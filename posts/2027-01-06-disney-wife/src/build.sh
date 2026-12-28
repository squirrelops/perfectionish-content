#!/bin/bash
# Disney wife clean text Reel. 4 beats + Jan clean end card.
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
EC=/home/claude/perfectionish-content/endcards/2027-01/2027-01-endcard-reel.mp4
GRADE="fps=30,eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5:allf=t"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
ENC="-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30"
seg() { # out src start srcdur prefilter overlay dur
  ffmpeg -v error -y -ss $3 -t $4 -i $2 -loop 1 -t $7 -i $6 -filter_complex \
   "[0:v]${5}setpts=PTS-STARTPTS,$FIT,$GRADE,tpad=stop_mode=clone:stop_duration=0.5,trim=0:$7,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
   -map "[o]" -an $ENC -frames:v $(python3 -c "print(round($7*30))") $1
}
seg $O/tmp/s1.mp4 $S/p6036727.mp4 0.0 4.2 "crop=1215:2160:1450:0," $L/b1.png 4.0
seg $O/tmp/s2.mp4 $S/p5900627.mp4 2.0 5.7 "crop=1215:2160:1500:0," $L/b2.png 5.5
seg $O/tmp/s3.mp4 $S/p19732710.mp4 0.0 5.7 "" $L/b3.png 5.5
seg $O/tmp/s4.mp4 $S/p7560581.mp4 0.6 4.2 "crop=810:1440:1100:0," $L/b4.png 4.0
ffmpeg -v error -y -i $EC -an $ENC $O/tmp/ec.mp4
printf "file '%s'\n" $O/tmp/s1.mp4 $O/tmp/s2.mp4 $O/tmp/s3.mp4 $O/tmp/s4.mp4 $O/tmp/ec.mp4 > $O/tmp/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/tmp/list.txt -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 96k -shortest -movflags +faststart $O/reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/reel.mp4
