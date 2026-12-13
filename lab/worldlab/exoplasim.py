"""ExoPlaSim's adapter: the input files of a GCM run, written from the lab's specifications, derivations and
calibrations (lab/design/architecture.md, "Model adapters"; plan.md, stage 2).

The lab writes every namelist PlaSim reads. Each starts from its template in the pinned ExoPlaSim 3.4.2 archive
and takes the entries ExoPlaSim's own `configure` writes for the same world (exoplasim/__init__.py:2469-2966, coded
here for the settings the lab uses), then the switches of the lab's patch series (models/exoplasim/README.md) and
the calibrations the run reads. `configure_arguments` gives the arguments under which `configure` writes the same
namelists, which the tests run in the lab's environment; the entries the lab writes otherwise are its
`departures`, each with its reason.

A run's calibrations come from the stages that fit them. `Calibrations.identity()` takes each at its identity
default, the released model's own value, with the curved air's terms and the gas bands off, as a world's first run
does (plan.md); otherwise every calibration the run's switches use must be given. A first run whose scenario
states a Rayleigh scale writes that scale in RAYSCALE (`rayleigh_scale`), as the Earth control's does: the
reciprocal of the coefficient `solarini` computes for its star file (defect log B16). `resolve` gives the switches as
the build, the calibrations and the world make them (world_spec.md, rule 7), which the run's record carries and the
registry tests.

A run's levels are the released model's own, an integer count, or a set generated from the heights the run states
(`derive.levels`; python/climate/gcm/levels.py). A generated set is written into plasim_namelist as NEQSIG -1, its
half levels in SIGH and PlaSim's friction on its top two levels in TFRC, and a calibration whose rows hold one value
for each layer states the half levels it is laid on, which a run on a generated set requires to be its own. A run
that states the friction's times on its highest levels (`top_friction_days`) has them in TFRC in place of PlaSim's
preset, on the released levels as on a generated set (`top_friction`).
"""
from __future__ import annotations

import functools
import hashlib
import io
import math
import os
import shutil
import tarfile
import tempfile
from dataclasses import dataclass, fields
from pathlib import Path

import numpy as np

from . import derive, registry, sunlight
from .data import DataError
from .geography import REFERENCE_LEVELS, ModelSurface
from .spec import LAB, Library, SpecError

ARCHIVE = LAB.parent / 'upstream' / 'exoplasim-3.4.2.tar.gz'
PINS = LAB.parent / 'models' / 'pins.sha256'
PACKAGE = 'exoplasim-3.4.2/exoplasim/'
TEMPLATES = 'plasim/run/'            # the namelists, within the package
SURFACES = 'plasim/dat/T{n}/'        # each resolution's surface files, which ExoPlaSim's compile copies into its run
                                     # folder (compile.sh:293)
NAMELISTS = ('plasim_namelist', 'planet_namelist', 'radmod_namelist', 'rainmod_namelist', 'landmod_namelist',
             'oceanmod_namelist', 'icemod_namelist', 'seamod_namelist', 'surfmod_namelist', 'vegmod_namelist',
             'carbonmod_namelist', 'glacier_namelist', 'hurricane_namelist', 'fluxmod_namelist', 'miscmod_namelist',
             'aero_namelist')
EARTH_RADIUS_M = 6371220.0           # ExoPlaSim's unit of radius (world_spec.md, rule 7)
# The registry's entries a run is held to as it is written: the class of air the model is adapted for.
AIR_CLASS = ('air-majority-gas', 'air-minor-gases', 'air-condensable')
# ExoPlaSim's own molar masses, g/mol, and gas constant, from which configure computes GASCON
# (exoplasim/__init__.py:25-34, 2575-2581); its CO2 takes 44.01 g/mol, the lab's derivations 44.0095.
MOLAR_MASS = {'N2': 28.0134, 'O2': 31.9988, 'Ar': 39.948, 'CO2': 44.01}
GAS_CONSTANT = 8314.46261815324
STAR_FILES = ('sun.dat', 'sun_hr.dat')   # in the run's own folder: the namelist holds a file name in 80 characters
SPEED_OF_LIGHT = 299792458.0         # ExoPlaSim divides its spectrum files' irradiance by it (makestellarspec.py:7, 223-224)
STAR_HEADER = ' Wavelength    Flux  \n'   # as makestellarspec.writedat writes it (makestellarspec.py:111-133)
# PlaSim's grid for the spectrum's energy fractions, µm: 1024 points below 0.75 µm and 1024 above, as ExoPlaSim's
# converter lays them (makestellarspec.py:198); the coarse file takes wvref.txt's 965 wavelengths (radmod.f90:219-230).
FINE_GRID_UM = np.concatenate([np.geomspace(0.2, 0.75, 1025)[:-1], np.geomspace(0.75, 100.0, 1024)])
LAND_MASK, GEOPOTENTIAL, ALBEDO_MAP = 172, 129, 174   # PlaSim's codes for its surface files
SRA_DATE = 20090101                  # the header's date, which PlaSim reads and sets aside (surfmod.f90:129): ExoPlaSim's
                                     # own land mask carries it, as Terluna's files do
SRA_WIDTH = 10                       # each value in ten characters with three decimals, a blank before its digits for
                                     # PlaSim's list-directed read (surfmod.f90:127-131)
TWILIGHT_ELEVATIONS = (2, 400)       # patch 07 stops PlaSim on a table outside these (NTWLMAX)
PLASIM_TH2OC = 0.024                 # PlaSim's own water continuum coefficient (radmod.f90:38)
ICE_BELOW_K = 235.15                 # patch 10's TICEOPT: cloud colder than -38 °C takes ice optics
SUN_CLOCKS = {'plasim': 0, 'model-day': 1, 'synodic': 2}             # patch 04's NSUNCLOCK
CLOUD_WATER = ('plasim', 'earth_path', 'full_column')                 # patch 02
TWILIGHT = ('none', 'full')                                           # patch 07: off, or the ledger's full terms
ICE_WEIGHTS = ('from-spectrum', 'patch-10')    # patch 11's weights from the spectrum, or patch 10's own
PATCH_11 = '11-ice-weights.patch'
# The surface transfer: PlaSim's own; Beljaars's gust in place of its free-convection term over water and its least
# wind (patch 12, NGUST); and CM1's surface-layer similarity over ice-free water with the gust (patch 13, NSIMW).
SURFACE_GUST = {'none': (), 'beljaars': ('12-surface-gust.patch',),
                'beljaars_similarity': ('12-surface-gust.patch', '13-similarity-over-water.patch')}
PATCH_12, PATCH_13 = SURFACE_GUST['beljaars_similarity']
# The evaporation of falling rain: PlaSim's own, a share gamma of each layer's saturation deficit; or from the drops'
# sizes and fall speeds, with the fall law of the scenario's air in a table in the run's folder (patch 14, NEVAPPREC).
RAIN_EVAPORATION = {'gamma': 1, 'drop_sizes': 2}
PATCH_14 = '14-rain-from-drop-sizes.patch'
RAIN_RULES = {'one_size': 0, 'join': 1, 'share': 2}                   # patch 14's NRDROP_JOIN, by the birth rule's name
RAIN_TABLE = 'lab_rain_law.txt'      # the table's name in the run's folder, python/atmosphere/rain/fall_law.TABLE_FILE
# Two settings that qualify the curved air's terms, by the patch and the entry each takes: the terms in the clear sky
# above each layer (patch 15, NTWLCLEAR), and each pass of swr started from zero where the Sun is down, so that the
# clear-sky diagnostic's pass leaves its twilight out of the run (patch 16, NTWLZERO; defect log C21).
TWILIGHT_QUALIFIERS = {'twilight_clear_share': ('15-twilight-clear-share.patch', 'NTWLCLEAR'),
                       'twilight_counted_once': ('16-twilight-counted-once.patch', 'NTWLZERO')}
PATCH_15, PATCH_16 = (patch for patch, _ in TWILIGHT_QUALIFIERS.values())
# The wind at 10 m, a diagnostic: surflx brings the lowest level's wind down Geleyn's profile through the lowest layer,
# from the drag of the surface transfer, and the output writes its mean as codes 165 and 166, which ExoPlaSim's
# postprocessor names uas and vas (patch 17, NWIND10). The model's state stays as it was.
PATCH_17 = '17-wind-at-10-m.patch'
# Deep convection: PlaSim's own Kuo scheme, or Frierson's (2007) simplified Betts-Miller scheme in its place (rainmod's
# NPRC). The scheme's settings by the patch that reads each, its namelist entry and the patch's default, at which the
# patch leaves the scheme of the patch before it: the relaxation, the reference humidity, the parcel's mixing and its
# inhibition limit (patch 18), the depth test as a share of the column's surface pressure with the mixing within layers
# (patch 19), and the shallow cap (patch 20). The relaxation time is seconds, or "similarity" for the time of
# [betts_miller.reference] scaled to the world by rule 9 (world_spec.md).
CONVECTION = {'kuo': 1, 'betts_miller': 2}
PATCH_18, PATCH_19, PATCH_20 = ('18-betts-miller-convection.patch', '19-betts-miller-depth-test.patch',
                                '20-betts-miller-shallow-cap.patch')
BETTS_MILLER = {'relaxation_s': (PATCH_18, 'TAU_BM', 7200.0), 'reference_humidity': (PATCH_18, 'RH_BM', 0.7),
                'parcel_mixing': (PATCH_18, 'EPS_BM', 0.0), 'inhibition_limit_j_kg': (PATCH_18, 'CIN_BM', 0.0),
                'depth_share': (PATCH_19, 'DSIGDEEP_BM', 0.0), 'mixing_steps': (PATCH_19, 'NSUB_BM', 1),
                'shallow_cap': (PATCH_20, 'NSHCAP_BM', False)}
# The forcing of a column of PlaSim's physics, diagnostics that leave the model's state as it was (patch 21): at each
# output the dynamics' tendencies of temperature, vapour, the winds and the surface pressure's log over the window
# since the last output, with the state the physics sees at the output's step (NCOLFORCE), and the physics' inputs and
# outputs at every grid point over a run's first steps, written to plasim_column (NCOLDUMP, their count).
PATCH_21 = '21-column-forcing.patch'
# The dynamics' step (patch 22, NDYNSTEP; defect log A14): PlaSim's own, 2 pi/ntspd of the rotation, which advances the
# air sidereal_day/ntspd seconds a step while the physics, the ground, the slab sea and the Sun advance the physics'
# step; or the physics' step itself, ww times deltsec, so that every part of the model advances the same seconds.
DYNAMICS_STEP = {'plasim': 0, 'physics': 1}
PATCH_22 = '22-dynamics-step-from-physics.patch'
# The damping times' conversion (patch 23, NDAMPTIME; defect log A15): PlaSim's own, by the 24-hour day, under which a
# time of the horizontal diffusion, the Rayleigh friction, the Newtonian cooling or the top sponge acts over its stated
# length times sidereal_day/86,400 s; or by the sidereal day, the day of PlaSim's scaled time, so that each time acts
# over its stated length.
DAMPING_TIMES = {'plasim': 0, 'stated': 1}
PATCH_23 = '23-damping-times-by-sidereal-day.patch'
# The Rayleigh friction on the highest levels (TFRC; plasim.f90, readnl): PlaSim's own preset, 20 and 100 days on the
# top two levels where it is compiled for ten, which the lab carries to a generated set (`level_entries`); or the times
# a run states, in days of 24 hours from the top level down.
TOP_FRICTION_PRESET = 'plasim'
# The boundary layer (patch 24, NPBL; defect log B32): PlaSim's local vertical diffusion alone; or the nonlocal
# boundary layer beneath it, Holtslag and Boville's (1993) profile with the explicit entrainment of Hong, Noh and
# Dudhia (2006), whose two explicit fluxes [nonlocal_boundary_layer] can take off one at a time (NPBLCG, NPBLENT).
# Its eleven constants, pure numbers fitted on Earth, keep fluxmod's defaults (registry,
# exoplasim-nonlocal-layer-constants).
BOUNDARY_LAYER = {'plasim': 0, 'nonlocal': 1}
PATCH_24 = '24-nonlocal-boundary-layer.patch'
NONLOCAL_LAYER = {'countergradient': 'NPBLCG', 'entrainment': 'NPBLENT'}
# The equinox (patch 25, PRECYEARS and PRECSTEP0; defect log B45): held at one place in the orbit,
# PlaSim's own; or regressing once around the orbit in the period the world states
# (rotation.equinox_regression_days), as a spin axis does that precesses, the Moon's with its orbit's node.
# [equinox_regression] states where the regression is counted from: "state", the run's first step for a run from
# rest and the count its restart carries for a restarted run, or a step, which a first branch from a state without
# a count gives.
EQUINOX = ('held', 'regressing')
PATCH_25 = '25-equinox-regression.patch'
COUNT_FROM_STATE = 'state'
# The cold cloud's factors (patch 26, ZICEWF and ZICERF; registry, exoplasim-cold-cloud-earth and
# exoplasim-cold-cloud-factors): factors by level on the water path and on the crystals' radius that the ice optics of
# patches 10 and 11 take for cloud colder than TICEOPT. PlaSim's cloud water holds Earth's in-cloud path at each
# pressure and the ice optics Earth's cirrus crystals; the factors carry both to the world's gravity on the layers
# they were made for, and a calibration (`ColdCloud`) states them with the half levels that bound those layers.
PATCH_26 = '26-cold-cloud-factors.patch'
COLD_CLOUD_WATER_BELOW, COLD_CLOUD_RADIUS_BELOW = 1e3, 1e2      # the bounds Terluna's runner holds the factors to
COLD_CLOUD_SAME_LEVEL = 1e-5         # and the distance within which it counts a layer's bound as the run's: its
                                     # products state their bounds as a run's output holds them, in single precision
