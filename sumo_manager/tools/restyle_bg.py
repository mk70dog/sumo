# 明るい紙の背景の力士の絵を、ほかの関取の絵(紺の背景・古紙の枠)に合わせる(v259・千代翔馬。ダルマさん「千代翔馬の画像は他の関取とテイストが違う?」「なんとかして」)
# usage: python3 tools/restyle_bg.py 直す絵 見本の関取の絵 出力 [左 右 上 下 地平線](直す絵の枠の内側と、壁と砂の境の y。省くと千代翔馬の値)
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
K=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(float)
import sys
C0=Image.open(sys.argv[1]).convert('RGB')
H,W=1024,583
# --- C の中身を切り出して K の内側の大きさに
cx0,cx1,cy0,cy1=27,556,31,997
HZ=707
if len(sys.argv)>8:cx0,cx1,cy0,cy1,HZ=map(int,sys.argv[4:9])
SYN=len(sys.argv)>9 and sys.argv[9]=='sand'  # 元の絵に土俵がないときは砂を作る
kx0,kx1,ky0,ky1=16,567,20,1007
s=(ky1-ky0)/(cy1-cy0);cw=min(round((cx1-cx0)*s),kx1-kx0);ch=ky1-ky0
Cc=np.asarray(C0.crop((cx0,cy0,cx1,cy1)).resize((cw,ch),Image.LANCZOS)).astype(float)
hz=round((HZ-cy0)*s)  # 地平線(Cc の座標)
lum=Cc@[.299,.587,.114]
h,w=lum.shape
# --- 人の形の取り出し
import os
DT=int(os.environ.get('DT','110'));DI=int(os.environ.get('DI','3'))  # 輪郭線の濃さのしきい値と、すき間をふさぐ太さ(線が細い絵は DT を上げる)
dark=(lum<DT)
dd=nd.binary_dilation(dark,iterations=DI)
cand=~dd
lab,n=nd.label(cand)
edge=set(np.unique(np.concatenate([lab[0,:],lab[-1,:],lab[:,0],lab[:,-1]])))-{0}
rg=Cc[...,0]-Cc[...,1]
bgc=np.zeros(n+1,bool)
for i in edge:bgc[i]=True
# 囲まれた部分も、色が壁(赤みが少ない)で地平線より上なら壁
ids=np.arange(1,n+1);m_rg=nd.mean(rg,lab,ids);m_y=nd.mean(np.indices(lum.shape)[0],lab,ids);sz=nd.sum(cand,lab,ids)
wm=np.array([Cc[...,c][np.isin(lab,list(edge))&(np.indices(lum.shape)[0]<hz)].mean() for c in range(3)])
for i,(r,y,z) in enumerate(zip(m_rg,m_y,sz),1):
  if os.environ.get('NOENC')!='1' and z>1200 and r<24 and y<hz:
    mc=np.array([Cc[...,c][lab==i].mean() for c in range(3)])
    if np.abs(mc-wm).max()<16:bgc[i]=True
bg=bgc[lab]
bg=nd.binary_dilation(bg,iterations=DI+2)&~(lum<DT+30)
fig=~bg
fl,fn=nd.label(fig);szz=nd.sum(fig,fl,range(1,fn+1));fig=np.isin(fl,1+np.where(szz>3000)[0])
yy,xx=np.indices(fig.shape)
bl=(Cc[...,2]>Cc[...,0]+6)
band=(yy<32)|(yy>h-30)|(xx<14)|(xx>w-14)
fig=fig&~(band&bl)
hd=np.where((lum[:70]<60).sum(axis=0)>4)[0]
hc=int(np.median(hd)) if len(hd) else w//2
prot=(np.abs(xx-hc)<95)
fig=fig&~((yy<48)&((lum>120)|bl)&(~prot|(rg<18)))
fl,fn=nd.label(fig);szz=nd.sum(fig,fl,range(1,fn+1));fig=np.isin(fl,1+np.where(szz>3000)[0])
# 下のふちの青い枠を砂の色でうめる
sm=np.median(Cc[h-70:h-40].reshape(-1,3),axis=0)
bb=(yy>h-34)&(bl|(lum<120))&~fig
noise=(np.random.RandomState(1).rand(*lum.shape)-.5)*14
fl,fn=nd.label(fig);my=nd.mean(yy,fl,range(1,fn+1));sz2=nd.sum(fig,fl,range(1,fn+1));big=1+int(np.argmax(sz2))
rm=[i+1 for i in range(fn) if i+1!=big and (my[i]>h-60 or my[i]<90)]
fig=fig&~np.isin(fl,rm)
y0b=h-40
for y in range(y0b,h):
  src=y-40
  m=~fig[y]
  ok=m&~fig[src]
  Cc[y,ok]=Cc[src,ok]
  rest=m&fig[src]
  Cc[y,rest]=sm
# --- 壁:K の左の帯から行ごとの紺色
rows=np.array([np.median(K[y,20:70],axis=0) for y in range(H)])
# --- 新しい絵
out=K.copy()
ox=kx0+(kx1-kx0-cw)//2
# 中の領域をまず作る
reg=np.zeros((ky1-ky0,kx1-kx0,3))
# 壁(上)と砂(下)の土台
for y in range(ky1-ky0):
  if y<hz: reg[y,:]=rows[ky0+int(y*(728-ky0)/max(hz,1))]
# 砂:C の砂の行を左右に引き伸ばす
sand=Cc[hz:,:,:]
reg[hz:,ox-kx0:ox-kx0+cw]=sand
reg[hz:,:ox-kx0]=sand[:,:1]*np.ones((1,ox-kx0,1)) if ox>kx0 else 0
rpad=(kx1-kx0)-(ox-kx0+cw)
if rpad>0:reg[hz:,ox-kx0+cw:]=sand[:,-1:]*np.ones((1,rpad,1))
# 壁のかすれ:C の紙のむらを少し
bw=(~fig).astype(float)
cl=nd.gaussian_filter(lum*bw,8)/np.maximum(nd.gaussian_filter(bw,8),1e-3)
tex=np.clip((lum-cl),-12,24)*0.5*bw
tex[:30]=0;tex[:,:12]=0;tex[:,-12:]=0
wall=reg[:hz,ox-kx0:ox-kx0+cw]+tex[:hz,:,None]
reg[:hz,ox-kx0:ox-kx0+cw]=wall
if SYN:
  rs=np.random.RandomState(5);hs=reg.shape[0]-hz;ww=reg.shape[1]
  g=nd.gaussian_filter(rs.randn(hs,ww),(8,30))*14+rs.randn(hs,ww)*4
  S=np.array([188,156,112.])[None,None,:]+g[...,None]
  dots=nd.binary_dilation(rs.rand(hs,ww)<0.004,iterations=1)&(rs.rand(hs,ww)<0.7);S[dots]=[60,50,40]
  for k in range(5):S[k]*=0.7+0.06*k
  reg[hz:]=S
# 人を重ねる(ふちを少しぼかす)
a=nd.gaussian_filter(fig.astype(float),0.7)[...,None]
sub=reg[:,ox-kx0:ox-kx0+cw]
g=Cc.mean(axis=2,keepdims=True);Cs=np.clip(g+(Cc-g)*1.18,0,255)*0.97
reg[:,ox-kx0:ox-kx0+cw]=sub*(1-a)+Cs*a
out[ky0:ky1,kx0:kx1]=reg
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(sys.argv[3])
print('ok',cw,ch,hz)
