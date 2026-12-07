#!/bin/sh
# Puts back the clientscheme colour and border files as they were before the Advanced Options rows were restyled to
# match the HUD Settings menu (2026-12-08). Run from anywhere, then restart TF2:
#   sh tools/scheme_backup/restore.sh
cd "$(dirname "$0")/../.." || exit 1
cp tools/scheme_backup/colors_scheme.res resource/scheme/colors_scheme.res
cp tools/scheme_backup/borders_scheme.res resource/scheme/borders_scheme.res
echo "Restored colors_scheme.res and borders_scheme.res. Restart TF2."
