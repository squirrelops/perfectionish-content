#!/bin/bash
# Olive cover (ReelCoverText style): real horse-stare frame from clip library v04 (plate pixelated) across the top 900 px
# fading into the Olive ground; hook in Bone, centred in the 3:4 grid crop (y 240-1680).
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
ffmpeg -v error -y -ss 5.5 -i $S/v04_px.mp4 -frames:v 1 -vf "crop=1080:900:0:0" $O/tmp/cphoto.png
ffmpeg -v error -y -f lavfi -i "color=c=0x5C6247:s=1080x1920" -i $O/tmp/cphoto.png -i $L/c1.png -filter_complex \
 "[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip((900-Y)/240,0,1)'[p];[0:v][p]overlay=0:0[a];[a][2:v]overlay=0:880" -frames:v 1 $O/cover.png
