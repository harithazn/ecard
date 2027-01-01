#!/bin/bash
# queue.sh FILM [AFTER] : produce FILM once AFTER has finished
while [ -n "$2" ] && [ ! -f $OUT/done_$2 ] && [ ! -f $OUT/fail_$2 ]; do sleep 5; done
"$(dirname "$0")"/produce.sh $1 || { touch $OUT/fail_$1; echo FAILED; exit 1; }
