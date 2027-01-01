#!/bin/bash
# join.sh مشروع crf : يضع الافتتاحية قبل الفيديو ويكتب final.mp4 من الإطارات الأصلية (بلا ضغط مزدوج)
cd "$(dirname "$0")"; p=$1; s=work/$p.seq; rm -rf $s; mkdir -p $s; i=0; for f in work/$p/*.jpg ../$p/frames/*.jpg; do ln -s "$(realpath $f)" $s/$(printf %05d $i).jpg; i=$((i+1)); done
ffmpeg -y -loglevel error -framerate 24 -i $s/%05d.jpg -i work/$p.wav -i ../$p/audio/mix.wav -filter_complex "[1:a]atrim=0:2,asetpts=N/SR/TB[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1[o]" -map 0:v -map "[o]" -c:v libx264 -preset medium -crf $2 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest work/$p.mp4 && rm -rf $s && echo "$p $i"
