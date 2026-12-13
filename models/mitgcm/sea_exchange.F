#include "PACKAGES_CONFIG.h"
#include "CPP_OPTIONS.h"

C     One tile, one thread. ExoPlaSim has north first, MITgcm south
C     first and two additional dry boundary rows. The climate
C     records are means over 143 half-hour exchanges, plus end states.
      SUBROUTINE SEA_EXCHANGE( input, iter, myThid )
      USE, INTRINSIC :: IEEE_ARITHMETIC
      IMPLICIT NONE
#include "SIZE.h"
#include "EEPARAMS.h"
#include "PARAMS.h"
#include "FFIELDS.h"
#include "DYNVARS.h"
#include "GRID.h"
#include "SURFACE.h"
      _RL wind2(1-OLx:sNx+OLx,1-OLy:sNy+OLy,nSx,nSy)
      COMMON /SEA_WIND/ wind2
      SAVE /SEA_WIND/
      LOGICAL input
      INTEGER iter, myThid
      INTEGER na,nb,ng
      PARAMETER (na=sNx, nb=sNy-2, ng=na*nb)
      INTEGER i,j,k,l,g,iw,n,unit,interval
      PARAMETER (interval=143)
      INTEGER, SAVE :: airFile,seaFile,stats,tick=0
      INTEGER, SAVE :: body(na,sNy)
      REAL*8, SAVE :: air(na,nb,8), reply(na,nb,2)
      REAL*8, SAVE :: block(na,nb,11),area(na,sNy)
      REAL*8, SAVE :: basinA(ng)
      REAL*8 inputMap(na,sNy),rate(ng)
      REAL*8 coeff,transfer,wtr,temp,cpv,speed,seaA
      REAL*8 state(na,nb,2+Nr)
      LOGICAL, SAVE :: isolated

      IF (input) THEN
       IF (tick.EQ.0) THEN
        IF (sNx.NE.64.OR.sNy.NE.34.OR.Nr.NE.15.OR.
     &      deltaTClock.NE.1800.D0) ERROR STOP 'sea grid'
        OPEN(newunit=unit,file='ocean.mode',status='old')
        READ(unit,*) n
        isolated=n.EQ.1
        CLOSE(unit)
        IF (isolated.EQV.tempAdvection)
     &      ERROR STOP 'sea mode'
        OPEN(newunit=unit,file='groups.bin',status='old',
     &       form='unformatted',access='stream')
        READ(unit) inputMap
        CLOSE(unit)
        body=NINT(inputMap)
        IF (MINVAL(body).LT.0.OR.MAXVAL(body).GT.ng)
     &    ERROR STOP 'basin id'
        OPEN(newunit=unit,file='air_area.bin',status='old',
     &       form='unformatted',access='stream')
        READ(unit) area
        CLOSE(unit)
        basinA=0.D0
        DO j=1,sNy
         DO i=1,na
          g=body(i,j)
          IF ((g.GT.0).NEQV.(hFacC(i,j,1,1,1).GT.0.D0))
     &      ERROR STOP 'sea mask'
          IF (g.GT.0) basinA(g)=basinA(g)+rA(i,j,1,1)
         ENDDO
        ENDDO
        OPEN(newunit=airFile,file='air.pipe',status='old',
     &       action='read',form='unformatted',access='stream',
     &       convert='little_endian')
        OPEN(newunit=seaFile,file='sea.pipe',status='old',
     &       action='write',form='unformatted',access='stream',
     &       convert='little_endian')
        OPEN(newunit=stats,file='sea.series',status='new',
     &       action='write',form='unformatted',access='stream')
        block=0.D0
       ENDIF
       tick=tick+1
       READ(airFile) n,air
       IF (n.NE.tick.OR.iter.NE.nIter0+tick-1.OR.
     &    .NOT.ALL(IEEE_IS_FINITE(air))) ERROR STOP 'air step'
       rate=0.D0
       wind2=0.D0
       DO j=2,sNy-1
        l=sNy-j
        DO i=1,na
         g=body(i,j)
         IF ((g.GT.0).NEQV.(air(i,l,8).LT.0.5D0))
     &     ERROR STOP 'air mask'
         IF (g.EQ.0) CYCLE
         IF (ABS(air(i,l,7)-273.15D0-theta(i,j,1,1,1))
     &      .GT.1.D-8) ERROR STOP 'surface temperature handoff'
         rate(g)=rate(g)+air(i,l,3)*area(i,j)
        ENDDO
       ENDDO