# The exponent of the longwave correction's rows (patch 27, NLWCEXP; defect log B18): patch 09 gives each layer and
# the ground its row times (T/T_ref)^4, and patch 27 reads the power from the namelist, an integer from 0 to 4, 4 by
# default; at 0 the rows are held fixed. The exponent belongs to the calibration (`Longwave.exponent`), since a
# table removes its state's mean errors under the exponent it was fitted with. The writer states NLWCEXP where the
# calibration's exponent is another than 4 and leaves it out at 4, so that a run at patch 09's form keeps the namelist
# every earlier build reads.
PATCH_27 = '27-longwave-exponent.patch'
LONGWAVE_EXPONENTS = (0, 1, 2, 3, 4)
LONGWAVE_FOURTH_POWER = 4            # patch 09's own, and patch 27's default
# PlaSim presets parts of rainmod for pairs of truncation and level count (rainmod.f90, rainini): at T42 its ten levels
# evaporate falling rain with a gamma of 0.007, where every other count keeps 0.01, and at T21 five levels switch its
# shallow convection off. A generated set that would run on another such preset than the released ten at its
# truncation is refused. radmod's presets by level count are idle while its daily cycle is on, the module's default,
# which radini tests before it reads the namelist, so that no count takes them. By truncation, the counts PlaSim
# presets.
PRESET_LEVELS = {21: (5,), 42: (10,)}
# switches.level_presets: "released" refuses such a set; "by_count" lets it run on the preset of its own count, the
# gamma of 0.01 that every count but ten keeps at T42 and that every count keeps at T21. Under patch 14 gamma still
# sets the sublimation of falling snow (rainmod.f90, the evaporation of precipitation), so the choice is stated.
LEVEL_PRESETS = ('released', 'by_count')
PRESETS_FOR = 10                     # the released count whose presets a generated set keeps
SAME_LEVEL = 1e-9                    # two half levels this close in sigma bound the same layer: the last digits of a
                                     # double differ between the compiled model's arithmetic and numpy's powers
GAS_BANDS = ('CO2 near infrared', 'O2 near infrared', 'O2 visible')   # patch 08's ZGASQ columns, in order
OZONE = {'none': 0, 'model-default': 1}                               # NO3: PlaSim's synthetic ozone is its own default
SCALE_BASES = ('identity', 'calibration', 'scenario')

# What configure writes for the features the lab leaves at configure's defaults: the vertical grid, output, the
# physics filters, the carbon cycle, vegetation, glaciers, aerosols, the ocean's zenith rule, soil, high-cadence
# output and storms (exoplasim/__init__.py:2469, 2600-2635, 2684, 2699-2730, 2747-2751, 2773-2775, 2790, 2819,
# 2831-2832, 2839, 2896, 2921-2924, 2951).
CONFIGURE_DEFAULTS = {
    'plasim_namelist': {'NOUTPUT': 1, 'NEQSIG': 0, 'DTTL': 0.0, 'NVEG': 0, 'FILTERKAPPA': 8.0, 'NFILTEREXP': 8,
                        'LANDHOSKN0': 15.0, 'L_AERO': 0, 'NHCADENCE': 0, 'HCSTARTSTEP': 320, 'HCENDSTEP': 576,
                        'HCINTERVAL': 4},
    'planet_namelist': {'NGENKEPLERIAN': 0},
    'radmod_namelist': {'NPBROADEN': 1, 'DESYNC': 0.0, 'NSIMPLEALBEDO': 1, 'NECHAM': 1, 'NECHAM6': 0},
    'landmod_namelist': {'NWETSOIL': 0, 'DSOILZ': (0.4, 0.8, 1.6, 3.2, 6.4)},
    'carbonmod_namelist': {'NCARBON': 0, 'NCO2EVOLVE': 0, 'VOLCANCO2': 50.0},
    'vegmod_namelist': {'NCVEG': 1, 'FORGROW': 1.0, 'RINIDAGG': 0.5, 'RINIDSC': 1.0, 'RINIDMR': 2.0, 'RINISOIL': 0.0,
                        'RINIVEG': 0.0},
    'glacier_namelist': {'NGLACIER': 0, 'GLACELIM': 2.0, 'ICESHEETH': -1.0},
    'hurricane_namelist': {'NSTORMS': 4},
}
# The entries the lab writes otherwise than configure for every world, each with its reason.
DEPARTURES = {
    ('plasim_namelist', 'NSTPW'): "the lab's output steps, whole means in each model day and year "
                                  '(derive.output_steps), where configure takes 7200 // the time step',
    ('radmod_namelist', 'STARFILE'): "the star's file by its name in the run's folder, where configure writes its "
                                     'path, since the namelist holds a file name in 80 characters',
    ('radmod_namelist', 'STARFILEHR'): 'as STARFILE',
}
CO2_FREE = (('radmod_namelist', 'CO2'), 'for air without CO2 the lab writes 0, where configure leaves a zero pCO2 out '
                                        'and writes its default of 300 ppm (exoplasim/__init__.py:2539, 2593)')
GENERATED_LEVELS = (('plasim_namelist', 'NEQSIG'), 'for a generated level set the lab writes -1, with which PlaSim '
                                                   'reads its half levels from SIGH, where configure writes its '
                                                   'vtype, 0 (exoplasim/__init__.py:2602)')
# The entries the lab adds to configure's, by name before any index: the random seed, the clear-sky and heating
# diagnostics, a generated set's half levels and top friction, a run's stated top friction, PlaSim's water continuum,
# and the patch series' switches and calibrations.
ADDITIONS = {
    'plasim_namelist': ('SEED', 'NDIAGCF', 'NDIAGGP', 'SIGH', 'TFRC', 'NCOLFORCE', 'NCOLDUMP', 'NDYNSTEP',
                        'NDAMPTIME'),
    'radmod_namelist': ('TH2OC', 'RAYSCALE', 'NSUNCLOCK', 'SWH2OSCALE', 'IRTOPDAY', 'IRTOPNIGHT', 'NTWILIGHT',
                        'NTWILW', 'ZMLUNAR', 'NGASBANDS', 'ZGASQ', 'ZGASW', 'ZMAIRLUNAR', 'NLWCORR', 'NICEOPT',
                        'TICEOPT', 'ZICEW', 'NTWLCLEAR', 'NTWLZERO', 'PRECYEARS', 'PRECSTEP0', 'ZICEWF',
                        'ZICERF', 'NLWCEXP'),
    'rainmod_namelist': ('CWGREF', 'CWSCALE', 'CONVDAY', 'RCRIT', 'NEVAPPREC', 'NRDROP_JOIN', 'RDROP_WARM',
                         'RDROP_MELT', 'RDROP_KSC', 'RDROP_RHOEXP', 'RDROP_STEP', 'NPRC', 'TAU_BM', 'RH_BM', 'EPS_BM',
                         'CIN_BM', 'DSIGDEEP_BM', 'NSUB_BM', 'NSHCAP_BM'),
    'fluxmod_namelist': ('NGUST', 'NSIMW', 'NWIND10', 'NPBL', 'NPBLCG', 'NPBLENT'),
}


# Calibrations and the sunlight's scale.

@dataclass(frozen=True)
class Ledger:
    """The curved air's terms for PlaSim (patch 07), from the ledger's stage. By solar elevation: the sunlight the
    curved air adds to the ground and to each layer, top first, per unit sunlight at the beam. The extra infrared
    each layer, top first, and the ground lose to space, W/m², and the temperatures it is given at. The coefficients
    (a, b, c) of the slant factor (μ + a)/(μ² + bμ + c) along the air's path (ZMLUNAR) and for well-mixed gases
    (ZMAIRLUNAR). `half_levels` states the level set its layers are: a run on a generated set takes a ledger laid on
    its own half levels, and a ledger that states none is read on the released model's levels alone."""
    elevation_deg: tuple
    ground: tuple
    layers: tuple
    escape_w_m2: tuple
    escape_temperature_k: tuple
    slant: tuple
    slant_air: tuple
    half_levels: tuple | None = None


@dataclass(frozen=True)
class Longwave:
    """The longwave correction by height (patch 09): the extra escape to space over land and over sea, W/m², for
    each layer, top first, and the ground, and the temperatures it is given at. `half_levels` states the level set
    its layers are, as the ledger's does. `exponent` is the power of T/T_ref under which a run applies each row, the
    one the table was fitted with (python/climate/gcm/longwave_fit.py): 4 where a calibration states none, patch
    09's form, and from 0, the rows held fixed, to 4 on a series with patch 27."""
    land: tuple
    sea: tuple
    temperature_k: tuple
    half_levels: tuple | None = None
    exponent: int = LONGWAVE_FOURTH_POWER

    def __post_init__(self):
        if isinstance(self.exponent, bool) or not isinstance(self.exponent, int) \
                or self.exponent not in LONGWAVE_EXPONENTS:
            raise SpecError(f"the longwave correction's exponent is an integer from {LONGWAVE_EXPONENTS[0]} to "
                            f'{LONGWAVE_EXPONENTS[-1]}, as patch 27 reads NLWCEXP, where it is {self.exponent!r}')


