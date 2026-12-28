#!/bin/bash
# Cover: Cognac ground (assigned), real hand-hold still (Pexels 8576686) across the top fading into the ground, hook in the centre 3:4 crop.
set -e
W=/tmp/claude-0/-home-claude-perfectionish-content/f0d08882-430d-5922-a3fa-bc4ea103ceb7/scratchpad/dk
GRADE="eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5"
ffmpeg -v error -y -ss 1.0 -i $W/src/p8576686.mp4 -frames:v 1 -vf "crop=1080:1080:420:0,$GRADE" $W/out/tmp/cphoto.png
ffmpeg -v error -y -f lavfi -i "color=c=0x8B5A3C:s=1080x1920" -i $W/out/tmp/cphoto.png -i $W/layers/c.png -filter_complex \
 "[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip((1040-Y)/200,0,1)'[p];[0:v][p]overlay=0:-180[a];[a][2:v]overlay=0:0" -frames:v 1 $W/out/cover.png
