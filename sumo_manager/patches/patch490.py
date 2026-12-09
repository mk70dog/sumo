# v487 ゲームを始めるときの選ぶ欄を、はじめは何も選ばれていない形に(ダルマさん 12-09「ゲーム開始時の選択項目は全て未選択にする」)。patches/uns490_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=486;","const APPV=487;")
rep("const SAVE='sumoManager486',SAVE485","const SAVE='sumoManager487',SAVE486='sumoManager486',SAVE485")
rep("[SAVE485,SAVE484,SAVE483","[SAVE486,SAVE485,SAVE484,SAVE483")
rep("<title>sumo's world v486</title>","<title>sumo's world v487</title>")
# --- 二人相撲の親(v421):✓ は自分で選んだものだけ(UI.mp2P) ---
rep("window.mp2Go=function(st){UI.mp2s=st;render();};","window.mp2Go=function(st){if(st==='k'&&!UI.mp2s)UI.mp2P={};UI.mp2s=st;render();};")
rep("window.mp2Pick=function(key,v){const o=sbDef();o[key]=v;","window.mp2Pick=function(key,v){const o=sbDef();o[key]=v;(UI.mp2P=UI.mp2P||{})[key]=1;")
rep("window.mp2Step=function(key,d){const o=sbDef();","window.mp2Step=function(key,d){const o=sbDef();(UI.mp2P=UI.mp2P||{})[key]=1;")
rep("window.mp2Next=function(){const o=sbDef();","window.mp2Next=function(){const o=sbDef();(UI.mp2P=UI.mp2P||{})[UI.mp2s]=1;")
rep("function body(){const o=sbDef();const st=UI.mp2s;","function body(){const o=sbDef();const st=UI.mp2s;const P=UI.mp2P||{};")
rep("<span>親になる ・ '+n+'/'+L.length+' '+NM[st]","<span>親になる ・ '+(P.k?n+'/'+L.length:n)+' '+NM[st]")
rep("opt(o.k===k,","opt(P.k&&o.k===k,")
rep("opt(o.y===y,","opt(P.y&&o.y===y,")
rep("opt(o.g===k,","opt(P.g&&o.g===k,")
rep("opt((o.lim||0)===x[0],","opt(P.lim&&(o.lim||0)===x[0],")
rep("opt(o.c===x[0],","opt(P.c&&o.c===x[0],")
rep("opt(!o.mk,","opt(P.mk&&!o.mk,")
rep("opt(!!o.mk,","opt(P.mk&&!!o.mk,")
rep("opt(o.go!=='real',","opt(P.go&&o.go!=='real',")
rep("opt(o.go==='real',","opt(P.go&&o.go==='real',")
rep("const TM0=topMode;topMode=function(m){UI.mp2s=null;","const TM0=topMode;topMode=function(m){UI.mp2s=null;UI.mp2P={};")
rep("   はじめから選ばれているもの:勝負の形=目標レース、","   はじめから選ばれているもの(v487 からは ✓ を付けない。選んだものだけ ✓。中の値の始めは同じ):勝負の形=目標レース、")
js=open('patches/uns490_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
