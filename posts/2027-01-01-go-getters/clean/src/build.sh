#!/bin/bash
# Build the three clean Reels. Usage: build.sh [r1|r2|r3]
set -e
W=/tmp/claude-0/-home-claude-perfectionish-content/83b8abd1-8678-5595-9105-ec9cba82f280/scratchpad/reels3
S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
EC=/home/claude/perfectionish-content/endcards
GRADE="fps=30,eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5:allf=t"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
ENC="-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30"

seg() { # out src start srcdur speedfactor prefilter overlay dur
  ffmpeg -v error -y -ss $3 -t $4 -i $2 -loop 1 -t $8 -i $7 -filter_complex \
   "[0:v]$6setpts=$5*(PTS-STARTPTS),$FIT,$GRADE,tpad=stop_mode=clone:stop_duration=0.3,trim=0:$8,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
   -map "[o]" -an $ENC -frames:v $(python3 -c "print(round($8*30))") $1
}
finish() { # out endcard parts...
  out=$1; ec=$2; shift 2; list=$O/tmp/list.txt; : > $list
  for p in "$@"; do echo "file '$p'" >> $list; done
  ffmpeg -v error -y -i $ec -an $ENC $O/tmp/ec.mp4; echo "file '$O/tmp/ec.mp4'" >> $list
  ffmpeg -v error -y -f concat -safe 0 -i $list -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 96k -shortest -movflags +faststart $out
  ffprobe -v error -show_entries format=duration -of csv=p=0 $out
}
case $1 in
r1)
  seg $O/tmp/r1s1.mp4 $S/p19492425.mp4 0.45 2.7 1.34 "" $L/r1b1.png 3.5
  seg $O/tmp/r1s2.mp4 $S/p7597168.mp4 1.0 4.4 1 "" $L/r1b2.png 4.2
  seg $O/tmp/r1s3.mp4 $S/p32082737.mp4 5.0 5.7 1 "crop=608:1080:846:0," $L/r1b3.png 5.5
  finish $O/r1-reel.mp4 $EC/2026-12/2026-12-endcard-reel.mp4 $O/tmp/r1s1.mp4 $O/tmp/r1s2.mp4 $O/tmp/r1s3.mp4 ;;
r2)
  ffmpeg -v error -y -ss 1.5 -t 8.5 -i $S/p13737095.mp4 -loop 1 -i $L/r2b1.png -loop 1 -i $L/r2b2.png -loop 1 -i $L/r2b3.png -filter_complex \
   "[0:v]setpts=1.36*(PTS-STARTPTS),$FIT,$GRADE,trim=0:11.5,setpts=PTS-STARTPTS[v];[v][1:v]overlay=enable='lt(t,3)'[a];[a][2:v]overlay=enable='between(t,3,8.5)'[b];[b][3:v]overlay=enable='gte(t,8.5)',format=yuv420p[o]" \
   -map "[o]" -an $ENC -t 11.5 $O/tmp/r2s.mp4
  finish $O/r2-reel.mp4 $EC/2027-01/2027-01-endcard-reel.mp4 $O/tmp/r2s.mp4 ;;
r3)
  ffmpeg -v error -y -i $S/v04_px.mp4 -loop 1 -i $L/r3b1.png -loop 1 -i $L/r3b2.png -filter_complex \
   "[0:v]fps=30,trim=0:8,setpts=PTS-STARTPTS[v];[v][1:v]overlay=enable='lt(t,4)'[a];[a][2:v]overlay=enable='gte(t,4)',format=yuv420p[o]" \
   -map "[o]" -an $ENC -t 8 $O/tmp/r3s.mp4
  finish $O/r3-reel.mp4 $EC/2027-01/2027-01-endcard-reel.mp4 $O/tmp/r3s.mp4 ;;
esac