@dataclass(frozen=True)
class RainDrops:
    """The rain's drops for PlaSim (patch 14). From the scenario's air at 2 m (python/climate/gcm/rain_drops.py,
    `settings`): the fall law's table as python/atmosphere/rain/fall_law.py gives it, the rate of rain's
    self-collection, m³/kg/s, and the exponent that each column's surface pressure over 1013.25 hPa takes in the
    breakup's two lengths. From a calibration on cloud-resolving boxes of the scenario: the rule by which rain formed
    as rain makes its drops, one of `RAIN_RULES`, and the mean diameters, m, of new rain and of rain melted from snow.
    `step_m` is the longest midpoint step the scheme takes through a layer."""
    table: dict
    self_collection_m3_kg_s: float
    density_exponent: float
    birth_rule: str
    new_rain_m: float
    melted_rain_m: float
    step_m: float = 1000.0

    @classmethod
    def from_settings(cls, found: dict) -> 'RainDrops':
        """From what `rain_drops.settings` gives for a world's air and a calibration of the births."""
        entries, births = found['namelist'], found['births']
        return cls(table=found['table'], self_collection_m3_kg_s=entries['rdrop_ksc'],
                   density_exponent=entries['rdrop_rhoexp'], birth_rule=births['rule'],
                   new_rain_m=births['new_rain_m'], melted_rain_m=births['melted_rain_m'], step_m=entries['rdrop_step'])

    def __post_init__(self):
        if self.birth_rule not in RAIN_RULES:
            raise SpecError(f"the rain's birth rule is one of {tuple(RAIN_RULES)}, where the calibration gives "
                            f'{self.birth_rule!r}')
        for name in ('new_rain_m', 'melted_rain_m', 'step_m'):
            _positive(getattr(self, name), f"the rain's {name}")
        _nonnegative(self.self_collection_m3_kg_s, "the rain's self_collection_m3_kg_s")
        if isinstance(self.density_exponent, bool) or not isinstance(self.density_exponent, (int, float)) \
                or not math.isfinite(self.density_exponent):
            raise SpecError(f"the rain's density_exponent is a number, where it is {self.density_exponent!r}")


@dataclass(frozen=True)
class ColdCloud:
    """The cold cloud's factors for PlaSim (patch 26): for each of the model's top layers, top first, the factor on
    the in-cloud ice water path and the factor on the crystals' effective radius, the world's over Earth's, which
    scale what the ice optics take for cloud colder than TICEOPT. `half_levels` holds the sigma bounds of those
    layers, the top's 0 first, one more than the layers: a run reads the factors where its own top half levels are
    these, and its levels below keep 1. `source` names the product they come from."""
    water: tuple
    radius: tuple
    half_levels: tuple
    source: str | None = None

    @classmethod
    def from_product(cls, product: dict, source: str | None = None) -> 'ColdCloud':
        """From a product of Terluna's climate/gcm/cold_cloud.py: its layers' central factors, rounded to six places
        as Terluna's runner writes them into a run, on the bounds the product states for each layer."""
        if product.get('schema') != 'terluna.climate.gcm-cold-cloud-factors/1':
            raise SpecError(f"a product of Terluna's cold_cloud.py states its schema, where this one states "
                            f"{product.get('schema')!r}")
        layers = sorted(product['layers'], key=lambda row: row['layer'])
        if [row['layer'] for row in layers] != list(range(1, len(layers) + 1)):
            raise SpecError("the cold cloud's product holds the top layers from the first")
        bounds = [float(layers[0]['sigma_top'])] + [float(row['sigma_bottom']) for row in layers]
        if any(float(row['sigma_top']) != bounds[k] for k, row in enumerate(layers)):
            raise SpecError("the cold cloud's product holds layers that leave gaps between them")
        return cls(water=tuple(round(float(row['factors']['water']), 6) for row in layers),
                   radius=tuple(round(float(row['factors']['radius']), 6) for row in layers),
                   half_levels=tuple(bounds), source=source)

    def __post_init__(self):
        count = len(self.water)
        if count < 1 or len(self.radius) != count or len(self.half_levels) != count + 1:
            raise SpecError("the cold cloud's factors hold a water and a radius factor for each layer and one half "
                            f'level more than the layers, where they hold {len(self.water)}, {len(self.radius)} and '
                            f'{len(self.half_levels)}')
        for name, values, below in (('water', self.water, COLD_CLOUD_WATER_BELOW),
                                    ('radius', self.radius, COLD_CLOUD_RADIUS_BELOW)):
            for value in values:
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0.0 < value < below:
                    raise SpecError(f"the cold cloud's {name} factors lie above 0 and below {below:g}, where one is "
                                    f'{value!r}')
        levels = tuple(float(x) for x in self.half_levels)
        if levels[0] != 0.0 or any(b <= a for a, b in zip(levels, levels[1:])) or levels[-1] > 1.0:
            raise SpecError("the cold cloud's half levels rise from 0 at the top to 1 at the most, where they are "
                            f'{levels}')


@dataclass(frozen=True)
class Calibrations:
    """The fitted values a run reads (architecture.md, "Calibrations, envelopes and loops"). `sunlight_scale` is the
    target stage's, for a scenario whose scale follows its reference temperature; `gas_bands` holds patch 08's five
    coefficients for each of `GAS_BANDS`; `rain_drops` holds what patch 14 reads, and `cold_cloud` what patch 26
    reads."""
    sunlight_scale: float | None = None
    rayleigh_scale: float | None = None        # RAYSCALE, patch 01
    water_absorption_scale: float | None = None   # SWH2OSCALE, patch 05
    water_continuum: float | None = None       # TH2OC
    ledger: Ledger | None = None
    gas_bands: tuple | None = None
    longwave: Longwave | None = None
    rain_drops: RainDrops | None = None
    cold_cloud: ColdCloud | None = None
    first_run: bool = False

    @classmethod
    def identity(cls) -> 'Calibrations':
        """A world's first run: every calibration at its identity default."""
        return cls(first_run=True)

    def __post_init__(self):
        given = [f.name for f in fields(self) if f.name != 'first_run' and getattr(self, f.name) is not None]
        if self.first_run and given:
            raise SpecError(f'a first run takes every calibration at its identity default, where {given} are given')
        for name in ('sunlight_scale', 'rayleigh_scale', 'water_absorption_scale', 'water_continuum'):
            value = getattr(self, name)
            if value is not None:
                _positive(value, f'calibration {name}')
        if self.gas_bands is not None and (len(self.gas_bands) != len(GAS_BANDS)
                                           or any(len(fit) != 5 for fit in self.gas_bands)):
            raise SpecError(f'gas_bands holds five coefficients for each of {GAS_BANDS}')
        if self.ledger is not None and (len(self.ledger.slant) != 3 or len(self.ledger.slant_air) != 3):
            raise SpecError("the ledger's slant factors each hold three coefficients, (a, b, c)")


@dataclass(frozen=True)
class TopOfAir:
    """The sunlight at the top of the air that GSOL0 takes, W/m², and its scale, with the scale's basis: `identity`
    in a first run, `calibration` from the target stage, or `scenario` as the scenario states it."""
    w_m2: float
    scale: float
    basis: str
    sunlight: dict | None = None


def top_of_air(world: dict, scenario: dict, calibrations: Calibrations, *, manifest=None, store=None) -> TopOfAir:
    """What the scenario's filter passes, times its scale. A scenario whose scale follows its reference temperature
    takes the target stage's, or 1 in a first run."""
    stated = scenario.get('sunlight', {}).get('scale')
    if stated == sunlight.TARGET_SCALE:
        if calibrations.first_run:
            scale, basis = 1.0, 'identity'
        elif calibrations.sunlight_scale is None:
            raise SpecError(f'{scenario.get("id")}: its sunlight scale follows its reference temperature, and the '
                            "target stage's scale is missing from the calibrations")
        else:
            scale, basis = calibrations.sunlight_scale, 'calibration'
    elif calibrations.sunlight_scale is not None:
        raise SpecError(f'{scenario.get("id")}: states its sunlight scale, {stated!r}, where the calibrations give '
                        "the target stage's")
    else:
        scale, basis = stated, 'scenario'
    light = sunlight.sunlight(world, scenario, manifest=manifest, store=store)
    return TopOfAir(light['filtered_w_m2'] * scale, scale, basis, light)


def _check_top(top: TopOfAir, scenario: dict, calibrations: Calibrations) -> float:
    """GSOL0, once the sunlight's scale agrees with the scenario and the calibrations."""
    stated = scenario.get('sunlight', {}).get('scale')
    if stated == sunlight.TARGET_SCALE:
        expected = ('identity', 1.0) if calibrations.first_run else ('calibration', calibrations.sunlight_scale)
    else:
        expected = ('scenario', stated)
    if top.basis not in SCALE_BASES or (top.basis, top.scale) != expected:
        raise SpecError(f'{scenario.get("id")}: the sunlight at the top takes scale {top.scale!r} ({top.basis}), '
                        f'where the scenario and the calibrations give {expected[1]!r} ({expected[0]})')
    return _positive(top.w_m2, 'the sunlight at the top')


def rayleigh_scale(scenario: dict, calibrations: Calibrations) -> tuple[float, str]:
    """RAYSCALE (patch 01) and its basis. A first run takes the scale its scenario states in
    `sunlight.rayleigh_scale`, basis `scenario`: an Earth-like control states the reciprocal of the coefficient
    `solarini` computes for its star file, which restores PlaSim's Earth value of 1.0 (defect log B16; 3.6522 for the
    lab's Sun). A first run whose scenario states none takes 1, basis `identity`, and a later run takes its
    calibrations', basis `calibration`."""
    if not calibrations.first_run:
        return _positive(calibrations.rayleigh_scale, 'calibration rayleigh_scale'), 'calibration'
    stated = scenario.get('sunlight', {}).get('rayleigh_scale')
    if stated is None:
        return 1.0, 'identity'
    return _positive(stated, f'{scenario.get("id")}: sunlight.rayleigh_scale'), 'scenario'


# Templates and the namelist format.

def templates(archive: Path = ARCHIVE, pins: Path = PINS) -> dict[str, str]:
    """The template namelists of the pinned ExoPlaSim archive, by file name."""
    files = archive_files(tuple(TEMPLATES + name for name in NAMELISTS), archive, pins)
    return {name: files[TEMPLATES + name].decode() for name in NAMELISTS}


def archive_files(names: tuple, archive: Path = ARCHIVE, pins: Path = PINS) -> dict[str, bytes]:
    """Files of the ExoPlaSim package in the pinned archive, by their path within the package, read from the bytes
    whose sha256 matches the archive's pin in models/pins.sha256. A name ending in "/" stands for the files of that
    folder."""
    archive = Path(archive)
    try:
        stat = archive.stat()
    except FileNotFoundError:
        raise DataError(f'{archive}: the pinned ExoPlaSim archive is missing (models/pins.sha256)') from None
    return dict(_members(str(archive), stat.st_size, stat.st_mtime_ns, str(pins), tuple(names)))


def _verified(path: str, pins_path: str) -> bytes:
    pins = {}
    for line in Path(pins_path).read_text().splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            digest, _, name = line.strip().partition(' ')
            pins[name.strip()] = digest
    data = Path(path).read_bytes()
    digest, name = hashlib.sha256(data).hexdigest(), Path(path).name
    if pins.get(name) != digest:
        raise DataError(f'{path}: sha256 {digest} differs from its pin, {pins.get(name)}')
    return data


@functools.lru_cache(maxsize=16)
def _members(path: str, size: int, mtime_ns: int, pins_path: str, names: tuple) -> tuple:
    data = _verified(path, pins_path)
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as tar:
        members = {m.name[len(PACKAGE):]: m for m in tar.getmembers() if m.isfile() and m.name.startswith(PACKAGE)}
        wanted = []
        for name in names:
            found = sorted(m for m in members if m.startswith(name) and '/' not in m[len(name):]) \
                if name.endswith('/') else [name]
            if not found or any(m not in members for m in found):
                raise DataError(f'{path}: the package holds no {name}')
            wanted += found
        return tuple((name, tar.extractfile(members[name]).read()) for name in wanted)


def parse(text: str) -> tuple[str, list[tuple[str, str]]]:
    """A namelist file's group and its entries in order, as ExoPlaSim writes them: one `NAME = value` a line between
    the `&group` line and `/END`, `&END` or `/`."""
    group, entries = None, []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.upper() in ('/END', '/', '&END'):
            break
        if stripped.startswith('&'):
            if group is not None:
                raise DataError(f'a second group, {stripped!r}, in the namelist of {group!r}')
            group = stripped[1:].strip()
            continue
        key, sep, value = stripped.partition('=')
        if group is None or not sep:
            raise DataError(f'a namelist line outside its group or without "=": {line!r}')
        if value.rstrip().endswith('/'):
            raise DataError(f"an entry and its group's end on one line: {line!r}")
        entries.append((key.strip(), value.strip()))
    if group is None:
        raise DataError('a namelist without its &group line')
    return group, entries


