#!/bin/bash
S=${OUT:?}; i=0; rm -f $S/n?.jpg $S/n?.txt
for g in "$@"; do i=$((i+1)); ${PY:-python3} render.py sheet $S/n$i.jpg $g > $S/n$i.txt 2>&1 & done; wait; grep -hE "rror:|shots.py.*line [0-9]+, in|s/frame" $S/n?.txt | sort | uniq -c
