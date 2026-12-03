# ジェミニの絵を切り分ける。usage: python3 tools/cut368.py 元の絵 最初の番号 名前の後ろ(1/2/3 か k か y) [列の数=4] [段の数=1] [使う枚の番号(0から),...]
# 年齢 3 枚(2 段 × 3 列)は suffix を "age" にすると p番号_1〜3 を段ごとに作る
import sys
from PIL import Image
import numpy as np
src,first,suf=sys.argv[1],int(sys.argv[2]),sys.argv[3]
nc=int(sys.argv[4]) if len(sys.argv)>4 else 4; nr=int(sys.argv[5]) if len(sys.argv)>5 else 1
take=[int(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else None
im=Image.open(src).convert('RGB');a=np.asarray(im).astype(int);light=(a.min(axis=2)>225)
def runs(v,th,mn):
    r=[];s=None
    for i,x in enumerate(v):
        if x<th and s is None:s=i
        if x>=th and s is not None:r.append((s,i));s=None
    if s is not None:r.append((s,len(v)))
    return [x for x in r if x[1]-x[0]>mn]
C=runs(light.mean(axis=0),0.7,60);R=runs(light.mean(axis=1),0.5,200);print(C,R)
assert len(C)==nc and len(R)==nr,(len(C),len(R))
k=0
for ri,(y0,y1) in enumerate(R):
    for ci,(x0,x1) in enumerate(C):
        if suf=='age': name='p%03d_%d'%(first+ri,ci+1)
        else: name='p%03d_%s'%(first+k,suf)
        if take is None or k in take: im.crop((x0,y0,x1,y1)).save('data/src/age368/%s.jpg'%name,quality=90)
        k+=1
