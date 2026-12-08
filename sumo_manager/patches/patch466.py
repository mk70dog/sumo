# v463 出来事の挿し絵 14 枚(SCENE)を錦絵に入れかえ(依頼書 docs/gemini_scene462.txt。元の絵 data/src/scene463/*_orig.jpg、入れたのは 720×483 q82)
import sys,re,base64
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=462;", "const APPV=463;")
rep("const SAVE='sumoManager462',SAVE461", "const SAVE='sumoManager463',SAVE462='sumoManager462',SAVE461")
rep('[SAVE461,SAVE460,SAVE459', '[SAVE462,SAVE461,SAVE460,SAVE459')
rep("<title>It's a Sumo World v462", "<title>It's a Sumo World v463")
i=s.find('const SCENE={');j=s.find('}',i)
seg=s[i:j]
for k in ['kensa','mage','seki','yusho','danpatsu','kaiken','kega','scout','nyumon','asageiko','dentatsu','zabuton','uchiage','goshugi']:
    b='data:image/jpeg;base64,'+base64.b64encode(open(f'data/src/scene463/{k}.jpg','rb').read()).decode()
    seg,n=re.subn(r'("'+k+r'":\s*")data:image/[a-z]+;base64,[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,seg)
    if n!=1: raise SystemExit(k)
s=s[:i]+seg+s[j:]
open(dst,'w',encoding='utf-8').write(s)
