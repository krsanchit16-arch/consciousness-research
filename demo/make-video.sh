#!/usr/bin/env bash
# demo.mp4 = real-time tour, then the whole run as a time-lapse (each 20 s frame shown for 0.25 s).
set -euo pipefail; cd "$(dirname "$0")"
ffmpeg -y -loglevel error -i tour.webm -vf "fps=30,scale=1600:1000,format=yuv420p" -c:v libx264 -crf 23 tour.mp4
ffmpeg -y -loglevel error -framerate 4 -i frames/%05d.png -vf "fps=30,scale=1600:1000,format=yuv420p" -c:v libx264 -crf 23 timelapse.mp4
printf "file 'tour.mp4'\nfile 'timelapse.mp4'\n" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy demo.mp4
ls -la demo.mp4
