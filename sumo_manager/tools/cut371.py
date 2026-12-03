# 1 人 2 枚の絵(縦 2 段×横 3 列、列=人)を切る。カードの下に字があっても、カードだけを切り出す
# 使い方: python3 tools/cut371.py 元の絵 最初の番号 [使う列 0 1 2] [notext]
# notext: カードの足もと(下 60px)に書かれた字を消す(OpenCV の inpaint)
import sys;from PIL import Image;import numpy as np
src=sys.argv[1];first=int(sys.argv[2]);nt='notext' in sys.argv;take=[int(x) for x in sys.argv[3:] if x!='notext'] or [0,1,2]
im=Image.open(src).convert('RGB');a=np.array(im.convert('L'));H,W=a.shape
def segs(v,th,mn):
    out=[];s=None
    for i,x in enumerate(list(v)+[0]):
        if x>th and s is None:s=i
        if x<=th and s is not None:
            if i-s>mn:out.append((s,i))
            s=None
    return out
cols=segs((a<225).mean(0),0.5,100);print(cols)
for j,(x0,x1) in enumerate(cols):
    rows=segs((a[:,x0:x1]<242).mean(1),0.6,200);print(j,rows)
    if j not in take: continue
    for k,(y0,y1) in enumerate(rows[:2]):
        c=im.crop((x0,y0,x1,y1))
        if nt:
            import cv2
            b=cv2.cvtColor(np.array(c),cv2.COLOR_RGB2BGR);g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY);h,w=g.shape;m=np.zeros_like(g)
            m[h-60:h-5,5:w-5]=(g[h-60:h-5,5:w-5]<110).astype(np.uint8)*255
            b=cv2.inpaint(b,cv2.dilate(m,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA);c=Image.fromarray(cv2.cvtColor(b,cv2.COLOR_BGR2RGB))
        c.save('data/src/age368/p%03d_%d.jpg'%(first+j,k+1),quality=92)
