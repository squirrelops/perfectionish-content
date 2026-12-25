"""Round 3: plain duplicated-frame slowdown (2.15x, no blending/interpolation) of source frames 31-118 (1.0 to 3.9 s,
starting after the horse's head clears the pickup; last frame held 0.75 s;
before the camera swings to the trailer). Tight push-in (1.62x -> 1.75x) whose left edge rides just inside the
horse's left edge, so the pickup (always directly left of the horse) stays out of frame and the plate never enters.
No plate blur. Gentle background softening with a generous mask that keeps the whole horse sharp. Input: raw frames (fr/)."""
import sys, os, math
from PIL import Image, ImageFilter, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
SLOW, FIRST, LAST, HOLD = 2.15, 31, 118, 0.75
# hand-measured source keyframes: t, horse left edge x, ear-top y, horse right edge x, hoof y
TR = [(0.0,262),(0.5,300),(1.0,318),(1.5,262),(2.0,288),(2.5,362),(3.0,350),(3.33,312),(3.67,250),(3.9,200)]  # pickup right edge x
K = [(0.0,250,550,612,1160),(0.5,300,625,610,1170),(1.0,320,612,600,1150),(1.5,288,600,560,1130),(2.0,275,637,512,1120),
     (2.5,350,625,560,1110),(3.0,325,620,550,1100),(3.33,320,512,540,1100),(3.67,258,450,500,1100),(3.9,212,450,475,1100)]
def lin(t, i):
    if t <= K[0][0]: return K[0][i]
    for a,b in zip(K,K[1:]):
        if a[0] <= t <= b[0]:
            u=(t-a[0])/(b[0]-a[0]); return a[i]+u*(b[i]-a[i])
    return K[-1][i]
def tr(t):
    for a,b in zip(TR,TR[1:]):
        if a[0]<=t<=b[0]: u=(t-a[0])/(b[0]-a[0]); return a[1]+u*(b[1]-a[1])
    return TR[-1][1]
def extra(t):  # extra shift measured from rendered frames where the pickup still peeked in
    if t < 2.1: return 12
    if t < 2.4: return 12 + 23*(t-2.1)/0.3
    if t < 3.7: return 35
    if t < 3.85: return 35 - 30*(t-3.7)/0.15
    return 5
def edge(t): return max(lin(t,1)-2, tr(t)+2) + extra(t)
def smooth(t, i, sig=0.2):
    f = edge if i == 'edge' else (lambda tt: lin(tt, i))
    ws=[(math.exp(-0.5*((d/30)/sig)**2), f(min(max(t+d/30,0),3.9))) for d in range(-18,19)]
    return sum(w*v for w,v in ws)/sum(w for w,_ in ws)
n_out = int(round(((LAST-FIRST+1)/30*SLOW + HOLD)*30))
log=[]
for i in range(n_out):
    to = i/30
    si = min(LAST, FIRST + int(to/SLOW*30)); ts=(si-1)/30
    im = Image.open(f'{src}/{si:04d}.png').convert('RGB')
    left, top, right, hoof = (lin(ts,k) for k in (1,2,3,4))
    # gentle background softening; mask covers the whole horse with room to spare
    bl = im.filter(ImageFilter.GaussianBlur(3.5))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).ellipse((left-160, top-170, right+160, hoof+170), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(70))
    im = Image.composite(im, bl, m)
    z = 1.62 + 0.13*(to/(n_out/30)); w, h = 1080/z, 1920/z  # push-in
    x0 = min(max(smooth(ts,'edge'), 0), 1080-w)
    y0 = min(max((smooth(ts,2)+smooth(ts,4))/2 - h*0.47, 0), 1920-h)
    im = im.crop((int(x0), int(y0), int(x0+w), int(y0+h))).resize((1080,1920), Image.LANCZOS)
    im.save(f'{dst}/{i+1:04d}.png')
    log.append((i+1, si, round(x0), round(y0), round(w), round(left), round(right), round(tr(ts)), round(top)))
import json; json.dump(log, open(dst+'/../crop_log.json','w'))
print(n_out)