def text(value) -> str:
    """A value as the namelist holds it: integers and floats as Python writes them, as configure writes its own; a
    string in quotes; a tuple as its values joined by commas."""
    if isinstance(value, bool):
        raise SpecError(f'a switch is written as an integer, where the value is the bool {value!r}')
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise SpecError(f'a namelist value is finite, where it is {value!r}')
        return repr(float(value))
    if isinstance(value, str):
        return f"'{value}'"
    if isinstance(value, tuple):
        return ','.join(text(v) for v in value)
    raise SpecError(f'a namelist value is a number, a string or a tuple, where it is {value!r}')


def merged(template: str, entries: dict) -> str:
    """A namelist file: the template's entries in order, each that `entries` names taking its value, then the rest
    of `entries` in their order. Names match without regard to case, as Fortran reads them."""
    group, lines = parse(template)
    wanted = {name.upper(): name for name in entries}
    if len(wanted) != len(entries):
        raise SpecError(f'{group}: entries repeat a name in another case: {sorted(entries)}')
    written, out = set(), []
    for key, value in lines:
        name = wanted.get(key.upper())
        if name is None:
            out.append((key, value))
        elif name not in written:
            out.append((key, text(entries[name])))
            written.add(name)
    out += [(name, text(value)) for name, value in entries.items() if name not in written]
    return f' &{group}\n' + ''.join(f' {key} = {value}\n' for key, value in out) + ' /END\n'


# The switches as the build and the calibrations make them.

def series(run: dict) -> tuple[str, ...]:
    """The patches of the run's build, in order: the series file its `patches` names, or the list it gives."""
    patches = run['patches']
    if isinstance(patches, str):
        return tuple(line.strip() for line in (LAB.parent / patches).read_text().splitlines() if line.strip())
    return tuple(patches)


def resolve(run: dict, calibrations: Calibrations, world: dict | None = None) -> dict:
    """The run's switches as its build, its calibrations and its world make them (world_spec.md, rule 7):
    `from-spectrum` ice weights take patch 10's constant weights while the series stops before patch 11; a first run
    holds the curved air's terms and the gas bands off; and a world locked to its star keeps PlaSim's own Sun clock,
    since patch 04's synodic clock replaces the fixed hour angle of ExoPlaSim's synchronous mode and, at a rotation
    equal to the year, holds the star over 0° E whatever FIXEDLON states (models/exoplasim/patches/04-sun-clock.patch;
    radmod.f90:1397-1414). A surface gust whose patches the run's series lacks is refused, and so is rain evaporated
    from its drops' sizes on a series without patch 14. The twilight's clear share and its single count
    (`TWILIGHT_QUALIFIERS`) qualify the curved air's terms, so they resolve off wherever those terms are off, a first
    run's among them. On, the clear share is refused on a series that lacks patch 15, and the single count, on by
    default, takes patch 07's passes on a series that stops before patch 16, as the ice weights take patch 10's. The
    wind at 10 m, a diagnostic on by default, holds in a first run as in any other, and a series that stops before
    patch 17 writes none. The simplified Betts-Miller scheme is refused on a series without patch 18, and its own
    settings on a series without the patch that reads them (`betts_miller`). The forcing of a column and the steps whose
    physics a run writes out, both off by default, are refused on a series without patch 21, the dynamics on the
    physics' step, off by default, on a series without patch 22, the damping times at their stated lengths, off by
    default, on a series without patch 23, and the nonlocal boundary layer, off by default, on a series without
    patch 24."""
    switches = dict(run['switches'])
    if world is not None and locked(world):
        switches['sun_clock'] = 'plasim'
    if switches.get('ice_weights') not in ICE_WEIGHTS:
        raise SpecError(f'switches.ice_weights is one of {ICE_WEIGHTS}, where the run states '
                        f'{switches.get("ice_weights")!r}')
    if switches['ice_weights'] == 'from-spectrum' and PATCH_11 not in series(run):
        switches['ice_weights'] = 'patch-10'
    if switches.get('surface_gust') not in SURFACE_GUST:
        raise SpecError(f'switches.surface_gust is one of {tuple(SURFACE_GUST)}, where the run states '
                        f'{switches.get("surface_gust")!r}')
    missing = [name for name in SURFACE_GUST[switches['surface_gust']] if name not in series(run)]
    if missing:
        raise SpecError(f'switches.surface_gust {switches["surface_gust"]!r} takes {" and ".join(missing)}, which the '
                        "run's series lacks")
    if switches.get('level_presets', LEVEL_PRESETS[0]) not in LEVEL_PRESETS:
        raise SpecError(f'switches.level_presets is one of {LEVEL_PRESETS}, where the run states '
                        f'{switches.get("level_presets")!r}')
    if switches.get('rain_evaporation') not in RAIN_EVAPORATION:
        raise SpecError(f'switches.rain_evaporation is one of {tuple(RAIN_EVAPORATION)}, where the run states '
                        f'{switches.get("rain_evaporation")!r}')
    if switches['rain_evaporation'] == 'drop_sizes' and PATCH_14 not in series(run):
        raise SpecError(f"switches.rain_evaporation 'drop_sizes' takes {PATCH_14}, which the run's series lacks")
    if calibrations.first_run:
        switches.update(twilight='none', gas_bands=False)
    for name, (patch, _) in TWILIGHT_QUALIFIERS.items():
        switches[name] = bool(_switch(switches.get(name), f'switches.{name}')) and switches['twilight'] != 'none'
        if switches[name] and patch not in series(run):
            if name == 'twilight_counted_once':         # the build's own passes, the double count of defect C21
                switches[name] = False
                continue
            raise SpecError(f"switches.{name} takes {patch}, which the run's series lacks")
    switches['wind_10m'] = bool(_switch(switches.get('wind_10m'), 'switches.wind_10m'))
    if switches['wind_10m'] and PATCH_17 not in series(run):
        switches['wind_10m'] = False                     # the build writes no wind at 10 m
    if switches.get('convection') not in CONVECTION:
        raise SpecError(f'switches.convection is one of {tuple(CONVECTION)}, where the run states '
                        f'{switches.get("convection")!r}')
    if switches['convection'] == 'betts_miller' and PATCH_18 not in series(run):
        raise SpecError(f"switches.convection 'betts_miller' takes {PATCH_18}, which the run's series lacks")
    switches['column_forcing'] = bool(_switch(switches.get('column_forcing'), 'switches.column_forcing'))
    steps = _integer(switches.get('column_dump_steps'), 'switches.column_dump_steps')
    if steps < 0:
        raise SpecError(f'switches.column_dump_steps counts steps from 0 up, where the run states {steps!r}')
    switches['column_dump_steps'] = steps
    for name, on in (('column_forcing', switches['column_forcing']), ('column_dump_steps', steps > 0)):
        if on and PATCH_21 not in series(run):
            raise SpecError(f"switches.{name} takes {PATCH_21}, which the run's series lacks")
    if switches.get('dynamics_step') not in DYNAMICS_STEP:
        raise SpecError(f'switches.dynamics_step is one of {tuple(DYNAMICS_STEP)}, where the run states '
                        f'{switches.get("dynamics_step")!r}')
    if switches['dynamics_step'] == 'physics' and PATCH_22 not in series(run):
        raise SpecError(f"switches.dynamics_step 'physics' takes {PATCH_22}, which the run's series lacks")
    if switches.get('damping_times') not in DAMPING_TIMES:
        raise SpecError(f'switches.damping_times is one of {tuple(DAMPING_TIMES)}, where the run states '
                        f'{switches.get("damping_times")!r}')
    if switches['damping_times'] == 'stated' and PATCH_23 not in series(run):
        raise SpecError(f"switches.damping_times 'stated' takes {PATCH_23}, which the run's series lacks")
    if switches.get('boundary_layer') not in BOUNDARY_LAYER:
        raise SpecError(f'switches.boundary_layer is one of {tuple(BOUNDARY_LAYER)}, where the run states '
                        f'{switches.get("boundary_layer")!r}')
    if switches['boundary_layer'] == 'nonlocal' and PATCH_24 not in series(run):
        raise SpecError(f"switches.boundary_layer 'nonlocal' takes {PATCH_24}, which the run's series lacks")
    cold = switches.get('cold_cloud')
    if not isinstance(cold, bool):
        raise SpecError(f'switches.cold_cloud is true or false, where the run states {cold!r}')
    if cold:
        if PATCH_26 not in series(run):
            raise SpecError(f"switches.cold_cloud takes {PATCH_26}, which the run's series lacks")
        if _switch(switches.get('ice_optics'), 'switches.ice_optics') != 1:
            raise SpecError("switches.cold_cloud scales what the ice optics take, so it is read with "
                            'switches.ice_optics on, where the run leaves the ice optics off')
        if calibrations.first_run:
            raise SpecError("a first run takes the cold cloud's factors off, where the run switches them on")
        if calibrations.cold_cloud is None:
            raise SpecError("the run reads the calibration cold_cloud, which is missing")
    if switches.get('equinox') not in EQUINOX:
        raise SpecError(f'switches.equinox is one of {EQUINOX}, where the run states {switches.get("equinox")!r}')
    if switches['equinox'] == 'regressing':
        if PATCH_25 not in series(run):
            raise SpecError(f"switches.equinox 'regressing' takes {PATCH_25}, which the run's series lacks")
        if world is not None:
            equinox_regression(run, world)            # refused where the world states no period, or the count is unsound
    return switches


def equinox_regression(run: dict, world: dict) -> dict:
    """The regression of a run's equinox as patch 25 reads it: its period in the orbit's years (PRECYEARS), from the
    period the world states, positive for an equinox that regresses and negative for one that advances, and the step
    it is counted from (PRECSTEP0), None where [equinox_regression] leaves the count to the state: the run's first
    step for a run from rest, and the count its restart carries for a restarted run."""
    where = world.get('id', 'the world')
    days = world.get('rotation', {}).get('equinox_regression_days')
    if isinstance(days, bool) or not isinstance(days, (int, float)) or days == 0.0 or not np.isfinite(days):
        raise SpecError(f"{where}: switches.equinox 'regressing' takes the period of the equinox's regression, "
                        f'rotation.equinox_regression_days, a number of days other than 0, where the world states '
                        f'{days!r}')
    given = run.get('equinox_regression')
    if not isinstance(given, dict) or set(given) != {'count_from'}:
        raise SpecError(f"[equinox_regression] states count_from, where the run gives {given!r}")
    count = given['count_from']
    if count == COUNT_FROM_STATE:
        step = None
    elif isinstance(count, bool) or not isinstance(count, int) or count < 0:
        raise SpecError(f'equinox_regression.count_from is {COUNT_FROM_STATE!r} or a step from 0 up, where the run '
                        f'states {count!r}')
    else:
        step = count
    year = derive.year_days(world)
    return dict(regression_days=float(days), year_days=year, period_years=float(days) / year,
                tilt_year_days=derive.tilt_year_days(float(days), year), count_from_step=step)


def cold_cloud_entries(cold: ColdCloud, level_set: dict) -> dict:
    """radmod_namelist's entries for the cold cloud's factors on a run's level set: ZICEWF and ZICERF on each of the
    top layers the calibration holds. The factors belong to the layers they were made for, so the run's top half
    levels are the calibration's, each within `COLD_CLOUD_SAME_LEVEL`; a run on other top levels refuses them."""
    stated, own = tuple(float(x) for x in cold.half_levels[1:]), tuple(level_set['half_levels'])
    if len(own) < len(stated) or any(not abs(a - b) <= COLD_CLOUD_SAME_LEVEL for a, b in zip(stated, own)):
        raise SpecError("the cold cloud's factors are laid on other top layers than the run's: below the top their "
                        f"half levels are {stated}, where the run's first are {own[:len(stated)]}")
    out = {}
    for level, (water, radius) in enumerate(zip(cold.water, cold.radius), 1):
        out[f'ZICEWF({level})'] = float(water)
        out[f'ZICERF({level})'] = float(radius)
    return out


