"""Patch 23 of models/exoplasim/patches, the damping times at their stated lengths (defect log A15), read from the
series' sources alone: the patch declares, reads and broadcasts NDAMPTIME once, 0 by default; readnl sets the day of
the conversion, dampday, to PlaSim's day_24hr and, with the switch, to the sidereal day, beside ww, the scale that
day defines; each of the seven conversions of a damping time into a rate of the scaled time divides dampday where
PlaSim's divides day_24hr, and is PlaSim's line otherwise; and the times that PlaSim converts by other forms stay as
they were. The runs are in lab/tests/test_damping_times.py.

The lab's own file."""
import re

PATCH = '23-damping-times-by-sidereal-day.patch'
# The seven conversions: the top sponge in readnl, and in initpm the Newtonian cooling, the Rayleigh friction and the
# horizontal diffusion of divergence, vorticity, temperature and humidity.
CONVERSIONS = ('dampsp=dampday/(TWOPI*dampsp)', 'damp = dampday / (TWOPI * restim)', 'tfrc = dampday / (TWOPI * tfrc)',
               'tdissd(jlev) = dampday/(TWOPI*tdissd(jlev))', 'tdissz(jlev) = dampday/(TWOPI*tdissz(jlev))',
               'tdisst(jlev) = dampday/(TWOPI*tdisst(jlev))', 'tdissq(jlev) = dampday/(TWOPI*tdissq(jlev))')


def _code(line: str) -> str:
    """A source line without its comment and trailing blanks."""
    return line.split('!')[0].rstrip()


def test_patch_23_declares_reads_and_broadcasts_its_switch_once_at_a_default_of_plasims_conversion(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PATCH))
    module = series_sources.source('plasimmod.f90', PATCH)
    main = series_sources.source('plasim.f90', PATCH)
    assert re.findall(r'integer :: ndamptime\s+= (\d+)', module) == ['0']
    assert re.findall(r'real :: dampday = ([0-9.]+)', module) == ['86400.0']
    assert len(re.findall(r'call mpbci\(ndamptime\)', main)) == 1 and len(re.findall(r'call mpbcr\(dampday\)', main)) == 1
    namelist = main[main.index('      namelist /plasim_nl/'):main.index('!     preset namelist parameter')]
    assert len(re.findall(r'\bndamptime\b', namelist)) == 1 and 'dampday' not in namelist
    # A value other than 0 or 1 stops the run as it reads its namelist.
    read = main[main.index('      read (11,plasim_nl)'):main.index('      read (11,plasim_nl)') + 600]
    assert 'if (ndamptime /= 0 .and. ndamptime /= 1)' in read and read.count('call mpabort(') == 2
    # The patch touches plasimmod.f90 and plasim.f90 alone, and leaves every other source of the series as it was.
    before = series_sources.before(PATCH)
    for name in ('radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90'):
        assert series_sources.source(name, PATCH) == series_sources.source(name, before), name


def test_the_day_of_the_conversion_is_plasims_by_default_and_the_sidereal_day_with_the_switch(series_sources):
    """readnl sets dampday on the two lines after ww, the scale the sidereal day defines: PlaSim's day_24hr, and the
    sidereal day where NDAMPTIME is 1. No other statement of the series assigns it, and both lines stand before the
    first conversion, the top sponge's at readnl's end."""
    main = series_sources.source('plasim.f90', PATCH)
    lines = [_code(line).strip() for line in main.splitlines()]
    k = lines.index('ww    = TWOPI / sidereal_day')
    assert lines[k + 1] == 'dampday = day_24hr' and lines[k + 2] == 'if (ndamptime == 1) dampday = sidereal_day'
    assigned = [line for name in ('plasim.f90', 'plasimmod.f90', 'radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90')
                for line in series_sources.source(name, PATCH).splitlines()
                if re.match(r'\s*(if \(.*\)\s*)?dampday\s*=', line)]
    assert len(assigned) == 2
    assert k + 2 < lines.index(CONVERSIONS[0])


def test_each_conversion_divides_the_day_of_the_conversion_and_is_plasims_line_otherwise(series_sources):
    """Each of the seven lines that turn a damping time into a rate stands once, where the source before the patch
    holds the same line with day_24hr, and no conversion by the 24-hour day over 2 pi remains. The patch removes those
    seven lines, the last line of plasim_nl's list, which it restates with its entry, and the argument of PlaSim's
    print of the diffusion's time, and nothing else: at the default, where dampday is day_24hr, the model converts by
    PlaSim's own arithmetic."""
    main = series_sources.source('plasim.f90', PATCH)
    earlier = series_sources.source('plasim.f90', series_sources.before(PATCH))
    codes = [_code(line).strip() for line in main.splitlines()]
    before = [_code(line).strip() for line in earlier.splitlines()]
    for conversion in CONVERSIONS:
        assert codes.count(conversion) == 1 and before.count(conversion) == 0, conversion
        assert before.count(conversion.replace('dampday', 'day_24hr')) == 1, conversion
    assert not re.search(r'day_24hr\s*/\s*\(TWOPI', '\n'.join(_code(line) for line in main.splitlines()))
    assert len(re.findall(r'day_24hr\s*/\s*\(TWOPI', earlier)) == 7
    removed = [_code(line[1:]).strip() for line in (series_sources.folder / PATCH).read_text().splitlines()
               if line.startswith('-') and not line.startswith('---')]
    assert sorted(removed) == sorted([c.replace('dampday', 'day_24hr') for c in CONVERSIONS]
                                     + [', l_aero  , ncolforce, ncoldump, ndynstep', '1.0/(TWOPI*tdisst(NLEV))'])
    # PlaSim's print keeps the stated time under either conversion, and the patch prints the days each time acts over.
    assert 'dampday/(day_24hr*TWOPI*tdisst(NLEV))' in main
    assert 'zday = sidereal_day / (TWOPI * day_24hr)' in main and main.count('zday/') == 11


def test_the_times_plasim_converts_by_other_forms_stay_as_they_were(series_sources):
    """The stratosphere's Newtonian cooling divides its tendency, per second of the physics, by taucool times the
    24-hour day, so its time acts as stated on any world; the patch leaves it, and the coupling time of PlaSim's paired
    runs, which a single run never reads."""
    main = series_sources.source('plasim.f90', PATCH)
    earlier = series_sources.source('plasim.f90', series_sources.before(PATCH))
    for line in ('            dtdt(:,k) = dtdt(:,k) + (mint(:) - (dt(:,k)+dtdt(:,k)))/(taucool*day_24hr)',
                 '      if (synctime > 0.0) syncstr = 1.0 / (TWOPI * synctime)',
                 '         pf(:) = pf(:) * day_24hr'):
        assert main.count(line) == earlier.count(line) == 1, line
