"""Round 2: plain 1.5x slowdown by frame repetition (no interpolation), gentle push-in crop that follows the horse,
mild depth-of-field softening of the background, crop bottom above the bag. Input: plate-blurred frames (frb/)."""
import sys, os, math
from PIL import Image, ImageFilter, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
SLOW, LAST, HOLD = 1.5, 144, 0.5            # last source frame used (1-based), hold seconds
K = [(0.0,425,780,240,320),(1.0,430,880,230,350),(2.0,400,880,210,330),(3.0,440,830,200,320),(3.5,420,710,210,340),
     (3.87,330,730,220,390),(4.27,410,760,300,520),(4.53,507,800,400,620),(4.8,500,780,420,650)]
def interp(t):
    if t <= K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if a[0] <= t <= b[0]:
            u=(t-a[0])/(b[0]-a[0]); return tuple(a[i]+u*(b[i]-a[i]) for i in range(1,5))
    return K[-1][1:]
n_out = int(round((LAST/30*SLOW + HOLD)*30))
cache = {}
for i in range(n_out):
    to = i/30
    si = min(LAST, int(to/SLOW*30)+1)
    ts = (si-1)/30
    cx, cy, rx, ry = interp(ts)
    im = Image.open(f'{src}/{si:04d}.png').convert('RGB')
    # mild background softening (depth-of-field look), wide feather
    bl = im.filter(ImageFilter.GaussianBlur(5))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).ellipse((cx-rx*1.25, cy-ry*1.2, cx+rx*1.25, cy+ry*1.35), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(90))
    im = Image.composite(im, bl, m)
    # push-in 1.18x -> 1.32x over the clip
    z = 1.34 + 0.10*(to/(n_out/30))
    w, h = 1080/z, 1920/z
    f = 0.32 + 0.18*min(1, max(0, (ts-3.6)/1.0)); ccx = 425 + 15*min(ts,3.0)/3.0 + 40*max(0,ts-3.0)/1.8; x0 = min(max(ccx - w*f, 0), 1080-w)  # smooth crop path, independent of the jittery horse track
    y0 = min(max(cy - h*0.45, 0), 1640-h)    # keep bottom edge above y 1640 (bag enters ~1700)
    im = im.crop((int(x0), int(y0), int(x0+w), int(y0+h))).resize((1080,1920), Image.LANCZOS)
    im.save(f'{dst}/{i+1:04d}.png')
print(n_out)
