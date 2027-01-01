#!/bin/bash
# sheets.sh "film shot shot ..." ... : contact sheets in parallel, $OUT/k1.jpg and so on
i=0; rm -f $OUT/k?.jpg $OUT/k?.txt; for g in "$@"; do i=$((i+1)); set -- $g; f=$1; shift; FILM=$f CUE=$NAR/n_$f/cue.json $PY render.py sheet $OUT/k$i.jpg $@ > $OUT/k$i.txt 2>&1 & done; wait
grep -hE "rror|films?/v3/[a-z]+.py.*line [0-9]+|s/frame" $OUT/k?.txt | sort | uniq -c
