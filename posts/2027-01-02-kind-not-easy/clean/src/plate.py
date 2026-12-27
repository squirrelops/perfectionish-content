"""Pixelate the pickup's licence plate in clip library v04 for every frame (keyframes + tracker), write v04_px.mp4."""
import cv2, json, subprocess, numpy as np, pathlib
W = pathlib.Path(__file__).resolve().parent.parent
tr = json.load(open(W / "plate.json"))
cap = cv2.VideoCapture(str(W / "src/v04.mp4")); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
N = len(fr)
# plate centres: manual keyframes outside the tracker's reliable range, tracker (top-left + offset) inside
key = {0: (210, 439), 10: (252, 460), 20: (273, 467), 30: (295, 515), 40: (315, 564)}
for i in range(45, 121, 5):
    x, y, _ = tr[str(i)]; key[i] = (x + 13, y + 7)
key.update({140: (203, 630), 160: (171, 623), 180: (168, 612), 200: (168, 605), 220: (189, 615), 240: (205, 640), 270: (215, 650)})
ks = sorted(key)
def at(i):
    for a, b in zip(ks, ks[1:]):
        if a <= i <= b:
            t = (i - a) / (b - a); return tuple(int(key[a][k] + (key[b][k] - key[a][k]) * t) for k in (0, 1))
    return key[ks[-1]]
def half(i):  # bigger box where position is interpolated / less certain
    return (56, 36) if (i < 45 or 120 < i < 138 or i > 225) else (42, 26)
pos = {}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30",
                      "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", str(W / "src/v04_px.mp4")],
                     stdin=subprocess.PIPE)
for i, f in enumerate(fr):
    cx, cy = at(i); hw, hh = half(i); pos[i] = (cx, cy, hw, hh)
    x0, y0, x1, y1 = max(0, cx - hw), max(0, cy - hh), min(1080, cx + hw), min(1920, cy + hh)
    X0, Y0, X1, Y1 = max(0, x0 - 20), max(0, y0 - 20), min(1080, x1 + 20), min(1920, y1 + 20)
    roi = f[Y0:Y1, X0:X1].astype(np.float32)
    bl = cv2.GaussianBlur(roi, (0, 0), 11)
    m = np.zeros(roi.shape[:2], np.float32); m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = 1
    m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]; m = np.clip(m * 1.6, 0, 1)
    f[Y0:Y1, X0:X1] = (bl * m + roi * (1 - m)).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
json.dump(pos, open(W / "plate_boxes.json", "w"))
# check sheet: crop around box every 6 frames
cap = cv2.VideoCapture(str(W / "src/v04_px.mp4")); out = []; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % 6 == 0:
        cx, cy, hw, hh = pos[i]
        c = f[max(0, cy - 150):cy + 150, max(0, cx - 200):cx + 200]
        c = cv2.resize(c, (400, 300)); cv2.putText(c, str(i), (5, 25), 0, .8, (0, 255, 255), 2); out.append(c)
    i += 1
while len(out) % 8: out.append(np.zeros_like(out[0]))
cv2.imwrite(str(W / "look/plate_check.jpg"), np.vstack([np.hstack(out[k:k + 8]) for k in range(0, len(out), 8)]))
