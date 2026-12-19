! The original call remains the default for this private continuation build.
      subroutine trial_flux(trans)
      use radmod, only: nhor,nlev,nlep,dt,dp,dq,dftu,dftd,dlwfl,sigma,dsigma,mypid,nstep
      use trace_paths, only: trace_fit,read_trace_fit,trace_increments
      use iso_fortran_env, only: int64
      implicit none
      real,intent(in) :: trans(nhor,nlev)
      type(trace_fit),save :: fit
      real :: delta_up(nhor,nlep),delta_down(nhor,nlep),change(nhor,2)
      common /atlas_correction/ change
      logical,save :: first=.true., use_local=.false.
      logical :: present
      integer,save :: u, calls=0
      integer :: unit,h
      integer(int64) :: counts(3)
      integer(int64),save :: total(3)=0
      real,save :: methane=0.
      character(len=64) :: filename
      namelist /trace_trial/ use_local,methane
      if(first) then
        first=.false.
        inquire(file='trial_namelist',exist=present)
        if(present) then
          open(newunit=unit,file='trial_namelist',status='old',action='read')
          read(unit,nml=trace_trial)
          close(unit)
        endif
        if(use_local) then
          if(nlev/=15) error stop 'trial vertical grid'
          inquire(file='trace_table.dat',exist=present)
          if(present) error stop 'two trace treatments'
          call read_trace_fit(fit,'trace_fit.bin',methane)
          write(filename,'("trace_check_",i0,".bin")') mypid
          open(newunit=u,file=filename,status='new',action='write',form='unformatted',access='stream')
          write(u) 'WCTRIAL1',methane,sigma,dsigma
        endif
      endif
      if(.not.use_local) then
        call trace_flux(trans)
        return
      endif
      call trace_increments(fit,nhor,dt,dq(:,1:nlev),dp,trans,delta_up,delta_down,counts)
      dftu=dftu+delta_up
      dftd=dftd+delta_down
      dlwfl=dlwfl+delta_up+delta_down
      change(:,1)=delta_up(:,1)
      change(:,2)=delta_down(:,nlep)
      ! The clear diagnostic immediately precedes the normal radiation call.
      calls=calls+1
      if(mod(calls,2)==0) then
        total=total+counts
        if(mod(calls/2,143)==0) then
          h=1+mod(97*(calls/286)+53*mypid,nhor)
          write(u) int([nstep,h],int64),total,dp(h),dt(h,:),dq(h,1:nlev),trans(h,:), &
               delta_up(h,:),delta_down(h,:)
          flush(u)
        endif
      endif
      end subroutine
