#!/bin/sh
# tools/package.sh <version> <fl2027-toolkit checkout> <assets folder> [out dir]
# Builds dist/TechnicalArea-<version>.zip: the installer at the top, release/<version>/ mirroring SiderAddons with
# Technical Area, the modules it comes with (from the toolkit) and the picture folders (crests, comps, avatars) that
# are kept outside git because of their size.
set -e
v="$1"; kit="$2"; assets="$3"; out="${4:-dist}"
[ -n "$v" ] && [ -d "$kit/modules" ] && [ -d "$assets" ] || { echo "usage: tools/package.sh <version> <toolkit dir> <assets dir> [out]"; exit 1; }
[ -f "release/$v/modules/technical_area.lua" ] || { echo "release/$v is missing: run tools/release.sh $v first"; exit 1; }
stage=$(mktemp -d); root="$stage/TechnicalArea-$v"; p="$root/release/$v"
mkdir -p "$root"
cp install.bat uninstall.bat install.ps1 README.md INSTALL.md LICENSE CREDITS.md CHANGELOG.md "$root/"
mkdir -p "$root/release" && cp -r "release/$v" "$p"
m="$p/modules"
cp "$kit"/modules/fl27_ai_transfers/fl27_ai_transfers.lua "$kit"/modules/fl27_ai_transfers/fl27_ai_transfers.ini "$kit"/modules/fl27_ai_transfers/fl27_ai_transfers_advanced.ini "$m/"
cp "$kit"/modules/fl27_budget/fl27_budget.lua "$kit"/modules/fl27_budget/fl27_budget.ini "$m/"
cp "$kit"/modules/fl27_write_guard/fl27_write_guard.lua "$kit"/modules/ML_FastForward/ML_FastForward.lua "$kit"/modules/fl27_ml_home/fl27_ml_home.lua "$m/"
mkdir -p "$p/content" && cp -r "$kit"/modules/fl27_ml_home/content/fl27-ml-home "$p/content/"
for d in crests comps avatars; do [ -d "$assets/$d" ] && { mkdir -p "$m/technical_area/$d"; cp -r "$assets/$d/." "$m/technical_area/$d/"; }; done
find "$root" -type d -name demo -prune -exec rm -rf {} +   # the private demo mode never ships
mkdir -p "$out"; z="$(cd "$out" && pwd)/TechnicalArea-$v.zip"; rm -f "$z"
(cd "$stage" && zip -qr -X "$z" "TechnicalArea-$v")
rm -rf "$stage"
echo "$z"; unzip -l "$z" | tail -1; md5sum "$z"
