#!/usr/bin/env bash
# Apply every patch series to a pristine copy of its pinned upstream source and compare the result with
# the recorded hashes: the sources Terluna compiled, and for ExoPlaSim and CM1 the lab's series after them.
# Nothing is compiled.
#
#   models/check_patches.sh [UPSTREAM_DIR]      # default: ./upstream (ignored by Git)
#
# UPSTREAM_DIR holds the files named in models/pins.sha256: the MITgcm, ExoPlaSim, CM1, SWAN and SWASH archives
# and WRF-ELEC's three files under wrf4-elec/. A missing file is reported as BLOCKED, never skipped silently.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
UP="$(cd "${1:-$HERE/../upstream}" 2>/dev/null && pwd)" || { echo "BLOCKED: no upstream folder"; exit 2; }
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
status=0
fail() { echo "FAIL: $*"; status=1; }

echo "== pins"
missing=0
while read -r sum name; do
    if [ ! -e "$UP/$name" ]; then echo "BLOCKED: $name missing"; missing=1; continue; fi
    [ "$(sha256sum "$UP/$name" | cut -d' ' -f1)" = "$sum" ] && echo "ok  $name" || fail "$name differs from its pin"
done < "$HERE/pins.sha256"

apply_series() {   # apply_series <patch-dir-root> <series-file>...
    local root=$1; shift
    for s in "$@"; do
        while read -r p; do
            [ -z "$p" ] && continue
            patch -p1 --quiet --no-backup-if-mismatch < "$root/$p" || { fail "$p does not apply"; return 1; }
        done < "$s"
    done
}

echo "== MITgcm checkpoint69s"
if [ -e "$UP/MITgcm-fef697a5-seas.tar.gz" ]; then
    ( cd "$TMP" && tar -xzf "$UP/MITgcm-fef697a5-seas.tar.gz" model/src/forward_step.F pkg/ggl90/ggl90_calc.F \
      && patch -p1 -F0 --quiet < "$HERE/mitgcm/forward_step.patch" \
      && patch -p1 -F0 --quiet < "$HERE/mitgcm/wind.patch" \
      && echo "0b963c53faf424076b19ba55b200846be86521bcc88278e2402847aa2fa1fb00  pkg/ggl90/ggl90_calc.F" | sha256sum -c --quiet - \
      && echo "c6bd397a87bee5fb456a1ed315577d44582e17de1df801976ad1aaea34dd6cf3  model/src/forward_step.F" | sha256sum -c --quiet - ) \
      && echo "ok  MITgcm sea exchange calls" || fail "MITgcm sea exchange"
fi

echo "== ExoPlaSim 3.4.2"
if [ -e "$UP/exoplasim-3.4.2.tar.gz" ]; then
    mkdir -p "$TMP/exo" && tar -xzf "$UP/exoplasim-3.4.2.tar.gz" -C "$TMP/exo" \
        exoplasim-3.4.2/exoplasim/plasim/src/oceanmod.f90 exoplasim-3.4.2/exoplasim/plasim/src/icemod.f90 \
        exoplasim-3.4.2/exoplasim/plasim/src/radmod.f90 exoplasim-3.4.2/exoplasim/plasim/src/rainmod.f90 \
        exoplasim-3.4.2/exoplasim/plasim/src/fluxmod.f90 exoplasim-3.4.2/exoplasim/plasim/src/plasimmod.f90 \
        exoplasim-3.4.2/exoplasim/plasim/src/outmod.f90 exoplasim-3.4.2/exoplasim/plasim/src/plasim.f90
    # Patches 01-10 are Terluna's deployed copy (expected.sha256); the lab's patches follow them (expected-series.sha256).
    ( cd "$TMP/exo/exoplasim-3.4.2/exoplasim" && sed '/^[[:space:]]*$/d; s|^|patches/|' "$HERE/exoplasim/patches/series" > "$TMP/exo.series" \
      && head -n 10 "$TMP/exo.series" > "$TMP/exo.deployed" && tail -n +11 "$TMP/exo.series" > "$TMP/exo.lab" \
      && apply_series "$HERE/exoplasim" "$TMP/exo.deployed" && sha256sum -c --quiet "$HERE/exoplasim/expected.sha256" \
      && apply_series "$HERE/exoplasim" "$TMP/exo.lab" && sha256sum -c --quiet "$HERE/exoplasim/expected-series.sha256" \
      && patch -p1 -F0 --quiet < "$HERE/exoplasim/patches/studies/cloud-phase.patch" \
      && echo "09a9438fa20a6d97961b4bdd1965e96ab6e568b8eeb90bf9d37e3e1c2a0edee9  plasim/src/radmod.f90" | sha256sum -c --quiet - \
      && patch -p1 -F0 --quiet < "$HERE/exoplasim/patches/studies/cloud-column.patch" \
      && echo "97117e177db4bdb03640eb59a3a08693408ff62992e376f4ba80dfd5acbe54e2  plasim/src/radmod.f90" | sha256sum -c --quiet - \
      && patch -p1 -F0 --quiet < "$HERE/exoplasim/patches/studies/sea-exchange.patch" \
      && echo "04fe7b78550510246570d080e15dbf936062c5cc717d2614d41c8b72126b322f  plasim/src/oceanmod.f90" | sha256sum -c --quiet - \
      && echo "8fa96d9e52c80c4d9735b0c09004070ae0050a3b57dfef2c99b7c6d96841f168  plasim/src/icemod.f90" | sha256sum -c --quiet - \
      && patch -p1 -F0 --quiet < "$HERE/exoplasim/patches/studies/falling-water.patch" \
      && echo "f8e71fb205c1159d451234a1bdb9bea569a102d9c597cf6aeb8d6fe837ca2c46  plasim/src/rainmod.f90" | sha256sum -c --quiet - ) \
      && echo "ok  patches 01-10 give the deployed copy, and the series of $(wc -l < "$TMP/exo.series") and the optional cloud, sea and falling-water studies give their expected sources" \
      || fail "ExoPlaSim series"
