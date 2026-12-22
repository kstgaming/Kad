#!/bin/bash
# render scenes one after another (resumes: finished frames are kept). ./build.sh scene...
cd "$(dirname "$0")"; mkdir -p clips
for n in "$@"; do node render.mjs $n 30 4 && ffmpeg -v error -y -framerate 30 -i frames/$n/%04d.jpg -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -vf scale=in_range=pc:out_range=tv -color_range tv clips/$n.mp4 && echo "DONE $n"; done
