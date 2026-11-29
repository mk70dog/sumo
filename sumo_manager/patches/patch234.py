# v230 -> v231:新着が開くとどれか分からない(ダルマさん)。
#   新弟子の候補・記録のメディア記事に「新」の印と「前回見てから新しい○件」の帯を付ける仕組みは前からあったが、
#   v206 でタブを部屋の上の窓(#pv)で開くようにしてから、窓を描く前に印付けが終わってしまい、印が出ていなかった。
#   窓を描いたあとにも印付けをする。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=230;\nconst SAVE='sumoManager230',SAVE229", "const APPV=231;\nconst SAVE='sumoManager231',SAVE230='sumoManager230',SAVE229")
rep('[SAVE229,SAVE228', '[SAVE230,SAVE229,SAVE228')
rep('<title>Grand Sumo Manager v230', '<title>Grand Sumo Manager v231')
rep("const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='scout')mkS();if(UI.view==='kiroku')mkK();}catch(e){console.error(e)}return x;};",
    "window.nwMark=function(){if(UI.view==='scout')mkS();if(UI.view==='kiroku')mkK();};const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(!document.getElementById('pv'))nwMark();}catch(e){console.error(e)}return x;};")
rep("const nb=document.querySelector('#pv .pvb');if(nb&&keep)nb.scrollTop=keep;};",
    "const nb=document.querySelector('#pv .pvb');if(nb&&keep)nb.scrollTop=keep;try{window.nwMark&&nwMark();}catch(e){console.error(e);}};")
# 新弟子の候補は札(.cards.sc .card)に変わっていて、古い一覧(.nl .nr)を探す印付けが空振りしていた。札にも付ける(名前で照らし合わせる)。
NW = r"""<script>/* v231:新弟子の札に「新」の印と帯 */
(function(){const m0=window.nwMark;window.nwMark=function(){try{m0&&m0();}catch(e){}try{if(UI.view!=='scout')return;const root=document.querySelector('#pv .pvb')||document;if(root.querySelector('.nwbar'))return;
 const wrap=root.querySelector('.cards.sc');if(!wrap)return;const S=UI.nwP||new Set();if(!S.size)return;const nm=new Set(G.pros.filter(p=>S.has(p.cid)).map(p=>p.n));let n=0;
 wrap.querySelectorAll(':scope>.card').forEach(c=>{const e=c.querySelector('.nm');if(!e||!nm.has(e.textContent.trim()))return;n++;e.insertAdjacentHTML('beforeend','<span class="nwt">新</span>');c.classList.add('nwc');});
 if(n){wrap.insertAdjacentHTML('beforebegin','<div class="nwbar">前回見てから <b>新しい候補 '+n+' 人</b>(「新」の印と金のふちの札)</div>');}}catch(e){console.error(e);}};})();
/* 窓のいちばん上に「新着 ○件 ▶ 見る」 */
(function(){const m1=window.nwMark;window.nwMark=function(){try{m1&&m1();}catch(e){}try{const pv=document.getElementById('pv');if(!pv)return;const bar=pv.querySelector('.pvb .nwbar');const hd=pv.querySelector('.pvh');if(!bar||!hd||hd.querySelector('.pvnw'))return;
 const t=(bar.querySelector('b')||bar).textContent.replace(/^新しい/,'');hd.querySelector('.pvs').insertAdjacentHTML('afterend','<button class="pvnw" onclick="nwGo()">新着 '+t+' ▶ 見る</button>');}catch(e){console.error(e);}};
 window.nwGo=function(){const pv=document.getElementById('pv');if(!pv)return;const el=pv.querySelector('.pvb .nwbar');const sb=pv.querySelector('.pvb');if(el&&sb){sb.scrollTop=Math.max(0,el.getBoundingClientRect().top-sb.getBoundingClientRect().top+sb.scrollTop-8);el.classList.remove('nwfl');void el.offsetWidth;el.classList.add('nwfl');}};})();
</script><style>.pvnw{margin-left:auto;margin-right:8px;background:#b5361f;color:#fff;border:0;border-radius:14px;padding:5px 12px;font-weight:700;font-size:13px;cursor:pointer;animation:pvp 1.6s ease-in-out infinite}@keyframes pvp{50%{box-shadow:0 0 0 5px rgba(181,54,31,.25)}}.nwfl{animation:nwf 1.2s ease}@keyframes nwf{0%,60%{background:rgba(201,162,74,.55)}}.cards.sc .card.nwc{outline:3px solid #c9a24a;outline-offset:-1px;box-shadow:0 0 0 4px rgba(201,162,74,.25)}</style>"""
rep('</body>\n</html>', NW + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
