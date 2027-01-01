#!/bin/bash
# full-quality frames in DIR, resumable: finished frames are skipped
for k in 0 1 2 3; do LP_NUM_THREADS=1 SS=${SS:-1.15} ${PY:-python3} render.py frames ${1:?frame dir} $k 4 & done; wait
