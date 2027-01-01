#!/bin/bash
# full film, one process per shot; resumable: finished frames are skipped
cd "$(dirname "$0")"; for s in build city map tablet anc300 bricks tar road cranes heaven burj clouds press top7k hot fall ruin taper oxygen anc2 ago loop; do SPP=10 DET=5 ${PY:-python3} full.py 720 $s 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW; done; echo DONE $(ls frames_full | grep -cE '^[0-9]{4}\.jpg$')
