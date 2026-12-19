! Exercise the actual rain and snow routine, including the second phase decision at the ground.
program check_fall
  use rainmod
  implicit none
  real :: unit_flux, control(NHOR)
  integer :: j
  ga=10.
  gascon=287.
  acpd=1005.
  rdbrv=287./461.51
  ra1=610.78
  ra2=17.2693882
  ra4=35.86
  dp=100000.
  sigma=[.1,.4,.8]
  dsigma=[.2,.4,.4]
  deltsec=900.
  deltsec2=1800.
  unit_flux=ga/dp(1)/86400.
  dt(:,1)=260.
  dt(:,2)=280.
  dt(:,3)=268.
  dt(:,4)=280.
  dt(2,4)=268.
  dq=0.
  dprcl=0.
  dprll=0.
  dprscl=0.
  dprsll=0.
  dprcl(:,1)=unit_flux
  dprll(:,2)=2.*unit_flux
  nevapprec=0
  do j=0,3
    nstep=10+j
    dqdt=0.
    dtdt=0.
    if(j==1) nfallsteps=2
    if(j==3) then
      ! Tiny fluxes in dry air vanish in the layers where they form.
      nevapprec=1
      dprcl=dprcl*.001
      dprll=dprll*.001
    endif
    call mkrain
    if(j==0) then
      if(allocated(fall_total)) error stop 'active by default'
      control=dprl+dprc
    else if(j<3) then
      if(any(control/=dprl+dprc)) error stop 'precipitation changed'
    endif
  enddo
  call rainstop
end program
