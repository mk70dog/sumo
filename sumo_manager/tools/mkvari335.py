# v332:成長の 6 枚(data/src/vari/v01〜v12.jpg)を切り分け、札の形(260×465)にそろえて data/vari335.json に。python3 tools/mkvari335.py
# 細い絵は左右に紙の色を足す(見本 vari_6mai.jpg)。並び:人ごとに [ざんばら, 細身, ふつう, 太め, 関取, ベテラン]。1〜10 人目=日本、11・12 人目=モンゴル。
import json,base64,io,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import numpy as np
from cut2x2 import cut
TW,TH=260,465;T='/tmp/cut335';os.makedirs(T,exist_ok=True)
def paper(im):
    a=np.asarray(im).astype(int);h,w,_=a.shape;p=a[int(h*.08):int(h*.25),int(w*.06):int(w*.2)].reshape(-1,3).mean(0);return tuple(int(x) for x in p)
def fit(im):
    s=TH/im.height;im=im.resize((round(im.width*s),TH),Image.LANCZOS)
    if im.width>TW:x=(im.width-TW)//2;return im.crop((x,0,x+TW,TH))
    c=Image.new('RGB',(TW,TH),paper(im));c.paste(im,((TW-im.width)//2,0));return c
def b64(im,q=78):
    bio=io.BytesIO();im.save(bio,'JPEG',quality=q,optimize=True);return 'data:image/jpeg;base64,'+base64.b64encode(bio.getvalue()).decode()
out=[]
for n in range(1,13):
    cs=cut('data/src/vari/v%02d.jpg'%n,T+'/v%02d'%n)
    if len(cs)!=6:raise SystemExit('切り分けの数が 6 でない: %d %d'%(n,len(cs)))
    out.append([b64(fit(Image.open(f).convert('RGB'))) for f,_ in cs])
json.dump(out,open('data/vari335.json','w'))
print('ok',sum(len(x) for p in out for x in p))
