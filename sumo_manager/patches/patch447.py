# v444 注目の選手の帯:自分で選んでいないとき(部屋でいちばん上の力士が自動で★)にも出す。oshiIds → oshiL(ダルマさん iPad の写真「帯が出ない」)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=443;\nconst SAVE='sumoManager443',SAVE442", "const APPV=444;\nconst SAVE='sumoManager444',SAVE443='sumoManager443',SAVE442")
rep('[SAVE442,SAVE441', '[SAVE443,SAVE442,SAVE441')
rep('<title>Grand Sumo Manager v443', '<title>Grand Sumo Manager v444')
rep("const ids=(typeof oshiIds==='function'?oshiIds():[]).filter(id=>G.R[id]&&B.rec[id]);if(!ids.length)return '';",
    "const ids=(typeof oshiL==='function'?oshiL().map(r=>r&&r.id):typeof oshiIds==='function'?oshiIds():[]).filter(id=>G.R[id]&&G.R[id].h===ME()&&!G.R[id].ret&&B.rec[id]);if(!ids.length)return '';/* v444 */")
open(dst,'w',encoding='utf-8').write(s)
