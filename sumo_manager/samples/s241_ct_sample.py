import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SET=open('s.py').read().split('SET=r"""')[1].split('"""')[0]
OPEN=open('s.py').read().split('OPEN=r"""')[1].split('"""')[0]
OV=r"""(end)=>{const b=window._b;const B=G.B;const day=b.day;const d=Math.min(G.R[b.w].d,G.R[b.l].d);
 const side=r=>r.side||(/^西/.test(r.rk||'')?'西':'東');
 const rec=(id,dd)=>{const c=B.rec[id];let w=0,l=0;for(let i=0;i<dd;i++){const x=c.res[i];if(!x)continue;if(x.r==='○'||x.r==='□')w++;else if(x.r==='●'||x.r==='■')l++;}return [w,l];};
 const ids=divIds(d).slice().sort((a,c)=>G.R[a].pos-G.R[c].pos);const seen={};const bo=[];
 ids.forEach(id=>{if(seen[id])return;const x=B.rec[id].res[day-1];if(!x||x.r==='や'||x.o==null)return;seen[id]=seen[x.o]=1;const r=G.R[id],q=G.R[x.o];let e=r,w=q;if(side(r)===side(q)){if(q.pos<r.pos){e=q;w=r;}}else if(side(r)!=='東'){e=q;w=r;}
  const ex=B.rec[e.id].res[day-1];bo.push({e,w,ew:ex.r==='○'||ex.r==='□',k:ex.k,top:Math.min(r.pos,q.pos),cur:(e.id===b.w||e.id===b.l)&&(w.id===b.w||w.id===b.l)});});
 bo.sort((a,c)=>c.top-a.top);const ci=bo.findIndex(x=>x.cur);const N=Math.max(5,Math.floor((document.getElementById('mbox').clientWidth-110)/50));const lo=Math.max(0,Math.min(ci-Math.floor(N/2),bo.length-N));const S=bo.slice(lo,lo+N);
 const nm=(r,win,show)=>{const L=r.n.length;return '<div class="nm'+(show&&win?' w':'')+(L>=5?' l5':L>=4?' l4':'')+'">'+esc(r.n)+'</div>';};
 const rc=(r,x)=>{const done=!x.cur||end;const t=rec(r.id,done?day:day-1);return '<div class="rec'+(t[0]>=8?' kk':'')+'">'+t[0]+'-'+t[1]+'</div>';};
 const col=x=>{const show=!x.cur||end;return '<div class="col'+(x.cur?' cur':'')+'">'+rc(x.w,x)+nm(x.w,!x.ew,show)+'<div class="km">'+(show?esc(x.k||''):'')+'</div>'+nm(x.e,x.ew,show)+rc(x.e,x)+'</div>';};
 const w=document.querySelector('#mbox .dhbox');let o=document.getElementById('sbd');if(o)o.remove();
 w.insertAdjacentHTML('beforebegin','<div id="sbd" class="hsw"><div class="hsb sbb"><div class="lab"><span class="ew">西</span><span class="dv">'+DN[d]+'</span><span class="ew">東</span></div><div class="cols">'+S.map(col).join('')+'</div></div></div>');
 document.querySelector('#mbox .dhbox').classList.add('ctr');if(!document.getElementById('ctrcss'))document.head.insertAdjacentHTML('beforeend','<style id="ctrcss">#mbox .dhbox.ctr{display:flex!important;flex-direction:column;align-items:center}#mbox .dhbox.ctr>div:first-child{width:min(520px,100%)}#mbox .dhbox.ctr ol.dhph{width:min(520px,100%);max-height:none;padding-left:22px}#mbox h2{text-align:center}#mbox .row{justify-content:center}#sbd .cols{justify-content:center}</style>');if(!document.getElementById('sbdcss'))document.head.insertAdjacentHTML('beforeend','<style id="sbdcss">#sbd{margin:0 0 8px}#sbd .hsb.sbb{background:linear-gradient(#2a1d14,#120c08)!important;padding:8px}.sbb .cols{overflow:hidden}.sbb .col{flex:0 0 44px}.sbb .nm{height:108px;font-size:20px}.sbb .km{height:62px;font-size:11px}.sbb .col.cur{outline:3px solid #ffd700;outline-offset:2px;border-radius:3px}.sbb .col.cur .km:empty::after{content:"取組中";writing-mode:vertical-rl;color:#c0392b;font-weight:800}</style>');}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,1500)),('phone',(390,1500))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);print(pg.evaluate(OPEN))
        pg.evaluate("()=>{const h=document.querySelector('#mbox h2 .sub');if(h)h.style.visibility='hidden';}")
        pg.wait_for_timeout(4200);pg.evaluate(OV,0);pg.wait_for_timeout(150);pg.locator('#mbox').screenshot(path=f'/home/claude/s241/ct_{name}_0.png')
        pg.wait_for_timeout(9000);pg.evaluate(OV,1);pg.wait_for_timeout(150);pg.locator('#mbox').screenshot(path=f'/home/claude/s241/ct_{name}_1.png');pg.close()
    print(errs)
