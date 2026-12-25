Level of peace Reel (card insp-aylen-horse-sunrise-peace), round 2
- Source: Clip library v02 (horse walks to camera, 5 s, already graded), board asset 52faa3c50b48ccf43ebde310fe758b9b. Source frames 1 to 144 (0 to 4.8 s) only; stops before the shoe/bag enters bottom right.
- blur_plate.py: light blur over the truck licence plate (keyframed, source 0 to ~4.35 s).
- reframe.py: plain 1.5x slowdown by frame repetition (no interpolation, no synthesized pixels), 0.5 s hold on the last real frame; slow push-in 1.34x to 1.44x on a smooth crop path that keeps the horse in frame and pushes the truck, house and bin mostly out; mild depth-of-field background softening; crop bottom kept above y 1640 (source) so the bag never shows.
- Grade on top (ffmpeg): eq=contrast=0.92:saturation=0.95:gamma=1.03, colorbalance=rs=.05:gs=.015:bs=-.05:rm=.03:bm=-.04:rh=.02:bh=-.03, curves=all='0/0.05 0.5/0.52 1/0.92' (warmer, softer).
- overlay.py: kit kraft label carrying the traced Still Counts. signature (espresso) + small bone star on its corner, x 71 to 450, y 1150 to 1381 (59 px above the 1440 limit); fades in 1.2 to 2.0 s.
- Audio: silent track; licensed catalog sound attached at scheduling.
- cover.png: last frame of reel.mp4.