fi

echo "== CM1 r22.0"
if [ -e "$UP/cm1r22.0.tar.gz" ]; then
    tar -xzf "$UP/cm1r22.0.tar.gz" -C "$TMP" cm1r22.0/src
    C="$HERE/cm1"
    while read -r want label; do
        R="$TMP/cm1-$label"; cp -r "$TMP/cm1r22.0" "$R"
        (
            cd "$R" || exit 1
            case $label in moon|earth_g) mk=makefile-gnu-mpi.patch ;; *) mk=makefile-gnu-omp.patch ;; esac
            patch -p1 --quiet < "$C/patches/$mk" || exit 1
            extra=()
            case $label in
                *terrain_sea_twilight) extra=(series-terrain series-sea series-twilight) ;;
                *terrain_sea) extra=(series-terrain series-sea) ;;
                *terrain) extra=(series-terrain) ;;
                *twilight) extra=(series-twilight) ;;
                *earth_fall) extra=(series-earth-fall) ;;
                *elec)
                    [ -e "$UP/wrf4-elec/module_mp_nssl_2mom_elec.F" ] || { echo "BLOCKED: WRF-ELEC files"; exit 3; }
                    cp "$UP/wrf4-elec/module_mp_nssl_2mom_elec.F" src/module_mp_nssl_2mom.F
                    cp "$UP/wrf4-elec/module_discharge_msz.F" src/
                    cp "$C/fortran/"*.F src/
                    extra=(series-elec) ;;
            esac
            apply_series "$C" "$C/series-core" "${extra[@]/#/$C/}" || exit 1
            case $label in moon|earth_g) ;; *) patch -p1 --quiet < "$C/patches/makefile-omp-O3-march-native.patch" || exit 1 ;; esac
            got=$( (cd src && sha256sum *.F Makefile | sort -k2) | sha256sum | cut -d' ' -f1)
            [ "$got" = "$want" ]
        ) && echo "ok  $label" || fail "CM1 $label"
    done < "$C/expected.sha256"
    # The lab's own patches (series-lab) follow the core series on the OpenMP makefile; expected-series.sha256
    # records the sources they give.
    while read -r want label; do
        R="$TMP/cm1-$label"; cp -r "$TMP/cm1r22.0" "$R"
        (
            cd "$R" || exit 1
            patch -p1 --quiet < "$C/patches/makefile-gnu-omp.patch" || exit 1
            apply_series "$C" "$C/series-core" "$C/series-lab" || exit 1
            got=$( (cd src && sha256sum *.F Makefile | sort -k2) | sha256sum | cut -d' ' -f1)
            [ "$got" = "$want" ] || exit 1
            patch -p1 -F0 --quiet < "$C/patches/studies/retain-condensate.patch" || exit 1
            echo "a3f274029466566c9e15258e98b5d502f9d6c793ea73c5b152661412b58dddde  src/module_mp_nssl_2mom.F" | sha256sum -c --quiet - || exit 1
            patch -p1 -F0 --quiet < "$C/patches/studies/joint-transport.patch" || exit 1
            echo "ef8635200e1b856749a10a98b894d7dbf1351fd4da47cca488ba80003a78b157  src/solve2.F" | sha256sum -c --quiet - || exit 1
            patch -p1 -F0 --quiet < "$C/patches/studies/cloud-mixing.patch" || exit 1
            echo "b0428a5fce0f29fd3c3d12cc85e741b57371686012d2315d42464b9bd5a72a18  src/Makefile" | sha256sum -c --quiet - || exit 1
            echo "2728c1a50c86e9b6e8b0079910e6041a0e790b0a158e72b0c1a5449ec62dbafe  src/turb.F" | sha256sum -c --quiet - || exit 1
            echo "952a7939bb5ea3f484d323a9560be312230de2f64e281244aa16d2df9dc6585c  src/solve2.F" | sha256sum -c --quiet - || exit 1
            patch -p1 -F0 --quiet < "$C/patches/studies/temperature-return.patch" || exit 1
            echo "f8bf312649b9e739dc06371789760865b624596b77a158676c66d1eae775e132  src/module_mp_nssl_2mom.F" | sha256sum -c --quiet - || exit 1
            echo "79bdc20469dbf558bed43b3bb846e532fc4ecc906f0cc92f4f9fe0059a92e732  src/mp_driver.F" | sha256sum -c --quiet -
        ) && echo "ok  $label: the lab's series after the core and the separate condensate, transport, mixing and precision trials" || fail "CM1 $label"
    done < "$C/expected-series.sha256"
fi

echo "== SWAN 41.51"
if [ -e "$UP/swan4151.tar.gz" ] && [ -f "$HERE/swan/patches/series" ]; then
    mkdir -p "$TMP/swan" && tar -xzf "$UP/swan4151.tar.gz" -C "$TMP/swan"
    src=$(dirname "$(find "$TMP/swan" -name swancom3.ftn | head -1)")
    ( cd "$src" && sed 's|^|patches/|' "$HERE/swan/patches/series" > "$TMP/swan.series" \
      && apply_series "$HERE/swan" "$TMP/swan.series" \
      && { [ ! -f "$HERE/swan/expected.sha256" ] || sha256sum -c --quiet "$HERE/swan/expected.sha256"; } ) \
      && echo "ok  SWAN patches" || fail "SWAN series"
fi

[ $missing -eq 1 ] && [ $status -eq 0 ] && exit 2
exit $status
