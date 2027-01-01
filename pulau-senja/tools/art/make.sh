#!/bin/sh
# Draws every building and prop again and packs the sheets of the game. Needs python3 with pillow, numpy and scipy (or uv). About two minutes on four cores.
cd "$(dirname "$0")" || exit 1
if command -v uv >/dev/null; then PY="uv run -q --with pillow --with numpy --with scipy python"; else PY=python3; fi
mkdir -p b3 p3 wt
$PY big1.py && $PY big2.py && $PY big3.py && $PY fest.py && $PY drone.py && $PY sea2.py && $PY bread2.py && $PY tin2.py && $PY vote2.py && $PY farm3.py && $PY glassruin.py && $PY sunflower.py && $PY winter.py && $PY fishes.py && mkdir -p o3 && $PY room4.py && $PY room5.py && $PY pack.py && echo "Now: node build.js"
