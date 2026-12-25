Level of peace Reel (card insp-aylen-horse-sunrise-peace), round 3
- Source: Clip library v02 (horse walks to camera, 5 s, already graded), board asset 52faa3c50b48ccf43ebde310fe758b9b. Raw frames, no plate blur.
- reframe.py: source frames 31 to 118 (1.0 to 3.9 s), ending before the camera swings to the trailer. Plain 2.15x slowdown by frame repetition (no blending, no interpolation), last real frame held 0.75 s. Push-in 1.62x to 1.75x with the crop's left edge riding just right of the pickup (which is always directly left of the horse), so no vehicle and no licence plate is ever in frame. Gentle background softening (3.5 px) with a mask that clears the whole horse.
- Grade (ffmpeg): eq=contrast=0.92:saturation=0.95:gamma=1.03, colorbalance=rs=.05:gs=.015:bs=-.05:rm=.03:bm=-.04:rh=.02:bh=-.03, curves=all='0/0.05 0.5/0.52 1/0.92'.
- overlay.py: kit kraft label with the traced Still Counts. signature + small bone star on its corner, lower right x 557 to 936, y 1150 to 1381; fades in 1.2 to 2.0 s.
- cover.py: source frame 100 (head-on, head lowered), crop starting right of the pickup, both ears inside the 3:4 crop. Same grade.
- Audio: silent track; licensed catalog sound attached at scheduling.
