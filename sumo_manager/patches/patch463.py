# v460 四股名の字をアプリ全体でポッタワンに(見本 sk_部屋・sk_力士・sk_番付。ダルマさん「修正」2 点 →「実施」)
# ・ポッタワンの字を全部(7258 字・漢字約 6300)埋め込み(v459 の番付用 580 字と入れ替え)。ポッタワンにない「磻」「靍」だけ Noto Sans JP の 900 で。
# ・画面に出た文の中の四股名を見つけて <span class="sk"> で包む(MutationObserver。入力欄・番付の 1 枚・script などは除く)。
#   2 文字以上の四股名はそのまま、1 文字の四股名は前後がかな・漢字でないとき(後ろが「関」は可)だけ。
import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
FULL=open('/tmp/pf/full.b64').read().strip();N1=open('/tmp/pf/n1.b64').read().strip();N2=open('/tmp/pf/n2.b64').read().strip()
rep("const APPV=459;", "const APPV=460;")
rep("const SAVE='sumoManager459',SAVE458", "const SAVE='sumoManager460',SAVE459='sumoManager459',SAVE458")
rep('[SAVE458,SAVE457,SAVE456', '[SAVE459,SAVE458,SAVE457,SAVE456')
rep("<title>It's a Sumo World v459", "<title>It's a Sumo World v460")
a="@font-face{font-family:'PottaBZ';src:url(data:font/woff2;base64,";i=s.find(a);assert s.count(a)==1
j=s.find(") format('woff2');font-display:swap}</style>",i);assert j>0
s=s[:i]+a+FULL+s[j:]
rep(") format('woff2');font-display:swap}</style>\n<script>/* v459 ",") format('woff2');font-display:swap}@font-face{font-family:'NotoBZ';src:url(data:font/woff2;base64,"+N1+") format('woff2');unicode-range:U+78FB}@font-face{font-family:'NotoBZ';src:url(data:font/woff2;base64,"+N2+") format('woff2');unicode-range:U+974D}</style>\n<script>/* v459 ")
rep('font-family:PottaBZ,"Hiragino Mincho ProN",serif;font-weight:400}','font-family:PottaBZ,NotoBZ,"Hiragino Mincho ProN",serif;font-weight:400}')
rep('.bz3 .md b{writing-mode:vertical-rl;font-family:PottaBZ,"Hiragino','.bz3 .md b{writing-mode:vertical-rl;font-family:PottaBZ,NotoBZ,"Hiragino')
JS=r"""<script>/* v460 四股名の字をポッタワンに(画面に出た文の中の四股名を包む) */
(function(){
const LET='\\p{Script=Han}\\p{Script=Hiragana}\\p{Script=Katakana}ー々ヶヵ';
let RX=null,KEY='';
const ex=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
function rx(){if(typeof G==='undefined'||!G||!G.R)return null;const N=[...new Set(Object.values(G.R).map(r=>r&&r.n).filter(n=>typeof n==='string'&&n.length))];const k=N.join('|');if(RX&&k===KEY)return RX;KEY=k;
 const M=N.filter(n=>[...n].length>=2).sort((a,b)=>b.length-a.length).map(ex),S=N.filter(n=>[...n].length===1).map(ex);
 const parts=[];if(M.length)parts.push('(?:'+M.join('|')+')');if(S.length){const sj='(?:'+S.join('|')+')';parts.push(sj+'(?=関)|(?<!['+LET+'])'+sj+'(?!['+LET+'])');}
 RX=parts.length?new RegExp(parts.join('|'),'gu'):null;return RX;}
const SKIP='.sk,.bz3,script,style,textarea,input,select,svg,canvas,[contenteditable],title';
function wrap(root){const R=rx();if(!R||!root)return;
 const one=t=>{const p=t.parentElement;if(!p||p.closest(SKIP))return;const s=t.data;if(!s||!s.trim())return;R.lastIndex=0;let m,last=0,f=null;
  while((m=R.exec(s))){if(!m[0].length){R.lastIndex++;continue;}f=f||document.createDocumentFragment();if(m.index>last)f.appendChild(document.createTextNode(s.slice(last,m.index)));const sp=document.createElement('span');sp.className='sk';sp.textContent=m[0];f.appendChild(sp);last=m.index+m[0].length;}
  if(!f)return;if(last<s.length)f.appendChild(document.createTextNode(s.slice(last)));t.parentNode.replaceChild(f,t);};
 if(root.nodeType===3){one(root);return;}if(root.nodeType!==1||root.closest&&root.closest(SKIP))return;
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);const A=[];while(w.nextNode())A.push(w.currentNode);A.forEach(one);}
window.skWrap=wrap;
let Q=new Set(),T=0;
function flush(){T=0;const L=[...Q];Q.clear();try{L.forEach(n=>{if(n.isConnected)wrap(n);});}catch(e){}}
function start(){try{wrap(document.body);}catch(e){}
 new MutationObserver(ms=>{for(const m of ms){if(m.type==='characterData'){Q.add(m.target);}else m.addedNodes.forEach(n=>{if(!(n.nodeType===1&&n.classList&&n.classList.contains('sk')))Q.add(n);});}if(Q.size&&!T)T=requestAnimationFrame(flush);}).observe(document.body,{childList:true,subtree:true,characterData:true});}
if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
document.head.insertAdjacentHTML('beforeend','<style>.sk{font-family:PottaBZ,NotoBZ,var(--kaku),sans-serif;font-weight:400;font-synthesis:none;letter-spacing:.02em}</style>');
})();
</script>
</body>"""
rep("</body>", JS)
open(dst,'w',encoding='utf-8').write(s)