def longwave_exponent_entries(longwave: Longwave, patches: tuple) -> dict:
    """radmod_namelist's entry for the exponent of the longwave correction's rows (patch 27, NLWCEXP) on a run that
    reads the correction. A calibration at 4, patch 09's fourth power, takes none: every build of the series applies
    that form, and the run's namelist stays as the writer gave it before the patch. Another exponent is stated, and
    refused on a series before patch 27, whose build would scale the rows with the fourth power whatever the
    calibration states."""
    if longwave.exponent == LONGWAVE_FOURTH_POWER:
        return {}
    if PATCH_27 not in patches:
        raise SpecError(f"the longwave correction's exponent {longwave.exponent} takes {PATCH_27}, which the run's "
                        'series lacks')
    return {'NLWCEXP': int(longwave.exponent)}


def nonlocal_layer(run: dict) -> dict:
    """The nonlocal boundary layer's settings as the run states them in [nonlocal_boundary_layer], checked: whether
    its countergradient transport and its entrainment flux act (NONLOCAL_LAYER)."""
    given = run.get('nonlocal_boundary_layer')
    if not isinstance(given, dict) or set(given) != set(NONLOCAL_LAYER):
        raise SpecError(f'[nonlocal_boundary_layer] states {sorted(NONLOCAL_LAYER)}, where the run gives {given!r}')
    return {name: bool(_switch(given[name], f'nonlocal_boundary_layer.{name}')) for name in NONLOCAL_LAYER}


def betts_miller(run: dict, world: dict, scenario: dict) -> dict:
    """The simplified Betts-Miller scheme's settings as the run states them in [betts_miller], checked, with its
    relaxation time in seconds: as stated, or with "similarity" the reference's time times (H/c)/(H/c)_ref at the
    scenario's reference temperature (`derive.similarity`; world_spec.md, rule 9), its basis and factor recorded beside
    it. A setting away from its patch's default is refused on a series that lacks the patch, and the mixing within
    layers needs the parcel to mix and the shallow cap the depth test, as the patches require."""
    given = run.get('betts_miller')
    if not isinstance(given, dict) or set(BETTS_MILLER) - set(given):
        raise SpecError(f'[betts_miller] states {sorted(BETTS_MILLER)}, where the run gives {given!r}')
    out = {}
    tau = given['relaxation_s']
    if tau == 'similarity':
        reference = given['reference']
        factor = derive.similarity(world, scenario, reference, label='exoplasim/defaults [betts_miller.reference]')
        base = _positive(reference['relaxation_s'], 'betts_miller.reference.relaxation_s')
        out['relaxation_s'] = base * factor['time']
        out['relaxation'] = dict(basis='similarity', factor=factor['time'], reference_s=base)
    else:
        out['relaxation_s'] = _positive(tau, 'betts_miller.relaxation_s (seconds, or "similarity")')
        out['relaxation'] = dict(basis='stated')
    rh = given['reference_humidity']
    if isinstance(rh, bool) or not isinstance(rh, (int, float)) or not 0.0 < rh <= 1.0:
        raise SpecError(f'betts_miller.reference_humidity lies above 0 and at most 1, where it is {rh!r}')
    out['reference_humidity'] = float(rh)
    out['parcel_mixing'] = _nonnegative(given['parcel_mixing'], 'betts_miller.parcel_mixing')
    out['inhibition_limit_j_kg'] = _nonnegative(given['inhibition_limit_j_kg'], 'betts_miller.inhibition_limit_j_kg')
    share = _nonnegative(given['depth_share'], 'betts_miller.depth_share')
    if share >= 1.0:
        raise SpecError(f'betts_miller.depth_share is a share of the surface pressure below 1, where it is {share!r}')
    out['depth_share'] = share
    steps = _integer(given['mixing_steps'], 'betts_miller.mixing_steps')
    if steps < 1 or (steps > 1 and out['parcel_mixing'] == 0.0):
        raise SpecError(f'betts_miller.mixing_steps is 1, or more with the parcel mixing, where it is {steps!r}')
    out['mixing_steps'] = steps
    out['shallow_cap'] = bool(_switch(given['shallow_cap'], 'betts_miller.shallow_cap'))
    if out['shallow_cap'] and share == 0.0:
        raise SpecError("betts_miller.shallow_cap holds a shallow top within the depth test's share, which needs a "
                        'depth_share above 0')
    patches = series(run)
    for name, (patch, _, default) in BETTS_MILLER.items():
        if out[name] != default and patch not in patches:
            raise SpecError(f"betts_miller.{name} {out[name]!r} takes {patch}, which the run's series lacks")
    return out


def locked(world: dict) -> bool:
    """Whether the world keeps one face to its star (rotation.locked_to)."""
    value = world['rotation'].get('locked_to')
    if value not in (None, 'star'):
        raise SpecError(f'{world.get("id")}: rotation.locked_to is "star", where the world states {value!r}')
    return value == 'star'


def substellar_longitude(world: dict) -> float:
    """The east longitude of the point under the star of a locked world, ExoPlaSim's substellarlon."""
    value = world['rotation'].get('substellar_longitude_deg')
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0.0 <= value < 360.0:
        raise SpecError(f'{world.get("id")}: a world locked to its star states rotation.substellar_longitude_deg from '
                        f'0 to 360°, where it states {value!r}')
    return float(value)


def all_ocean(world: dict) -> bool:
    return world.get('surface', {}).get('geometry') == 'ocean'


# The entries.

def namelists(world: dict, scenario: dict, run: dict, *, top: TopOfAir,
              calibrations: Calibrations) -> dict[str, dict]:
    """The entries the lab sets in each namelist for one GCM run, by file and name: configure's for the same world,
    then the patch series' switches and the calibrations. `run` holds the run's resolved settings, its model's
    defaults with the study's changes, and `top` the sunlight at the top of the air (`top_of_air`)."""
    where = scenario.get('id', 'the scenario')
    air, water = scenario['air'], scenario['water']
    if air.get('reference_level') not in REFERENCE_LEVELS:
        raise SpecError(f'{where}: PlaSim takes its surface pressure at the level its heights start from, '
                        f'{" or ".join(REFERENCE_LEVELS)}, where the scenario states {air.get("reference_level")!r}')
    if air.get('water_vapour') != 'prognostic':
        raise SpecError(f'{where}: PlaSim carries water vapour as a prognostic field, where the scenario states '
                        f'{air.get("water_vapour")!r}')
    if air.get('ozone') not in OZONE:
        raise SpecError(f'{where}: the ozone is one of {tuple(OZONE)}, where the scenario states {air.get("ozone")!r}')
    ocean = water.get('ocean', {})
    if ocean.get('kind') != 'slab':
        raise SpecError(f'{where}: ExoPlaSim runs a slab ocean, where the scenario states {ocean.get("kind")!r}')
    switches = resolve(run, calibrations, world)
    g = derive.gravity(world)
    cal = derive.calendar(world, run)
    orbit, rotation = world['orbit'], world['rotation']
    entries = {name: dict(CONFIGURE_DEFAULTS.get(name, {})) for name in NAMELISTS}

    plasim = entries['plasim_namelist']
    plasim.update(PSURF=_positive(air['surface_pressure_pa'], f'{where}: air.surface_pressure_pa'),
                  MPSTEP=float(run['timestep_min']), NSTPW=cal['steps_per_mean'],
                  N_DAYS_PER_YEAR=cal['n_days_per_year'], N_RUN_STEPS=cal['run_steps_per_year'],
                  SEED=_integer(run['seed'], 'seed'), NDIAGCF=_switch(run['clear_sky'], 'clear_sky'),
                  NDIAGGP=_switch(run['heating_diagnostics'], 'heating_diagnostics'))
    # The forcing of a column and the steps whose physics the run writes out, where the run's series holds patch 21.
    if PATCH_21 in series(run):
        plasim.update(NCOLFORCE=int(switches['column_forcing']), NCOLDUMP=switches['column_dump_steps'])
    # The dynamics' step, where the run's series holds patch 22.
    if PATCH_22 in series(run):
        plasim['NDYNSTEP'] = DYNAMICS_STEP[switches['dynamics_step']]
    # The damping times' conversion, where the run's series holds patch 23.
    if PATCH_23 in series(run):
        plasim['NDAMPTIME'] = DAMPING_TIMES[switches['damping_times']]
    level_set = derive.levels(run, world, scenario)
    plasim.update(level_entries(level_set, run, where))     # nothing for the released model's own levels
    friction = top_friction(run, level_set['count'], where)
    if friction is not None:                                # the run's own times, in place of PlaSim's preset
        plasim['TFRC'] = friction

    planet = entries['planet_namelist']
    planet.update(GSOL0=_check_top(top, scenario, calibrations), GASCON=gas_constant(scenario), GA=g,
                  PLARAD=float(world['body']['radius_m']), SIDEREAL_YEAR=derive.year_days(world) * derive.DAY_S,
                  ECCEN=float(orbit['eccentricity']), OBLIQ=float(rotation['obliquity_deg']),
                  NFIXORB=_switch(run['fixed_orbit'], 'fixed_orbit'))
    perihelion = perihelion_longitude(world)
    if perihelion is not None:
        planet['MVELP'] = perihelion
    if cal['rotationperiod'] != 1.0:
        planet['ROTSPD'] = 1.0 / cal['rotationperiod']

    radmod = entries['radmod_namelist']
    radmod.update(CO2=_nonnegative(air['co2_ppm'], f'{where}: air.co2_ppm'),
                  NRADICE=_switch(ocean['sea_ice'], 'water.ocean.sea_ice'), NO3=OZONE[air['ozone']], NSTARFILE=1,
                  STARFILE=STAR_FILES[0], STARFILEHR=STAR_FILES[1])
    radmod.update(_radiation_switches(scenario, switches, calibrations, where, top))
    # The twilight's two qualifiers, each written where the run's series holds its patch (patches 15 and 16), so that
    # a build at an earlier point reads a namelist of the names it knows.
    patches = series(run)
    radmod.update({entry: int(switches[name]) for name, (patch, entry) in TWILIGHT_QUALIFIERS.items()
                   if patch in patches})
    # The longwave correction's exponent, where the run reads a correction fitted with another than patch 09's 4.
    if radmod['NLWCORR']:
        radmod.update(longwave_exponent_entries(calibrations.longwave, patches))
    # The equinox, where the run's series holds patch 25: its regression's period in the orbit's years, 0 for the
    # held equinox, and the step it is counted from where the run states one.
    if PATCH_25 in patches:
        radmod['PRECYEARS'] = 0.0
        if switches['equinox'] == 'regressing':
            regression = equinox_regression(run, world)
            radmod['PRECYEARS'] = regression['period_years']
            if regression['count_from_step'] is not None:
                radmod['PRECSTEP0'] = float(regression['count_from_step'])
    # The cold cloud's factors, where the run takes them: each on the level its layer is, the levels below at
    # PlaSim's 1, which the namelist leaves unstated.
    if switches['cold_cloud']:
        radmod.update(cold_cloud_entries(calibrations.cold_cloud, level_set))
    if locked(world):                                 # configure's synchronous mode (exoplasim/__init__.py:2628-2630)
        if rotation['obliquity_deg'] != 0.0 or orbit['eccentricity'] != 0.0:
            raise SpecError(f'{world["id"]}: ExoPlaSim\'s synchronous mode holds the star at the latitude of the '
                            'obliquity all year and leaves out the libration of an eccentric orbit (radmod.f90:1397-1402); '
                            'a world locked to its star states obliquity 0 and eccentricity 0')
        radmod['NFIXED'] = 1
        plasim['FIXEDLON'] = substellar_longitude(world)
    if all_ocean(world):                              # configure's aquaplanet (exoplasim/__init__.py:2858-2860)
        plasim['NAQUA'] = 1

    rainmod = entries['rainmod_namelist']
    reference, scale = cloud_water(switches['cloud_water'], g)
    day = switches['convective_day_s']
    if isinstance(day, bool) or not isinstance(day, (int, float)) or not day >= 0:
        raise SpecError(f'{where}: switches.convective_day_s is 0 (the model day) or a number of seconds, where the '
                        f'run states {day!r}')
    rainmod.update(CWGREF=reference, CWSCALE=scale, CONVDAY=float(day))
    rcrit = switches['surface_cloud_rcrit']
    if isinstance(rcrit, bool) or not isinstance(rcrit, (int, float)) or not 0.0 <= rcrit < 1.0:
        raise SpecError(f"{where}: switches.surface_cloud_rcrit is 0 (PlaSim's own) or lies below 1, where the run "
                        f'states {rcrit!r}')
    if rcrit > 0.0:                                   # the lowest layer is the last of RCRIT
        rainmod[f'RCRIT({level_set["count"]})'] = float(rcrit)

    # The rain's evaporation, written where the run's series holds patch 14: PlaSim's own switch, and with the drops'
    # sizes the six entries the patch reads, from the scenario's air and the calibration of the births.
    if PATCH_14 in patches:
        rainmod.update(_rain_entries(switches, calibrations, where))

    # The deep convection, written where the run's series holds patch 18: PlaSim's own switch, and with the simplified
    # Betts-Miller scheme its settings, each where the series holds the patch that reads it.
    if PATCH_18 in patches:
        rainmod['NPRC'] = CONVECTION[switches['convection']]
        if switches['convection'] == 'betts_miller':
            settings = betts_miller(run, world, scenario)
            rainmod.update({entry: int(settings[name]) if isinstance(default, (bool, int)) else settings[name]
                            for name, (patch, entry, default) in BETTS_MILLER.items() if patch in patches})

    # The surface transfer's switches and the wind at 10 m, each written where the run's series holds its patch
    # (patches 12, 13 and 17).
    fluxmod = entries['fluxmod_namelist']
    if PATCH_12 in patches:
        fluxmod['NGUST'] = int(switches['surface_gust'] != 'none')
    if PATCH_13 in patches:
        fluxmod['NSIMW'] = int(switches['surface_gust'] == 'beljaars_similarity')
    if PATCH_17 in patches:
        fluxmod['NWIND10'] = int(switches['wind_10m'])
    # The boundary layer, where the run's series holds patch 24: the switch, and with the nonlocal scheme its two
    # parts.
    if PATCH_24 in patches:
        fluxmod['NPBL'] = BOUNDARY_LAYER[switches['boundary_layer']]
        if switches['boundary_layer'] == 'nonlocal':
            parts = nonlocal_layer(run)
            fluxmod.update({entry: int(parts[name]) for name, entry in NONLOCAL_LAYER.items()})

    albedo = scenario['land']['albedo']
    if albedo != 'model-default':
        albedo = _positive(albedo, f'{where}: land.albedo')
        entries['landmod_namelist'].update(ALBLAND=albedo, DGROUNDALB=(albedo, albedo))
    entries['oceanmod_namelist']['MLDEPTH'] = _positive(ocean['mixed_layer_m'], f'{where}: water.ocean.mixed_layer_m')
    return {name: values for name, values in entries.items() if values}


