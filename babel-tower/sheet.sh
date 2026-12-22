#!/bin/bash
# contact sheet: ./sheet.sh width t1 t2 ... (8 stills)
w=$1; shift; node render.mjs still $w $(IFS=,; echo "$*")
ffmpeg -v error -y $(for t in "$@"; do echo -i preview_$t.jpg; done) -filter_complex "[0][1][2][3][4][5][6][7]xstack=inputs=8:layout=0_0|w0_0|w0+w0_0|w0+w0+w0_0|0_h0|w0_h0|w0+w0_h0|w0+w0+w0_h0" preview.jpg
