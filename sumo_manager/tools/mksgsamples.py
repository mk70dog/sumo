# 保存データに名前を付けて GitHub に預け、選んで再開する見本 sg1(預ける窓)・sg2(選んで再開)・sg3(スタート画面)
# (ダルマさん「sumoアプリのセーブデータも同期を利用して別のiPadでセーブデータから再開」「セーブデータに名前をつけて選択して再開ができるようにする」)
# usage: python3 tools/mksgsamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);try{applySkin('urushik');}catch(e){}save();UI.view='sys';render();}"""
JS = r"""(v)=>{
const css='<style>.sgl{display:flex;flex-direction:column;gap:6px;margin:6px 0}.sgr{display:flex;gap:10px;align-items:center;border:1px solid #6b5a33;border-radius:6px;padding:8px 10px;background:rgba(255,255,255,.04)}.sgr.on{border-color:#e0b44a;background:rgba(201,162,74,.12)}.sgr .b{flex:1;min-width:0;font:13px/1.5 var(--kaku)}.sgr .b b{font:bold 16px var(--min)}.sgr .m{opacity:.7;font-size:12px}.sgtag{font-size:11px;border:1px solid #c9a24a;color:#e0b44a;border-radius:3px;padding:0 5px;margin-left:6px}.sgin{width:100%;font-size:16px;padding:8px;border-radius:4px;border:1px solid #c9a24a;background:#14110d;color:#eee3cc}.sgsm{font-size:12px;opacity:.75}@media(max-width:600px){.sgr{flex-wrap:wrap}.sgr .btns{width:100%}}</style>';
document.head.insertAdjacentHTML('beforeend',css);
const L=[['本番 伊勢ヶ濱',me().n+'部屋',bname(G.bnum),'力士 '+own().length+' 人・関取 10 人','2026-12-02 12:10','iPad(リビング)',1],
 ['安治川で横綱を育てる','安治川部屋','2031年 名古屋場所','力士 24 人・関取 3 人','2026-12-01 21:40','iPad(寝室)',0],
 ['独立 稲川','稲川部屋','2028年 春場所','力士 9 人・関取 0 人','2026-11-30 19:05','iPad(リビング)',0],
 ['ためし 二所ノ関','二所ノ関部屋','2027年 初場所','力士 30 人・関取 6 人','2026-11-28 08:12','iPad(寝室)',0]];
const row=(x,i,mode)=>'<div class="sgr'+(x[6]?' on':'')+'"><div class="b"><b>'+x[0]+'</b>'+(x[6]?'<span class="sgtag">いま遊んでいるデータ</span>':'')+'<br>'+x[1]+'・'+x[2]+'・'+x[3]+'<br><span class="m">預けた日 '+x[4]+'・'+x[5]+'</span></div>'+
 (mode==='save'?'<div class="btns"><button class="btn sm">これに上書き</button></div>':'<div class="btns"><button class="btn sm main">この続きから</button><button class="btn sm">名前を変える</button><button class="btn sm">消す</button></div>')+'</div>';
if(v===1){openM('<button class="btn sm x">閉じる</button><h2>GitHub に預ける</h2><p class="kaku sgsm" style="margin:0 0 6px">'+me().n+'部屋・'+bname(G.bnum)+'・力士 '+own().length+' 人(大きさ 約 120 KB に縮めて送ります)</p>'+
 '<label class="kaku">名前</label><input class="sgin" value="本番 伊勢ヶ濱"><div class="btns" style="margin-top:8px"><button class="btn main">新しく預ける</button></div>'+
 '<label style="display:block;margin:8px 0;font:14px var(--kaku)"><input type="checkbox" checked> 場所が終わるたびに、この名前で自動で預ける</label>'+
 '<div style="margin-top:10px;font:bold 15px var(--min)">預けてあるデータ(4 件・あと 6 件まで)</div><div class="sgl">'+L.map((x,i)=>row(x,i,'save')).join('')+'</div>'+
 '<p class="kaku sgsm">預けたデータは、二人相撲と同じ GitHub の鍵で、あなたの非公開の Gist に入ります。上書きしても 1 つ前の分は残るので、間違えても戻せます。</p>');}
if(v===2){openM('<button class="btn sm x">閉じる</button><h2>GitHub から続きを選ぶ</h2><p class="kaku sgsm" style="margin:0 0 6px">預けてあるデータ 4 件(新しい順)。「この続きから」を押すと、読み込む前に確かめる画面が出ます。</p><div class="sgl">'+L.map((x,i)=>row(x,i,'load')).join('')+'</div>'+
 '<details><summary class="kaku sgsm" style="cursor:pointer">1 つ前の分にもどす</summary><p class="kaku sgsm">名前ごとに、上書きする前の 1 つ前のデータも取ってあります。</p></details>');}
if(v===3){G=null;UI.title=true;UI.start=null;render();const b=document.querySelector('.st-go2,.st-btns,.st-menu')||document.body;
 const d=document.createElement('div');const cs=[...document.querySelectorAll('button,div')].filter(e=>/一人相撲/.test(e.textContent)&&e.offsetHeight<300&&e.offsetHeight>40);const top=cs.length?Math.min(...cs.map(e=>e.getBoundingClientRect().top)):innerHeight-200;d.style.cssText='position:fixed;left:50%;top:'+(top-74)+'px;transform:translateX(-50%);z-index:30;display:flex;gap:10px;white-space:nowrap';d.innerHTML='<button class="btn main" style="font-size:18px;padding:12px 22px">☁ GitHub から続きを選ぶ</button>';document.body.appendChild(d);}
if(v===4){const pn=[...document.querySelectorAll('.pn')].find(p=>/^保存データ/.test((p.querySelector('h2')||{}).textContent||''));
 pn.insertAdjacentHTML('beforeend','<div style="margin-top:10px;border-top:1px solid #4a3f2c;padding-top:8px"><b style="font:bold 15px var(--min)">☁ GitHub(別の iPad と共有)</b><p class="kaku sgsm" style="margin:2px 0">最後に預けた日 2026-12-02 12:10(「本番 伊勢ヶ濱」・場所が終わるたびに自動)</p><div class="btns"><button class="btn main">GitHub に預ける</button><button class="btn main">GitHub から続きを選ぶ</button></div></div>');pn.scrollIntoView({block:'start'});window.scrollBy(0,-20);}
return 1;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v, name in ((4, 'sg0'), (1, 'sg1'), (2, 'sg2'), (3, 'sg3')):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200); pg.evaluate(SETUP); pg.wait_for_timeout(400)
            pg.evaluate(JS, v); pg.wait_for_timeout(600)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_phone') + '.png'))
            print(name, nm, errs[:2]); pg.close()
