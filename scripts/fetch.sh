#!/bin/sh
# Download the historical series (NOAA WDS Paleo) and JMA's Kyoto full-bloom tables into archive/ (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -sSf -A "$UA" -o KyotoFullFlower7.xls https://www.ncei.noaa.gov/pub/data/paleo/historical/phenology/japan/LatestVersion/KyotoFullFlower7.xls
curl -sSf -A "$UA" -o kyoto2010flower.txt https://www.ncei.noaa.gov/pub/data/paleo/historical/phenology/japan/kyoto2010flower.txt
for n in 00 01 02 03 04 05 06 07; do
  curl -sSf -A "$UA" -o "jma-sakura004_$n.html" "https://www.data.jma.go.jp/sakura/data/sakura004_$n.html"
  sleep 1
done
curl -sSfL -A "$UA" -o jma-copyright.html https://www.jma.go.jp/jma/en/copyright.html
shasum -a 256 *.xls *.txt *.html > SHA256SUMS
