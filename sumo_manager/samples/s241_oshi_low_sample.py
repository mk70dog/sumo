import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SET=r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','0');newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 const o=own().filter(r=>!r.ret).sort((a,b)=>a.pos-b.pos);G.oshi=[o[0].id,o[3].id,o[6].id];
 for(let d=0;d<6;d++)UI.bouts=advanceDay();render();go('basho');document.querySelectorAll('.cvov').forEach(e=>e.remove());}"""
LOW=r"""()=>{UI.hs.v='news';hsSet('d',2);const t=document.querySelector('#hsP .hstab:nth-of-type(2)');
 t.innerHTML='<b>幕内</b><b>十両</b><b class="on">幕下</b><b>三段目</b><b>序二段</b><b>序ノ口</b>';
 document.getElementById('hsP').scrollIntoView();}"""
OSHI=r"""()=>{const root=document.querySelector('#pv .pvb');const res=[...root.querySelectorAll('.pn')].find(e=>/日目の結果/.test(e.querySelector('h2').textContent));
 const ids=oshiIds();const B=G.B;const day=B.day;
 const card=id=>{const r=G.R[id];const x=B.rec[id].res[day-1];if(!x||x.r==='や')return '<div class="osc"><div class="ost2">★ 注目</div><b class="n">'+esc(r.n)+'</b><div class="mute">'+esc(r.rkS)+'・今日は取組なし</div></div>';const o=G.R[x.o];const win=x.r==='○'||x.r==='□';const c=B.rec[id];
  const pic=typeof piOfR==='function'?piOfR(r):null;
  return '<div class="osc '+(win?'w':'l')+'"><div class="ost2">★ 注目</div><div class="osh">'+(pic?'<img src="'+pic+'">':'')+'<div><b class="n">'+esc(r.n)+'</b><div class="mute">'+esc(r.rkS)+'</div></div><span class="big '+(win?'w':'l')+'">'+(win?'勝ち':'負け')+'</span></div><div class="osk">'+(win?esc(x.k)+'で '+esc(o.n)+' に':esc(o.n)+' の'+esc(x.k)+'に')+'</div><div class="osr"><b>'+c.w+'勝'+c.l+'敗</b><span class="dots">'+c.res.map(y=>y?'<i class="'+(y.r==='○'||y.r==='□'?'o':y.r==='や'?'y':'x')+'"></i>':'<i class="n"></i>').join('')+'</span></div><button class="btn sm">▶ 土俵で見る</button></div>';};
 res.querySelector('h2').insertAdjacentHTML('afterend','<div class="osw">'+ids.map(card).join('')+'</div><div class="mute" style="font-size:12px;margin:6px 0">ほかの部屋の力士</div>');
 res.querySelectorAll('.r1').forEach(e=>{const t=e.textContent;if(ids.some(id=>t.indexOf(G.R[id].n)>=0))e.remove();else e.classList.add('cmp');});
 document.head.insertAdjacentHTML('beforeend','<style>.osw{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin:6px 0}.osc{border:2px solid #c9a24a;border-radius:10px;padding:10px;background:rgba(201,162,74,.08);position:relative}.ost2{position:absolute;top:-10px;left:10px;background:#c9a24a;color:#111;font-size:11px;font-weight:800;padding:1px 8px;border-radius:9px}.osh{display:flex;gap:8px;align-items:center}.osh img{width:48px;height:48px;border-radius:50%;object-fit:cover;object-position:top}.osh .n{font-size:20px}.osh .big{margin-left:auto;font-size:20px;font-weight:900;padding:4px 12px;border-radius:6px;color:#fff}.osh .big.w{background:#c0392b}.osh .big.l{background:#3d5a80}.osk{margin:6px 0;font-size:14px}.osr{display:flex;align-items:center;gap:8px;margin-bottom:6px}.dots{display:flex;gap:3px}.dots i{width:10px;height:10px;border-radius:50%;border:1px solid #888}.dots i.o{background:#fff;border-color:#c9a24a}.dots i.x{background:#222}.dots i.y{background:#888}.dots i.n{opacity:.3}.r1.cmp{padding:6px 8px;font-size:13px}</style>');
 root.scrollTop=0;res.scrollIntoView();}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,820)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(OSHI);pg.wait_for_timeout(300)
        pg.screenshot(path=f'/home/claude/s241/os_{name}.png')
        pg.evaluate(LOW);pg.wait_for_timeout(300);pg.screenshot(path=f'/home/claude/s241/low_{name}.png');pg.close()
    print(errs)
