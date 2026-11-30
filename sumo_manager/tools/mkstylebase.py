# ジェミニに渡す「人のいない見本」(古紙の枠・紺の背景・砂の土俵)を作る。人の顔が写るとジェミニがその顔で描いてしまうため(2026-11-30)。
# 枠は見本の関取の絵から、中は色だけ見本からとって作り直す。
# usage: python3 tools/mkstylebase.py 見本の関取の絵(霧島など) 出力.png
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
K=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float);H,W,_=K.shape
x0,x1,y0,y1,hz=16,567,20,1007,736
rs=np.random.RandomState(3);out=K.copy()
# 上の枠にはみ出した見本の力士のまげを、となりの枠で隠す
lum0=out[:y0]@[.299,.587,.114]
for x in range(200,W-200):
  for y in range(y0+2):
    if lum0[min(y,y0-1),x]<120 or y>=y0-4:out[y,x]=K[y,x-120]
# 壁:左の帯の色(外れ値をのぞく)を上下になめらかに
prof=np.array([np.median(K[y,22:60],axis=0) for y in range(H)])
lum=prof@[.299,.587,.114];good=lum<120
for c in range(3):
  v=prof[:,c].copy();idx=np.arange(H);v[~good]=np.interp(idx[~good],idx[good],v[good]);prof[:,c]=nd.gaussian_filter1d(v,25)
h=hz-y0;w=x1-x0
wall=prof[y0:hz][:,None,:]*np.ones((1,w,1))
grain=nd.gaussian_filter(rs.randn(h,w),(0.6,1.5))*9+nd.gaussian_filter(rs.randn(h,w),(12,40))*25
wall=wall+grain[...,None]*np.array([.8,1,1])
out[y0:hz,x0:x1]=wall
# 砂
sand=np.array([188,156,112.])
hs=y1-hz
g=nd.gaussian_filter(rs.randn(hs,w),(8,30))*14+rs.randn(hs,w)*4
S=sand[None,None,:]+g[...,None]
# 黒い点々
dots=(rs.rand(hs,w)<0.004);dots=nd.binary_dilation(dots,iterations=1)&(rs.rand(hs,w)<0.7)
S[dots]=[60,50,40]
out[hz:y1,x0:x1]=S
# 俵(地平線のすぐ下に、わら色の帯)
im=Image.fromarray(np.clip(out,0,255).astype('uint8'));d=ImageDraw.Draw(im)
for (a,b) in ((x0,x0+150),(x1-150,x1)):
  d.rounded_rectangle((a,hz+6,b,hz+40),radius=16,fill=(196,160,92),outline=(40,30,20),width=3)
  for t in range(a+12,b,14):d.line((t,hz+8,t,hz+38),fill=(150,118,62),width=2)
# 地平線の影
arr=np.asarray(im).astype(float);
for k in range(5):arr[hz+k,x0:x1]*=0.7+0.06*k
Image.fromarray(np.clip(arr,0,255).astype('uint8')).save(sys.argv[2])