def level_entries(level_set: dict, run: dict, where: str) -> dict:
    """plasim_namelist's entries for a run's level set (`derive.levels`). The released model's own levels take none,
    so that PlaSim computes them from its formula under configure's NEQSIG 0. A generated set takes NEQSIG -1, its
    half levels in SIGH and, in TFRC, the friction PlaSim presets on the top two levels of its ten
    (python/climate/gcm/levels.py, `namelist_entries`). A generated set is refused at a truncation and count for
    which rainmod's presets differ from those of the released ten at that truncation (`PRESET_LEVELS`), unless the
    run states `switches.level_presets` "by_count" and so takes the preset of its own count."""
    if level_set['basis'] == 'released':
        return {}
    from climate.gcm import levels                    # the level tools load with the first generated set written
    truncation, count = derive.truncation(run['resolution']), level_set['count']
    preset = PRESET_LEVELS.get(truncation, ())
    by_count = run.get('switches', {}).get('level_presets', LEVEL_PRESETS[0]) == 'by_count'
    if not by_count and (count in preset) != (PRESETS_FOR in preset):
        raise SpecError(f'{where}: PlaSim presets its rain for {" and ".join(str(n) for n in preset)} levels at '
                        f'T{truncation} (rainmod.f90, rainini: gamma 0.007 on ten levels at T42, shallow convection '
                        f'off on five at T21), so a generated set of {count} levels would run there on another '
                        f"preset than the released model's {PRESETS_FOR}; switches.level_presets \"by_count\" states "
                        'that choice')
    try:
        return levels.namelist_entries(level_set['half_levels'])
    except ValueError as error:
        raise SpecError(f'{where}: {error}') from None


def top_friction(run: dict, count: int, where: str) -> tuple | None:
    """TFRC, in seconds, where a run states the Rayleigh friction's times on its highest levels
    (`top_friction_days`): a time in days of 24 hours for each level from the top down, 0 for a level without friction,
    and no friction on the levels below those stated. None where the run keeps 'plasim', PlaSim's preset of 20 and 100
    days on the top two of its ten levels, which `level_entries` carries to a generated set. PlaSim reads TFRC after
    its preset (plasim.f90, readnl), so a stated list replaces the preset on the released levels too. The times act
    over their stated lengths where the run converts its damping times with the sidereal day (patch 23,
    `switches.damping_times` 'stated'); under PlaSim's conversion each acts over sidereal_day/86,400 s times its
    length (defect log A15)."""
    stated = run.get('top_friction_days', TOP_FRICTION_PRESET)
    if stated == TOP_FRICTION_PRESET:
        return None
    if not isinstance(stated, (list, tuple)) or not 1 <= len(stated) <= count:
        raise SpecError(f"{where}: top_friction_days is {TOP_FRICTION_PRESET!r}, PlaSim's preset, or a list of 1 to "
                        f"{count} times in days from the run's top level down, where the run states {stated!r}")
    days = [_nonnegative(value, f'{where}: a time of top_friction_days') for value in stated]
    return tuple(day * derive.DAY_S for day in days) + (0.0,) * (count - len(days))


def _rain_entries(switches: dict, cal: Calibrations, where: str) -> dict:
    """Patch 14's entries in rainmod's namelist: NEVAPPREC 1 for PlaSim's constant gamma, or 2 with the rule and the
    sizes of the rain's births, its self-collection rate, the breakup's density exponent and the scheme's step."""
    if switches['rain_evaporation'] == 'gamma':
        return {'NEVAPPREC': RAIN_EVAPORATION['gamma']}
    if cal.first_run:
        raise SpecError(f"{where}: a first run evaporates its rain by PlaSim's constant, where the run switches the "
                        "drops' sizes on")
    rain = cal.rain_drops
    if rain is None:
        raise SpecError(f"{where}: the run reads calibrations ['rain_drops'], which are missing")
    return {'NEVAPPREC': RAIN_EVAPORATION['drop_sizes'], 'NRDROP_JOIN': RAIN_RULES[rain.birth_rule],
            'RDROP_WARM': float(rain.new_rain_m), 'RDROP_MELT': float(rain.melted_rain_m),
            'RDROP_KSC': float(rain.self_collection_m3_kg_s), 'RDROP_RHOEXP': float(rain.density_exponent),
            'RDROP_STEP': float(rain.step_m)}


def _radiation_switches(scenario: dict, switches: dict, cal: Calibrations, where: str, top: TopOfAir) -> dict:
    """The radiation's patch switches and calibrations: patches 01 and 04 to 11, and PlaSim's water continuum."""
    out = {}
    if switches['sun_clock'] not in SUN_CLOCKS:
        raise SpecError(f'{where}: switches.sun_clock is one of {tuple(SUN_CLOCKS)}, where the run states '
                        f'{switches["sun_clock"]!r}')
    out['NSUNCLOCK'] = SUN_CLOCKS[switches['sun_clock']]
    if switches['twilight'] not in TWILIGHT:
        raise SpecError(f'{where}: switches.twilight is one of {TWILIGHT}, where the run states '
                        f'{switches["twilight"]!r}')
    if switches['top_infrared'] != 'from-scenario':
        raise SpecError(f"{where}: switches.top_infrared takes the scenario's stated infrared, where the run asks "
                        f"{switches['top_infrared']!r}; the glow producer comes with plan stage 5")
    infrared = scenario['forcing']['top_infrared_w_m2']
    out.update(IRTOPDAY=_nonnegative(infrared['day'], f'{where}: forcing.top_infrared_w_m2.day'),
               IRTOPNIGHT=_nonnegative(infrared['night'], f'{where}: forcing.top_infrared_w_m2.night'))
    twilight = switches['twilight'] == 'full'
    gas_bands = _switch(switches['gas_bands'], 'switches.gas_bands') == 1
    longwave = _switch(switches['longwave_correction'], 'switches.longwave_correction') == 1
    if cal.first_run:
        if longwave:
            raise SpecError(f'{where}: a first run takes the longwave correction off, where the run switches it on')
        out.update(RAYSCALE=rayleigh_scale(scenario, cal)[0], SWH2OSCALE=1.0, TH2OC=PLASIM_TH2OC, NTWILIGHT=0,
                   NTWILW=0, NGASBANDS=0, NLWCORR=0)
    else:
        needed = {'rayleigh_scale': True, 'water_absorption_scale': True, 'water_continuum': True,
                  'ledger': twilight or gas_bands, 'gas_bands': gas_bands, 'longwave': longwave}
        missing = [name for name, wanted in needed.items() if wanted and getattr(cal, name) is None]
        if missing:
            raise SpecError(f'{where}: the run reads calibrations {missing}, which are missing')
        out.update(RAYSCALE=rayleigh_scale(scenario, cal)[0], SWH2OSCALE=float(cal.water_absorption_scale),
                   TH2OC=float(cal.water_continuum), NTWILIGHT=int(twilight), NTWILW=int(twilight),
                   NGASBANDS=int(gas_bands), NLWCORR=int(longwave))
        if twilight:
            out.update({f'ZMLUNAR({i})': float(x) for i, x in enumerate(cal.ledger.slant, 1)})
        if gas_bands:
            for j, fit in enumerate(cal.gas_bands, 1):
                out.update({f'ZGASQ({i},{j})': float(x) for i, x in enumerate(fit, 1)})
            mass = derive.zgasw(derive.mole_fractions(scenario))
            out.update({'ZGASW(1)': mass['CO2'], 'ZGASW(2)': mass['O2']})
            out.update({f'ZMAIRLUNAR({i})': float(x) for i, x in enumerate(cal.ledger.slant_air, 1)})
    ice = _switch(switches['ice_optics'], 'switches.ice_optics')
    out['NICEOPT'] = ice
    if ice:
        out['TICEOPT'] = ICE_BELOW_K
        if switches['ice_weights'] == 'from-spectrum':          # patch 11: the shares of the light at the top of the air
            weights = (top.sunlight or {}).get('ice_weights')
            if weights is None or len(weights) != 4:
                raise SpecError(f'{where}: patch 11 takes the ice weights of the sunlight at the top of the air '
                                '(top_of_air), which the run lacks')
            if min(weights) < 0.0 or abs(sum(weights) - 1.0) > 1e-9:
                raise SpecError(f'{where}: the ice weights are shares of band 2, from 0 up and summing to 1, where '
                                f'they are {tuple(weights)}')
            out.update({f'ZICEW({i})': float(w) for i, w in enumerate(weights, 1)})
    return out


