#!/bin/bash
# Pony-not-iPad clean text Reel (Jan 8). Hook / iPad line / pony line / payoff + Jan clean end card.
# Footage: clip library v02 (walks to camera), v03 (feed bag), v04 (feed bag, then the stare), board assets
#   52faa3c50b48ccf43ebde310fe758b9b, 58f5319ff5253e40d2036b055e2d1698, f21b17c14b1e6d0f136d059c02bfebed,
#   licence plate pixelated by plates.py (src/<clip>_px.mp4); Pexels 4068399 (blank iPad on a stand, adult hands only).
# Clips live in src/ locally and are not committed (her raw footage stays off the repo; stock re-downloadable by id).
# Audio: silent track; a licensed Instagram catalog song is attached at scheduling.
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
EC=/home/claude/perfectionish-content/endcards/2027-01/2027-01-endcard-reel.mp4
STOCK="eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5:allf=t"
CLIP="noise=alls=3:allf=t"   # clip library is already graded in the brand look
FIT="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
ENC="-c:v libx264 -preset veryfast -crf 24 -pix_fmt yuv420p -r 30"
seg() { # out src start srcdur grade overlay dur
  ffmpeg -v error -y -ss $3 -t $4 -i $2 -loop 1 -t $7 -i $6 -filter_complex \
   "[0:v]fps=30,setpts=PTS-STARTPTS,$FIT,$5,tpad=stop_mode=clone:stop_duration=0.6,trim=0:$7,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
   -map "[o]" -an $ENC -frames:v $(python3 -c "print(round($7*30))") $1
}
seg $O/tmp/s1.mp4  $S/v02_px.mp4    0.0  4.0 "$CLIP"  $L/b1.png 4.0   # hook, 7 words
seg $O/tmp/s2.mp4  $S/p4068399.mp4 10.3  3.2 "$STOCK" $L/b2.png 3.2   # iPad line, 5 words
seg $O/tmp/s3a.mp4 $S/v03_px.mp4    0.0  3.4 "$CLIP"  $L/b3.png 3.4   # pony line, 12 words (5.5 s over two shots)
seg $O/tmp/s3b.mp4 $S/v04_px.mp4    1.4  2.1 "$CLIP"  $L/b3.png 2.1
seg $O/tmp/s4.mp4  $S/v04_px.mp4    3.9  4.4 "$CLIP"  $L/b4.png 4.4   # payoff, 8 words
ffmpeg -v error -y -i $EC -an $ENC $O/tmp/ec.mp4
printf "file '%s'\n" $O/tmp/s1.mp4 $O/tmp/s2.mp4 $O/tmp/s3a.mp4 $O/tmp/s3b.mp4 $O/tmp/s4.mp4 $O/tmp/ec.mp4 > $O/tmp/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/tmp/list.txt -c copy $O/tmp/v.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/tmp/v.mp4)
ffmpeg -v error -y -i $O/tmp/v.mp4 -f lavfi -i anullsrc=r=44100:cl=stereo -t $D -map 0:v -map 1:a \
 -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart $O/reel.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/reel.mp4
