# 記録タブを見やすくする見本 kr1(上に分類のタブ)・kr2(タブ+たたんだ見出しの一覧)(ダルマさん「記録タブを見やすくする」)
# usage: python3 tools/mkkrsamples.py 本体.html 保存データ.txt 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); sv = open(sys.argv[2], encoding='utf-8').read(); out = sys.argv[3]
JS = r"""(a)=>{const v=a[0],tab=a[1];
const GR=[['heya','部屋',['部屋の歩み','育成の成績','部屋の目標','達成','引退した弟子','若い衆のライバル','部屋日誌']],['yu','優勝・番付',['幕内優勝の歴史','部屋の優勝','部屋番付','給金番付','土俵の時代','横綱審議委員会']],['kak','角界',['相撲部屋の一覧','角界の部屋','不祥事の記録']],['med','メディア',['メディア','新聞の予想','取材の記事']]];
const pv=document.querySelector('.pvb');
/* 入れ子の .pn を外に出す */
pv.querySelectorAll('.pn .pn, .pn .grid2').forEach(x=>{const top=x.parentElement.closest('.pn');if(top&&top.parentElement===pv){top.after(x);}});
for(let k=0;k<3;k++)pv.querySelectorAll(':scope > .pn').forEach(p=>{[...p.children].filter(c=>c.matches('.pn,.grid2')).reverse().forEach(c=>p.after(c));});
const secs=[...pv.children].filter(c=>c.matches('.pn,.grid2'));
const ttl=c=>[...c.querySelectorAll('h2')].map(h=>(h.childNodes[0]||{}).textContent.trim());
const grp=c=>{const t=ttl(c)[0]||'';const g=GR.find(g=>g[2].some(k=>t.indexOf(k)===0));return g?g[0]:'etc';};
const cnt={};secs.forEach(c=>{const g=grp(c);cnt[g]=(cnt[g]||0)+ttl(c).length;});
const css='<style>.krt{position:sticky;top:0;z-index:5;display:flex;gap:6px;flex-wrap:wrap;padding:8px 0;background:var(--bg,#141210)}.krt button{flex:1;min-width:110px;padding:9px 6px;border:1px solid #c9a24a;background:transparent;color:#e0b44a;border-radius:6px;font:15px var(--kaku)}.krt button.on{background:#c9a24a;color:#1d1a16;font-weight:bold}.krt button small{font-size:11px;opacity:.75;margin-left:4px}'+
 '.pvb .tb .nm,.pvb td.nm,.pvb .nm{font-family:var(--min)!important;font-weight:700!important;letter-spacing:.02em}'+
 '.krs{border:1px solid #6b5a33;border-radius:6px;margin:6px 0;background:rgba(255,255,255,.03)}.krs>summary{list-style:none;cursor:pointer;padding:10px 12px;display:flex;align-items:center;gap:10px;font:bold 17px var(--min)}.krs>summary::-webkit-details-marker{display:none}.krs>summary:before{content:"▶";font-size:11px;color:#e0b44a}.krs[open]>summary:before{content:"▼"}.krs>summary small{margin-left:auto;font:13px var(--kaku);opacity:.75}.krs>.pn,.krs>.grid2{margin:0 8px 8px}.krs>.pn>h2:first-child{display:none}.krs{background:rgba(20,16,12,.92)!important}'+
 '.krsum{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:4px 0 8px}.krsum div{border:1px solid #6b5a33;border-radius:6px;padding:6px 10px;text-align:center}.krsum b{display:block;font:bold 22px var(--min);color:#e0b44a}.krsum small{font:12px var(--kaku);opacity:.8}@media(max-width:600px){.krsum{grid-template-columns:repeat(2,1fr)}}</style>';
document.head.insertAdjacentHTML('beforeend',css);
const bar=document.createElement('div');bar.className='krt';bar.innerHTML=GR.map(g=>'<button class="'+(g[0]===tab?'on':'')+'">'+g[1]+'<small>'+(cnt[g[0]]||0)+'</small></button>').join('')+(cnt.etc?'<button>その他<small>'+cnt.etc+'</small></button>':'');
pv.prepend(bar);
const ach=(G.ach||[]).length,ys=G.yusho.filter(y=>y.own).length,mk=G.yusho.filter(y=>y.own&&y.d===0).length,rt=G.retired.filter(x=>x.own).length;
if(tab==='heya'){const sm=document.createElement('div');sm.className='krsum';sm.innerHTML='<div><b>'+mk+'</b><small>幕内優勝</small></div><div><b>'+ys+'</b><small>部屋の優勝(全部の段)</small></div><div><b>'+ach+'</b><small>達成</small></div><div><b>'+rt+'</b><small>引退した弟子</small></div>';bar.after(sm);}
const sub=c=>{const s=c.querySelector('h2 .sub');return s?s.textContent:'';};
const ordI=c=>{const t=ttl(c)[0]||'';for(const g of GR){const i=g[2].findIndex(k=>t.indexOf(k)===0);if(i>=0)return i;}return 99;};
const mine=secs.filter(c=>grp(c)===tab).sort((x,y)=>ordI(x)-ordI(y));let anc=bar.nextSibling&&bar.nextSibling.className==='krsum'?bar.nextSibling:bar;mine.forEach(c=>{anc.after(c);anc=c;});
secs.forEach(c=>{if(grp(c)!==tab){c.style.display='none';return;}
 if(v===2){const d=document.createElement('details');d.className='krs';const t=ttl(c).join('・');d.innerHTML='<summary>'+t+'<small>'+sub(c)+'</small></summary>';c.before(d);d.appendChild(c);if(/^(部屋の歩み|幕内優勝の歴史|相撲部屋の一覧|メディア)/.test(t))d.open=true;}});
pv.scrollTop=0;return Object.entries(cnt).map(x=>x.join(':')).join(' ');}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v, tab, name in ((1, 'heya', 'kr1_heya'), (1, 'yu', 'kr1_yu'), (2, 'heya', 'kr2_heya'), (2, 'yu', 'kr2_yu')):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200)
            pg.evaluate("(s)=>{localStorage.clear();G=migrate(JSON.parse(s));applyMode(!!G.real);UI.title=false;UI.start=null;try{applySkin('urushik')}catch(e){};UI.view='kiroku';render();}", sv); pg.wait_for_timeout(500)
            pg.evaluate("""()=>{const pv=document.querySelector('.pvb');document.querySelectorAll('body *').forEach(e=>{const cs=getComputedStyle(e);if(cs.position==='fixed'&&!e.contains(pv)&&!(pv&&pv.contains(e))&&e.offsetHeight>100)e.style.display='none';});}""")
            r = pg.evaluate(JS, [v, tab]); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_phone') + '.png'))
            print(name, nm, r, errs[:2]); pg.close()
