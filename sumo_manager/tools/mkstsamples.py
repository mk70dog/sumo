# スタッフタブを見やすくする見本 st1(分類のタブ+たたむ)・st2(st1+一人ずつのカードにまとめる)(ダルマさん「スタッフタブ 見やすくする」)
# usage: python3 tools/mkstsamples.py 本体.html 保存データ.txt 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); sv = open(sys.argv[2], encoding='utf-8').read(); out = sys.argv[3]
JS = r"""(a)=>{const v=a[0],tab=a[1];const pv=document.querySelector('.pvb');
const css='<style>.pvb .nm,.pvb b.nm{font-family:var(--min)!important;font-weight:700!important}.stp{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;margin:8px 0;background:rgba(20,16,12,.92)}.stp>.stf{border:0!important;margin:0!important;padding:0!important}.stp details{margin-top:6px;border-top:1px dotted #4a3f2c;padding-top:4px}.stp summary{cursor:pointer;color:#e0b44a;font:14px var(--kaku)}.stp .cop{border:0!important;background:none!important;padding:4px 0!important;margin:0!important}.stken{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:13px var(--kaku);margin-top:6px;border-top:1px dotted #4a3f2c;padding-top:6px}.stken .lbl{color:#e0b44a;margin-right:4px}.stsum{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:4px 0 8px}.stsum div{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:6px 10px;text-align:center}.stsum b{display:block;font:bold 22px var(--min);color:#e0b44a}.stsum small{font:12px var(--kaku);opacity:.8}@media(max-width:600px){.stsum{grid-template-columns:repeat(2,1fr)}}</style>';
document.head.insertAdjacentHTML('beforeend',css);
const secs=[...pv.children].filter(c=>c.matches('.pn'));const t=c=>(((c.querySelector('h2')||{}).childNodes||[])[0]||{}).textContent||'';
const GR=v===1?[['zu','人の図',['部屋の人の図']],['oya','親方・おかみさん',['親方','おかみさん']],['stf','部屋のスタッフ',['部屋のスタッフ','世話人','部屋付き親方の人物']],['hire','雇う・研修',['こんな親方','雇える人','研修に出す']]]
 :[['zu','人の図',['部屋の人の図']],['oya','親方・おかみさん',['親方','おかみさん']],['co','部屋付き親方',[]],['mg','マネージャー・世話人',['世話人']],['hire','雇う',['こんな親方','雇える人']]];
const grp=c=>{const s=t(c).trim();const g=GR.find(g=>g[2].some(k=>s.indexOf(k)===0&&!(k==='親方'&&s.indexOf('親方')!==0)));return g?g[0]:'etc';};
const bar='<div class="krt">'+GR.map(g=>'<button class="'+(g[0]===tab?'on':'')+'">'+g[1]+'</button>').join('')+'</div>';
let html='';
if(v===1){secs.forEach(c=>{const g=(t(c).trim()==='親方')?'oya':grp(c);if(g!==tab)return;const d=document.createElement('details');d.className='krs';d.open=true;d.innerHTML='<summary><span>'+t(c)+'</span><small>'+((c.querySelector('h2 .sub')||{}).textContent||'')+'</small></summary>';d.appendChild(c);html+=d.outerHTML;});pv.innerHTML=bar+html;pv.scrollTop=0;return 1;}
/* v2:一人ずつのカード */
const staffPn=secs.find(c=>/^部屋のスタッフ/.test(t(c)));const copPn=secs.find(c=>/^部屋付き親方の人物/.test(t(c)));const kenPn=secs.find(c=>/^研修に出す/.test(t(c)));
const rows=[...staffPn.querySelectorAll('.stf')];const cops=copPn?[...copPn.querySelectorAll('.cop')]:[];const kens=kenPn?[...kenPn.querySelectorAll('table.ken tr')]:[];
const core=s=>s.replace(/^元・/,'').replace(/親方.*$/,'').replace(/\(.*$/,'').trim();
const card=(r)=>{const nm=core(((r.querySelector('.nm')||{}).textContent||''));const box=document.createElement('div');box.className='stp';box.appendChild(r);
 const cp=cops.find(c=>core(c.textContent.slice(0,14))===nm);if(cp){const d=document.createElement('details');d.innerHTML='<summary>人物と弟子とのつながり(出身・性格・つながり・助言)</summary>';d.appendChild(cp);box.appendChild(d);}
 const kr=kens.find(k=>core(k.cells[0].textContent)===nm);if(kr){const k=document.createElement('div');k.className='stken';k.innerHTML='<span class="lbl">研修</span><span class="kssm">'+kr.cells[0].innerText.split('\n').slice(1).join('・')+'</span>';[...kr.cells].slice(1).forEach(c=>[...c.childNodes].forEach(n=>k.appendChild(n)));box.appendChild(k);}
 return {nm,box};};
const co=G.staff.filter(s=>s.role==='co').length,sc=G.staff.filter(s=>s.role==='sc').length,sal=G.staff.filter(s=>s.role!=='co').reduce((x,s)=>x+s.sal,0);
const sum='<div class="stsum"><div><b>'+co+'</b><small>部屋付き親方</small></div><div><b>'+sc+'</b><small>マネージャー</small></div><div><b>'+man(sal)+'</b><small>部屋が払う給与/場所</small></div><div><b>'+(G.okami?'あり':'—')+'</b><small>おかみさん</small></div></div>';
if(tab==='co'||tab==='mg'){const L=rows.map(card);const coN=G.staff.filter(s=>s.role==='co').length;const pick=tab==='co'?L.slice(0,coN):L.slice(coN);
 html=bar+sum+'<div class="pn"><h2>'+(tab==='co'?'部屋付き親方':'マネージャー')+'<span class="sub">'+(tab==='co'?co+'/10 人・給与は協会から':sc+'/3 人・給与は部屋から')+'</span></h2>'+pick.map(x=>x.box.outerHTML).join('')+'</div>';
 if(tab==='mg')secs.filter(c=>/^世話人/.test(t(c))).forEach(c=>html+=c.outerHTML);}
pv.innerHTML=html;pv.scrollTop=0;return 1;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v, tab, name in ((1, 'stf', 'st1_stf'), (2, 'co', 'st2_co'), (2, 'mg', 'st2_mg')):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200)
            pg.evaluate("(s)=>{localStorage.clear();G=migrate(JSON.parse(s));applyMode(!!G.real);UI.title=false;UI.start=null;try{applySkin('urushik')}catch(e){};UI.view='staff';render();}", sv); pg.wait_for_timeout(900)
            pg.evaluate("()=>{try{closeM()}catch(e){};document.querySelectorAll('.cvov').forEach(e=>e.remove());}"); pg.wait_for_timeout(200)
            r = pg.evaluate(JS, [v, tab]); pg.wait_for_timeout(300)
            if name=='st2_co': pg.evaluate("()=>{const d=document.querySelector('.stp details');if(d)d.open=true;}"); pg.wait_for_timeout(200)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_phone') + '.png'))
            print(name, nm, r, errs[:2]); pg.close()
