# v512 おまかせ二人相撲:親方を詳細を見て選ぶ・親方の得意は選ばない(二人相撲・一人相撲の独立と実在の部屋でも)。patches/oy515_omk.js・oy515_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=511;","const APPV=512;")
rep("const SAVE='sumoManager511',SAVE510","const SAVE='sumoManager512',SAVE511='sumoManager511',SAVE510")
rep("[SAVE510,SAVE509","[SAVE511,SAVE510,SAVE509")
rep("<title>sumo's world v511</title>","<title>sumo's world v512</title>")
# おまかせ二人相撲の窓(v509 のコードを直す)
rep("""function tSel(){return '<span class="mute" style="margin-left:8px">親方の得意:</span><select id="omk_t" onchange="UI.omk&&(UI.omk.T=this.value)">'+['押','四','技'].map(t=>'<option'+(((UI.omk||{}).T||'四')===t?' selected':'')+'>'+t+'</option>').join('')+'</select>';}""",open('patches/oy515_omk.js',encoding='utf-8').read())
rep("const L=pick3(Object.values(G.R).filter(r=>r.h===0));const o=pickOya(P,[]);\n out=o?Object.assign(o,{P:P,","const L=pick3(Object.values(G.R).filter(r=>r.h===0));const o=pickOya(P,[]);\n out=o?Object.assign(o,{oyas:oyaList(P,[]),P:P,")
rep(" const o=pickOya(P,used);if(o&&!o.syn){const tt=G.toshi&&G.toshi.find(t=>t.n===o.en);if(!tt||tt.shi||tt.left||tt.heya!==P)return null;}\n return o?Object.assign(o,{P:P,",
    " const ok=n=>{const tt=G.toshi&&G.toshi.find(t=>t.n===n);return !!(tt&&!tt.shi&&!tt.left&&tt.heya===P);};const oyas=oyaList(P,used,ok);const o=oyas[0]||null;\n return o?Object.assign({},o,{oyas:oyas,P:P,")
rep("'<h3><span class=\"no\">2</span> 連れて行く弟子(幕下以下から '","'<h3><span class=\"no\">3</span> 連れて行く弟子(幕下以下から '")
rep("const AUTO='<h3><span class=\"no\">4</span> 親方におまかせ</h3>","const AUTO='<h3><span class=\"no\">5</span> 親方におまかせ</h3>")
rep("const GOAL1='<h3><span class=\"no\">3</span> 最初の目標</h3>","const GOAL1='<h3><span class=\"no\">4</span> 最初の目標</h3>")
rep("function hostWin(){const o=UI.omk||{};const x=o.P?(o.plan||(o.plan=planHost(o.P))):null;\n openM(",
    "function hostWin(){const o=UI.omk||{};const x0=o.P?(o.plan||(o.plan=planHost(o.P))):null;const x=withOya(x0,o.Y);\n if(x0&&o.det){openM(oyaDetHTML(x0,o.det,'h'));return;}\n openM(")
rep("(o.P?planHTML(x):'<div class=\"mute\">ふたりとも","(o.P?oyaHTML(x0,o.Y,'h')+planHTML(x):'<div class=\"mute\">ふたりとも")
rep("window.omkSel=function(P){UI.omk=Object.assign(UI.omk||{},{P:P,plan:null});","window.omkSel=function(P){UI.omk=Object.assign(UI.omk||{},{P:P,plan:null,Y:'',det:''});")
rep("const x=o.plan;if(!x)return;","const x=withOya(o.plan,o.Y);if(!x)return;",2)
rep("newGameDok(x.en,x.ws.map(w=>w.n),o.T||'四');","newGameDok(x.en,x.ws.map(w=>w.n),oyTR(x));")
rep("oyT:(document.getElementById('omk_t')||{}).value||o.T||'四',","oyT:oyTR(x),")
rep("window.omkGSel=function(P){UI.omkG=Object.assign(UI.omkG||{},{P:P,plan:P?planGuest(P):null});","window.omkGSel=function(P){UI.omkG=Object.assign(UI.omkG||{},{P:P,plan:P?planGuest(P):null,Y:'',det:''});")
rep("const ex=[(G.dok||{}).from].concat(G.heya.filter((h,i)=>isPH(i)).map(h=>h.n));\n",
    "const ex=[(G.dok||{}).from].concat(G.heya.filter((h,i)=>isPH(i)).map(h=>h.n));\n   if(o.plan&&o.det)return mpBar()+'<div class=\"pn\">'+oyaDetHTML(o.plan,o.det,'g')+'</div>';\n")
rep("(o.P?planHTML(o.plan):'<div class=\"mute\">親が選んだ部屋","(o.P?oyaHTML(o.plan,o.Y,'g')+planHTML(withOya(o.plan,o.Y)):'<div class=\"mute\">親が選んだ部屋")
rep("</body>",open('patches/oy515_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
