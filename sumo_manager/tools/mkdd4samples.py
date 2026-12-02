# 見本 dd4(dd1 を直したもの:「詳細」・親方の能力・ついて来る見込みの新しい決め方)。元は dd1〜dd3(ダルマさん「各ボタンに詳細ボタンを追加 親方の詳細情報 連れていける可能性のある弟子の詳細情報を表示」)
# usage: python3 tools/mkdksamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{try{applySkin('urushik');}catch(e){}UI.title=false;UI.start='dok';render();}"""
JS = r"""(a)=>{const v=a[0],open=a[1];
const NM='稲川';
const ry0=x=>x.ret?(+x.ret.slice(0,4)+(+x.ret.slice(5,7)-1)/12):2020;
const mik=(w,x)=>{const L=[];let p=30;const add=(t,n)=>{L.push([t,n]);p+=n;};
 if(w.tg.includes('親子'))return {p:95,L:[['親子',0]]};
 if(w.tg.includes('内弟子(記事あり)'))add('内弟子と記事にある',+45);
 w.tg.forEach(t=>{if(/^同じ.*大$/.test(t))add(t,+25);});
 if(w.tg.includes('同じ高校'))add('同じ高校',+20);
 w.tg.forEach(t=>{if(/^同郷/.test(t))add(t,+15);});
 if(w.tg.includes('引退後に入門')){add('引退後に入門',+10);if(w.dy!=null&&w.dy-ry0(x)<=5)add('引退から 5 年以内に入門',+5);}
 if(w.dy!=null&&2026.87-w.dy<=3)add('入門 3 年以内',+5);
 if(/^(幕内|十両|関脇|小結)/.test(w.rk))add('関取(元の部屋での立場がある)',-10);
 return {p:Math.max(15,Math.min(95,p)),L:L};};
const pct=w=>w.m.p;
const yrs=s=>{if(!s)return '';const p=s.split('-');const y=2026.87-(+p[0]+((+p[1]||1)-1)/12);return Math.floor(y)+' 年';};
const cand=w=>{const l=REALB.find(s=>s.split('|')[1]===w.n)||'';const f=l.split('|');const k=(typeof KEI!=='undefined'&&KEI[w.n])||[];const db=DEBUT[w.n]||[];const rp=(typeof RPROF!=='undefined'&&RPROF[w.n])||[];
 return Object.assign({},w,{home:f[2]||'',ht:f[5]||'',wt:f[6]||'',sch:(k[3]||k[2]||'').replace(/[(（].*$/,''),deb:db[0]||'',dy:db[0]?(+String(db[0]).slice(0,4)+((+String(db[0]).slice(5,7)||1)-1)/12):null,best:db[1]||'',yomi:(rp[1]||'').split(' ')[0],img:(typeof PIMG!=='undefined'&&PIMG[w.n])||''});};
const oyD=x=>{const T=(typeof KEIT!=='undefined'&&KEIT[x.sh])||[];const t=TOSHI.find(t=>t[0]===x.n)||[];
 return {img:(typeof PIMGO!=='undefined'&&PIMGO[x.sh])||'',bp:T[0]||x.home,hs:(T[2]||'').replace(/[(（].*$/,''),uni:(T[3]||'').replace(/[(（].*$/,''),fam:(T[6]||'').split(';').filter(s=>s),src:T[7]||'',left:65-x.age,ret:x.ret,birth:t[6]||''};};
const css='<style id="ddcss">.hcard.dd{position:relative;padding-bottom:44px}.ddb{position:absolute;right:10px;bottom:8px;background:transparent;border:1px solid #c9a24a;color:#e0b44a;border-radius:4px;padding:4px 12px;font:14px var(--kaku)}'+
 '.ddb2{display:block;width:100%;margin-top:8px;background:rgba(201,162,74,.12);border:1px solid #c9a24a;color:#e0b44a;border-radius:4px;padding:6px;font:14px var(--kaku)}'+
 '.ddtabs{display:flex;gap:6px;margin:10px 0 8px}.ddtabs button{flex:1;padding:7px;border:1px solid #c9a24a;background:transparent;color:#e0b44a;border-radius:4px;font:15px var(--kaku)}.ddtabs button.on{background:#c9a24a;color:#1d1a16;font-weight:bold}'+
 '.ddo{display:flex;gap:14px;align-items:flex-start}.ddo img{width:120px;height:170px;object-fit:cover;object-position:top;border:1px solid #c9a24a;border-radius:4px;flex:none}.ddo dl{flex:1;margin:0!important}'+
 '.ddc{display:flex;gap:10px;border:1px solid #6b5a33;border-radius:6px;padding:8px;margin:6px 0;background:rgba(255,255,255,.05)}.ddc img,.ddc .ph{width:64px;height:80px;object-fit:cover;object-position:top;border-radius:4px;flex:none;background:#3a332a}.ddc .b{flex:1;font:13px/1.55 var(--kaku)}.ddc .b b{font:bold 17px var(--min)}'+
 '.ddbar{height:8px;background:#3a332a;border-radius:4px;overflow:hidden;margin-top:3px}.ddbar i{display:block;height:100%;background:#b8862e}'+
 '.dktg{font-style:normal;font-size:11px;background:rgba(201,162,74,.15);color:#e0b44a;border:1px solid #c9a24a;border-radius:3px;padding:0 5px;margin-right:4px;white-space:nowrap}'+
 '.ddin{grid-column:1/-1;background:rgba(20,18,16,.96);border:1.5px solid #c9a24a;border-radius:6px;padding:12px 14px;color:#eee3cc;font:14px/1.6 var(--kaku)}.ddin .row{display:flex;gap:14px}.ddin img.o{width:96px;height:136px;object-fit:cover;object-position:top;border:1px solid #c9a24a;border-radius:4px}'+
 '.ddin .mini{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.ddin .mini div{width:118px;background:rgba(255,255,255,.05);border:1px solid #6b5a33;border-radius:4px;padding:4px;font-size:12px;line-height:1.4;text-align:center}.ddin .mini img,.ddin .mini .ph{width:100%;height:96px;object-fit:cover;object-position:top;border-radius:3px;background:#3a332a;display:block}'+
 '#hsheet.wide .in{max-width:1100px}.dd3{display:grid;grid-template-columns:300px 1fr;gap:16px}.dd3 .l img{width:100%;height:330px;object-fit:cover;object-position:top;border:1px solid #c9a24a;border-radius:4px}'+
 '.dd3 table{width:100%;border-collapse:collapse;font:13px/1.45 var(--kaku)}.dd3 th{text-align:left;color:#7d7365;font-weight:normal;border-bottom:1px solid #c9a24a;padding:3px 4px}.dd3 td{border-bottom:1px solid #4a3f2c;padding:4px;vertical-align:middle}.dd3 td img,.dd3 td .ph{width:36px;height:44px;object-fit:cover;object-position:top;border-radius:3px;display:block;background:#3a332a}'+
 '@media(max-width:700px){.dd3{grid-template-columns:1fr}.dd3 .l img{height:220px;width:150px}.ddin .row{flex-direction:column}}</style>';
if(!document.getElementById('ddcss'))document.head.insertAdjacentHTML('beforeend',css);
const L=dokOK();
/* 札:札そのものは今どおり押すと独立の窓。右下に「くわしく」 */
document.querySelectorAll('.hgrid .hcard').forEach((b,i)=>{const x=L[i];if(!x)return;const d=document.createElement('div');d.className='hcard dd';d.innerHTML=b.innerHTML+(v===2?'<button class="ddb2">▼ くわしく(親方・内弟子の候補 '+dokWs(x).length+' 人)</button>':'<button class="ddb">詳細</button>');b.replaceWith(d);});
const x=L.find(y=>y.n===NM)||L[0];const o=oyD(x);const ws=dokWs(x).map(cand).map(w=>(w.m=mik(w,x),w)).sort((a,b)=>b.m.p-a.m.p);
const ph=s=>s?'<img src="'+s+'" alt="">':'<div class="ph"></div>';
const oyDL='<dl><dt>年寄名</dt><dd>'+x.n+'(元'+x.sh+')</dd><dt>現役の最高位</dt><dd>'+x.top+'</dd><dt>引退</dt><dd>'+(o.ret||'—')+'(引退して '+yrs(o.ret)+')</dd><dt>年齢</dt><dd>'+x.age+' 歳(定年 65 歳まで あと '+o.left+' 年)</dd><dt>出身</dt><dd>'+o.bp+'</dd><dt>学校</dt><dd>'+([o.hs,o.uni].filter(s=>s).join('→')||'分かっていません')+'</dd><dt>いま</dt><dd>'+x.par+'部屋の部屋付き親方('+ICR[x.ic]+'一門)</dd>'+(o.fam.length?'<dt>家族</dt><dd>'+o.fam.join('・')+'</dd>':'')+'<dt>部屋を興す条件</dt><dd>'+(/^(横綱|大関)/.test(x.top)?'満たしている(横綱・大関)':'三役 25 場所以上か幕内 60 場所以上が必要(場所数は調べて足す)')+'</dd></dl>';
const cBody=w=>'<b>'+w.n+'</b> <span class="mute">'+(w.yomi||'')+'</span><br>'+w.rk+'・'+w.age+' 歳・'+(w.ht?w.ht+'cm '+w.wt+'kg':'')+'・'+w.home+'<br>入門 '+(w.deb||'—')+(w.sch?'・'+w.sch:'')+(w.best?'・最高位 '+w.best:'')+'<div style="display:flex;align-items:center;gap:8px;margin-top:2px"><span style="white-space:nowrap">ついて来る見込み <b style="font-size:15px;color:#e0b44a">'+pct(w)+'%</b></span><div class="ddbar" style="flex:1"><i style="width:'+pct(w)+'%"></i></div></div><div class="mute" style="font-size:12px">内訳:もと 30'+w.m.L.map(a=>'・'+a[0]+(a[1]?(a[1]>0?' +':' ')+a[1]:'')).join('')+'</div>';
const note='<p class="kaku mute" style="font-size:12px;margin:6px 0 0">内弟子かどうかはほとんど公表されていないので、つながりから推定した候補です。見込みは推定(もと 30%・同じ大学 +25・同じ高校 +20・同郷 +15・引退後に入門 +10・引退から 5 年以内 +5・入門 3 年以内 +5・関取 −10。親子 95%。15〜95% におさめる)。</p>';
const foot='<div class="btns" style="margin-top:10px"><button class="btn main">この親方で独立する(内弟子を選ぶ)</button><button class="btn">閉じる</button></div>';
const hs=t=>{let h=0;for(const c of t)h=(h*31+c.charCodeAt(0))>>>0;return ()=>{h=(h*1103515245+12345)>>>0;return (h>>>8)/16777216;};};
const rn=hs(x.n);const nz=()=>(rn()+rn()+rn()-1.5)*2.4;const q=rankQ(x.top);const yy=Math.max(0,2026.87-ry0(x));
const sk={osh:q+nz(),yot:q+nz(),waz:q+nz(),tai:q-1+nz(),sei:9+Math.min(4,yy/5)+nz(),meki:8+Math.min(5,yy/4)+nz()};for(const k in sk)sk[k]=Math.round(Math.max(1,Math.min(20,sk[k])));
const skH='<div style="margin:10px 0 2px;font:bold 16px var(--min)">親方の能力 <small class="mute" style="font:12px var(--kaku)">(1〜20・推定。14 以上で得意、17 以上で名人)</small></div><div style="display:grid;grid-template-columns:auto 1fr auto;gap:4px 10px;align-items:center;font:14px var(--kaku)">'+
 ['osh','yot','waz','tai','sei','meki'].map(k=>'<span>'+TOKN[k]+'</span><div class="ddbar" style="height:10px"><i style="width:'+sk[k]*5+'%"></i></div><span>'+sk[k]+(sk[k]>=17?' <span class="tokt tm">名人</span>':sk[k]>=14?' <span class="tokt">得意</span>':'')+'</span>').join('')+'</div>'+
 '<p class="kaku mute" style="font-size:12px;margin:4px 0 0">現役の最高位・親方になってからの年数から推定(ゲームを始めるたびに変わらないよう、親方ごとに決まった値)。独立するとこの能力で部屋を始めます。</p>';
const sh=$('#hsheet'),inn=$('#hsheet .in');
if(v===1&&open){const tab=open===2?1:0;inn.innerHTML='<h2>'+x.n+' 親方 '+hIc(x)+'<button class="x">閉じる</button></h2><div class="ddtabs"><button class="'+(tab===0?'on':'')+'">親方</button><button class="'+(tab===1?'on':'')+'">内弟子の候補 '+ws.length+' 人</button></div>'+
 (tab===0?'<div class="ddo">'+ph(o.img)+'<div style="flex:1">'+oyDL+skH+'</div></div>':ws.map(w=>'<div class="ddc">'+ph(w.img)+'<div class="b">'+cBody(w)+'</div></div>').join('')+note)+foot;sh.classList.add('on');$('#hcover').classList.add('on');document.body.classList.add('hs-open');}
if(v===2&&open){const cards=[...document.querySelectorAll('.hgrid .hcard')];const i=L.indexOf(x);const c=cards[i];c.style.outline='2px solid #e0b44a';c.querySelector('.ddb2').textContent='▲ たたむ';
 const d=document.createElement('div');d.className='ddin';d.innerHTML='<div class="row">'+(o.img?'<img class="o" src="'+o.img+'">':'')+'<div style="flex:1">'+oyDL.replace('<dl>','<dl style="display:grid;grid-template-columns:auto 1fr;gap:2px 12px;margin:0">')+'</div></div>'+
 '<div style="margin-top:8px;color:#e0b44a">内弟子の候補 '+ws.length+' 人(押すとくわしく・見込みは推定)</div><div class="mini">'+ws.map(w=>'<div>'+ph(w.img)+'<b style="font-size:14px">'+w.n+'</b><br>'+w.rk+'・'+w.age+' 歳<br>'+(w.ht?w.ht+'cm '+w.wt+'kg<br>':'')+w.tg.slice(0,2).join('・')+'<br><span style="color:#e0b44a">見込み '+pct(w)+'%</span></div>').join('')+'</div>';
 const per=Math.max(1,Math.round(document.querySelector('.hgrid').clientWidth/260));let after=Math.min(cards.length-1,Math.floor(i/per)*per+per-1);cards[after].after(d);c.scrollIntoView({block:'start'});window.scrollBy(0,-20);}
if(v===3&&open){sh.classList.add('wide');inn.innerHTML='<h2>'+x.n+' 親方 '+hIc(x)+'<button class="x">閉じる</button></h2><div class="dd3"><div class="l">'+(o.img?'<img src="'+o.img+'">':'')+oyDL+'</div><div><div style="font:bold 16px var(--min);margin-bottom:4px">内弟子の候補 '+ws.length+' 人</div><table><tr><th></th><th>四股名</th><th>地位・年齢</th><th>体</th><th>つながり</th><th>見込み</th></tr>'+
 ws.map((w,j)=>'<tr'+(j===0?' style="background:rgba(201,162,74,.12)"':'')+'><td>'+ph(w.img)+'</td><td><b style="font:bold 15px var(--min)">'+w.n+'</b><br><small class="mute">'+w.home+'</small></td><td>'+w.rk+'<br>'+w.age+' 歳</td><td>'+(w.ht?w.ht+'cm<br>'+w.wt+'kg':'')+'</td><td>'+w.tg.map(t=>'<em class="dktg">'+t+'</em>').join('')+'</td><td style="min-width:70px">'+pct(w)+'%<div class="ddbar"><i style="width:'+pct(w)+'%"></i></div></td></tr>'+
 (j===0?'<tr style="background:rgba(201,162,74,.12)"><td></td><td colspan="5" style="font-size:12px">入門 '+(w.deb||'—')+(w.sch?'・'+w.sch:'')+(w.best?'・最高位 '+w.best:'')+'(行を押すと開く)</td></tr>':'')).join('')+'</table>'+note+'</div></div>'+foot;sh.classList.add('on');$('#hcover').classList.add('on');document.body.classList.add('hs-open');}
return x.n+' '+ws.length+' img:'+(!!o.img);}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    shots = [(1,0,'dd4_list'),(1,1,'dd4_oyakata'),(1,2,'dd4_deshi')]
    for v, op, name in shots:
        for nm, vp in (('pad', (1180, 820)), ('padv', (820, 1180)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200); pg.evaluate(SETUP); pg.wait_for_timeout(300)
            r = pg.evaluate(JS, [v, op]); pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_' + nm) + '.png'))
            print(name, nm, r, errs[:2]); pg.close()
