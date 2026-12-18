! Local methane and nitrous oxide absorption in the warm Open Moon experiment.
! Input temperatures in K, pressure in Pa, specific humidity in kg/kg.
! Flux increments (W/m2) are positive downward in both directions.
module trace_paths
  use, intrinsic :: iso_fortran_env, only: real64, int64, iostat_end
  use, intrinsic :: ieee_arithmetic, only: ieee_is_finite
  implicit none
  private
  integer, parameter :: rk=real64, nz=15, paths=120
  public :: trace_fit, read_trace_fit, trace_increments

  type trace_fit
    private
    real(rk) :: centre(8,paths), scale(8,paths), coef(15,3,paths)
    real(rk) :: lower(3,paths), upper(3,paths)
    real(rk) :: curve(0:3,140:330,paths)
    real(rk) :: ds(nz), sigma(nz)
    logical :: ready=.false.
  end type

contains
  subroutine read_trace_fit(fit, filename, methane)
    type(trace_fit), intent(out) :: fit
    character(*), intent(in) :: filename
    real(rk), intent(in) :: methane
    character(8) :: magic
    real(rk) :: table(0:4,140:330), slope(0:3)
    integer :: u, k, l, status
    if (.not.ieee_is_finite(methane) .or. methane<22.59_rk .or. methane>22.61_rk) &
        error stop 'trace_paths: methane outside the warm trial'
    open(newunit=u,file=filename,status='old',action='read',access='stream',form='unformatted')
    read(u) magic,fit%ds,fit%sigma
    if (magic/='WCPATH01') error stop 'trace_paths: wrong format'
    if (.not.all(ieee_is_finite(fit%ds)) .or. .not.all(ieee_is_finite(fit%sigma))) error stop 'trace_paths: grid'
    if (minval(fit%ds)<=0 .or. abs(sum(fit%ds)-1._rk)>1.e-10_rk) error stop 'trace_paths: layer thickness'
    do k=1,nz
      if (fit%sigma(k)<=sum(fit%ds(:k-1)).or.fit%sigma(k)>=sum(fit%ds(:k))) error stop 'trace_paths: level'
    enddo
    do k=1,paths
      read(u) fit%centre(:,k),fit%scale(:,k),fit%coef(:,:,k),fit%lower(:,k),fit%upper(:,k),table
      if (.not.all(ieee_is_finite(table))) error stop 'trace_paths: invalid curves'
      fit%curve(:,: ,k)=table(:3,:)
      fit%curve(0,:,k)=table(0,:)+(methane-22.598_rk)*table(4,:)
      ! All corners of the bounded score range must give increasing positive emission.
      do l=140,330
        slope=fit%curve(:,l,k)
        if (l>140) slope=slope-fit%curve(:,l-1,k)
        if (slope(0)+sum(min(slope(1:)*fit%lower(:,k),slope(1:)*fit%upper(:,k)))<=0) &
            error stop 'trace_paths: source outside physical bounds'
      enddo
    enddo
    read(u,iostat=status) magic(1:1)
    close(u)
    if (status/=iostat_end) error stop 'trace_paths: trailing data'
    if (.not.all(ieee_is_finite(fit%centre)).or..not.all(ieee_is_finite(fit%scale)).or. &
        .not.all(ieee_is_finite(fit%coef)).or..not.all(ieee_is_finite(fit%lower)).or. &
        .not.all(ieee_is_finite(fit%upper))) error stop 'trace_paths: nonfinite fit'
    if (any(fit%scale<=0).or.any(fit%lower>fit%upper)) error stop 'trace_paths: invalid fit'
    fit%ready=.true.
  end subroutine

  subroutine trace_increments(fit,n,t,q,p,trans,up,down,limits)
    type(trace_fit), intent(in) :: fit
    integer, intent(in) :: n
    real(rk), intent(in) :: t(n,nz+1),q(n,nz),p(n),trans(n,nz)
    real(rk), intent(out) :: up(n,nz+1),down(n,nz+1)
    integer(int64), intent(out) :: limits(3)
    real(rk) :: water(n),level(n),square(n),thermal(n),air(n),mask(n),frac(n,nz+1)
    real(rk) :: x(15),score(3),a(0:3),m,r,w,change(4),humidity,thickness
    integer :: i,j,k,l,cell,src(4),ix(n,nz+1),idx
    if (.not.fit%ready .or. n<1) error stop 'trace_paths: uninitialised'
    if (.not.all(ieee_is_finite(t)).or..not.all(ieee_is_finite(q)).or. &
        .not.all(ieee_is_finite(p)).or..not.all(ieee_is_finite(trans))) error stop 'trace_paths: invalid profile'
    if (any(p<=0).or.any(t<140).or.any(t>330).or.any(trans<0).or.any(trans>1)) error stop 'trace_paths: range'
    ix=min(329,int(t))
    frac=t-ix
    up=0
    down=0
    limits=[int(n,int64)*paths,0_int64,0_int64]
    k=0
    do i=1,nz
      water=0
      level=0
      square=0
      thermal=0
      air=0
      mask=1
      thickness=0
      do j=i,nz
        k=k+1
        thickness=thickness+fit%ds(j)
        src=[j+1,j,i,max(1,i-1)]
        do cell=1,n
          mask(cell)=mask(cell)*trans(cell,j)
          humidity=max(0._rk,q(cell,j))
          m=humidity*fit%ds(j)*p(cell)/1.62421067065339_rk
          water(cell)=water(cell)+m
          level(cell)=level(cell)+m*fit%sigma(j)
          square(cell)=square(cell)+m*humidity
          thermal(cell)=thermal(cell)+m*(t(cell,j)-270._rk)
          air(cell)=air(cell)+fit%ds(j)*t(cell,j)
          w=water(cell)+0.25_rk
          r=1._rk/w
          x(1)=1
          x(2:9)=[log(w),p(cell),air(cell)/thickness,level(cell)*r,square(cell)*r, &
                thermal(cell)*r,t(cell,j)-t(cell,i),water(cell)*r]
          x(2:9)=(x(2:9)-fit%centre(:,k))*fit%scale(:,k)
          if (any(abs(x(2:9))>4)) limits(2)=limits(2)+1
          x(2:9)=max(-4._rk,min(4._rk,x(2:9)))
          x(10:12)=x(2:4)**2
          x(13:15)=[x(2)*x(3),x(2)*x(4),x(3)*x(4)]
          do l=1,3
            score(l)=dot_product(x,fit%coef(:,l,k))
          enddo
          if (any(score<fit%lower(:,k)).or.any(score>fit%upper(:,k))) limits(3)=limits(3)+1
          score=max(fit%lower(:,k),min(score,fit%upper(:,k)))
          do l=1,4
            idx=ix(cell,src(l))
            a=fit%curve(:,idx,k)+frac(cell,src(l))*(fit%curve(:,idx+1,k)-fit%curve(:,idx,k))
            change(l)=a(0)+dot_product(a(1:),score)
          enddo
          if (i==1) change(4)=0
          up(cell,i)=up(cell,i)+mask(cell)*(change(1)-change(2))
          down(cell,j+1)=down(cell,j+1)+mask(cell)*(change(3)-change(4))
        enddo
      enddo
    enddo
  end subroutine
end module
