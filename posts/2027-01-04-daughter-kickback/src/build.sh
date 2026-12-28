#!/bin/bash
# Daughter kickback text Reel: 4 beats + Jan clean end card. Pexels footage, hands/feet/objects only.
set -e
W=/tmp/claude-0/-home-claude-perfectionish-content/f0d08882-430d-5922-a3fa-bc4ea103ceb7/scratchpad/dk
S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
EC=/home/claude/perfectionish-content/endcards/2027-01/2027-01-endcard-reel.mp4
GRADE="fps=30,eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5:allf=t"
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
ENC="-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30"
seg() { # out src start srcdur speed prefilter overlay dur
  ffmpeg -v error -y -ss $3 -t $4 -i $2 -loop 1 -t $8 -i $7 -filter_complex \
   "[0:v]$6setpts=$5*(PTS-STARTPTS),$FIT,$GRADE,tpad=stop_mode=clone:stop_duration=1,trim=0:$8,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
   -map "[o]" -an $ENC -frames:v $(python3 -c "print(round($8*30))") $1
}
# B1 hook 4.0 s: parent and child holding hands, walking (Pexels 8576686, 1920x1080)
seg $O/tmp/s1.mp4 $S/p8576686.mp4 0 4.2 1 "crop=608:1080:740:0," $L/b1.png 4.0
# B2 5.5 s: foot tapping in a sneaker (Pexels 7329806, 3840x2160), slowed slightly
seg $O/tmp/s2.mp4 $S/p7329806.mp4 2.0 5.0 1.1 "crop=1215:2160:980:0,eq=saturation=0.75," $L/b2.png 5.5
# B3 4.6 s: lip gloss still (Pexels photo 3373740), slow push-in, darkened
ffmpeg -v error -y -loop 1 -t 4.6 -i $S/ph3373740.jpg -loop 1 -t 4.6 -i $L/b3.png -filter_complex \
 "[0:v]crop=900:1600:560:0,scale=2160:3840,zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=brightness=-0.06:saturation=0.7,$GRADE[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
 -map "[o]" -an $ENC -frames:v 138 $O/tmp/s3.mp4
# B4 send line 4.5 s: mom and little daughter in matching outfits, back view (Pexels photo 7879678), slow push-in
ffmpeg -v error -y -loop 1 -t 4.5 -i $S/ph7879678.jpg -loop 1 -t 4.5 -i $L/b4.png -filter_complex \
 "[0:v]crop=2025:3600:190:0,scale=2160:3840,zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,$GRADE[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
 -map "[o]" -an $ENC -frames:v 135 $O/tmp/s4.mp4
list=$O/tmp/list.txt; : > $list
for p in s1 s2 s3 s4; do echo "file '$O/tmp/$p.mp4'" >> $list; done
ffmpeg -v error -y -i $EC -an $ENC $O/tmp/ec.mp4; echo "file '$O/tmp/ec.mp4'" >> $list
ffmpeg -v error -y -f concat -safe 0 -i $list -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 96k -shortest -movflags +faststart $O/reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/reel.mp4
