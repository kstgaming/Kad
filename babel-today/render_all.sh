#!/bin/bash
# one process per shot; resumable: finished frames are skipped
cd "$(dirname "$0")"; for r in "0 63" "64 117" "118 177" "178 212" "213 239"; do SPP=10 DET=5 ${PY:-python3} shots.py 720 $r 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW; done; echo DONE $(ls frames | grep -cE '^[0-9]{4}\.jpg$')
