# v480 名札掛け:v473 の「日数」で出かけた親方・部屋付き親方の名札を裏返す(ダルマさん「視察に行った部屋付き親方の札が裏になっていない」)。
# 原因:名札掛け(v381 の plates)は前の「週ごと」の留守(G.tmp.away・awW)しか見ていなかった。v473 からの日数(oyD・coD)も見る。海外スカウトなら「海外視察」。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=479;","const APPV=480;")
rep("const SAVE='sumoManager479',SAVE478","const SAVE='sumoManager480',SAVE479='sumoManager479',SAVE478")
rep("[SAVE478,SAVE477","[SAVE479,SAVE478,SAVE477")
rep("<title>sumo's world v479</title>","<title>sumo's world v480</title>")
rep("r:'師匠',out:oyAway||oyK,why:oyK?'研修':oyAway?((tw.oy||[]).length?'新弟子に会いに':'外出'):(G.awayN?'来週 不在':'')",
    "r:'師匠',out:oyAway||oyK||(typeof oyD==='function'&&oyD()>0),why:oyK?'研修':oyAway?((tw.oy||[]).length?'新弟子に会いに':'外出'):(typeof oyD==='function'&&oyD()>0)?(((G.tmp&&G.tmp.oyL)||[]).some(x=>/海外/.test(x[0]))?'海外視察':'新弟子に会いに'):(G.awayN?'来週 不在':'')")
rep("r:'部屋付き',out:a>0||k,why:k?'研修':a?'新弟子に会いに':''",
    "r:'部屋付き',out:a>0||k||(typeof coD==='function'&&coD(s.sid)>0),why:k?'研修':(typeof coD==='function'&&coD(s.sid)>0&&((G.tmp&&G.tmp.coL)||[]).some(x=>String(x[0])===String(s.sid)&&/海外/.test(x[1])))?'海外視察':(a||(typeof coD==='function'&&coD(s.sid)>0))?'新弟子に会いに':''")
open(dst,'w',encoding='utf-8').write(s)
