# 明るい紙の背景の力士の絵を、ほかの関取の絵(紺の背景・古紙の枠)に合わせる(v259・千代翔馬。ダルマさん「千代翔馬の画像は他の関取とテイストが違う?」「なんとかして」)
# usage: python3 tools/restyle_bg.py 直す絵 見本の関取の絵 出力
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
kx0,kx1,ky0,ky1=16,567,20,1007
s=(ky1-ky0)/(cy1-cy0);cw=round((cx1-cx0)*s);ch=ky1-ky0
Cc=np.asarray(C0.crop((cx0,cy0,cx1,cy1)).resize((cw,ch),Image.LANCZOS)).astype(float)
hz=round((707-cy0)*s)  # 地平線(Cc の座標)
lum=Cc@[.299,.587,.114]
h,w=lum.shape
# --- 人の形の取り出し
dark=(lum<110)
dd=nd.binary_dilation(dark,iterations=3)
cand=~dd
lab,n=nd.label(cand)
edge=set(np.unique(np.concatenate([lab[0,:],lab[-1,:],lab[:,0],lab[:,-1]])))-{0}
rg=Cc[...,0]-Cc[...,1]
bgc=np.zeros(n+1,bool)
for i in edge:bgc[i]=True
# 囲まれた部分も、色が壁(赤みが少ない)で地平線より上なら壁
ids=np.arange(1,n+1);m_rg=nd.mean(rg,lab,ids);m_y=nd.mean(np.indices(lum.shape)[0],lab,ids);sz=nd.sum(cand,lab,ids)
for i,(r,y,z) in enumerate(zip(m_rg,m_y,sz),1):
  if z>150 and r<24 and y<hz and np.mean(lum[lab==i])>190:bgc[i]=True
bg=bgc[lab]
bg=nd.binary_dilation(bg,iterations=5)&~(lum<140)
fig=~bg
fl,fn=nd.label(fig);szz=nd.sum(fig,fl,range(1,fn+1));fig=np.isin(fl,1+np.where(szz>3000)[0])
yy,xx=np.indices(fig.shape)
bl=(Cc[...,2]>Cc[...,0]+6)
band=(yy<32)|(yy>h-30)|(xx<14)|(xx>w-14)
fig=fig&~(band&bl)
fl,fn=nd.label(fig);szz=nd.sum(fig,fl,range(1,fn+1));fig=np.isin(fl,1+np.where(szz>3000)[0])
# 下のふちの青い枠を砂の色でうめる
sm=np.median(Cc[h-70:h-40].reshape(-1,3),axis=0)
bb=(yy>h-34)&(bl|(lum<120))&~fig
noise=(np.random.RandomState(1).rand(*lum.shape)-.5)*14
fl,fn=nd.label(fig);my=nd.mean(yy,fl,range(1,fn+1));fig=fig&~np.isin(fl,1+np.where(my>h-60)[0])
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
  if y<hz: reg[y,:]=rows[ky0+y]
# 砂:C の砂の行を左右に引き伸ばす
sand=Cc[hz:,:,:]
reg[hz:,ox-kx0:ox-kx0+cw]=sand
reg[hz:,:ox-kx0]=sand[:,:1]*np.ones((1,ox-kx0,1)) if ox>kx0 else 0
rpad=(kx1-kx0)-(ox-kx0+cw)
if rpad>0:reg[hz:,ox-kx0+cw:]=sand[:,-1:]*np.ones((1,rpad,1))
# 壁のかすれ:C の紙のむらを少し
bw=(~fig).astype(float)
cl=nd.gaussian_filter(lum*bw,8)/np.maximum(nd.gaussian_filter(bw,8),1e-3)
tex=np.clip((lum-cl),-30,30)*0.5*bw
wall=reg[:hz,ox-kx0:ox-kx0+cw]+tex[:hz,:,None]
reg[:hz,ox-kx0:ox-kx0+cw]=wall
# 人を重ねる(ふちを少しぼかす)
a=nd.gaussian_filter(fig.astype(float),0.7)[...,None]
sub=reg[:,ox-kx0:ox-kx0+cw]
g=Cc.mean(axis=2,keepdims=True);Cs=np.clip(g+(Cc-g)*1.18,0,255)*0.97
reg[:,ox-kx0:ox-kx0+cw]=sub*(1-a)+Cs*a
out[ky0:ky1,kx0:kx1]=reg
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(sys.argv[3])
print('ok',cw,ch,hz)
