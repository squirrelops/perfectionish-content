import cv2, json, sys, numpy as np
src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); frames=[]
while True:
    ok,f = cap.read()
    if not ok: break
    frames.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
N=len(frames); print(N)
# template: wider patch around plate incl bumper (more texture)
x0,y0,w,h = 240,596,80,50   # contains plate (270-296,615-630)
px,py = 270-x0, 615-y0      # plate offset in patch
start=90
tpl0 = frames[start][y0:y0+h, x0:x0+w].copy()
pos={start:(x0,y0,1.0)}
def run(rng):
    tpl=tpl0.copy(); (x,y,_) = pos[start]
    for i in rng:
        g=frames[i]; R=45
        sx0,sy0=max(0,x-R),max(0,y-R); sx1,sy1=min(g.shape[1],x+w+R),min(g.shape[0],y+h+R)
        win=g[sy0:sy1,sx0:sx1]
        r=cv2.matchTemplate(win,tpl,cv2.TM_CCOEFF_NORMED); r0=cv2.matchTemplate(win,tpl0,cv2.TM_CCOEFF_NORMED)
        r=np.maximum(r,r0)
        _,mv,_,ml=cv2.minMaxLoc(r)
        nx,ny=sx0+ml[0],sy0+ml[1]
        if mv>0.5:
            x,y=nx,ny
            if mv>0.75: tpl=g[y:y+h,x:x+w].copy()
        pos[i]=(x,y,float(mv))
run(range(start+1,N)); run(range(start-1,-1,-1))
json.dump({i:[pos[i][0]+px,pos[i][1]+py,pos[i][2]] for i in range(N)}, open(out,'w'))
