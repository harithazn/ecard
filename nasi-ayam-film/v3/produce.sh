#!/bin/bash
# produce.sh FILM : full-quality frames, checks, captions, sound -> $OUT/FILM.mp4   (needs NAR, OUT, PY, MESH_CACHE, FONT)
set -e; export FILM=$1 CUE=$NAR/n_$1/cue.json HEIGHT=${HEIGHT:-2346}; cd "$(dirname "$0")"; SCAN=scan.py; if [ $1 = nasiayam ]; then cd ../v2; export CUE=$NAR/nar/cue.json; SCAN=; fi; F=$OUT/f_$1; D=$OUT/seg_$1; mkdir -p $D; rm -f $D/*
for k in 0 1 2 3; do LP_NUM_THREADS=1 SS=${SS:-1.1} $PY render.py frames $F $k 4 & done; wait
N=$(ls $F/*.jpg | wc -l); [ -z "$SCAN" ] || $PY $SCAN $F 1; Q=$((N/4))
for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : a+Q )); $PY overlay.py seg $F $D/$i.mp4 $a $b & echo "file $D/$i.mp4" >> $D/l.txt; echo "file $D/${i}_tall.mp4" >> $D/lt.txt; done; wait
fin() { ffmpeg -y -v error -f concat -safe 0 -i $1 -i $OUT/mx_$FILM.wav -map 0:v -map 1:a -c:v copy -af "aresample=192000,volume=0.7dB,alimiter=limit=0.68:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 320k -movflags +faststart $2; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames -show_entries format=size,duration -of compact $2; }
fin $D/l.txt $OUT/$1-9x16.mp4; [ -f $D/0_tall.mp4 ] && fin $D/lt.txt $OUT/$1-iphone-fullscreen.mp4; ffmpeg -hide_banner -i $OUT/$1-9x16.mp4 -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak"; touch $OUT/done_$1
