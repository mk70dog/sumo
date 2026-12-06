# ジェミニの 1 段 4 枚のカードを切り分ける。usage: python3 tools/cut438.py data/src/staff438/rNN.jpg → rNN_0〜3.jpg
import sys
from PIL import Image
import numpy as np
src=sys.argv[1];im=Image.open(src).convert('RGB');a=np.asarray(im).astype(int);light=(a.min(axis=2)>232)
def runs(v,th,mn):
    r=[];s=None
    for i,x in enumerate(v):
        if x<th and s is None:s=i
        if x>=th and s is not None:r.append((s,i));s=None
    if s is not None:r.append((s,len(v)))
    return [x for x in r if x[1]-x[0]>mn]
C=runs(light.mean(axis=0),0.85,200)
if len(C)!=4:
    w=im.width/4;C=[(round(i*w)+10,round((i+1)*w)-10) for i in range(4)]
for k,(x0,x1) in enumerate(C):
    R=runs(light[:,x0:x1].mean(axis=1),0.85,300);y0,y1=(R[0] if R else (0,im.height))
    im.crop((x0,y0,x1,y1)).save(src[:-4]+'_%d.jpg'%k,quality=90)
print(src,len(C),C)
