# v464 帯の絵を高く(最大 125px → 170px)、絵ごとの見せる位置を合わせ直し(見本 band_A。ダルマさん「顔が切れているのが多い」→「実施」)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=463;", "const APPV=464;")
rep("const SAVE='sumoManager463',SAVE462", "const SAVE='sumoManager464',SAVE463='sumoManager463',SAVE462")
rep('[SAVE462,SAVE461,SAVE460', '[SAVE463,SAVE462,SAVE461,SAVE460')
rep("<title>It's a Sumo World v463", "<title>It's a Sumo World v464")
rep(".rkban{display:block;width:100%;height:clamp(80px,11vw,125px);",".rkban{display:block;width:100%;height:clamp(110px,15vw,170px);")
rep("window.TBBAN.rikishi.u=window.RKBAN;","window.TBBAN.rikishi.u=window.RKBAN;{const Y={rikishi:20,keiko:15,basho:30,scout:10,staff:10,keiei:30,kiroku:45};for(const k in Y)if(window.TBBAN[k])window.TBBAN[k].y=Y[k];}")
open(dst,'w',encoding='utf-8').write(s)
