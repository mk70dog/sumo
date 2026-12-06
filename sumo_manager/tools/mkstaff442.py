# v442 マネージャー 10 人・1 枚だけだった人 14 人(data/src/staff442/rNN_K.jpg)→ data/staff442.json
import json, io, base64
from PIL import Image
def pic(n,k):
    im=Image.open('data/src/staff442/r%02d_%d.jpg'%(n,k)).convert('RGB');W,H=im.size
    im=im.crop((int(W*.03),int(H*.02),int(W*.97),int(H*.98)));W,H=im.size
    im=im.resize((240,round(240*H/W)),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=78,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
D={'mgM':[pic(1,0),pic(1,1),pic(1,2),pic(1,3),pic(2,0),pic(2,1),pic(3,0)],'mgF':[pic(2,2),pic(2,3),pic(3,1)],
   'shigi':[pic(3,2),pic(3,3)],'ginko':[pic(4,0),pic(4,1)],'it':[pic(4,2),pic(4,3)],'tsuhan':[pic(5,0),pic(5,1)],
   'mental':[pic(5,2),pic(5,3)],'bed':[pic(6,0),pic(6,1)],'sleep':[pic(6,2)],'o2':[pic(6,3)]}
s=json.dumps(D,ensure_ascii=False);open('data/staff442.json','w').write(s);print('KB',len(s)//1024)
