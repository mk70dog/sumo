# 部屋の画面の「注目選手」の札にコンディション・やる気などを出す見本 os1〜os3(ダルマさん「部屋の注目の力士パネルの表示を変更 コンディション やる気なども表示 サンプル」)
# usage: python3 tools/mkossamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f=os.path.abspath(sys.argv[1]); out=sys.argv[2] if len(sys.argv)>2 else 'samples'
JS=r"""(v)=>{
const R=own().slice().sort((a,b)=>a.pos-b.pos).slice(0,3);G.oshi=R.map(r=>r.id);R[1].fat=68;R[1].mor=78;R[2].inj={p:'膝',s:1,wk:2,t:2};R[2].cond=30;R[0].cond=72;
const lvC=(v,inv)=>{const x=inv?100-v:v;return x>=65?'g':x>=40?'m':'b';};
const cW=r=>condWord(r),mW=r=>r.mor>=80?'やる気満々':r.mor>=60?'やる気十分':r.mor>=40?'ふつう':r.mor>=25?'元気がない':'やる気なし',fW=r=>fatWord(r);
const iW=r=>r.inj?r.inj.p+'・'+SEV[r.inj.s]+'(あと '+Math.ceil(r.inj.wk)+' 週)':'なし';
const kW=r=>((MENU[r.menu]||{}).n||'').replace(/\(.*$/,'')+'・'+INT[r.it==null?1:r.it].n;
const pic=r=>{const p=piOfR(r);return p?'<img src="'+p+'">':'';};
const head='<div class="hbk">★ 注目選手 <small>3/3 人</small><button class="chg">選ぶ</button></div>';
let h='';
if(v===1){h=head+R.map(r=>'<div class="o1"><h3><a>'+esc(r.n)+'</a><small>'+esc(r.rkS)+'・'+Math.floor(r.age)+' 歳</small></h3>'+
 '<div class="qg">'+[['調子',r.cond,cW(r),0],['やる気',r.mor,mW(r),0],['疲れ',r.fat,fW(r),1],['けが',r.inj?100:0,r.inj?r.inj.p+'・'+SEV[r.inj.s]:'なし',1]].map(x=>'<div class="qb"><div class="qt"><span>'+x[0]+'</span><b class="'+lvC(x[1],x[3])+'">'+x[2]+'</b></div><span class="qbg"><i class="'+lvC(x[1],x[3])+'" style="width:'+(x[0]==='けが'?(r.inj?100:0):Math.round(x[1]))+'%"></i></span></div>').join('')+'</div>'+
 '<div class="qgl">'+oshiGoal(r)+'</div></div>').join('')+'<div class="mute" style="font-size:11px">まわりの風(おかみさん・同期・後援会…)は名前を押すと見られます</div>';}
if(v===2){h=head+R.map(r=>'<div class="o2">'+pic(r)+'<div class="o2b"><h3><a>'+esc(r.n)+'</a><small>'+esc(r.rkS)+'</small></h3><div class="bd">'+
 '<span class="'+lvC(r.cond)+'">調子 '+cW(r)+'</span><span class="'+lvC(r.mor)+'">'+mW(r)+'</span><span class="'+lvC(r.fat,1)+'">'+fW(r)+'</span><span class="'+(r.inj?'b':'g')+'">けが '+(r.inj?r.inj.p+'・'+SEV[r.inj.s]:'なし')+'</span></div>'+
 '<div class="sm">今週:'+kW(r)+'<br>'+oshiGoal(r)+'</div></div></div>').join('');}
if(v===3){const dot=(c,t)=>'<td><i class="d '+c+'"></i>'+t+'</td>';const sc=r=>({絶好調:'絶好調',好調:'好調',普通:'普通',不調:'不調',絶不調:'絶不調'})[cW(r)],sm=r=>r.mor>=80?'満々':r.mor>=60?'十分':r.mor>=40?'ふつう':r.mor>=25?'低い':'なし',sf=r=>({疲労困憊:'困憊',疲れ気味:'疲れ',普通:'普通',元気:'元気'})[fW(r)];h=head+'<table class="o3"><tr><th></th><th>調子</th><th>やる気</th><th>疲れ</th><th>けが</th></tr>'+R.map(r=>'<tr><td class="n"><a>'+esc(r.n)+'</a><small>'+esc(r.rkS)+'</small></td>'+dot(lvC(r.cond),sc(r))+dot(lvC(r.mor),sm(r))+dot(lvC(r.fat,1),sf(r))+dot(r.inj?'b':'g',r.inj?r.inj.p:'なし')+'</tr>').join('')+'</table>'+
 '<div class="o3d"><b>'+esc(R[0].n)+'</b>(押した力士):'+oshiGoal(R[0])+'<div class="otg">'+oshiItems(R[0]).slice(0,4).map(x=>'<span class="otag s'+x.c+'">'+x.lb+':'+esc(x.t)+'</span>').join('')+'</div></div>';}
document.head.insertAdjacentHTML('beforeend','<style>.o1{border-top:1px solid rgba(255,255,255,.12);padding:6px 0}.o1 h3,.o2 h3{margin:0 0 4px;font-size:16px}.o1 h3 small,.o2 h3 small{font-size:11px;opacity:.7;margin-left:6px;font-weight:normal}'+
 '.qg{display:grid;grid-template-columns:1fr 1fr;gap:3px 8px}.qt{display:flex;justify-content:space-between;font-size:11px}.qt span{opacity:.75}.qt b.g{color:#8fd19c}.qt b.m{color:#e0c16a}.qt b.b{color:#ff8a70}.qbg{display:block;height:6px;border-radius:3px;background:rgba(255,255,255,.12);overflow:hidden}.qbg i{display:block;height:100%}.qgl{font-size:11px;opacity:.85;margin-top:4px;line-height:1.4}'+
 'i.g,.d.g{background:#6fae7c}i.m,.d.m{background:#c9a24a}i.b,.d.b{background:#c0503a}.wd.g{color:#8fd19c}.wd.m{color:#e0c16a}.wd.b{color:#ff8a70}'+
 '.o2{display:flex;gap:8px;border-top:1px solid rgba(255,255,255,.12);padding:6px 0}.o2 img{width:54px;height:66px;object-fit:cover;border-radius:4px;border:1px solid #c9a24a}.o2b{flex:1}.bd{display:flex;flex-wrap:wrap;gap:3px}.bd span{font-size:11px;padding:1px 6px;border-radius:8px;color:#fff}.bd .g{background:#3f7a4b}.bd .m{background:#8a6d25}.bd .b{background:#9a3524}.o2 .sm{font-size:11px;opacity:.85;margin-top:3px;line-height:1.4}'+
 'table.o3{width:100%;border-collapse:collapse;font-size:12px}.o3 th{font-weight:normal;opacity:.7;font-size:11px;text-align:left}.o3 td{white-space:nowrap;padding:4px 2px;border-top:1px solid rgba(255,255,255,.12)}.o3 td.n a{font-weight:bold;font-size:14px}.o3 td.n small{display:block;font-size:10px;opacity:.7}.d{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:3px}.o3d{font-size:12px;margin-top:8px;line-height:1.5}</style>');
document.querySelector('.hbslot.hbright .hbo').innerHTML=h;document.querySelectorAll('.hbslot.hbright,.hbslot.hbright *').forEach(e=>e.scrollTop=0);}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for v in (1,2,3):
     for W,H,suf in ((1180,820,'_ipad'),(820,1180,'_ipadv')):
        pg=b.new_page(viewport={'width':W,'height':H});pg.goto('file://'+f);pg.wait_for_timeout(1200)
        pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);applySkin('urushik');UI.view='home';render();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});document.querySelectorAll('.hbq,.hbtop *,.hbsay,.hbnext').forEach(e=>e.remove());}")
        pg.evaluate(JS,v);pg.wait_for_timeout(400)
        pg.screenshot(path=f'{out}/os{v}{suf}.png');pg.close()
    print('ok')
