! Rings of an array flown side by side, one tile standing for each, and what each flight amounts to.
!
! The pull, the light and the steps are those of array_dynamics.carry, and the readings those of array_dynamics.measure.
! array_flights.py compiles this file and calls it. REAL_BYTES, 8 or 4, sets the working precision. With ON_GPU the
! rings go to the graphics processor, and otherwise to the processor's threads.
!
! Lengths come in units of 1e7 m and times in units of 1e4 s, which keeps the numbers near one. Two things carry a long
! flight through in single precision. A ring's place and speed are each held as a number and what rounding took from it
! (Kahan's sum). An outside body's pull is taken in Battin's form, which never subtracts two nearly equal pulls.

module array_flights
  use iso_c_binding, only: c_int, c_float, c_double
  implicit none
  private
  public :: fly_rings, flies_on_gpu

#if REAL_BYTES == 4
  integer, parameter :: rk = c_float
#else
  integer, parameter :: rk = c_double
#endif
  integer, parameter :: settings = 10          ! numbers a ring brings, in the order `pull` takes them apart
  integer, parameter :: quarters = 4           ! of an orbit, each with a level for the patches
  integer, parameter :: readings = 9           ! numbers a flight comes down to, in the order `read_one` writes them
  integer, parameter :: most_rates = 128       ! rates of circling that `read_one` can try
  real(rk), parameter :: pi = 3.14159265358979323846_c_double, one = 1, two = 2, half = 0.5_rk

  type :: vec
    real(rk) :: x, y, z
  end type vec

  type, bind(c), public :: world
    real(rk) :: gm, radius, star_radius, pressure, step, fade
  end type world

  interface operator(+)
    module procedure plus
  end interface
  interface operator(-)
    module procedure minus
  end interface
  interface operator(*)
    module procedure times
  end interface

contains

  ! The parts of a vector are set one by one, since the constructor vec(...) would call flang's library each time.
  pure function at(x) result(a)
    !$omp declare target
    real(rk), intent(in) :: x(3)
    type(vec) :: a
    a%x = x(1); a%y = x(2); a%z = x(3)
  end function at

  pure function plus(a, b) result(c)
    !$omp declare target
    type(vec), intent(in) :: a, b
    type(vec) :: c
    c%x = a%x+b%x; c%y = a%y+b%y; c%z = a%z+b%z
  end function plus

  pure function minus(a, b) result(c)
    !$omp declare target
    type(vec), intent(in) :: a, b
    type(vec) :: c
    c%x = a%x-b%x; c%y = a%y-b%y; c%z = a%z-b%z
  end function minus

  pure function times(s, a) result(c)
    !$omp declare target
    real(rk), intent(in) :: s
    type(vec), intent(in) :: a
    type(vec) :: c
    c%x = s*a%x; c%y = s*a%y; c%z = s*a%z
  end function times

  pure function dot(a, b) result(s)
    !$omp declare target
    type(vec), intent(in) :: a, b
    real(rk) :: s
    s = a%x*b%x+a%y*b%y+a%z*b%z
  end function dot

  pure function cross(a, b) result(c)
    !$omp declare target
    type(vec), intent(in) :: a, b
    type(vec) :: c
    c%x = a%y*b%z-a%z*b%y; c%y = a%z*b%x-a%x*b%z; c%z = a%x*b%y-a%y*b%x
  end function cross

  pure function within(x, low, high) result(y)
    !$omp declare target
    real(rk), intent(in) :: x, low, high
    real(rk) :: y
    y = min(max(x, low), high)
  end function within

  ! Adds `part` to a sum held as `total` and the rounding `rest`.
  pure subroutine add(total, rest, part)
    !$omp declare target
    real(rk), intent(inout) :: total, rest
    real(rk), intent(in) :: part
    real(rk) :: whole, grown
    whole = part+rest
    grown = total+whole
    rest = whole-(grown-total)
    total = grown
  end subroutine add

  ! The acceleration of a tile at q moving at v: the origin's pull, the outside bodies' and the push of light. `sky` is
  ! the star's place and then the bodies', at this moment, and `level` how far the patches are switched by quarter: the
  ! sunward half on the way toward the star and away from it, and the far half likewise.
  pure function pull(w, bodies, sky, gm_body, grid, push, ring, level, q, v) result(a)
    !$omp declare target
    type(world), intent(in) :: w
    integer, intent(in) :: bodies, grid
    real(rk), intent(in) :: sky(3, 0:bodies), gm_body(bodies), push(3, grid), ring(settings)
    real(rk), intent(in) :: level(quarters)
    type(vec), intent(in) :: q, v
    type(vec) :: a, p, d, star, pole, motion, outward, normal
    real(rk) :: r2, d2, far, c, f, up, tilt, cos_u, free, rise, chi, mu, x, reflected, absorbed, clear, load
    real(rk) :: loading, side, night, day, back, service, shingle, steeper, reach, nearing, ahead, along, inside
    real(rk), parameter :: edge_on = merge(1e-12_c_double, 1e-6_c_double, rk == c_double)
    integer :: b, i, quarter

    r2 = dot(q, q)
    a = (-w%gm/(r2*sqrt(r2)))*q
    do b = 1, bodies
      p = at(sky(1, b))
      d = q-p
      d2 = dot(d, d)
      c = dot(q, q-two*p)/dot(p, p)
      f = c*(3+c*(3+c))/(one+(one+c)*sqrt(one+c))
      a = a+(-gm_body(b)/(d2*sqrt(d2)))*(q+f*p)
    end do

    loading = ring(1); side = ring(2); night = ring(3); day = ring(4); back = ring(5); service = ring(6)
    shingle = ring(7); steeper = ring(8)
    d = at(sky(1, 0))-q
    d2 = dot(d, d)
    far = sqrt(d2)
    star = (one/far)*d
    pole = cross(q, v)
    pole = (one/sqrt(dot(pole, pole)))*pole
    motion = (one/sqrt(dot(v, v)))*v
    outward = cross(motion, pole)
    up = dot(star, q)                            ! toward the star from the plane through the origin
    tilt = dot(star, pole)
    cos_u = within(up/sqrt(r2*max(one-tilt*tilt, edge_on)), -one, one)

    c = abs(cos_u)                               ! the roll toward the free side, array_roll.free_roll
    if (cos_u > 0) then
      rise = within((acos(cos_u)-service)/(half*pi-service), 0._rk, one)
      free = day*sin(pi*rise)**2
      chi = side*free
      quarter = 1
    else
      free = night*c*c-asin(back*c*c/(c*c*c+w%fade**3))
      chi = -side*free
      shingle = shingle+steeper*c*c
      quarter = 3
    end if
    chi = chi+ring(9)                            ! what a steering tile adds
    normal = sin(shingle)*motion+cos(shingle)*(cos(chi)*outward-sin(chi)*pole)
    mu = dot(normal, star)

    ! Patches switch where a tile crosses toward and away from the star, and the origin's shadow takes its light within
    ! minutes. Both are averaged over the way it goes in a step, half to either side, or the light of a turn would hang on
    ! where the steps fall.
    reach = half*w%step*sqrt(dot(v, v))
    nearing = dot(motion, star)
    ahead = within(half+half*nearing*sqrt(r2)/reach, 0._rk, one)

    x = (cos_u+one)*half*(grid-1)                ! the film's shares, tabled in even steps of cos u
    i = min(int(x), grid-2)
    x = x-i
    reflected = push(1, i+1)*(one-x)+push(1, i+2)*x &
              +(push(3, i+1)*(one-x)+push(3, i+2)*x)*(level(quarter)*ahead+level(quarter+1)*(one-ahead)+ring(10))
    absorbed = push(2, i+1)*(one-x)+push(2, i+2)*x

    clear = one
    if (up < 0) then
      reach = max(reach, -up*w%star_radius/far)  ! the star's disc blurs the edge too
      along = (dot(q, motion)-up*nearing)/sqrt(max(one-nearing*nearing, edge_on))
      inside = sqrt(max(w%radius*abs(w%radius)-max(r2-up*up-along*along, 0._rk), 0._rk))
      clear = one-max(min(along+reach, inside)-max(along-reach, -inside), 0._rk)/(two*reach)
    end if
    load = -w%pressure/d2/loading*abs(mu)*clear
    a = a+load*(absorbed*star+(two*reflected*mu)*normal)
  end function pull

  ! One ring from the `first` of its steps up to the `last`, by fourth-order Runge-Kutta steps, its own steps counted from
  ! the sky's step `start` of `whole`. The patches' levels stand at even marks from the sky's start to its end, and each
  ! step takes them at its middle. `state` holds the ring's place, what rounding took from that, its speed and what
  ! rounding took from that. `path` keeps every `keep`th place and speed.
  pure subroutine fly_one(w, bodies, whole, sky, gm_body, grid, push, ring, marks, levels, start, first, last, keep, &
      state, j, rings, path)
    !$omp declare target
    type(world), intent(in) :: w
    integer, intent(in) :: bodies, whole, grid, marks, start, first, last, keep, j, rings
    real(rk), intent(in) :: sky(3, 0:bodies, 0:*), gm_body(bodies), push(3, grid), ring(settings), levels(quarters, marks)
    real(rk), intent(inout) :: state(3, 4), path(rings, 6, *)
    type(vec) :: q, v, q_rest, v_rest, a1, a2, a3, a4, v2, v3, v4, dq, dv
    real(rk) :: h, h2, h6, level(quarters), x
    integer :: s, i, k, m

    q = at(state(1, 1)); q_rest = at(state(1, 2)); v = at(state(1, 3)); v_rest = at(state(1, 4))
    h = w%step; h2 = h/2; h6 = h/6
    do i = first, last-1
      if (mod(i, keep) == 0) then
        k = i/keep+1
        path(j, 1, k) = q%x; path(j, 2, k) = q%y; path(j, 3, k) = q%z
        path(j, 4, k) = v%x; path(j, 5, k) = v%y; path(j, 6, k) = v%z
      end if
      s = start+i
      x = (s+half)/whole*(marks-1)
      k = min(int(x), max(marks-2, 0))
      x = x-k
      do m = 1, quarters
        level(m) = levels(m, k+1)*(one-x)+levels(m, min(k+2, marks))*x
      end do
      a1 = pull(w, bodies, sky(1, 0, 2*s), gm_body, grid, push, ring, level, q, v)
      v2 = v+h2*a1
      a2 = pull(w, bodies, sky(1, 0, 2*s+1), gm_body, grid, push, ring, level, q+h2*v, v2)
      v3 = v+h2*a2
      a3 = pull(w, bodies, sky(1, 0, 2*s+1), gm_body, grid, push, ring, level, q+h2*v2, v3)
      v4 = v+h*a3
      a4 = pull(w, bodies, sky(1, 0, 2*s+2), gm_body, grid, push, ring, level, q+h*v3, v4)
      dq = h6*(v+two*(v2+v3)+v4)
      dv = h6*(a1+two*(a2+a3)+a4)
      call add(q%x, q_rest%x, dq%x); call add(q%y, q_rest%y, dq%y); call add(q%z, q_rest%z, dq%z)
      call add(v%x, v_rest%x, dv%x); call add(v%y, v_rest%y, dv%y); call add(v%z, v_rest%z, dv%z)
    end do
    state(1, 1) = q%x; state(2, 1) = q%y; state(3, 1) = q%z
    state(1, 2) = q_rest%x; state(2, 2) = q_rest%y; state(3, 2) = q_rest%z
    state(1, 3) = v%x; state(2, 3) = v%y; state(3, 3) = v%z
    state(1, 4) = v_rest%x; state(2, 4) = v_rest%y; state(3, 4) = v_rest%z
  end subroutine fly_one

  ! What one kept flight comes down to, as array_dynamics.measure takes it. The fits arrive as the sums to take over the
  ! kept states: `weight` gives a trend a day, and `wave` the circling at each rate tried, with its mean. Where no rate
  ! can be judged, as in a flight that keeps one state, `found` keeps what the caller put there for the eccentricities.
  pure subroutine read_one(gm, rings, kept, rates, toward, along, sun, weight, wave, mean_wave, path, j, found)
    !$omp declare target
    real(rk), intent(in) :: gm
    integer, intent(in) :: rings, kept, rates, j
    real(rk), intent(in) :: toward(3, kept), along(3, kept), sun(3, kept), weight(kept), wave(2, rates, kept)
    real(rk), intent(in) :: mean_wave(2, rates), path(rings, 6, kept)
    real(rk), intent(inout) :: found(readings)
    type(vec) :: q, v, h, e, across
    real(rk) :: circling(2, most_rates), node, lean, leans, leaning, turning, spiral, angle, last, whole, size2
    real(rk) :: speed2, r, wide
    real(rk) :: first_wide, first_x, first_y, x, y, mean_x, mean_y, on, off, gain, best, free
    integer :: t, i

    node = 0; leans = 0; leaning = 0; turning = 0; spiral = 0; mean_x = 0; mean_y = 0
    last = 0; whole = 0; first_wide = 0; first_x = 0; first_y = 0
    do i = 1, rates
      circling(1, i) = 0; circling(2, i) = 0
    end do
    do t = 1, kept
      q%x = path(j, 1, t); q%y = path(j, 2, t); q%z = path(j, 3, t)
      v%x = path(j, 4, t); v%y = path(j, 5, t); v%z = path(j, 6, t)
      h = cross(q, v)
      size2 = dot(h, h)
      h = (one/sqrt(size2))*h
      on = dot(h, at(toward(1, t))); off = dot(h, at(along(1, t)))
      node = node+size2
      lean = asin(min(sqrt(on*on+off*off), one))
      leans = leans+lean
      leaning = leaning+weight(t)*lean
      angle = atan2(off, on)                     ! counted on past half a turn
      if (t > 1) whole = whole-anint((angle-last)/(two*pi))
      last = angle
      turning = turning+weight(t)*(angle+two*pi*whole)
      r = sqrt(dot(q, q)); speed2 = dot(v, v)
      wide = one/(two/r-speed2/gm)
      e = (one/gm)*((speed2-gm/r)*q-dot(q, v)*v)
      across = at(sun(1, t))
      across = across-dot(h, across)*h
      across = (one/sqrt(dot(across, across)))*across
      x = -dot(e, across); y = -dot(e, cross(h, across))
      if (t == 1) then                           ! what is common to all would only cost digits
        first_wide = wide; first_x = x; first_y = y
      end if
      spiral = spiral+weight(t)*(wide-first_wide)
      x = x-first_x; y = y-first_y
      mean_x = mean_x+x; mean_y = mean_y+y
      do i = 1, rates
        circling(1, i) = circling(1, i)+wave(1, i, t)*x+wave(2, i, t)*y
        circling(2, i) = circling(2, i)+wave(1, i, t)*y-wave(2, i, t)*x
      end do
    end do
    mean_x = mean_x/kept; mean_y = mean_y/kept
    best = -one
    do i = 1, rates                              ! least squares of a rest and a circling about it, the best rate kept
      x = circling(1, i)/kept-mean_wave(1, i)*mean_x-mean_wave(2, i)*mean_y
      y = circling(2, i)/kept-mean_wave(1, i)*mean_y+mean_wave(2, i)*mean_x
      free = one-mean_wave(1, i)**2-mean_wave(2, i)**2
      gain = (x*x+y*y)/free
      if (gain > best) then
        best = gain
        x = x/free; y = y/free
        found(5) = first_x+mean_x-(x*mean_wave(1, i)-y*mean_wave(2, i))
        found(6) = first_y+mean_y-(x*mean_wave(2, i)+y*mean_wave(1, i))
        found(7) = x; found(8) = y
      end if
    end do
    found(1) = node/kept/gm; found(2) = leans/kept; found(3) = turning; found(4) = spiral
    found(9) = leaning
  end subroutine read_one

  ! 1 where this library's rings fly on the graphics processor, and 0 where they stay on the processor.
  integer(c_int) function flies_on_gpu() bind(c)
#ifdef ON_GPU
    use omp_lib, only: omp_is_initial_device
    integer :: there

    there = 0
    !$omp target map(tofrom: there)
    there = merge(0, 1, omp_is_initial_device())
    !$omp end target
    flies_on_gpu = there
#else
    flies_on_gpu = 0
#endif
  end function flies_on_gpu

  ! Flies `rings` rings through `steps` steps, each from its own step `start` of a sky of `whole`, and from the places and
  ! speeds in `state`, where it leaves the last ones. It reads the flights into `found` where `rates` is above 0, which
  ! takes flights that start with the sky. The graphics processor takes `chunk` steps at a launch, so that other work on it
  ! gets its turn, and returns the kept states in `path` where `whole_path` is set. The processor writes them either way.
  ! The answer is 0, or 1 where more rates are asked for than `read_one` has room for.
  integer(c_int) function fly_rings(w, rings, kinds, grid, bodies, whole, steps, keep, kept, marks, rates, whole_path, &
      chunk, threads, sky, gm_body, push, kind, start, ring, levels, toward, along, sun, weight, wave, mean_wave, state, &
      path, found) bind(c)
    type(world), intent(in) :: w
    integer(c_int), value :: rings, kinds, grid, bodies, whole, steps, keep, kept, marks, rates, whole_path, chunk, threads
    real(rk), intent(in) :: sky(3, 0:bodies, 0:2*whole), gm_body(bodies), push(3, grid, kinds), ring(settings, rings)
    integer(c_int), intent(in) :: kind(rings), start(rings)
    real(rk), intent(in) :: levels(quarters, marks, rings)
    real(rk), intent(in) :: toward(3, kept), along(3, kept), sun(3, kept), weight(kept), wave(2, max(rates, 1), kept)
    real(rk), intent(in) :: mean_wave(2, max(rates, 1))
    real(rk), intent(inout) :: state(3, 4, rings), path(rings, 6, kept), found(readings, rings)
    integer :: first, last, j

    fly_rings = merge(1, 0, rates > most_rates)
    if (rates > most_rates) return
#ifdef ON_GPU
    !$omp target data map(to: w, sky, gm_body, push, kind, start, ring, levels, toward, along, sun, weight, wave) &
    !$omp& map(to: mean_wave) map(tofrom: state, found) map(alloc: path)
    do first = 0, steps-1, chunk
      last = min(first+chunk, steps)
      !$omp target teams distribute parallel do
      do j = 1, rings
        call fly_one(w, bodies, whole, sky, gm_body, grid, push(1, 1, kind(j)), ring(1, j), marks, levels(1, 1, j), &
                     start(j), first, last, keep, state(1, 1, j), j, rings, path)
      end do
    end do
    if (rates > 0) then
      !$omp target teams distribute parallel do
      do j = 1, rings
        call read_one(w%gm, rings, kept, rates, toward, along, sun, weight, wave, mean_wave, path, j, found(1, j))
      end do
    end if
    if (whole_path > 0) then
      !$omp target update from(path)
    end if
    !$omp end target data
#else
    first = 0
    last = steps
    !$omp parallel do num_threads(threads) schedule(dynamic)
    do j = 1, rings
      call fly_one(w, bodies, whole, sky, gm_body, grid, push(1, 1, kind(j)), ring(1, j), marks, levels(1, 1, j), &
                   start(j), first, last, keep, state(1, 1, j), j, rings, path)
      if (rates > 0) then
        call read_one(w%gm, rings, kept, rates, toward, along, sun, weight, wave, mean_wave, path, j, found(1, j))
      end if
    end do
#endif
  end function fly_rings

end module array_flights
