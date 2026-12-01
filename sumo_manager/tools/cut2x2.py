# 2x2(または1x4)のカード絵を白いすき間で切り分ける。python3 tools/cut2x2.py in.jpg outprefix
import sys
from PIL import Image
import numpy as np
def runs(m):
    r=[];s=None
    for i,v in enumerate(m):
        if v and s is None:s=i
        if not v and s is not None:r.append((s,i));s=None
    if s is not None:r.append((s,len(m)))
    return r
def cut(p,pre):
    im=Image.open(p).convert('RGB');a=np.asarray(im).astype(int)
    wh=(a.min(2)>235)
    col=wh.mean(0)<.97; row=wh.mean(1)<.97
    C=[x for x in runs(col) if x[1]-x[0]>im.width*.15]
    R=[x for x in runs(row) if x[1]-x[0]>im.height*.15]
    out=[]
    for ri,(y0,y1) in enumerate(R):
        for ci,(x0,x1) in enumerate(C):
            c=im.crop((x0,y0,x1,y1)); f=f"{pre}_{ri}{ci}.jpg"; c.save(f,quality=92); out.append((f,c.size))
    return out
if __name__=='__main__':
    for f,s in cut(sys.argv[1],sys.argv[2]):print(f,s)
