# 保存データをファイルで書き出す・読み込む見本 sv1・sv2・確認の窓 svc・スタート画面の設定 svt(ダルマさん「セーブデータをファイルでインポート エクスポートできるようにする」)
# usage: python3 tools/mksvsamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);try{applySkin('urushik');}catch(e){}save();UI.view='sys';render();}"""
JS = r"""(v)=>{
const fn='GrandSumo_'+me().n+'部屋_'+bname(G.bnum).replace(/\s/g,'')+'_v'+APPV+'.json';const kb=Math.round(saveStr().length/1024);
const info='<div class="svi"><b>'+me().n+'部屋</b>・'+bname(G.bnum)+'・力士 '+own().length+' 人・資金 '+man(G.money)+'</div>';
const css='<style>.svi{font:14px/1.6 var(--kaku);margin:4px 0}.svbox{border:1px solid #6b5a33;border-radius:6px;padding:10px 12px;background:rgba(255,255,255,.04)}.svg2{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:8px}@media(max-width:700px){.svg2{grid-template-columns:1fr}}.svbox h3{margin:0 0 4px;font:bold 17px var(--min)}.svfn{font:12px monospace;opacity:.75;word-break:break-all}.svsm{font-size:12px;opacity:.7}.svt td{padding:3px 8px;border-bottom:1px solid #4a3f2c;font:14px var(--kaku)}.svt th{padding:3px 8px;text-align:left;color:#e0b44a;font:13px var(--kaku);border-bottom:1px solid #c9a24a}</style>';
document.head.insertAdjacentHTML('beforeend',css);
const pn=[...document.querySelectorAll('.pn')].find(p=>/保存データ/.test((p.querySelector('h2')||{}).textContent||''));
if(v===1){pn.innerHTML='<h2>保存データ</h2><p class="kaku mute" style="font-size:13px">進み具合はこの端末に自動で保存されます(いまの大きさ '+kb+' KB)。別の端末へ移すときや、念のために取っておくときは、ファイルに書き出してください。</p>'+info+
 '<div class="btns"><button class="btn">いま保存</button><button class="btn main">ファイルに書き出す</button><button class="btn main">ファイルから読み込む</button><button class="btn">はじめからやり直す</button></div>'+
 '<p class="kaku svsm" style="margin:6px 0 0">ファイル名の例:<span class="svfn">'+fn+'</span>。iPad では「ファイル」アプリ・AirDrop・メールなどに送れます。</p>'+
 '<details style="margin-top:6px"><summary class="kaku svsm" style="cursor:pointer">文字で書き出す・貼り付けて読み込む(今までのやり方)</summary><div class="btns"><button class="btn sm">文字で書き出す</button><button class="btn sm">貼り付けて読み込む</button></div></details>';}
if(v===2){pn.innerHTML='<h2>保存データ</h2><p class="kaku mute" style="font-size:13px">進み具合はこの端末に自動で保存されます。別の端末へ移すとき・念のため取っておくときに使います。</p><div class="svg2">'+
 '<div class="svbox"><h3>書き出す</h3>'+info+'<div class="svfn">'+fn+'('+kb+' KB)</div><div class="btns"><button class="btn main">ファイルに書き出す</button></div><p class="kaku svsm" style="margin:4px 0 0">iPad では「ファイルに保存」・AirDrop・メールなどを選べます。</p></div>'+
 '<div class="svbox"><h3>読み込む</h3><p class="kaku" style="font-size:14px;margin:4px 0">書き出したファイル(.json)を選びます。読み込む前に、中身を確かめる画面が出ます。</p><div class="btns"><button class="btn main">ファイルを選ぶ</button></div><p class="kaku svsm" style="margin:4px 0 0">前の版のファイルも読み込めます(新しい版に合わせて直します)。</p></div></div>'+
 '<div class="btns" style="margin-top:10px"><button class="btn sm">いま保存</button><button class="btn sm">文字で書き出す</button><button class="btn sm">貼り付けて読み込む</button><button class="btn sm">はじめからやり直す</button></div>';}
if(v===3){openM('<button class="btn sm x">閉じる</button><h2>このファイルを読み込みますか?</h2><p class="kaku svsm" style="margin:0 0 6px">'+fn.replace('伊勢ヶ濱','安治川').replace(bname(G.bnum).replace(/\s/g,''),'2031年名古屋場所')+'</p>'+
 '<table class="svt" style="width:100%;border-collapse:collapse"><tr><th></th><th>読み込むファイル</th><th>いまのデータ</th></tr><tr><td>部屋</td><td><b>安治川部屋</b></td><td>'+me().n+'部屋</td></tr><tr><td>場所</td><td>2031 年 名古屋場所</td><td>'+bname(G.bnum)+'</td></tr><tr><td>力士</td><td>24 人(関取 3 人)</td><td>'+own().length+' 人</td></tr><tr><td>資金</td><td>8,420 万円</td><td>'+man(G.money)+'</td></tr><tr><td>書き出した日</td><td>2026-12-01 21:40</td><td>—</td></tr><tr><td>版</td><td>v318(v'+APPV+' に合わせて直します)</td><td>v'+APPV+'</td></tr></table>'+
 '<p class="kaku" style="font-size:14px;color:#e8a080;margin:8px 0 4px">いまのデータは上書きされて消えます。</p><div class="btns"><button class="btn main">いまのデータを書き出してから読み込む</button><button class="btn">そのまま読み込む</button><button class="btn">やめる</button></div>');}
if(v===4){G=null;UI.title=true;UI.start='set';render();const p=[...document.querySelectorAll('.pn')][2]||document.querySelector('.pn');const d=document.createElement('div');d.className='pn';
 d.innerHTML='<h2>保存データ</h2><p class="kaku mute" style="font-size:13px">この端末にはまだ保存データがありません。ほかの端末で書き出したファイルがあれば、ここから読み込んで続きから遊べます。</p><div class="btns"><button class="btn main">ファイルから読み込む</button><button class="btn">貼り付けて読み込む</button></div>';
 p.parentElement.insertBefore(d,p);d.scrollIntoView({block:'start'});window.scrollBy(0,-20);}
if(v!==3&&v!==4){pn.scrollIntoView({block:'start'});window.scrollBy(0,-20);}
return fn;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v, name in ((1, 'sv1'), (2, 'sv2'), (3, 'svc'), (4, 'svt')):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200); pg.evaluate(SETUP); pg.wait_for_timeout(400)
            r = pg.evaluate(JS, v); pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_phone') + '.png'))
            print(name, nm, r, errs[:2]); pg.close()
