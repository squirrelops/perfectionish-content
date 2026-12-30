#!/bin/bash
# House-noise clean text Reel (Jan 9). 3 text beats (hook / payoff / send line) + Jan clean end card.
# Footage: Pexels 34317467 (calm window desk), 31804128 (hands typing, warm desk), 3254066 (hands typing, mug).
# Audio: Epidemic Sound "Crowds, Children, Kids Play With Toys" (via Higgsfield download_sound_effect), mixed under the whole Reel.
# Source clips and the mp3 live in src/ locally and are not committed (licensed stock; re-download by id).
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
seg $O/tmp/s1.mp4 $S/p34317467.mp4 4.6 4.7 "" $L/b1.png 4.5
seg $O/tmp/s2.mp4 $S/p31804128.mp4 2.0 4.7 "" $L/b2.png 4.5
seg $O/tmp/s3.mp4 $S/p3254066.mp4 3.0 5.4 "crop=1215:2160:1500:0," $L/b3.png 5.2
ffmpeg -v error -y -i $EC -an $ENC $O/tmp/ec.mp4
printf "file '%s'\n" $O/tmp/s1.mp4 $O/tmp/s2.mp4 $O/tmp/s3.mp4 $O/tmp/ec.mp4 > $O/tmp/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/tmp/list.txt -c copy $O/tmp/v.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/tmp/v.mp4)
# kids-playing bed from the noisiest stretch, loudness normalised, cut in at frame 0, fades out over the end card
ffmpeg -v error -y -i $O/tmp/v.mp4 -ss 4 -i $S/kids_toys.mp3 -filter_complex \
 "[1:a]atrim=0:$D,asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,afade=t=out:st=$(python3 -c "print($D-1.8)"):d=1.8,apad,atrim=0:$D[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k -ac 2 -movflags +faststart $O/reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/reel.mp4
