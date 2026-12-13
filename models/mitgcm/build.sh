#!/bin/bash
# Use a new, empty build directory. Argument 1 is the clean pinned source tree.
set -eu
src=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
opt="$src/tools/build_options/linux_amd64_gfortran"
ref="$src/verification/global_ocean.90x40x15/code"
mkdir mods
sed -E 's/(sNx *= *)10/\164/;s/(sNy *= *)10/\134/;s/(nS[xy] *= *)[49]/\11/' "$ref/SIZE.h" > mods/SIZE.h
sed 's/#undef SHORTWAVE_HEATING/#define SHORTWAVE_HEATING/' "$ref/CPP_OPTIONS.h" > mods/CPP_OPTIONS.h
printf 'gfd\nggl90\n' > mods/packages.conf
cp "$here/sea_exchange.F" mods/
patch -F0 -o mods/ggl90_calc.F "$src/pkg/ggl90/ggl90_calc.F" < "$here/wind.patch"
patch -F0 -o mods/forward_step.F "$src/model/src/forward_step.F" < "$here/forward_step.patch"
"$src/tools/genmake2" -rootdir "$src" -mods "$PWD/mods" -of "$opt"
make depend
make -j "${JOBS:-1}"
sha256sum mitgcmuv
