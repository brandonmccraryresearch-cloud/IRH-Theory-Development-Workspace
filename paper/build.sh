#!/bin/bash
# Standalone build: run from this directory. Needs LuaLaTeX (TeX Live 2026) with Noto Sans (.ttf) and Fira Sans/Fira Math available to luaotfload; Noto Sans Math is bundled in ./fonts.
set -u
cd "$(dirname "$0")"
for i in 1 2 3; do lualatex -interaction=nonstopmode IRH_v95_draft.tex > build_pass$i.out 2>&1; echo "pass $i EXIT $?"; done
L=IRH_v95_draft.log
echo "errors: $(grep -c '^!' $L)"; echo "undefined: $(grep -ci 'undefined' $L)"; echo "missing chars: $(grep -c 'Missing character' $L)"; echo "overfull: $(grep -c Overfull $L)"
command -v pdfinfo >/dev/null && pdfinfo IRH_v95_draft.pdf | grep Pages
