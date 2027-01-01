#!/bin/bash
# captioned.sh FRAMES SOURCE.mp4 OUT.mp4 : text on top of finished frames, sound copied from SOURCE
D=$(mktemp -d); P=${PY:-python3}; N=$(ls $1/*.jpg | wc -l); Q=$((N/4))
for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : a+Q )); $P overlay.py seg $1 $D/$i.mp4 $a $b & echo "file $D/$i.mp4" >> $D/l.txt; done; wait
ffmpeg -y -v error -f concat -safe 0 -i $D/l.txt -i $2 -map 0:v -map 1:a -c copy -movflags +faststart $3; rm -r $D
