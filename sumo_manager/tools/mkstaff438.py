# v439 スタッフの絵 80 人(data/src/staff438/rNN_K.jpg)→ data/staff438.json(幅 240 の JPEG の data URI)
import json, io, base64
from PIL import Image
def pic(n,k):
    im=Image.open('data/src/staff438/r%02d_%d.jpg'%(n,k)).convert('RGB');W,H=im.size
    im=im.crop((int(W*.03),int(H*.02),int(W*.97),int(H*.98)));W,H=im.size
    im=im.resize((240,round(240*H/W)),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=78,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
R=lambda n,ks=(0,1,2,3):[pic(n,k) for k in ks]
D={'oy':sum([R(n) for n in range(1,7)],[]),
 'ok':sum([R(n) for n in (7,8,9)],[]),'okAge':[45,52,67,38,58,48,63,41,55,70,46,50],
 'mgM':R(10,(1,2))+R(11,(0,1,3)),'mgF':R(10,(0,3))+R(11,(2,)),
 'gyo':R(12),'yobi':R(13),'toko':R(14),'sewa':R(15)+R(16,(0,1)),'wkg':R(16,(2,3))+R(17,(0,1)),
 'con':{'gym':{'std':pic(17,2),'core':pic(17,3),'top':pic(18,0)},'clinic':{'town':pic(18,1),'std':pic(18,2),'sp':pic(18,3)},
        'diet':{'sp':pic(19,0)},'doc':{'std':pic(19,1),'sp':pic(19,2)},'mental':{'std':pic(19,3)},
        'bed':{'std':pic(20,0)},'sleep':{'std':pic(20,1)},'o2':{'std':pic(20,2)}},
 'nurse':pic(20,3)}
s=json.dumps(D,ensure_ascii=False);open('data/staff438.json','w').write(s)
n=sum(len(v) if isinstance(v,list) and isinstance(v[0],str) else 0 for v in D.values())+sum(len(v) for v in D['con'].values())+1
print('pics',n,'KB',len(s)//1024)
