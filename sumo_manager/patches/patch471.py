# v468 親方の名前もポッタワンに(ダルマさん「親方のフォントも変更する」)
# ・四股名の字(v460 skWrap)に、親方の名前を足す:
#   「○○親方」の○○(部屋の年寄名)、「元・○○」の○○(親方・部屋付き親方の現役の四股名)。
#   「伊勢ヶ濱部屋」「伊勢ヶ濱一門」のように 親方 が続かないときは包まない。
# ・名札掛けの師匠・部屋付き親方の札もポッタワン。マネージャー(ふつうの人の名前)の札は今の字のまま。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=467;", "const APPV=468;")
rep("const SAVE='sumoManager467',SAVE466", "const SAVE='sumoManager468',SAVE467='sumoManager467',SAVE466")
rep('[SAVE466,SAVE465,SAVE464', '[SAVE467,SAVE466,SAVE465,SAVE464')
rep("<title>It's a Sumo World v467", "<title>It's a Sumo World v468")
rep("""function rx(){if(typeof G==='undefined'||!G||!G.R)return null;const N=[...new Set(Object.values(G.R).map(r=>r&&r.n).filter(n=>typeof n==='string'&&n.length))];const k=N.join('|');if(RX&&k===KEY)return RX;KEY=k;""",
"""function oyNames(){/* v468 親方の名前:年寄名(後ろに 親方)と、元・の四股名 */
 const H=new Set(),F=new Set();const fo=t=>{const m=String(t||'').match(/元・([^)()\\s・]+)/);if(m)F.add(m[1]);};
 try{Object.values(G.heya||{}).forEach(h=>{if(h&&typeof h.n==='string'&&h.n)H.add(h.n);if(h)fo(h.o);});}catch(e){}
 try{(G.staff||[]).forEach(x=>fo(x&&x.n));}catch(e){}
 try{const o=me()&&me().o;if(o)H.add(String(o).replace(/[((].*$/,''));fo(o);}catch(e){}
 return {H:[...H].filter(Boolean),F:[...F].filter(Boolean)};}
function rx(){if(typeof G==='undefined'||!G||!G.R)return null;const N=[...new Set(Object.values(G.R).map(r=>r&&r.n).filter(n=>typeof n==='string'&&n.length))];const O=oyNames();const k=N.join('|')+'#'+O.H.join('|')+'#'+O.F.join('|');if(RX&&k===KEY)return RX;KEY=k;""")
rep(""" RX=parts.length?new RegExp(parts.join('|'),'gu'):null;return RX;}""",
""" if(O.F.length)parts.push('(?<=元・)(?:'+O.F.sort((a,b)=>b.length-a.length).map(ex).join('|')+')');
 if(O.H.length)parts.push('(?:'+O.H.sort((a,b)=>b.length-a.length).map(ex).join('|')+')(?=親方)');
 RX=parts.length?new RegExp(parts.join('|'),'gu'):null;return RX;}""")
rep("</body>","""<style>/* v468 名札掛け:師匠・部屋付き親方の札もポッタワン */
.nf[title="師匠"] b,.nf[title="部屋付き"] b{font-family:PottaBZ,NotoBZ,var(--kaku),sans-serif;font-weight:400;font-synthesis:none}
</style>
</body>""")
open(dst,'w',encoding='utf-8').write(s)
