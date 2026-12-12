#!/bin/zsh
# Génère les PDF et les aperçus des posters corrigés (Google Chrome et poppler requis).
cd "${0:A:h}"; python3 ecologie.py
OUT=../../assets/posters; mkdir -p $OUT; TMP=$(mktemp -d)
for f in [0-9]-*.html e-*.html; do n=${${f%.html}#e-}; n=${n#[0-9]-}
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=$TMP/c --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf=$OUT/$n.pdf "file://$PWD/$f" >/dev/null 2>&1
  # une image par page : 1800 px de large en paysage, 1200 px en portrait
  W=$(pdfinfo $OUT/$n.pdf | awk '/Page size/{print ($3>$5)?1800:1200}'); rm -f $TMP/p*.jpg; i=1
  pdftoppm -scale-to-x $W -scale-to-y -1 -jpeg -jpegopt quality=84 $OUT/$n.pdf $TMP/p
  for g in $TMP/p*.jpg; do mv $g $OUT/$n-page-$i.jpg; i=$((i+1)); done
  echo "$n $(pdfinfo $OUT/$n.pdf | grep Pages)"
done