C      Route the atmosphere water imbalance to an external reservoir
C      in each connected basin. Isolated columns maintain local level.
       DO j=2,sNy-1
        l=sNy-j
        DO i=1,na
         g=body(i,j)
         IF (g.EQ.0) CYCLE
         iw=MOD(i+na-2,na)+1
         coeff=area(i,j)/rA(i,j,1,1)
         Qnet(i,j,1,1)=-air(i,l,1)*coeff
         Qsw(i,j,1,1)=-air(i,l,2)*coeff
         wtr=air(i,l,3)*coeff-rate(g)/basinA(g)
         IF (isolated) wtr=0.D0
         EmPmR(i,j,1,1)=-1000.D0*wtr
         wind2(i,j,1,1)=(air(i,l,4)**2+air(i,l,5)**2)
     &                 *mass2rUnit**2
         fu(i,j,1,1)=air(i,l,4)
         fv(i,j,1,1)=air(i,l,5)
         IF (body(iw,j).EQ.g) fu(i,j,1,1)=
     &       0.5D0*(air(iw,l,4)+air(i,l,4))
         IF (body(i,j-1).EQ.g) fv(i,j,1,1)=
     &       0.5D0*(air(i,l+1,5)+air(i,l,5))
         block(i,l,1:5)=block(i,l,1:5)+air(i,l,1:5)
         block(i,l,6)=block(i,l,6)+wtr/coeff
         block(i,l,7)=block(i,l,7)+wtr/coeff*1000.D0
     &                  *HeatCapacity_Cp*theta(i,j,1,1,1)
        ENDDO
       ENDDO
       _EXCH_XY_RL( wind2, myThid )
       _EXCH_XY_RS( Qnet, myThid )
       _EXCH_XY_RS( Qsw, myThid )
       _EXCH_XY_RS( EmPmR, myThid )
       CALL EXCH_UV_XY_RS( fu,fv,.TRUE.,myThid )
       IF (tick.GT.1) RETURN
      ELSE
C      Restore the upper layer to freezing when ice remains or the
C      surface supercools. Return the heat used, per unit air area.
       IF (iter.NE.nIter0+tick) ERROR STOP 'sea step'
       reply=0.D0
       cpv=rhoConst*HeatCapacity_Cp
       DO j=2,sNy-1
        l=sNy-j
        DO i=1,na
         IF (body(i,j).EQ.0) CYCLE
         transfer=0.D0
         DO k=1,Nr
          temp=theta(i,j,k,1,1)
C         Only freshwater ice is represented in this comparison.
          IF (hFacC(i,j,k,1,1).GT.0.D0.AND.
     &        salt(i,j,k,1,1).GT.0.D0.AND.
     &        (temp.LE.0.D0.OR.air(i,l,6).GT.0.D0))
     &      ERROR STOP 'salt basin reached fresh ice threshold'
          IF (temp.LT.0.D0.OR.
     &        (k.EQ.1.AND.air(i,l,6).GT.0.D0)) THEN
           transfer=transfer-temp*cpv*drF(k)*hFacC(i,j,k,1,1)
     &              *rA(i,j,1,1)/area(i,j)/deltaTClock
           theta(i,j,k,1,1)=0.D0
          ENDIF
         ENDDO
         reply(i,l,1)=theta(i,j,1,1,1)+273.15D0
         reply(i,l,2)=transfer
         speed=SQRT(0.5D0*(uVel(i,j,1,1,1)**2
     &         +uVel(i+1,j,1,1,1)**2+vVel(i,j,1,1,1)**2
     &         +vVel(i,j+1,1,1,1)**2))
         block(i,l,8)=block(i,l,8)+transfer
         block(i,l,9)=block(i,l,9)+speed
         block(i,l,10)=block(i,l,10)+theta(i,j,1,1,1)
         block(i,l,11)=block(i,l,11)+air(i,l,6)
        ENDDO
       ENDDO
       _EXCH_XYZ_RL( theta, myThid )
       IF (.NOT.ALL(IEEE_IS_FINITE(reply)).OR.
     &    MAXVAL(reply(:,:,1)).GT.330.D0) ERROR STOP 'sea return'
       WRITE(seaFile) tick,reply
       FLUSH(seaFile)
       IF (MOD(tick,interval).NE.0.AND.iter.NE.nEndIter) RETURN
      ENDIF
C     Initial and end-of-interval column heat (relative to 0 C) and
C     volume per air area, and potential temperatures by layer.
      state=0.D0
      DO j=2,sNy-1
       l=sNy-j
       DO i=1,na
        IF (body(i,j).EQ.0) CYCLE
        seaA=rA(i,j,1,1)/area(i,j)
        DO k=1,Nr
         wtr=drF(k)*hFacC(i,j,k,1,1)*seaA
         temp=theta(i,j,k,1,1)
         state(i,l,1)=state(i,l,1)
     &         +rhoConst*HeatCapacity_Cp*wtr*temp
         state(i,l,2)=state(i,l,2)+wtr
         state(i,l,2+k)=temp
        ENDDO
       ENDDO
      ENDDO
      IF (input) THEN
       WRITE(stats) state
      ELSE
       n=MOD(tick-1,interval)+1
       WRITE(stats) block/DBLE(n),state
       FLUSH(stats)
       block=0.D0
      ENDIF
      RETURN
      END
