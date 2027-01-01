#!/bin/bash
# contact sheets, four workers
S=${OUT:?}; P=${PY:-python3}; i=0
for g in "$@"; do i=$((i+1)); $P render.py sheet $S/c$i.jpg $g > $S/c$i.txt 2>&1 & done; wait; grep -hE "Error|line [0-9]+, in|s/frame" $S/c*.txt | sort | uniq -c
