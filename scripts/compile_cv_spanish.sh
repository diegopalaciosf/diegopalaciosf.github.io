#!/usr/bin/env bash
# Compile Spanish LaTeX CV -> files/CV_spanish_November2026.pdf
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/cv"
latexmk -pdf -interaction=nonstopmode -halt-on-error CV_spanish.tex
cp -f CV_spanish.pdf "$ROOT/files/CV_spanish_November2026.pdf"
echo "Wrote $ROOT/files/CV_spanish_November2026.pdf"
