#!/bin/zsh
# Génère les PDF et les aperçus des posters corrigés (Google Chrome et poppler requis).
cd "${0:A:h}"; python3 ecologie.py
OUT=../../assets/posters; mkdir -p $OUT; TMP=$(mktemp -d)
for f in [0-9]-*.html e-*.html; do n=${${f%.html}#e-}; n=${n#[0-9]-}
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=$TMP/c --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf=$OUT/$n.pdf "file://$PWD/$f" >/dev/null 2>&1
  pdftoppm -f 1 -l 1 -scale-to 1400 -jpeg -jpegopt quality=84 -singlefile $OUT/$n.pdf $OUT/$n
  echo "$n $(pdfinfo $OUT/$n.pdf | grep Pages)"
done
