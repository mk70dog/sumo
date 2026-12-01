# v287:ジェミニの絵(親方・スタッフ・場面・力士 2 組目)を data/pic287.json にまとめる。python3 tools/mkpic287.py
import json,base64,io,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from cut2x2 import cut
T='/tmp/cut287';os.makedirs(T,exist_ok=True)
U='data/src/uk100b/';S='data/src/staff284/'
def cuts(p,pre):
    return [f for f,_ in cut(p,T+'/'+pre)]
def b64(path,w,q=80):
    im=Image.open(path).convert('RGB');h=round(im.height*w/im.width);im=im.resize((w,h),Image.LANCZOS)
    bio=io.BytesIO();im.save(bio,'JPEG',quality=q,optimize=True);return 'data:image/jpeg;base64,'+base64.b64encode(bio.getvalue()).decode()
FW=240
out={}
# --- 人物 ---
s01=cuts(S+'s01_oyakata.jpg','s01');P={k:cuts(S+'s0%d.jpg'%k,'s0%d'%k) for k in range(2,8)}
out['oy']=[b64(f,FW) for f in s01]                       # 丸眼鏡55・にこやか50・きびしい60・やせ58
out['ok']=[b64(P[2][0],FW),b64(P[2][1],FW)]              # 0=白髪62・1=黒髪42
out['mg']=[b64(P[2][2],FW),b64(P[2][3],FW),b64(P[3][0],FW)]
out['ura']=[b64(P[3][1],FW),b64(P[3][2],FW),b64(P[3][3],FW),b64(P[4][0],FW)]  # 行司・呼出・床山・世話人
out['tr']={'gym':b64(P[4][1],FW),'mental':b64(P[4][2],FW),'diet':b64(P[4][3],FW),'clinic':b64(P[5][0],FW),'doc':b64(P[7][3],FW)}
out['tm']=[b64(P[5][1],FW),b64(P[5][2],FW),b64(P[5][3],FW),b64(P[6][0],FW)]  # 建設・IT・女将・病院
out['kai']=[b64(P[6][1],FW),b64(P[6][2],FW),b64(P[6][3],FW),b64(P[7][0],FW)] # 建設・旅館・酒造・会頭
out['ki']=b64(P[7][1],FW);out['sh']=b64(P[7][2],FW)
# --- 場面 ---
SC={'kensa':'sc08_kensa','mage':'sc09_mage','seki':'sc10_sekitori','yusho':'sc11_yusho','danpatsu':'sc12_danpatsu','kaiken':'sc13_shazai',
    'kega':'scB_kega','scout':'scC_scout','nyumon':'scD_nyumon','asageiko':'scE_asageiko','dentatsu':'scF_dentatsu','zabuton':'scG_zabuton','uchiage':'scH_uchiage','goshugi':'scI_goshugi'}
out['sc']={k:b64(S+v+'.jpg',720,78) for k,v in SC.items()}
# --- 力士 ---
doc=open('docs/gemini_rikishi100b.txt').read()
def desc(n):
    i=doc.index('第%d回('%n);seg=doc[i:doc.index('==============================',doc.index('【4人',i))] if n<25 else doc[i:]
    return [l for l in seg.split('\n') if l.startswith('・') and l[1:3] in('左上','右上','左下','右下')][:4]
def wcls(t):
    if re.search('細身|やせ|手足が長く|背が高く細め|背が高いがまだ|小兵|やや細め',t):return 0
    if re.search('あんこ|太鼓腹|ぽっちゃり|丸い|とても大きな|おなか|太め',t):return 2
    return 1
zb=[];cm=[[],[],[]];sk=[]
for f in cuts(U+'r01_c_ok.jpg','r01c'):zb.append(f)
for n in range(2,8):zb+=cuts(U+'r%02d.jpg'%n,'r%02d'%n)
zb+=cuts(U+'r08_redo.jpg','r08r')
p8=cuts(U+'r08_partial.jpg','r08p');d8=desc(8);zb.append(p8[0])
for f,t in zip(p8[1:],d8[1:]):cm[wcls(t)].append(f)
zb+=cuts(U+'r09.jpg','r09')
for nm in ['r01_a_chonmage','r01_e_chonmage']:
    for f,t in zip(cuts(U+nm+'.jpg',nm),desc(1)):cm[wcls(t)].append(f)
for n in range(10,20):
    for f,t in zip(cuts(U+'r%02d.jpg'%n,'r%02d'%n),desc(n)):cm[wcls(t)].append(f)
for n in (20,21):sk+=cuts(U+'r%02d.jpg'%n,'r%02d'%n)
c22=cuts(U+'r22_c.jpg','r22');c23=cuts(U+'r23.jpg','r23');c24=cuts(U+'r24.jpg','r24');c25=cuts(U+'r25.jpg','r25')
fr={'mn':[c22[0]],'ca':[c22[2],c25[2]],'cau':[c22[3],c25[3]],'pac':[c23[3],c24[1]],'cn':[c24[2]],'eu':[c24[3]]}
frz={'mn':[c22[1],c25[1]],'eu':[c23[0]],'cau':[c23[1]],'br':[c23[2]],'pac':[c24[0]],'me':[c25[0]]}
out['zb']=[b64(f,FW) for f in zb];out['cm']=[[b64(f,FW) for f in L] for L in cm];out['sk']=[b64(f,FW) for f in sk]
out['fr']={k:[b64(f,FW) for f in v] for k,v in fr.items()};out['frz']={k:[b64(f,FW) for f in v] for k,v in frz.items()}
json.dump(out,open('data/pic287.json','w'))
print('zb',len(zb),'cm',[len(x) for x in cm],'sk',len(sk),'fr',{k:len(v) for k,v in fr.items()},'frz',{k:len(v) for k,v in frz.items()},'bytes',os.path.getsize('data/pic287.json'))
