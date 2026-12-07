#!/usr/bin/env bash
# Build the customized Bootstrap stylesheet and copy the vendored assets
# into the static directory.
#
# Usage: related/bootstrap/build.sh
# Requires node and npm; the npm dependencies are installed automatically.
set -euo pipefail

cd "$(dirname "$0")"
STATIC=../../static
BS_MAJOR=4

if [ ! -d node_modules ] || [ package.json -nt node_modules ]; then
    npm ci --no-audit --no-fund || npm install --no-audit --no-fund
    touch node_modules
fi

mkdir -p "$STATIC/bootstrap-$BS_MAJOR/css" "$STATIC/bootstrap-$BS_MAJOR/js"
SASS=(npx sass --style=compressed --no-source-map --no-error-css --quiet-deps
      --load-path=node_modules --load-path=node_modules/@selectize/selectize/dist)
"${SASS[@]}" "scss/bootstrap$BS_MAJOR.scss" "$STATIC/bootstrap-$BS_MAJOR/css/bootstrap.min.css"
"${SASS[@]}" "scss/selectize$BS_MAJOR.scss" "$STATIC/selectize/selectize.bootstrap$BS_MAJOR.css"
cp node_modules/bootstrap/dist/js/bootstrap.bundle.min.js "$STATIC/bootstrap-$BS_MAJOR/js/"
cp node_modules/bootstrap/LICENSE "$STATIC/bootstrap-$BS_MAJOR/"
