! Small radiation state for the optional trial adapter.
module radmod
  implicit none
  integer, parameter :: nhor=40, nlev=15, nlep=16, mypid=0
  integer :: nstep=0
  real :: dt(nhor,nlep),dq(nhor,nlep),dp(nhor),sigma(nlev),dsigma(nlev)
  real :: dftu(nhor,nlep),dftd(nhor,nlep),dlwfl(nhor,nlep)
end module

program check_trace
  use radmod
  implicit none
  real :: trans(nhor,nlev), change(nhor,2)
  common /atlas_correction/ change
  integer :: i
  dsigma=1./15.
  sigma=[( (i-.5)/15., i=1,15 )]
  open(unit=10,file='profiles',status='old',action='read')
  do i=1,nhor
    read(10,*) dt(i,:),dq(i,1:nlev),dp(i),trans(i,:)
  enddo
  close(10)
  dftu=0.
  dftd=0.
  dlwfl=7.
  call trial_flux(trans)
  if (any(abs(dlwfl-7.-dftu-dftd)>1.e-11)) error stop 'net flux'
  if (any(change(:,1)/=dftu(:,1)).or.any(change(:,2)/=dftd(:,nlep))) error stop 'boundary'
  do i=1,nhor
    write(*,*) dftu(i,:),dftd(i,:)
  enddo
end program

subroutine trace_flux(trans)
  use radmod
  implicit none
  real, intent(in) :: trans(nhor,nlev)
  real :: change(nhor,2)
  common /atlas_correction/ change
  if (any(trans<0.)) error stop 'transmission'
  dftu=-1.
  dftd=2.
  dlwfl=dlwfl+dftu+dftd
  change(:,1)=dftu(:,1)
  change(:,2)=dftd(:,nlep)
end subroutine

include 'trace_trial.inc'
