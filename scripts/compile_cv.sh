#!/usr/bin/env bash
# Compile LaTeX CV -> files/CV_english_September2026.pdf
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/cv"
latexmk -pdf -interaction=nonstopmode -halt-on-error CV_english.tex
cp -f CV_english.pdf "$ROOT/files/CV_english_September2026.pdf"
echo "Wrote $ROOT/files/CV_english_September2026.pdf"
