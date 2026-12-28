#!/bin/bash
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out
GRADE="eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5"
# Oxblood ground; real map-and-finger frame (Pexels 6036727) across the top 1000 px fading into the ground; hook centred in the 3:4 grid crop
ffmpeg -v error -y -ss 1.5 -i $S/p6036727.mp4 -frames:v 1 -vf "crop=1215:2160:1450:0,scale=1080:-2,crop=1080:1000:0:180,$GRADE" $O/tmp/cphoto.png
ffmpeg -v error -y -f lavfi -i "color=c=0x6B3A3A:s=1080x1920" -i $O/tmp/cphoto.png -i $L/c1.png -filter_complex \
 "[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip((1000-Y)/200,0,1)'[p];[0:v][p]overlay=0:0[a];[a][2:v]overlay=0:990" -frames:v 1 $O/cover.png
