# 力士の札(showR)に下の名前・読み・生年月日などを足す見本 nm1〜nm3(ダルマさん「ここに追加する サンプル」)
# 大の里のデータ:大の里 泰輝(おおのさと だいき)、2000 年 6 月 7 日生まれ、初土俵 令和5年5月場所(幕下10枚目格付出)、新十両 令和5年9月、新入幕 令和6年1月
#   出典:Number Web(2025)、Sportiva(2025-06-07)、チケットジャム マガジン。本名は入れない。
# usage: python3 tools/mknmsamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);UI.view='banzuke';try{applySkin('urushik');}catch(e){}render();
 const id=Object.keys(G.R).find(k=>G.R[k].n==='大の里'&&!G.R[k].ret);showR(+id);
 [...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300&&!e.querySelector('.kv'))e.remove();});return id;}"""
JS = r"""(v)=>{const M=[...document.querySelectorAll('.kv')].find(x=>/初土俵/.test(x.textContent));const rk=M.parentElement.querySelector('.rk');
 const row=(t,d)=>'<dt>'+t+'</dt><dd>'+d+'</dd>';
 const dts=[...M.querySelectorAll('dt')];const after=(lab,html)=>{const dt=dts.find(x=>x.textContent===lab);dt.nextElementSibling.insertAdjacentHTML('afterend',html);};
 const st=document.createElement('style');document.head.appendChild(st);
 if(v===1){rk.insertAdjacentHTML('afterend','<div class="nmx">大の里 泰輝<small>(おおのさと だいき)</small></div>');
  st.textContent='.nmx{font-size:18px;font-weight:700;margin-top:2px;letter-spacing:2px}.nmx small{font-size:13px;font-weight:400;opacity:.75;margin-left:6px;letter-spacing:0}';
  after('初土俵',row('新十両','2023 年 09 月')+row('新入幕','2024 年 01 月'));
  const a=dts.find(x=>x.textContent==='年齢');a.nextElementSibling.textContent+='(2000 年 6 月 7 日生まれ)';
  after('部屋',row('しこ名','大の里(初土俵から)'));}
 if(v===2){rk.innerHTML='<span class="nmb">大の里 泰輝</span><span class="nmr">'+rk.textContent+'</span><div class="nmy">(おおのさと だいき)</div>';
  st.textContent='.nmb{font-size:24px;letter-spacing:3px;color:var(--ink,#f2f2f2);margin-right:18px}.nmr{font-size:20px}.nmy{font-size:13px;opacity:.75;letter-spacing:1px;margin-top:2px;color:var(--ink,#ddd)}';
  const a=dts.find(x=>x.textContent==='年齢');a.nextElementSibling.textContent+='(2000 年 6 月 7 日生まれ)';
  const d=dts.find(x=>x.textContent==='初土俵');d.nextElementSibling.textContent+='・新十両 2023 年 09 月・新入幕 2024 年 01 月';
  after('部屋',row('しこ名履歴','大の里'));}
 if(v===3){rk.insertAdjacentHTML('afterend','<div class="nmx">大の里 泰輝<small>おおのさと だいき</small></div>');
  st.textContent='.nmx{font-size:17px;font-weight:700;margin-top:2px;letter-spacing:2px}.nmx small{display:block;font-size:12px;font-weight:400;opacity:.7;letter-spacing:1px}.nmd{margin-top:10px;border-top:1px solid #6b5530;padding-top:8px}.nmd summary{cursor:pointer;color:#e0b44a;font-size:14px}.nmd .kv{margin-top:6px}';
  M.insertAdjacentHTML('afterend','<details class="nmd" open><summary>力士のデータ(日本相撲協会の紹介から)</summary><dl class="kv">'+row('生年月日','2000 年 6 月 7 日')+row('しこ名履歴','大の里')+row('初土俵','2023 年 5 月場所(幕下 10 枚目格付出)')+row('新十両','2023 年 9 月場所')+row('新入幕','2024 年 1 月場所')+row('得意技','突き・押し・右四つ・寄り')+'</dl></details>');}
 return 1;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1000); pg.evaluate(SETUP); pg.evaluate(JS, v); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, 'nm%d%s.png' % (v, '' if nm == 'pad' else '_phone')))
            print('nm%d' % v, nm, errs[:2]); pg.close()
    br.close()
