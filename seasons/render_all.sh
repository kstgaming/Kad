#!/bin/bash
# resumable: finished frames are skipped
cd "$(dirname "$0")"; for a in 0 96 192 288; do SPP=10 DET=5 ${PY:-python3} scene.py 720 $a $((a+95)) 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW; done; echo DONE $(ls frames | grep -cE '^[0-9]{4}\.jpg$')
