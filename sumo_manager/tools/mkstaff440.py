# v440 タニマチ・後援会長・記者・商店街の人 20 人(data/src/staff440/rNN_K.jpg)→ data/staff440.json
import json, io, base64
from PIL import Image
def pic(n,k):
    im=Image.open('data/src/staff440/r%02d_%d.jpg'%(n,k)).convert('RGB');W,H=im.size
    im=im.crop((int(W*.03),int(H*.02),int(W*.97),int(H*.98)));W,H=im.size
    im=im.resize((240,round(240*H/W)),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=78,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
D={'tm':{'運送':[pic(1,0),pic(1,1)],'不動産':[pic(1,2),pic(1,3)],'食品':[pic(2,0),pic(2,1)],'呉服':[pic(2,2),pic(2,3)],'焼肉':[pic(3,0),pic(3,1)],
        '女将':[pic(3,2)],'病院':[pic(3,3)],'通販':[pic(4,0)]},
   'kai':{'市議':[pic(4,1)],'銀行':[pic(4,2)],'建設':[pic(4,3)]},
   'ki':[pic(5,0),pic(5,1)],'sh':[pic(5,2),pic(5,3)]}
s=json.dumps(D,ensure_ascii=False);open('data/staff440.json','w').write(s);print('KB',len(s)//1024)