def perihelion_longitude(world: dict) -> float | None:
    """PlaSim's MVELP: the orbit's longitude of perihelion from the vernal equinox, which an eccentric orbit states;
    a circular orbit may leave it out, and the template's value then stands."""
    orbit, where = world['orbit'], world.get('id', 'the world')
    value = orbit.get('perihelion_longitude_deg')
    if value is None:
        if orbit['eccentricity'] > 0.0:
            raise SpecError(f"{where}: an eccentric orbit states its longitude of perihelion, "
                            "orbit.perihelion_longitude_deg, where PlaSim's template holds Earth's")
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0.0 <= value < 360.0:
        raise SpecError(f'{where}: orbit.perihelion_longitude_deg lies from 0 to 360°, where the world states {value!r}')
    return float(value)


def gas_constant(scenario: dict) -> float:
    """GASCON as configure computes it: ExoPlaSim's gas constant over the mean of its own molar masses, weighted by
    the air's mole fractions (world_spec.md, rule 7)."""
    fractions = derive.mole_fractions(scenario)
    return GAS_CONSTANT / sum(x * MOLAR_MASS[gas] for gas, x in fractions.items())


def cloud_water(choice: str, gravity_m_s2: float) -> tuple[float, float]:
    """Patch 02's CWGREF and CWSCALE: the gravity at which the cloud-water formula counts heights and precipitable
    water (0, the planet's own) and a multiplier on the water. `earth_path` gives each cloud the water path it holds
    at the same pressures on Earth; `full_column` keeps the mixing ratio over the whole column."""
    if choice == 'plasim':
        return 0.0, 1.0
    if choice == 'earth_path':
        return derive.STANDARD_G, gravity_m_s2 / derive.STANDARD_G
    if choice == 'full_column':
        return derive.STANDARD_G, 1.0
    raise SpecError(f'switches.cloud_water is one of {CLOUD_WATER}, where the run states {choice!r}')


def departures(scenario: dict, run: dict | None = None) -> dict:
    """The entries the lab writes otherwise than configure for this scenario, with their reasons: `DEPARTURES`, the
    CO2 of air without it, and for a run on a generated level set its NEQSIG."""
    out = dict(DEPARTURES)
    if scenario['air']['co2_ppm'] == 0:
        out[CO2_FREE[0]] = CO2_FREE[1]
    if run is not None and derive.level_count(run) and isinstance(run['levels'], dict):
        out[GENERATED_LEVELS[0]] = GENERATED_LEVELS[1]
    return out


def configure_arguments(world: dict, scenario: dict, run: dict, *, top: TopOfAir, starspec: str,
                        landmap: str | None = None, topomap: str | None = None) -> dict:
    """The arguments under which ExoPlaSim's own configure writes the namelists `namelists` gives, the scenario's
    `departures` and the patch series' switches aside: what Terluna's runner passed (exoplasim_run.py:1018-1024),
    from the lab's derivations."""
    cal = derive.calendar(world, run)
    pressures = derive.partial_pressures_bar(scenario)
    ocean, albedo = scenario['water']['ocean'], scenario['land']['albedo']
    return dict(flux=top.w_m2, starspec=starspec, **pressures, gravity=derive.gravity(world),
                radius=world['body']['radius_m'] / EARTH_RADIUS_M, rotationperiod=cal['rotationperiod'],
                synchronous=locked(world), substellarlon=substellar_longitude(world) if locked(world) else 180.0,
                aquaplanet=all_ocean(world), year=derive.year_days(world),
                eccentricity=world['orbit']['eccentricity'], obliquity=world['rotation']['obliquity_deg'],
                lonvernaleq=perihelion_longitude(world), fixedorbit=bool(run['fixed_orbit']), landmap=landmap,
                topomap=topomap, mldepth=ocean['mixed_layer_m'], seaice=bool(ocean['sea_ice']),
                ozone=bool(OZONE[scenario['air']['ozone']]), soilalbedo=None if albedo == 'model-default' else albedo,
                timestep=run['timestep_min'], snapshots=None, runsteps=cal['run_steps_per_year'])


# Writing.

def namelist_texts(entries: dict[str, dict], *, archive: Path = ARCHIVE) -> dict[str, str]:
    """Every namelist PlaSim reads, by file name, each its template with the lab's entries."""
    unknown = sorted(set(entries) - set(NAMELISTS))
    if unknown:
        raise SpecError(f"entries for files outside ExoPlaSim's namelists: {unknown}")
    return {name: merged(template, entries.get(name, {})) for name, template in templates(archive).items()}


def write_namelists(folder: Path, entries: dict[str, dict], *, archive: Path = ARCHIVE) -> dict[str, str]:
    """Write every namelist PlaSim reads into `folder` and return each file's sha256."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    written = {}
    for name, content in namelist_texts(entries, archive=archive).items():
        (folder / name).write_text(content)
        written[name] = hashlib.sha256(content.encode()).hexdigest()
    return written


# The input files.

def star_files(world: dict, scenario: dict, *, archive: Path = ARCHIVE, manifest=None, store=None) -> dict[str, str]:
    """The star's light at 1 AU through the scenario's filter, in ExoPlaSim's two spectrum files, by name: on
    PlaSim's fine grid and on wvref.txt's wavelengths, in µm, each irradiance in W m⁻² µm⁻¹ over the speed of light,
    as ExoPlaSim's own converter writes them. PlaSim takes the files' common shape, dividing both by the fine file's
    light (radmod.f90:356-368), and GSOL0 the total at the world's distance."""
    spectrum, _ = sunlight.star_spectrum(world, manifest=manifest, store=store)
    filt = sunlight.scenario_filter(scenario, manifest=manifest, store=store)
    coarse = np.loadtxt(io.BytesIO(archive_files(('wvref.txt',), archive)['wvref.txt']))
    out = {}
    for name, grid_um in ((STAR_FILES[0], coarse), (STAR_FILES[1], FINE_GRID_UM)):
        grid_nm = grid_um * 1000.0
        light = sunlight.through(spectrum, filt, grid_nm)
        if grid_nm[0] < light.wavelength_nm[0] or grid_nm[-1] > light.wavelength_nm[-1]:
            raise SpecError(f'{world.get("id")}: the star\'s spectrum spans {light.wavelength_nm[0]:.4g} to '
                            f'{light.wavelength_nm[-1]:.4g} nm, short of PlaSim\'s grid for {name}')
        values = np.interp(grid_nm, light.wavelength_nm, light.irradiance) * 1000.0 / SPEED_OF_LIGHT
        out[name] = STAR_HEADER + ''.join(f'{float(x)!r} {float(y)!r}\n' for x, y in zip(grid_um, values))
    return out


def land_mask(land_fraction: np.ndarray, area: np.ndarray, water_share: float) -> np.ndarray:
    """PlaSim's binary mask, 1 for land: cells turn to sea in order of least land, until the sea covers
    `water_share` of the area, the last cell overshooting by less than its own area (Terluna's rule,
    climate/gcm/exoplasim_run.py:924-931)."""
    order = np.argsort(land_fraction, axis=None, kind='stable')
    covered = np.cumsum(area.ravel()[order]) / area.sum()
    sea = np.zeros(land_fraction.size, dtype=bool)
    sea[order[:int(np.searchsorted(covered, water_share)) + 1]] = True
    return (~sea).reshape(land_fraction.shape).astype(float)


def sra(code: int, field: np.ndarray) -> str:
    """A PlaSim surface file: a header of eight integers, then the field from the north and from 0 E, eight values a
    line, each in ten characters with three decimals, as Terluna's runner wrote them (exoplasim_run.py:914-921).
    A value whose digits would fill the ten characters is refused, since the read takes the blank before them."""
    nlat, nlon = field.shape
    flat = np.asarray(field, dtype=float).ravel()
    values = [f'{v:{SRA_WIDTH}.3f}' for v in flat]
    if not np.all(np.isfinite(flat)) or any(v[0] != ' ' for v in values):
        bad = [v for v in values if v[0] != ' ' or 'nan' in v or 'inf' in v]
        raise SpecError(f'surface file {code}: each value keeps a blank before its digits in {SRA_WIDTH} characters, '
                        f'where it is {bad[0].strip()}')
    lines = [f'{code:10d}{0:10d}{SRA_DATE:10d}{0:10d}{nlon:10d}{nlat:10d}{0:10d}{0:10d}']
    lines += [''.join(values[i:i + 8]) for i in range(0, len(values), 8)]
    return '\n'.join(lines) + '\n'


def surface_files(surface: ModelSurface, gravity_m_s2: float) -> tuple[dict[str, str], dict]:
    """PlaSim's land mask and surface geopotential from a scenario's surface on its Gaussian grid, by file name, with
    the mask's land share. The mask keeps the surface's water share. The geopotential multiplies by the gravity the
    land's mean height above the water level where a cell is land, and the water's own surface, a lake's above the
    seas' level, where it is water."""
    land, area = np.asarray(surface.land_fraction, float), np.asarray(surface.cell_area_fraction, float)
    nlat = land.shape[0]
    for name in ('land_fraction', 'land_elevation_m', 'water_surface_m', 'cell_area_fraction'):
        if np.shape(getattr(surface, name)) != (nlat, 2 * nlat):
            raise SpecError(f"the surface's {name} spans {np.shape(getattr(surface, name))} cells, where PlaSim's "
                            f'Gaussian grid of {nlat} latitudes holds {(nlat, 2 * nlat)}')
    mask = land_mask(land, area, 1.0 - float((land * area).sum() / area.sum()))
    height = np.where(mask > 0, np.maximum(surface.land_elevation_m, 0.0), np.maximum(surface.water_surface_m, 0.0))
    files = {f'N{nlat:03d}_surf_{LAND_MASK:04d}.sra': sra(LAND_MASK, mask),
             f'N{nlat:03d}_surf_{GEOPOTENTIAL:04d}.sra': sra(GEOPOTENTIAL, height * gravity_m_s2)}
    return files, dict(mask_land_share=float((mask * area).sum() / area.sum()),
                       surface_land_share=float((land * area).sum() / area.sum()))


def laid_on(half_levels, level_set: dict, what: str) -> None:
    """A calibration by layer is read on the level set its rows are laid on. One that states its half levels takes a
    run on those half levels, each within `SAME_LEVEL` of the run's, far inside the four places a generated set is
    rounded to; one that states none is read on the released model's own levels alone, as the calibrations made
    before the lab generated sets are, so a run on a generated set refuses it."""
    if half_levels is None:
        if level_set['basis'] == 'generated':
            raise SpecError(f'{what} state no half levels, where the run generates its level set: a calibration by '
                            "layer is laid on the run's own half levels and states them")
        return
    stated, own = tuple(float(x) for x in half_levels), tuple(level_set['half_levels'])
    if len(stated) != len(own) or any(not abs(a - b) <= SAME_LEVEL for a, b in zip(stated, own)):
        raise SpecError(f"{what} are laid on other half levels than the run's: {stated}, where the run's are {own}")


def twilight_table(ledger: Ledger, levels: int) -> str:
    """twilight.dat as patch 07 reads it: the number of solar elevations; for each, the elevation in degrees and the
    sunlight the curved air adds to the ground and to each layer, top first; then the extra infrared each layer and
    the ground lose to space, W/m², and the temperatures it is given at (models/exoplasim/README.md)."""
    n = len(ledger.elevation_deg)
    if not TWILIGHT_ELEVATIONS[0] <= n <= TWILIGHT_ELEVATIONS[1]:
        raise SpecError(f'patch 07 reads {TWILIGHT_ELEVATIONS[0]} to {TWILIGHT_ELEVATIONS[1]} elevations, where the '
                        f'ledger holds {n}')
    values = [ledger.elevation_deg, ledger.ground, *ledger.layers, ledger.escape_w_m2, ledger.escape_temperature_k]
    if not all(np.all(np.isfinite(np.asarray(v, dtype=float))) for v in values):
        raise SpecError("the ledger's terms are finite numbers")
    if len(ledger.ground) != n or len(ledger.layers) != levels or any(len(layer) != n for layer in ledger.layers):
        raise SpecError(f'the ledger holds the ground and {levels} layers at each of its {n} elevations, where it '
                        f'holds {len(ledger.ground)} values for the ground and {len(ledger.layers)} layers')
    if len(ledger.escape_w_m2) != levels + 1 or len(ledger.escape_temperature_k) != levels + 1:
        raise SpecError(f"the ledger's infrared holds {levels} layers and the ground, {levels + 1} values each")
    rows = [f'{n}'] + [' '.join(f'{x:.6e}' for x in [el, ledger.ground[i]] + [layer[i] for layer in ledger.layers])
                       for i, el in enumerate(ledger.elevation_deg)]
    rows += [' '.join(f'{x:.6e}' for x in values) for values in (ledger.escape_w_m2, ledger.escape_temperature_k)]
    return '\n'.join(rows) + '\n'


