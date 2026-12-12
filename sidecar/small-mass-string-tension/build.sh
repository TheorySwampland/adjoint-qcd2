#!/bin/sh
# Build one document. Additional arguments, if present, precede latexmk.
set -eu
cd "$(dirname "$0")"
case "${1-}" in
    paper-en|paper-zh|significance-en|significance-zh) job=$1 ;;
    *) echo "Expected a paper or significance document in en or zh." >&2; exit 2 ;;
esac
shift
export TZ=UTC SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
mkdir -p .aux output/pdf
"$@" latexmk -lualatex -outdir=.aux -auxdir=.aux -synctex=0 \
    -interaction=nonstopmode -file-line-error -halt-on-error "$job.tex"
test -s ".aux/$job.pdf"
if grep -iE 'Missing character|[Oo]verfull|LaTeX Error|undefined (references|citations)|multiply defined|[Cc]itation .*undefined|[Rr]eference .*undefined|duplicate destination' ".aux/$job.log"; then
    echo "Inspect the final LaTeX log." >&2
    exit 1
fi
cp ".aux/$job.pdf" "output/pdf/$job.pdf"
