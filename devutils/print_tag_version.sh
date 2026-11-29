#!/bin/bash -eu

_root_dir="$(dirname "$(dirname "$(readlink -f "$0")")")"
_core_dir="$_root_dir/core"

printf '%s-%s.%s' "$(cat "$_core_dir/chromium_version.txt")" "$(cat "$_core_dir/revision.txt")" "$(cat "$_root_dir/revision.txt")"
