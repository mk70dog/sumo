# v441 管理栄養士・後援会長 8 人(data/src/staff441/rNN_K.jpg)→ data/staff441.json
import json, io, base64
from PIL import Image
def pic(n,k):
    im=Image.open('data/src/staff441/r%02d_%d.jpg'%(n,k)).convert('RGB');W,H=im.size
    im=im.crop((int(W*.03),int(H*.02),int(W*.97),int(H*.98)));W,H=im.size
    im=im.resize((240,round(240*H/W)),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=78,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
D={'diet':[pic(1,0),pic(1,1)],'ryokan':[pic(1,2)],'ryokanF':[pic(1,3)],'sake':[pic(2,0),pic(2,1)],'kaito':[pic(2,2),pic(2,3)]}
s=json.dumps(D,ensure_ascii=False);open('data/staff441.json','w').write(s);print('KB',len(s)//1024)
