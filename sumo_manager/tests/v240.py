# v240:場内・掲示板・その場で再生・注目選手・本場所タブ・おすすめ・字体。usage: python3 v240.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
SET = r"""(fz)=>{localStorage.clear();localStorage.setItem('sumoFz',fz?'1':'0');newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 const o=own().filter(r=>!r.ret).sort((a,b)=>a.pos-b.pos);G.oshi=[o[0].id,o[2].id,o[5].id];
 for(let d=0;d<5;d++)UI.bouts=advanceDay();render();go('basho');document.querySelectorAll('.cvov').forEach(e=>e.remove());}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []; R = {}
    for name, vw in [('ipad', (1180, 820)), ('phone', (390, 844))]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(name+':'+str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400); pg.evaluate(SET, False); pg.wait_for_timeout(300)
        R[name] = pg.evaluate(r"""()=>{const o={};o.tabs=[...document.querySelectorAll('.bsbar b')].map(e=>e.textContent);o.on=(document.querySelector('.bsbar b.on')||{}).textContent;
          o.osc=document.querySelectorAll('.osw .osc').length;o.autoplay=!!document.querySelector('.r1 .dhin');
          const vis=[...document.querySelectorAll('[data-bs]')].filter(e=>e.style.display!=='none').map(e=>e.dataset.bs);o.vis=vis;return o;}""")
        pg.screenshot(path=f'{out}/v240_res_{name}.png')
        # その場で再生
        pg.click('.osw .osc .dhbtn'); pg.wait_for_timeout(1500)
        R[name+'_inline'] = pg.evaluate("()=>({dhx:!!document.querySelector('.dhx'),bd:document.querySelectorAll('.dhx .dbb .col').length,cur:!!document.querySelector('.dhx .col.cur'),now:!!document.querySelector('.dhx .col.cur .now'),modal:document.getElementById('mdl').classList.contains('on'),vb:document.querySelector('.dhx svg').getAttribute('viewBox'),ofc:!!document.querySelector('.dhx .ofc')})")
        pg.screenshot(path=f'{out}/v240_inline_mid_{name}.png')
        pg.wait_for_timeout(6500)
        R[name+'_end'] = pg.evaluate("()=>({now:!!document.querySelector('.dhx .col.cur .now'),win:!!document.querySelector('.dhx .col.cur .nm.w')})")
        pg.locator('.dhx').screenshot(path=f'{out}/v240_inline_end_{name}.png')
        # タブ切り替え
        for k in ['nx','hs','st','yu']:
            pg.evaluate(f"bsGo('{k}')"); pg.wait_for_timeout(150); pg.screenshot(path=f'{out}/v240_{k}_{name}.png')
        R[name+'_nxcl'] = pg.evaluate("()=>[document.querySelectorAll('.nx.cl').length,document.querySelectorAll('.nx').length]")
        pg.evaluate("bsGo('hs')"); pg.evaluate("()=>{UI.hs.v='news';hsSet('d',3)}"); pg.wait_for_timeout(150)
        R[name+'_low'] = pg.evaluate("()=>[document.querySelectorAll('#hsP .hsn .row').length,[...document.querySelectorAll('#hsP .hstab b')].map(e=>e.textContent).join('/')]")
        pg.screenshot(path=f'{out}/v240_low_{name}.png')
        R[name+'_ovf'] = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
        # モーダル(取組板の上の欄から)
        pg.evaluate("()=>{if(UI.dhO&&UI.dhO.length)dhOpen('o',0)}"); pg.wait_for_timeout(1200)
        R[name+'_modal'] = pg.evaluate("()=>({on:document.getElementById('mdl').classList.contains('on'),bd:document.querySelectorAll('#mbox .dbb .col').length,ctr:!!document.querySelector('#mbox .dhbox.ctr')})")
        pg.wait_for_timeout(5500); pg.locator('#mbox').screenshot(path=f'{out}/v240_modal_{name}.png')
        pg.close()
    # 結果を伏せる:オン
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append('fz:'+str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400); pg.evaluate(SET, True); pg.wait_for_timeout(300)
    R['fz'] = pg.evaluate("()=>({fuse:document.querySelectorAll('.osw .osc.fuse').length,blur:document.querySelectorAll('.fzw').length})")
    pg.screenshot(path=f'{out}/v240_fz.png')
    # おすすめ・字体
    R['kp'] = pg.evaluate(r"""()=>{closeM&&closeM();go('keiko');const b=document.querySelector('.kpre button[onclick*="ktPre"]');if(!b)return 'nobtn';b.click();const on=document.querySelector('.kpre button.kon');const t=document.getElementById('tst');return {on:on?on.textContent.slice(0,20):null,toast:t&&t.textContent};}""")
    pg.screenshot(path=f'{out}/v240_kp.png')
    R['gf'] = pg.evaluate(r"""async()=>{const r=own()[0];r.n='猫力';UI.view='rikishi';render();await new Promise(x=>setTimeout(x,600));return [...document.querySelectorAll('.gfb')].map(e=>e.textContent).slice(0,5);}""")
    pg.screenshot(path=f'{out}/v240_gf.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False, indent=0))
