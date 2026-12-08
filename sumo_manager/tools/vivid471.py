# v471 帯と挿し絵の鮮やかさを部屋タブの絵(稽古場の錦絵)にそろえる(ダルマさん「部屋タブの画像の鮮やかさを他のタブも」→ 見本 →「A」)。
# 色の量(colorfulness、Hasler & Süsstrunk 2003)と明るさの平均を、部屋タブの絵の値(67.4・120.7)に合わせる。コントラストは 1.08 倍。
import glob,os,numpy as np
from PIL import Image,ImageEnhance
TC,TB=67.4,120.7
def cf(im):
  a=np.asarray(im.convert('RGB')).astype(float);R,G,B=a[...,0],a[...,1],a[...,2];rg=R-G;yb=.5*(R+G)-B
  return np.sqrt(rg.std()**2+yb.std()**2)+.3*np.sqrt(rg.mean()**2+yb.mean()**2), a.mean()
def fit(im):
  c=b=1.0
  for _ in range(14):
    x=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(c)).enhance(1.08)).enhance(b)
    cc,bb=cf(x);c*=(TC/cc)**.8;b*=(TB/bb)**.8
  return x,c,b
for d in ['ban462','scene463']:
  for f in sorted(glob.glob(f'data/src/{d}/*.jpg')):
    if f.endswith('_orig.jpg'):continue
    im=Image.open(f).convert('RGB');x,c,b=fit(im)
    o=f'data/src/vivid471/{d}_{os.path.basename(f)}';x.save(o,quality=82)
    print(o,round(c,2),round(b,2),[round(v,1) for v in cf(x)])
