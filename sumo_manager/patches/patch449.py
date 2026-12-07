# v446 ボタン 2 つが iPad で反応しない件(ダルマさん「作戦ボタン 反応しない」「悩みボタン反応しない」・不具合の報告 v445)
# ① 明日の作戦を決める:v4xx から明日の取組の札は 1 行の札(.br)+たたんだ中身(.bopen)になり、作戦の欄(.nx)はたたまれて見えなかった。たたんだ中身をひらいてから、その行へ動かす。
# ② 親方の悩みごと N 件:本場所の最中は部屋の画面に悩みごとの欄がなく、窓が空で何も起きなかった。欄が画面にないときは、悩みごと(G.ev)から窓の中身を作る。どの画面でも窓で答えられる。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=445;\nconst SAVE='sumoManager445',SAVE444", "const APPV=446;\nconst SAVE='sumoManager446',SAVE445='sumoManager445',SAVE444")
rep('[SAVE444,SAVE443', '[SAVE445,SAVE444,SAVE443')
rep('<title>Grand Sumo Manager v445', '<title>Grand Sumo Manager v446')
# ②
rep("const p=L[0];if(!p)return '';\n return '<div class=\"evmw\">",
    "let p=L[0];/* v446 */if(!p){if(!(G&&G.ev&&G.ev.length))return '';const d=document.createElement('div');d.innerHTML='<div class=\"pn\"><h2>親方の悩みごと</h2>'+G.ev.map(e=>{const E=EVT[e.k];if(!E)return '';return evHead(e,E)+'<div class=\"btns\">'+(typeof E.c==='function'?E.c(e):E.c).map((c,i)=>'<button class=\"btn sm'+(i===0?' ai':'')+'\" onclick=\"doEv(\\''+e.id+'\\','+i+')\">'+c+'</button>').join('')+'</div>';}).join('')+'</div>';p=d.firstChild;}\n return '<div class=\"evmw\">")
rep("if(UI.evM){if(G&&G.ev&&G.ev.length&&UI.view==='home')evmOpen();", "if(UI.evM){if(G&&G.ev&&G.ev.length)evmOpen();")
rep("const j0=window.evJump;window.evJump=function(){if(document.body.classList.contains('vh1')&&UI.view==='home'){UI.evM=1;evmOpen();return;}",
    "const j0=window.evJump;window.evJump=function(){const has=[...document.querySelectorAll('#app .pn')].some(p=>{const h=p.querySelector(':scope>h2');return h&&/親方の悩みごと/.test(h.textContent)&&p.offsetParent;});if((document.body.classList.contains('vh1')&&UI.view==='home')||!has){UI.evM=1;evmOpen();return;}")
# ①
rep("window.osTac=function(id){const r=G.R[id];if(!r)return;if(typeof bsGo==='function')bsGo('nx');setTimeout(()=>{const x=[...document.querySelectorAll('.nx')].find(e=>{const m=e.querySelector('.nxm .nm');return m&&m.textContent===r.n;});if(!x)return;x.classList.remove('cl');x.scrollIntoView({block:'center',behavior:'smooth'});x.classList.add('osfl');setTimeout(()=>x.classList.remove('osfl'),1800);},80);};",
    "window.osTac=function(id){const r=G.R[id];if(!r)return;if(typeof bsGo==='function')bsGo('nx');setTimeout(()=>{const x=[...document.querySelectorAll('.nx')].find(e=>{const m=e.querySelector('.nxm .nm');return m&&m.textContent===r.n;});if(!x)return;x.classList.remove('cl');"
    "const box=x.closest('.bopen');let tg=x;if(box){const row=box.previousElementSibling;if(box.style.display==='none'&&row&&row.classList.contains('br'))row.click();if(row)tg=row;}"
    "try{tg.scrollIntoView({block:'start',behavior:'smooth'});}catch(e){tg.scrollIntoView(true);}x.classList.add('osfl');if(tg!==x)tg.classList.add('osfl');setTimeout(()=>{x.classList.remove('osfl');tg.classList.remove('osfl');},2200);},80);};")
rep(".nx.osfl{box-shadow:0 0 0 3px #5d8ed0;transition:box-shadow .3s}", ".nx.osfl,.br.osfl{box-shadow:0 0 0 3px #5d8ed0;transition:box-shadow .3s}")
js="(function(){const d0=window.doEv||doEv;window.doEv=doEv=function(){const m=UI.evM;const r=d0.apply(this,arguments);try{if(m){if(G.ev&&G.ev.length){UI.evM=1;const h=document.querySelector('#mbox .evmw');if(h&&typeof render==='function'){}}else{UI.evM=0;if(document.querySelector('#mbox .evmw')&&typeof closeM==='function')closeM();}}}catch(e){}return r;};})();"
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>/* v446 悩みごとの窓:最後の 1 件に答えたら窓を閉じる */'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
