#!/bin/bash -eux

REPO_ROOT=$(dirname "$(dirname "$(greadlink -f "${BASH_SOURCE[0]}")")")

"$REPO_ROOT/core/devutils/check_patch_files.py" -p "$REPO_ROOT/patches"
