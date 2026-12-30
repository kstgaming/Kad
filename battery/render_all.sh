#!/bin/bash
# resumable: skips frames that already exist
cd "$(dirname "$0")"; for s in ${*:-12 6 7 8 9 10 11}; do SPP=14 ${PY:-python3} shots.py $s 720 2>&1 | grep -E "Error|more.py"; done; echo DONE $(ls frames/*.jpg | grep -vc tmp)
