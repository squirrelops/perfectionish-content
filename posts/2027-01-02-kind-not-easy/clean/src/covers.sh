#!/bin/bash
# Clean covers: no labels, tape or stars. 1080x1920 PNG.
set -e
W=/tmp/claude-0/-home-claude-perfectionish-content/83b8abd1-8678-5595-9105-ec9cba82f280/scratchpad/reels3
S=$W/src; L=$W/layers; O=$W/out
GRADE="eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5"
# C1: Espresso ground, real sparkler photo across the top 1040 px fading into the ground, hook on the espresso
ffmpeg -v error -y -ss 12.4 -i $S/p14938328.mp4 -frames:v 1 -vf "scale=-2:1200,crop=1080:1040:(iw-1080)/2+120:80,$GRADE" $O/tmp/c1photo.png
ffmpeg -v error -y -f lavfi -i "color=c=0x2F2218:s=1080x1920" -i $O/tmp/c1photo.png -i $L/c1.png -filter_complex \
 "[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip((1040-Y)/180,0,1)'[p];[0:v][p]overlay=0:0[a];[a][2:v]overlay=0:0" -frames:v 1 $O/r1-cover.png
# C2: full-bleed photo ground (iced coffee mid-swirl), hook on a soft scrim
ffmpeg -v error -y -ss 6.0 -i $S/p13737095.mp4 -i $L/c2.png -frames:v 1 -filter_complex \
 "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,$GRADE[v];[v][1:v]overlay=0:0" $O/r2-cover.png
# C3: horse stare frame from clip library v04 (plate blurred), hook on a soft scrim
ffmpeg -v error -y -ss 5.6 -i $S/v04_px.mp4 -i $L/c3.png -frames:v 1 -filter_complex "[0:v][1:v]overlay=0:0" $O/r3-cover.png
