! Linked to the ice routines, with no atmosphere or dynamics.
program check_ice
  use icemod
  implicit none
  real :: entering(NHOR), sunlight(NHOR),latent(NHOR),residual(NHOR)
  nprint=0
  nseaice=1
  nice=1
  ntskin=1
  nsnow=1
  xdt=1800.
  TFREEZE=273.15
  xmind=.10
  xls=0.
  xsst=TFREEZE
  xts=TFREEZE
  xiced=.05
  xiced(3:4)=0.
  xsst(3)=277.
  xiced(5)=.18
  xicec=0.
  xswfl=40.
  xheat=20.
  xheat(2)=-20.
  xsnow=0.
  xsnow(6)=.001
  xprs=0.
  xoflux=0.
  xscflx=0.
  xsmflx=0.
  entering=xiced
  call skintemp
  call mkcflux
  sunlight=xswfl
  call sea_ice_flux(sunlight)
  call subsnow
  call mkice
  latent=(entering-xiced)*CRHOI*CLFI/xdt
  residual=xheat-latent-xsmflx-xtsflux-xcflux
  print *, 'Thin ice melt and freeze powers, W/m2',latent(1:2)
  print *, 'Shortwave to water, W/m2',sunlight(1:5)
  print *, 'Maximum heat residual, W/m2',maxval(abs(residual))
  if (maxval(abs(latent(1:2)-xheat(1:2)))>1.e-8) error stop 'thin ice'
  if (abs(latent(6))>1.e-8 .or. abs(xsmflx(6)-20.)>1.e-8) error stop 'snow melt'
  if (any(sunlight(1:5)/=[0.,0.,40.,0.,0.])) error stop 'penetration'
  if (maxval(abs(residual))>1.e-8) error stop 'ice heat budget'
end program check_ice

subroutine mpgagp
  error stop 'unexpected diagnostic'
end subroutine mpgagp
