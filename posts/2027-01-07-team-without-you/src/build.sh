#!/bin/bash
# Team-without-you clean text Reel. Built with 5 beats; CD review cut beat 3 (build list, frames 252-386) to meet the 3-4 beat rule. Final: 4 text beats + Jan clean end card, 21.1 s.
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
EC=/home/claude/perfectionish-content/endcards/2027-01/2027-01-endcard-reel.mp4
GRADE="fps=30,eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5:allf=t"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
ENC="-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30"
seg() { # out src start srcdur prefilter overlay dur
  ffmpeg -v error -y -ss $3 -t $4 -i $2 -loop 1 -t $7 -i $6 -filter_complex \
   "[0:v]${5}setpts=PTS-STARTPTS,$FIT,$GRADE,tpad=stop_mode=clone:stop_duration=0.6,trim=0:$7,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
   -map "[o]" -an $ENC -frames:v $(python3 -c "print(round($7*30))") $1
}
seg $O/tmp/s1.mp4 $S/p9655673.mp4 0.0 4.4 "" $L/b1.png 4.2
seg $O/tmp/s2.mp4 $S/p5077474.mp4 0.5 4.4 "" $L/b2.png 4.2
seg $O/tmp/s3.mp4 $S/p32421244.mp4 2.0 4.7 "" $L/b3.png 4.5
# beat 4: Espresso ground, wide hand-off footage (Pexels 7710497) as a band from y 860, fading up into the ground
ffmpeg -v error -y -ss 1.0 -t 5.7 -i $S/p7710497.mp4 -f lavfi -i "color=c=0x2F2218:s=1080x1920:r=30" -loop 1 -t 5.5 -i $L/b4.png -filter_complex \
 "[0:v]setpts=PTS-STARTPTS,crop=2200:2160:300:0,scale=1080:1060,$GRADE,tpad=stop_mode=clone:stop_duration=0.6,trim=0:5.5,setpts=PTS-STARTPTS,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip(Y/180,0,1)'[v];[1:v][v]overlay=0:860:shortest=1[a];[a][2:v]overlay=0:0,format=yuv420p[o]" \
 -map "[o]" -an $ENC -frames:v 165 $O/tmp/s4.mp4
seg $O/tmp/s5.mp4 $S/p6771488.mp4 3.6 5.4 "crop=608:1080:700:0," $L/b5.png 5.2
ffmpeg -v error -y -i $EC -an $ENC $O/tmp/ec.mp4
printf "file '%s'\n" $O/tmp/s1.mp4 $O/tmp/s2.mp4 $O/tmp/s3.mp4 $O/tmp/s4.mp4 $O/tmp/s5.mp4 $O/tmp/ec.mp4 > $O/tmp/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/tmp/list.txt -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 96k -shortest -movflags +faststart $O/reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/reel.mp4
