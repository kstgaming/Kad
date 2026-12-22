#!/bin/bash
# contact sheet of 8 stills: ./sheet.sh scene width t1..t8
n=$1; w=$2; shift 2; cd "$(dirname "$0")"; node render.mjs $n still $w $(IFS=,; echo "$*")
ffmpeg -v error -y $(for t in "$@"; do echo -i preview_${n}_$t.jpg; done) -filter_complex "[0][1][2][3][4][5][6][7]xstack=inputs=8:layout=0_0|w0_0|w0+w0_0|w0+w0+w0_0|0_h0|w0_h0|w0+w0_h0|w0+w0+w0_h0" preview_$n.jpg
