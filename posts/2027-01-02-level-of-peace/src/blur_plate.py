"""Blur the truck licence plate in v02 frames (keyframed centres, linear interpolation)."""
import sys, glob, os
from PIL import Image, ImageFilter, ImageDraw
K=[(0.0,40,824),(0.4,80,824),(0.8,86,830),(1.2,80,824),(1.6,100,796),(2.0,110,794),(2.4,160,776),(2.8,170,750),(3.2,150,704),(3.6,80,620),(3.8,90,588),(4.0,115,560),(4.1,134,557),(4.17,154,563),(4.23,215,567),(4.35,240,567)]
W,H=150,80
src,dst=sys.argv[1],sys.argv[2]
for f in sorted(glob.glob(src+'/*.png')):
    i=int(os.path.basename(f)[:-4])-1; t=i/30
    im=Image.open(f).convert('RGB')
    if t<=K[-1][0]:
        for a,b in zip(K,K[1:]):
            if a[0]<=t<=b[0]:
                u=(t-a[0])/(b[0]-a[0]); cx=a[1]+u*(b[1]-a[1]); cy=a[2]+u*(b[2]-a[2]); break
        box=(int(max(0,cx-W/2)),int(cy-H/2),int(cx+W/2),int(cy+H/2))
        reg=im.crop(box).filter(ImageFilter.GaussianBlur(9))
        m=Image.new('L',reg.size,0); ImageDraw.Draw(m).rounded_rectangle((4,4,reg.size[0]-4,reg.size[1]-4),12,fill=255)
        m=m.filter(ImageFilter.GaussianBlur(4)); im.paste(reg,box[:2],m)
    im.save(dst+'/'+os.path.basename(f))
