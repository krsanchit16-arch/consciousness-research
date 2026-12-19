#!/usr/bin/env bash
# demo-narrated.mp4 = tour + a slower time-lapse (40 frames over 30 s), with the narration
# voice (from narrate.py) mixed in and narration.srt burned in as subtitles.
#   ./make-narrated.sh AUDIO_DIR      (AUDIO_DIR holds seg_N.wav and segments.json)
set -euo pipefail; cd "$(dirname "$0")"; A=$1
ffmpeg -y -loglevel error -framerate 4/3 -i frames/%05d.png -vf "fps=30,scale=1600:1000,format=yuv420p" -c:v libx264 -crf 23 timelapse-slow.mp4
printf "file 'tour.mp4'\nfile 'timelapse-slow.mp4'\n" > list-n.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list-n.txt -c copy video-n.mp4
# one input per segment, each delayed to its start time, then mixed
mapfile -t starts < <(python3 -c "import json;[print(int(s['start']*1000)) for s in json.load(open('$A/segments.json'))]")
ins=(); f=""; n=${#starts[@]}
for i in "${!starts[@]}"; do ins+=(-i "$A/seg_$i.wav"); f+="[$((i+1)):a]adelay=${starts[$i]}|${starts[$i]}[a$i];"; done
for i in "${!starts[@]}"; do f+="[a$i]"; done
f+="amix=inputs=$n:normalize=0,apad=whole_dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video-n.mp4)[aout]"
style="FontName=DejaVu Sans,FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H40100804,BorderStyle=3,Outline=5,Shadow=0,MarginV=78,Alignment=2"
ffmpeg -y -loglevel error -i video-n.mp4 "${ins[@]}" -filter_complex "$f;[0:v]subtitles=narration.srt:force_style='$style'[v]" \
  -map "[v]" -map "[aout]" -c:v libx264 -crf 22 -preset medium -c:a aac -b:a 160k demo-narrated.mp4
rm -f list-n.txt video-n.mp4
ls -la demo-narrated.mp4
