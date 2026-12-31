"""Track and pixelate the pickup's licence plate in clip library v02, v03, v04 (frames this Reel uses).
CSRT tracker seeded on a hand-picked frame, run forwards and backwards; writes src/<clip>_px.mp4 and a check sheet.
Usage: python3 plates.py            (all clips)"""
import cv2, json, subprocess, numpy as np, pathlib, sys
W = pathlib.Path(__file__).resolve().parent
# clip: list of (seed frame, seed box x,y,w,h around the plate + bumper, frame range to track [a,b])
SEEDS = {
    "v02": [(30, (60, 810, 60, 34), (0, 125))],
    "v03": [(45, (74, 386, 62, 38), (0, 101))],
    "v04": [(40, (296, 550, 40, 28), (36, 116)), (180, (150, 602, 38, 22), (117, 231))],
}
PAD = {"v02": (14, 10), "v03": (14, 10), "v04": (12, 9)}

def load(c):
    cap = cv2.VideoCapture(str(W / f"src/{c}.mp4")); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    return fr

def track(fr, seed, box, rng):
    out = {seed: box}
    for step in (1, -1):
        t = cv2.TrackerCSRT_create(); t.init(fr[seed], box); i = seed + step
        while rng[0] <= i <= rng[1] and 0 <= i < len(fr):
            ok, b = t.update(fr[i])
            if not ok: b = out[i - step]
            out[i] = tuple(int(v) for v in b); i += step
    return out

for c in (sys.argv[1:] or SEEDS):
    fr = load(c); boxes = {}
    for seed, box, rng in SEEDS[c]:
        boxes.update(track(fr, seed, box, rng))
    px, py = PAD[c]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30",
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                          str(W / f"src/{c}_px.mp4")], stdin=subprocess.PIPE)
    chk = []
    for i, f in enumerate(fr):
        g = f.copy()
        if i in boxes:
            x, y, w, h = boxes[i]
            x0, y0, x1, y1 = max(0, x - px), max(0, y - py), min(1080, x + w + px), min(1920, y + h + py)
            if x1 > x0 and y1 > y0:
                roi = g[y0:y1, x0:x1]
                s = cv2.resize(roi, (max(1, (x1 - x0) // 9), max(1, (y1 - y0) // 9)), interpolation=cv2.INTER_AREA)
                g[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(s, (x1 - x0, y1 - y0), interpolation=cv2.INTER_NEAREST), (0, 0), 3)
            if i % 6 == 0:
                cx, cy = x + w // 2, y + h // 2
                cy0, cx0 = min(max(0, cy - 120), 1920 - 240), min(max(0, cx - 160), 1080 - 320)
                tile = g[cy0:cy0 + 240, cx0:cx0 + 320].copy()
                cv2.putText(tile, str(i), (5, 25), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 255, 255), 2)
                chk.append(tile)
        p.stdin.write(g.tobytes())
    p.stdin.close(); p.wait()
    rows = [np.hstack(chk[k:k + 8] + [np.zeros_like(chk[0])] * (8 - len(chk[k:k + 8]))) for k in range(0, len(chk), 8)]
    cv2.imwrite(str(W / f"look/{c}_plate_check.jpg"), np.vstack(rows))
    json.dump(boxes, open(W / f"look/{c}_plate_boxes.json", "w"))
    print(c, len(boxes), "frames")
