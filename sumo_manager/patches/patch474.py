# v471 帯(7 枚)と挿し絵(14 枚)の鮮やかさを部屋タブの絵にそろえる(案 A。tools/vivid471.py で作った data/src/vivid471/*.jpg に入れかえ)。
# 元の絵は data/src/ban462/*.jpg・data/src/scene463/*.jpg に残してある。
import sys,base64,glob,os
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=470;", "const APPV=471;")
rep("const SAVE='sumoManager470',SAVE469", "const SAVE='sumoManager471',SAVE470='sumoManager470',SAVE469")
rep('[SAVE469,SAVE468,SAVE467', '[SAVE470,SAVE469,SAVE468,SAVE467')
rep("<title>It's a Sumo World v470", "<title>It's a Sumo World v471")
n=0
for d in ['ban462','scene463']:
  for f in sorted(glob.glob(f'data/src/{d}/*.jpg')):
    if f.endswith('_orig.jpg'):continue
    a=base64.b64encode(open(f,'rb').read()).decode()
    b=base64.b64encode(open(f'data/src/vivid471/{d}_{os.path.basename(f)}','rb').read()).decode()
    c=s.count(a)
    if c<1: raise SystemExit('not found '+f)
    s=s.replace(a,b);n+=c
print('replaced',n)
open(dst,'w',encoding='utf-8').write(s)
