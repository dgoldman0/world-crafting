"""Basin projection, walls and runtime configuration for the lunar circulation comparison."""
from pathlib import Path

import numpy as np
from scipy.ndimage import label

DZ = (4, 5, 7, 10, 15, 22, 35, 55, 90, 145, 235, 380, 615, 995, 1610)
STEP = 1800
YEAR = 17160
RADIUS = 1737400.0
GRAVITY = 1.62421067065339
OMEGA = 2 * np.pi * 0.03660099581793362 / 86400


def connected(wet):
    """Four-neighbour connectivity, with longitude periodic and separate polar cells."""
    ids, count = label(wet)
    parent = np.arange(count + 1)

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for a, b in zip(ids[:, 0], ids[:, -1]):
        if a and b:
            parent[find(b)] = find(a)
    return np.array([find(i) for i in parent], dtype=np.int32)[ids]


def components(primary):
    """Relabel each connected piece independently after coarsening."""
    result = np.zeros_like(primary, dtype=np.int32)
    count = 0
    for body in np.unique(primary[primary != 0]):
        parts = connected(primary == body)
        for k in np.unique(parts[parts != 0]):
            count += 1
            result[parts == k] = count
    return result


def project(depth, sea, rotation, wet):
    """Rotate source pixels into the climate frame and sum wet area and volume.

    Each coarse wet cell uses its largest body by wet area. Lakes and seas
    remain separate on contact, even if the lake spills over its sill.
    The diagnostic wet_fraction divides pixel-centre quadrature by exact
    target area. It may slightly exceed one. Only wet selects model water.
    """
    if depth.shape != sea.shape or depth.shape[1] != 2 * depth.shape[0] or wet.shape != (32, 64):
        raise ValueError('incompatible lunar grids')
    if not np.allclose(rotation.T @ rotation, np.eye(3)) or np.linalg.det(rotation) < 0:
        raise ValueError('improper frame')
    if not np.isfinite(depth).all() or np.any(depth < 0):
        raise ValueError('invalid depths')
    sea_ids = connected(sea)
    raw = np.where(sea, sea_ids, -connected((depth > 0) & ~sea))
    ny, nx = depth.shape
    width = np.pi / ny
    lon = (np.arange(nx) + 0.5) * width
    boundaries = np.cumsum(np.polynomial.legendre.leggauss(32)[1])[:-1] - 1
    area, volume = np.zeros((2, wet.size))
    votes = [{} for _ in area]
    for start in range(0, ny, 64):
        j, i = np.where(raw[start:start+64])
        j += start
        phi = (j + 0.5) * width
        w = np.sin(phi)
        x, y, z = rotation @ np.array([w*np.cos(lon[i]), w*np.sin(lon[i]), np.cos(phi)])
        row = 31 - np.searchsorted(boundaries, z)
        col = np.floor(np.arctan2(y, x) * 32 / np.pi + 0.5).astype(int) % 64
        cell = 64*row + col
        area += np.bincount(cell, weights=w, minlength=wet.size)
        volume += np.bincount(cell, weights=w*depth[j, i], minlength=wet.size)
        stride = 2*raw.size
        key, index = np.unique(cell*stride + raw[j, i] + raw.size, return_inverse=True)
        for pair, share in zip(key, np.bincount(index, weights=w)):
            c, body = divmod(int(pair), stride)
            votes[c][body - raw.size] = votes[c].get(body - raw.size, 0.) + share
    primary = np.zeros_like(wet, dtype=int)
    purity = np.zeros_like(wet, dtype=float)
    for c in np.flatnonzero(wet):
        if not votes[c]:
            raise ValueError('water on air grid lacks depth')
        primary.flat[c] = max(votes[c], key=votes[c].get)
        purity.flat[c] = max(votes[c].values()) / area[c]
    mean = np.divide(volume, area, out=np.zeros_like(area), where=area > 0).reshape(wet.shape)
    return dict(raw_m=mean*wet, depth_m=wet*np.clip(mean, 16., sum(DZ)),
                body=primary, basin=components(primary), share=purity,
                wet_fraction=area.reshape(wet.shape) * (width * 2*np.sin(width/2)) /
                (np.polynomial.legendre.leggauss(32)[1][:, None] * np.pi/32))


def edges():
    """Water cells run south to north with a dry row beyond each polar cap."""
    interior = np.degrees(np.arcsin(np.cumsum(np.polynomial.legendre.leggauss(32)[1])[:-1] - 1))
    return np.r_[-89.8, -89.4, interior, 89.4, 89.8]


