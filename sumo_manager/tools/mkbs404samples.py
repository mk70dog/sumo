# 見本 bs404:本場所タブを見やすく(a=表の形・b=札の形)。どちらも「幕内上位の取組」を 1 番 1 行に直す
import asyncio,sys
from playwright.async_api import async_playwright
CSS="""<style>
.bsx{margin:0 0 10px}.bsx h3{margin:12px 0 6px;font-size:14px;color:#c9a24a;border-bottom:1px solid #3a2f20;padding-bottom:3px}
.bst{width:100%;border-collapse:collapse;font-size:14px}.bst td{padding:7px 6px;border-bottom:1px solid #2a2218;vertical-align:middle}.bst tr:hover{background:#1a140e}
.bst .nm{font:800 17px/1.1 serif;white-space:nowrap}.bst .rk{font-size:11px;color:#8a7a5a;display:block}
.hos{display:inline-grid;grid-template-columns:repeat(15,13px);gap:2px}.hos i{width:13px;height:13px;border-radius:50%;border:1px solid #5a4a30;font-style:normal;font-size:9px;line-height:11px;text-align:center}.hos i.w{background:#f3ead8;border-color:#f3ead8}.hos i.l{background:#111;border-color:#888}.hos i.k{background:#444;border-color:#444}.hos i.n{border-color:#c9a24a;border-width:2px}
.sc{font:800 16px serif;white-space:nowrap}.sc small{font-size:11px;color:#8a7a5a;margin-left:3px}
.vsx{white-space:nowrap}.vsx b{font:700 15px serif}.vsx small{color:#8a7a5a;font-size:11px;margin-left:4px}
.yb{display:flex;align-items:center;gap:6px;min-width:120px}.yb .bar{flex:1;height:8px;border-radius:4px;background:#2a2218;position:relative;overflow:hidden}.yb .bar i{position:absolute;left:0;top:0;bottom:0;background:#d06a4a}.yb em{font-style:normal;font-size:12px;white-space:nowrap}
.tac{display:inline-block;padding:3px 10px;border-radius:12px;border:1px solid #5a4a30;font-size:12px;color:#eadfc8;white-space:nowrap}
.kk{display:inline-block;padding:1px 7px;border-radius:8px;font-size:11px;font-weight:700;margin-left:6px}.kk.kc{background:#b3261e;color:#fff}.kk.mk{background:#333;color:#ccc}.kk.yu{background:#c9a24a;color:#1d1a16}
.bsc{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:8px}.bcd{border:1px solid #3a2f20;border-radius:10px;background:#120e0a;padding:10px 12px}.bcd .t{display:flex;align-items:baseline;gap:8px}.bcd .t .nm{font:800 20px serif}.bcd .t .rk{font-size:12px;color:#8a7a5a}.bcd .t .sc{margin-left:auto}
.bcd .m{margin:8px 0 6px;display:flex;align-items:center;gap:8px;padding:6px 8px;background:#1a140e;border-radius:8px}.bcd .m .lb{font-size:11px;color:#8a7a5a}.bcd .f{display:flex;align-items:center;gap:8px}
.jr2{display:grid;grid-template-columns:1fr 70px 1fr;align-items:center;padding:6px 4px;border-bottom:1px solid #2a2218;font-size:14px}.jr2 .e{text-align:right}.jr2 .e b,.jr2 .w b{font:700 16px serif}.jr2 small{color:#8a7a5a;font-size:11px;margin:0 4px}.jr2{grid-template-columns:1fr 150px 1fr}.jr2 .mid{display:flex;justify-content:center;gap:6px;color:#d06a4a;font-size:12px;white-space:nowrap}.jr2 .mid em{font-style:normal;color:#eadfc8;font-size:13px;letter-spacing:1px}
@media(max-width:700px){.bst,.bst tbody{display:block}.bst tr{display:grid;grid-template-columns:auto 1fr auto;gap:4px 8px;padding:8px 2px;border-bottom:1px solid #2a2218}.bst td{border:0;padding:0}.bst td:nth-child(2){grid-column:1/4;order:5}.bst td:nth-child(4){grid-column:1/3}.hos{grid-template-columns:repeat(15,14px)}.jr2{grid-template-columns:1fr 96px 1fr;font-size:12px}.jr2 .e b,.jr2 .w b{font-size:14px}.jr2 small{display:block}}
</style>"""
JS=r"""(mode)=>{const app=document.getElementById('app');const B=G.B;const d=B.day+1;
 const pn=[...app.querySelectorAll(':scope>.pn')].find(e=>/日目の取組/.test(e.textContent)&&e.querySelector('.br'));const top=[...app.querySelectorAll(':scope>.pn')].find(e=>/幕内上位/.test(e.textContent));
 const rows=[...pn.querySelectorAll('.br')].map(br=>{const an=br.querySelector('.a>span').textContent.replace('★','');const cn=br.querySelector('.c>span').textContent;const ck=br.querySelector('.c small').textContent;const pp=br.querySelector('.p');const pt=pp&&pp.querySelector('b')?pp.querySelector('b').textContent:'';const ot=pp?(pp.textContent.split('対')[1]||'').split('・')[0].trim():'';return {an,cn,ck,pt,ot};});
 const sc=s=>[...s].reduce((t,c)=>t+({'◎':3,'○':2,'▲':1.5,'△':1}[c]||0),0);
 const R=own().filter(r=>B.rec[r.id]);const by=n=>R.find(r=>r.n===n);
 const hos=r=>{const c=B.rec[r.id];return '<span class="hos">'+c.res.slice(0,c.nb||15).map((x,i)=>x?'<i class="'+(x.r==='○'?'w':x.r==='●'?'l':'k')+'"></i>':'<i class="'+(i===B.day?'n':'')+'"></i>').join('')+'</span>';};
 const st=r=>{const c=B.rec[r.id];const nb=c.nb||15;const h=Math.floor(nb/2)+1;const k=c.w>=h?'<span class="kk kc">勝ち越し</span>':c.l>=h?'<span class="kk mk">負け越し</span>':'';return '<span class="sc">'+c.w+'-'+(c.l+c.ab)+k+'</span>';};
 const yb=x=>{const a=sc(x.pt),b=sc(x.ot);const p=a+b?Math.round(a/(a+b)*100):50;const t=p>=60?'有利':p<=40?'不利':'互角';return '<div class="yb"><div class="bar"><i style="width:'+p+'%"></i></div><em>'+t+'</em></div>';};
 const grp=[['関取',r=>r.d<=1],['幕下',r=>r.d===2],['三段目以下',r=>r.d>=3]];
 let h='<div class="pn" id="bsx"><h2>'+d+'日目の取組<span class="sub">押すと新聞の予想・本人の話・作戦</span></h2><div class="bsx"><button class="btn sm">全員おすすめの作戦にする</button>';
 grp.forEach(([g,f])=>{const L=rows.map(x=>({x,r:by(x.an)})).filter(o=>o.r&&f(o.r));if(!L.length)return;h+='<h3>'+g+'('+L.length+'人)</h3>';
  if(mode==='a'){h+='<table class="bst">'+L.map(({x,r})=>'<tr><td><span class="nm">'+(r.id===UI.meStar?'★':'')+esc(r.n)+'</span><span class="rk">'+esc(r.rk)+'</span></td><td>'+hos(r)+'</td><td>'+st(r)+'</td><td class="vsx">明日 <b>'+esc(x.cn)+'</b><small>'+esc(x.ck)+'</small></td><td>'+yb(x)+'</td><td><span class="tac">作戦 おまかせ ▾</span></td></tr>').join('')+'</table>';}
  else{h+='<div class="bsc">'+L.map(({x,r})=>'<div class="bcd"><div class="t"><span class="nm">'+esc(r.n)+'</span><span class="rk">'+esc(r.rk)+'</span>'+st(r)+'</div><div style="margin-top:6px">'+hos(r)+'</div><div class="m"><span class="lb">明日</span><b style="font:700 16px serif">'+esc(x.cn)+'</b><small style="color:#8a7a5a;font-size:11px">'+esc(x.ck)+'</small></div><div class="f">'+yb(x)+'<span class="tac">作戦 おまかせ ▾</span></div></div>').join('')+'</div>';}});
 h+='</div></div>';
 const J=[...top.querySelectorAll('.jor')].map(j=>{const a=j.children[0],c=j.children[2];const m=e=>[...e.querySelectorAll('.mk')].map(b=>b.textContent).join('');return '<div class="jr2"><div class="e"><b>'+a.querySelector('.nm').textContent+'</b><small>'+a.querySelector('.sm').textContent+'</small></div><div class="mid">対<em>'+m(a)+' | '+m(c)+'</em></div><div class="w"><b>'+c.querySelector('.nm').textContent+'</b><small>'+c.querySelector('.sm').textContent+'</small></div></div>';}).join('');
 const t2='<div class="pn" id="bsx2"><h2>幕内上位の取組<span class="sub">'+d+'日目・結び前 5 番・予想は 日 角 裏 の順</span></h2>'+J+'</div>';
 pn.outerHTML=h;top.outerHTML=t2;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for mode in ['a','b']:
            for nm,w,h in [('mini',1133,744),('phone',390,844)]:
                pg=await b.new_page(viewport={'width':w,'height':h})
                await pg.goto('file:///home/claude/sumo/sumo_manager/sumo_manager_v400.html');await pg.wait_for_timeout(900)
                await pg.evaluate("(css)=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();let k=0;while(G.phase==='train'&&k++<10)doWeek();k=0;while(G.phase==='basho'&&G.B.day<6&&k++<10)advanceDay();document.head.insertAdjacentHTML('beforeend',css);go('basho');}",CSS)
                await pg.wait_for_timeout(400)
                await pg.evaluate("()=>{try{closeM()}catch(e){}}")
                await pg.evaluate(JS,mode)
                await pg.wait_for_timeout(200)
                await pg.screenshot(path='samples/bs404%s_%s.png'%(mode,nm),full_page=True)
                print(mode,nm,await pg.evaluate("()=>[document.documentElement.scrollHeight,document.documentElement.scrollWidth]"))
        await b.close()
asyncio.run(main())
