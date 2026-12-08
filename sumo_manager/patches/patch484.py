# v481 海外スカウトを 1 週間の旅にして、次の週に報告(日記・会った子の札・つながり)。patches/fs484_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=480;","const APPV=481;")
rep("const SAVE='sumoManager480',SAVE479","const SAVE='sumoManager481',SAVE480='sumoManager480',SAVE479")
rep("[SAVE479,SAVE478","[SAVE480,SAVE479,SAVE478")
rep("<title>sumo's world v480</title>","<title>sumo's world v481</title>")

# 影響する場所の洗い出し(tools/impact.py 'G.tmp.away')で見つけた、日数の外出(v473〜)を見ていなかった 2 か所も直す
rep("function band(){const a=G.tmp&&G.tmp.away||0,c=G.tmp&&G.tmp.coAway||0;const L=[];",
    "function band(){const a=G.tmp&&G.tmp.away||0,c=G.tmp&&G.tmp.coAway||0;const L=[];try{const od=typeof oyD==='function'?oyD():0;if(!(a>0)&&od>0){const ls=(G.tmp.oyL||[]).map(x=>x[0]).join('・');L.push('親方が外出 '+od+' 日('+ls+')→ 全員の稽古の伸び −'+(Math.round(4*Math.min(3,od/6)*10)/10)+'%'+(od>=3?'、自分で見る注目選手は 1 人':''));}const CL=(G.tmp.coL||[]);if(!(c>0)&&CL.length){const ns=[...new Set(CL.map(x=>{const s=(G.staff||[]).find(t=>String(t.sid)===String(x[0]));return s?s.n:'部屋付き親方';}))];L.push('部屋付き親方 '+ns.join('・')+'が外出('+CL.map(x=>x[1]).join('・')+')→ 稽古の伸び −'+(Math.round(2*Math.min(3,typeof coAw==='function'?coAw():0)*10)/10)+'%');}}catch(e){}")
rep("if(id==='oy'&&G.tmp&&G.tmp.away>0)return ['out','不在'];}",
    "if(id==='oy'&&G.tmp&&G.tmp.away>0)return ['out','不在'];try{const dd=id==='oy'?(typeof oyD==='function'?oyD():0):(a&&typeof coD==='function'?coD(a):0);if(dd>0){const LL=id==='oy'?(G.tmp.oyL||[]).map(x=>x[0]):(G.tmp.coL||[]).filter(x=>String(x[0])===String(a)).map(x=>x[1]);return [dd>=5?'out':'vis',LL.some(x=>/海外/.test(x))?'海外視察':'外出 '+dd+' 日'];}}catch(e){}}")
js=open('patches/fs484_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
