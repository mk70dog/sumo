# 化粧まわしの依頼の見本の束 data/src/age368/ref_kNN.jpg を作る(4 人の「中(若手)」の絵 pNNN_2.jpg を横に並べ、上に 1〜4 の番号)。
# usage: python3 tools/mkref369.py [回の番号 ...](なしなら作れる回を全部)
import sys, os
from PIL import Image, ImageDraw
D='data/src/age368'
ks=[int(x) for x in sys.argv[1:]] or range(1,26)
for k in ks:
    fs=['%s/p%03d_2.jpg'%(D,4*k-3+i) for i in range(4)]
    if not all(os.path.exists(f) for f in fs): continue
    ims=[Image.open(f).convert('RGB') for f in fs];h=max(i.height for i in ims)
    ims=[i.resize((round(i.width*h/i.height),h)) for i in ims];W=sum(i.width for i in ims)+50
    out=Image.new('RGB',(W,h+40),'white');d=ImageDraw.Draw(out);x=10
    for n,i in enumerate(ims):
        out.paste(i,(x,40));d.text((x+i.width//2-4,10),str(n+1),fill='black');x+=i.width+10
    out.save('%s/ref_k%02d.jpg'%(D,k),quality=90);print('ref_k%02d'%k)
