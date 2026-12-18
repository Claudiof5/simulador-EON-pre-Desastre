#!/bin/sh
# Marks the changes between two versions of the paper with latexdiff and compiles the result.
# Usage (from overleaf/): ./diff_versions.sh main.tex main_v2.tex  ->  out/main_diff.pdf
# Style: TYPE=CFONT ./diff_versions.sh main.tex main_v2.tex main_diff_cfont.tex (no underline, so the PDF text can be searched)
# TikZ figures and tables are shown whole (new version); latexdiff breaks on tables whose columns changed.
set -e
old=${1:-main.tex}; new=${2:-main_v2.tex}; out=${3:-main_diff.tex}
latexdiff --type=${TYPE:-UNDERLINE} --math-markup=whole \
  --config="PICTUREENV=(?:picture|DIFnomarkup|tikzpicture|tabular)[\w\d*@]*" \
  "$old" "$new" 2>/dev/null \
  | sed -E 's/\\ref\{sec:(cost|rules|load)\}/6/g' > "$out"  # subsections that exist only in v1
latexmk "$out" >/dev/null 2>&1 || true
grep -o "Output written.*" "out/${out%.tex}.log"
