# v497 見本:注目の選手の札に「おすすめ作戦」(ダルマさん 12-09「赤枠内ボタン おすすめ作戦ボタン追加 一度選択するとオフするまでその力士はおすすめ作戦」)
# A=「明日の作戦を決める」の横にボタン / B=札の右上にスイッチ。1 枚目オフ・2 枚目と 3 枚目オン。
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O='samples/img/'
CSS=""".osbb.rec{border-color:#c9a24a;border-style:dashed;background:transparent;color:#e0b44a}
.osbb.rec.on{border-style:solid;background:linear-gradient(180deg,#f0cf6a,#c99a2e);color:#1b1206;font-weight:700}
.osrn{margin-top:6px;font-size:12.5px;color:#e8d9b0}.osrn b{color:#f6d77a}.osrn small{color:#a99d84;margin-left:4px}
.osbh{position:relative}.ossw{position:absolute;right:0;top:0;display:flex;align-items:center;gap:6px;font-size:12px;color:#c9b98f;cursor:pointer}
.ossw i{width:38px;height:20px;border-radius:10px;background:#3a3226;border:1px solid #6b5a3c;position:relative;display:inline-block}
.ossw i:after{content:'';position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#8a7d66;transition:.2s}
.ossw.on{color:#f6d77a}.ossw.on i{background:#7a5a12;border-color:#e0b44a}.ossw.on i:after{left:20px;background:#f6d77a}"""
SET="""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const step=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}};
 while(G.phase!=='basho')step();const L=Object.values(G.R).filter(r=>r.h===ME()&&!r.ret).sort((a,b)=>(a.rk||0)-(b.rk||0));G.oshi=L.slice(0,3).map(r=>r.id);step();while(G.ev.length)resolveEv(G.ev[0].id,0);
 for(let k=0;k<5;k++){try{closeM()}catch(e){}}go('basho');window.scrollTo(0,0);return G.oshi;}"""
INJ="""(mode)=>{const C=[...document.querySelectorAll('.osbc')];
 C.forEach((c,i)=>{const on=i>0;const w=c.querySelector('.osbbw')||(()=>{const d=document.createElement('div');d.className='osbbw';c.appendChild(d);return d;})();
  const tom=!!c.querySelector('.osb.tom');
  const nt=on?'<div class="osrn">'+(tom?'明日の作戦:<b>'+(i===1?'かち上げで止める':'まわしを取りに行く')+'</b><small>おすすめ・勝ち目 およそ '+(i===1?58:47)+'%</small>':'<b>おすすめ作戦</b>で取ります<small>取組が決まったら、その日のおすすめに</small>')+'</div>':'';
  if(mode==='A'){w.insertAdjacentHTML('beforeend','<button class="osbb rec'+(on?' on':'')+'">'+(on?'★ おすすめ作戦 ON':'☆ おすすめ作戦')+'</button>');if(nt)w.insertAdjacentHTML('afterend',nt);}
  else{c.querySelector('.osbh').insertAdjacentHTML('beforeend','<span class="ossw'+(on?' on':'')+'">おすすめ作戦<i></i></span>');if(nt)c.querySelector('.osbs').insertAdjacentHTML('afterend',nt);}});}"""
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    for mode in 'AB':
      pg=b.new_page(viewport={'width':w,'height':h});pg.goto('file://'+f);pg.wait_for_timeout(1500)
      print(pg.evaluate(SET));pg.wait_for_timeout(600);shut(pg)
      pg.add_style_tag(content=CSS);pg.evaluate(INJ,mode);pg.wait_for_timeout(200)
      pg.locator('.osband').screenshot(path=O+'osrec_%s_%s.png'%(mode,nm))
      pg.close()
  b.close()