def grid_inputs(folder, depth, basin, temperature, columns=False, *, salinity=None):
    """Ocean binary files use the compiler's big-endian convention, longitude fastest."""
    wet = basin > 0
    if (depth.shape != (32, 64) or not np.array_equal(depth > 0, wet)
            or np.any(depth[wet] < 16) or np.any(depth > sum(DZ))
            or not np.isfinite(depth).all() or not np.isfinite(temperature).all()):
        raise ValueError('invalid water columns')

    def field(name, values):
        np.pad(values[..., ::-1, :], [(0, 0)]*(values.ndim-2) + [(1, 1), (0, 0)]).astype('>f8').tofile(folder/name)

    if salinity is not None:
        salt = np.asarray(salinity, dtype=float)
        if (salt.shape != wet.shape or not np.isfinite(salt).all()
                or np.any(salt < 0) or np.any(salt[~wet] != 0)):
            raise ValueError('invalid initial salinity')
        if np.any(temperature[salt > 0] <= 0):
            raise ValueError('salt basin starts at freshwater freezing')
        field('salt.bin', np.broadcast_to(salt, (len(DZ), *wet.shape)))
    field('bottom.bin', -depth)
    field('groups.bin', basin)
    areas = np.polynomial.legendre.leggauss(32)[1][:, None] * np.pi/32 * RADIUS**2
    field('air_area.bin', areas*wet)
    for name, axis, shift in [('west', 1, 1), ('south', 0, -1)]:
        adjacent = np.roll(basin, shift, axis)
        if axis == 0:
            adjacent[-1] = 0
        field(name+'.bin', wet & (adjacent > 0) & ((basin != adjacent) | columns))
    z = (np.cumsum(DZ) - 0.5*np.array(DZ))[:, None, None]
    t = 4 + (temperature - 4)*np.exp(-np.maximum(z - 50., 0.)/150.)
    t[1:] = np.maximum(0., t[1:])
    field('initial.bin', t*wet)
    (folder/'eedata').write_text(' &EEPARMS\n nTx=1, nTy=1, useSETRLSTK=.TRUE.,\n &\n')
    (folder/'data.pkg').write_text(' &PACKAGES\n useGGL90=.TRUE.,\n &\n')
    (folder/'data.ggl90').write_text(
        ' &GGL90_PARM01\n GGL90TKEmin=1.E-7, mxlMaxFlag=3, GGL90mixingLengthMin=3.,\n &\n')
    (folder/'ocean.mode').write_text(f'{int(columns)}\n')


def configure(folder: Path, start, steps=YEAR, columns=False, *, saline=False):
    if int((folder/'ocean.mode').read_text()) != int(columns) or start < 0 or steps <= 0:
        raise ValueError('ocean mode or step mismatch')
    if (folder/'salt.bin').is_file() != saline:
        raise ValueError('salinity input and mode disagree')
    if saline and (start % 143 or steps % 143):
        raise ValueError('salinity snapshots require whole 143-step intervals')
    # Pair salt profiles with the exchange record every 143 steps.
    dumps = ' dumpFreq=257400., dumpInitAndLast=.FALSE.,\n' if saline else ''
    tracer = " hydrogSaltFile='salt.bin',\n" if saline else ''
    switch = '.FALSE.' if columns else '.TRUE.'
    vectors = lambda a: ',\n '.join(', '.join(str(v) for v in a[i:i+3]) for i in range(0, len(a), 3))
    (folder/'data').write_text(f""" &PARM01
 gravity={GRAVITY}, gBaro={GRAVITY},
 rhoConst=1000., rhoNil=1000., HeatCapacity_Cp=4180.,
 rotationPeriod={2*np.pi/OMEGA}, selectCoriMap=2,
 tRef=15*4., sRef=15*0., eosType='JMD95Z', selectP_inEOS_Zc=0,
 implicitFreeSurface=.TRUE., rigidLid=.FALSE., nonlinFreeSurf=4, select_rStar=2,
 exactConserv=.TRUE., useRealFreshWaterFlux=.TRUE.,
 implicSurfPress=1., implicDiv2DFlow=1.,
 momStepping=.TRUE., tempAdvection={switch}, saltAdvection={switch},
 viscAh=400., viscAr=1.E-4, diffKrT=1.E-5, diffKrS=1.E-5,
 diffKhT=0., diffKhS=0., implicitDiffusion=.TRUE., implicitViscosity=.TRUE.,
 bottomDragQuadratic=0.0025, no_slip_sides=.FALSE., no_slip_bottom=.TRUE.,
 tempAdvScheme=33, saltAdvScheme=33, staggerTimeStep=.TRUE.,
 hFacMin=0.2, hFacMinDr=4.,
 readBinaryPrec=64, writeBinaryPrec=64, useSingleCpuIO=.TRUE., globalFiles=.TRUE.,
 &
 &PARM02
 cg2dMaxIters=500, cg2dTargetResidual=1.E-11,
 &
 &PARM03
 nIter0={start}, nTimeSteps={steps}, deltaT={STEP}.,
{dumps} pChkPtFreq={steps*STEP}., monitorFreq=257400.,
 &
 &PARM04
 usingSphericalPolarGrid=.TRUE., rSphere={RADIUS},
 xgOrigin=-2.8125, ygOrigin=-89.8, delX=64*5.625,
 delY={vectors(np.diff(edges()))},
 delR={vectors(DZ)},
 &
 &PARM05
{tracer} checkIniTemp=.FALSE., bathyFile='bottom.bin', hydrogThetaFile='initial.bin',
 addWwallFile='west.bin', addSwallFile='south.bin',
 &
""")