def longwave_table(longwave: Longwave, levels: int) -> str:
    """lwcorr.dat as patch 09 reads it: three rows of the layers, top first, and the ground: the extra escape over
    land and over sea, W/m², and the temperatures it is given at."""
    rows = (longwave.land, longwave.sea, longwave.temperature_k)
    if not all(np.all(np.isfinite(np.asarray(row, dtype=float))) for row in rows):
        raise SpecError('the longwave correction holds finite numbers')
    if any(len(row) != levels + 1 for row in rows):
        raise SpecError(f'the longwave correction holds {levels} layers and the ground, {levels + 1} values a row')
    return ''.join(' '.join(f'{x:.6e}' for x in row) + '\n' for row in rows)


def rain_table(rain: RainDrops, gravity_m_s2: float) -> str:
    """lab_rain_law.txt as patch 14 reads it, the table that CM1's rain law reads: the count of its rows with the
    first ln(lambda) and the step, then for each lambda the natural logs of rain's mass-weighted and number-weighted
    mean fall speeds and of its ventilation integral (python/atmosphere/rain/fall_law.py, `table_text`). The text is
    read back as the model reads it, and a table on which the model would stop at the world's gravity is refused."""
    from atmosphere.rain import fall_law               # the rain's tools load with the first table written
    from climate.gcm import rain_drops
    table, keys = rain.table, ('ln_mass_weighted', 'ln_number_weighted', 'ln_ventilation')
    try:
        points, rows = table['points'], [table[key] for key in keys]
        first, step = float(table['ln_lambda_first']), float(table['ln_lambda_step'])
    except (KeyError, TypeError, ValueError):
        raise SpecError("the rain's fall law holds its count of rows, its first ln(lambda), its step and three rows of "
                        f'logs, {keys}') from None
    if isinstance(points, bool) or not isinstance(points, int) or any(len(row) != points for row in rows):
        raise SpecError(f"the rain's fall law states {points!r} rows, where its three moments hold "
                        f'{[len(row) for row in rows]}')
    if not all(np.all(np.isfinite(np.asarray(row, dtype=float))) for row in rows) or not math.isfinite(first):
        raise SpecError("the rain's fall law holds finite numbers")
    text = fall_law.table_text(table)
    try:
        rain_drops.inverse(gravity_m_s2, rain_drops.law_from_text(text))
    except ValueError as error:
        raise SpecError(f"the rain's fall law: {error}") from None
    return text


def model_surfaces(resolution: str, *, albedo_map: bool, archive: Path = ARCHIVE) -> dict[str, bytes]:
    """ExoPlaSim's own surface files at a resolution, Earth's land, seas, heights and soils, for a world whose
    surface is the model's default; less the albedo map where the scenario states a land albedo, as configure
    removes it (exoplasim/__init__.py:2797-2799)."""
    folder = SURFACES.format(n=derive.truncation(resolution))
    files = archive_files((folder,), archive)
    out = {name[len(folder):]: data for name, data in files.items() if name.endswith('.sra')}
    if not albedo_map:
        out = {name: data for name, data in out.items() if not name.endswith(f'_surf_{ALBEDO_MAP:04d}.sra')}
    return out


def air_class(scenario: dict, *, overrides: dict | None = None, entries: list | None = None) -> dict:
    """The registry's three entries on the class of air PlaSim is adapted for, nitrogen-oxygen air with minor
    gases alone beside them and water as its condensable (`AIR_CLASS`), evaluated on a scenario's air: the checks,
    once no entry stops the run, and registry.Refused where one does and `overrides` holds no justification under
    its id. `entries` are the
    registry's, read from the lab's own file where none are given. The registry's other ExoPlaSim entries wait for
    the reach report of plan stage 6, which evaluates them with the calibrations' envelopes."""
    held = [e for e in (Library().registry() if entries is None else entries) if e['id'] in AIR_CLASS]
    q = dict(air_majority_gas=derive.majority_gas(scenario), air_n2_o2_share=derive.n2_o2_share(scenario),
             air_condensable=derive.condensable(scenario))
    checks = registry.evaluate(held, 'exoplasim', dict(q=q, world={}, scenario=scenario, settings={}), overrides)
    return registry.require(checks, scenario.get('id', 'the scenario'))


def write_run(folder: Path, world: dict, scenario: dict, run: dict, *, calibrations: Calibrations,
              surface: ModelSurface | None = None, archive: Path = ARCHIVE, manifest=None, store=None,
              overrides: dict | None = None) -> dict:
    """Write a GCM run's input files into `folder`, a new or empty folder: its namelists, the star's two files, its
    surface files, and the curved air's, the longwave correction's and the rain's tables where its switches read
    them. A world of pinned heights takes `surface`, its scenario's surface on the run's grid
    (worldlab.geography.model_surface), and its scenario states its pressure at the water level, where those heights
    start; a world of the model's own surface keeps ExoPlaSim's files. Every file is made before any is written, and
    they reach `folder` together.
    Returns the run's record: each file's sha256, the switches as resolved, the sunlight at the top with its scale
    and basis, the Rayleigh scale with its basis (`rayleigh_scale`), the level set with its half levels
    (`derive.levels`), the surface's kind and land shares, and with the simplified Betts-Miller scheme its settings
    (`betts_miller`), with the nonlocal boundary layer its two parts (`nonlocal_layer`), with a regressing equinox
    its period and count (`equinox_regression`), with the cold cloud's factors the factors and the layers they
    are laid on, and with a longwave correction of another exponent than 4 that exponent.
    Before any file is made the scenario's air is held to the class the model is adapted for (`air_class`): a run
    of an air outside it is refused (registry.Refused) unless `overrides` states a justification under the entry's
    id, and the record keeps the entries checked and those overridden (`registry`)."""
    folder = Path(folder)
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise SpecError(f'{folder}: a run is written into a new or empty folder')
    air = air_class(scenario, overrides=overrides)
    geometry, where = world.get('surface', {}).get('geometry'), world.get('id', 'the world')
    nlat = next(n for n, t in derive.TRUNCATION_BY_LATITUDES.items() if t == derive.truncation(run['resolution']))
    if geometry == 'model-default':
        if surface is not None or scenario['water'].get('seas') != 'model-default':
            raise SpecError(f"{where}: keeps ExoPlaSim's own surface, which takes no surface of the lab's and seas of "
                            f"the model's own, where the scenario states {scenario['water'].get('seas')!r}")
    elif geometry == 'ocean':
        if surface is not None:
            raise SpecError(f'{where}: a world all ocean takes no surface, where one is given')
    elif isinstance(geometry, str) and geometry not in ('unchosen', 'none'):
        if surface is None or np.shape(surface.land_fraction)[0] != nlat:
            raise SpecError(f"{where}: its heights need the scenario's surface on the run's grid of {nlat} latitudes "
                            '(worldlab.geography.model_surface)')
        if scenario['air'].get('reference_level') != 'water':
            raise SpecError(f"{scenario.get('id')}: PlaSim's heights start at the water level, where the scenario "
                            f"states its pressure at {scenario['air'].get('reference_level')!r}")
    else:
        raise SpecError(f'{where}: surface.geometry is a pinned surface, model-default or ocean, where the world '
                        f'states {geometry!r}')
    top = top_of_air(world, scenario, calibrations, manifest=manifest, store=store)
    entries = namelists(world, scenario, run, top=top, calibrations=calibrations)
    texts = namelist_texts(entries, archive=archive)
    texts.update(star_files(world, scenario, archive=archive, manifest=manifest, store=store))
    level_set = derive.levels(run, world, scenario)
    radmod, levels = entries['radmod_namelist'], level_set['count']
    if radmod['NTWILIGHT']:
        laid_on(calibrations.ledger.half_levels, level_set, "the ledger's terms")
        texts['twilight.dat'] = twilight_table(calibrations.ledger, levels)
    if radmod['NLWCORR']:
        laid_on(calibrations.longwave.half_levels, level_set, "the longwave correction's rows")
        texts['lwcorr.dat'] = longwave_table(calibrations.longwave, levels)
    if entries['rainmod_namelist'].get('NEVAPPREC') == RAIN_EVAPORATION['drop_sizes']:
        texts[RAIN_TABLE] = rain_table(calibrations.rain_drops, derive.gravity(world))
    record = dict(files={}, switches=resolve(run, calibrations, world), first_run=calibrations.first_run,
                  sunlight=dict(top_w_m2=top.w_m2, scale=top.scale, basis=top.basis), levels=level_set)
    record['rayleigh_scale'] = dict(zip(('value', 'basis'), rayleigh_scale(scenario, calibrations)))
    record['registry'] = dict(checked=air['checked'], overridden=air['overridden'])
    if record['switches']['convection'] == 'betts_miller':
        record['betts_miller'] = betts_miller(run, world, scenario)
    if record['switches']['boundary_layer'] == 'nonlocal':
        record['nonlocal_boundary_layer'] = nonlocal_layer(run)
    if record['switches']['equinox'] == 'regressing':
        record['equinox_regression'] = equinox_regression(run, world)
    if record['switches']['cold_cloud']:
        cold = calibrations.cold_cloud
        record['cold_cloud'] = dict(water=list(cold.water), radius=list(cold.radius),
                                    half_levels=list(cold.half_levels), source=cold.source)
    if 'NLWCEXP' in radmod:
        record['longwave_correction'] = dict(exponent=radmod['NLWCEXP'])
    data = {}
    if geometry == 'model-default':
        data = model_surfaces(run['resolution'], albedo_map=scenario['land']['albedo'] == 'model-default',
                              archive=archive)
        record['surface'] = dict(kind='model-default', files=sorted(data))
    elif geometry == 'ocean':                         # configure's aquaplanet removes every surface file
        record['surface'] = dict(kind='ocean', mask_land_share=0.0)
    else:
        written, shares = surface_files(surface, derive.gravity(world))
        texts.update(written)
        record['surface'] = dict(kind='heights', **shares)
    data.update({name: content.encode() for name, content in texts.items()})
    folder.parent.mkdir(parents=True, exist_ok=True)
    partial = Path(tempfile.mkdtemp(prefix=f'.{folder.name}.part-', dir=folder.parent))
    try:
        for name, content in data.items():
            (partial / name).write_bytes(content)
            record['files'][name] = hashlib.sha256(content).hexdigest()
        if folder.exists():
            folder.rmdir()
        os.replace(partial, folder)
    except BaseException:
        shutil.rmtree(partial, ignore_errors=True)
        raise
    return record


def _switch(value, name: str) -> int:
    if not isinstance(value, bool):
        raise SpecError(f'{name} is true or false, where the run states {value!r}')
    return int(value)


def _integer(value, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise SpecError(f'{name} is an integer, where the run states {value!r}')
    return value


def _positive(value, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not value > 0:
        raise SpecError(f'{where} is a positive number, where it is {value!r}')
    return float(value)


def _nonnegative(value, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise SpecError(f'{where} is a number from 0 up, where it is {value!r}')
    return float(value)
