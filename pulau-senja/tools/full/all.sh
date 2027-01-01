#!/bin/bash
# The whole big test, one round: bash tools/full/all.sh ROUND [how many at the same time=3] [only=regex]. About 25 minutes. Results: /tmp/banana-full/ROUND/*.json and /tmp/banana-full/ROUND.log
cd "$(dirname "$0")/../.."; R=$1; N=${2:-3}; ONLY=${3:-.}; LOG=/tmp/banana-full/$R.log; : > $LOG
jobs_() { cat <<J
tools
machines m
machines h
dishes
crafts
shops
wear
nature c
nature f
beasts
fish
caves m
caves d
furniture w
furniture f
info
places
village a
village b
people p1
people p2
people p3
people r
people l1
people l2
people l3
people l4
people l5
stories gus
stories nell
stories house
stories dinner
stories vote
stories homes
stories bala1
stories bala2
stories bala3
stories bala4
stories days
stories land
stories book
festivals 1
festivals 2
festivals 3
festivals 4
festivals 5
break bag
break time
break body
break save
break world
break hands
break close0
break close1
J
}
jobs_ | grep -E "$ONLY" | xargs -P $N -I{} bash -c 'set -- {}; o=$(timeout -s TERM 400 node tools/full/$1.js '$R' $2 </dev/null 2>&1 | head -1 | cut -c1-200); echo "$1 $2: $o" >> '$LOG
echo end >> $LOG
