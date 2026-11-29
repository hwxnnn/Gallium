# Loads core quilt settings and points them at Gallium's unified patch series.
# Source this, don't run it.
_quilt_root=$(dirname "$(dirname "$(greadlink -f "${BASH_SOURCE[0]:-${(%):-%x}}")")")

source "$_quilt_root/core/devutils/set_quilt_vars.sh"
export QUILT_PATCHES="$_quilt_root/patches"
export QUILT_SERIES="$QUILT_PATCHES/series"

unset _quilt_root
