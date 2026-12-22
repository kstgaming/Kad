#!/bin/bash
# full build: npm install && ./make.sh
set -e; cd "$(dirname "$0")"; [ "$1" = keep ] || rm -rf frames; node render.mjs 30 4; python3 audio.py
ffmpeg -v error -y -framerate 30 -i frames/%04d.jpg -i audio.wav -c:v libx264 -preset slow -crf 19 -maxrate 22M -bufsize 30M -pix_fmt yuv420p -color_range tv -vf scale=in_range=pc:out_range=tv -c:a aac -b:a 192k -shortest -movflags +faststart babel.mp4
