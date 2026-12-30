#!/bin/bash
# Photo cover: calm window desk (Pexels 34317467, frame at 0.6 s with the cup), hook centred in the 3:4 grid crop (y 240-1680).
set -e
W=$(cd "$(dirname "$0")" && pwd); S=$W/src; L=$W/layers; O=$W/out; mkdir -p $O/tmp
GRADE="eq=saturation=0.8:contrast=1.06,colorbalance=rs=.04:gs=.01:bs=-.07:rh=.03:bh=-.05,curves=all='0/0.055 0.5/0.5 1/0.94',vignette=PI/5,noise=alls=5"
ffmpeg -v error -y -ss 0.6 -i $S/p34317467.mp4 -i $L/c1.png -filter_complex \
 "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,$GRADE[p];[p][1:v]overlay=0:600" -frames:v 1 $O/cover.png
