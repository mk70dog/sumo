# 今ある力士の浴衣を切り分ける。usage: python3 tools/cut370.py 元の絵 回の番号 → data/src/yk370/<id>_y.jpg
import sys, json
from PIL import Image
import numpy as np
src,ks=sys.argv[1],sys.argv[2]
L=json.load(open('data/src/yk370/list.json',encoding='utf-8'))
if ks.startswith('z'):
    k=int(ks[1:]);G=L[20+(k-1)*5:20+k*5]
else:
    k=int(ks);G=L[(k-1)*10:k*10]
im=Image.open(src).convert('RGB');a=np.asarray(im).astype(int);light=(a.min(axis=2)>225)
def runs(v,th,mn):
    r=[];s=None
    for i,x in enumerate(v):
        if x<th and s is None:s=i
        if x>=th and s is not None:r.append((s,i));s=None
    if s is not None:r.append((s,len(v)))
    return [x for x in r if x[1]-x[0]>mn]
R=runs(light.mean(axis=1),0.5,200);print(R)
n=0
for (y0,y1) in R:
    C=runs(light[y0:y1].mean(axis=0),0.7,60);print(C)
    for (x0,x1) in C:
        if n<len(G): im.crop((x0,y0,x1,y1)).save('data/src/yk370/%s_y.jpg'%G[n]['id'],quality=90)
        n+=1
print('cards',n,'expected',len(G))
