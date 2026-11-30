# 週の予定の窓を細かく・分かりやすくする見本 wp1〜wp3(ダルマさん「わかりやすくもう少し細かい設定ができるようにする」)
# usage: python3 tools/mkwpsamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);try{applySkin('urushik');}catch(e){}UI.view='cal';render();}"""
JS = r"""(v)=>{
const B=(t,on,sub)=>'<button class="btn sm'+(on?' main':'')+'" style="text-align:left;line-height:1.25">'+t+(sub?'<br><small style="opacity:.7;font-size:11px">'+sub+'</small>':'')+'</button>';
const row=(a)=>'<div class="btns" style="flex-wrap:wrap;gap:6px">'+a.join('')+'</div>';
const H=(t,d)=>'<h3 style="margin:12px 0 4px">'+t+(d?' <small style="font-weight:normal;opacity:.65;font-size:12px">'+d+'</small>':'')+'</h3>';
const days=row([B('いつも通り',1,'週 6 日'),B('週 6 日',0,''),B('週 5 日',0,'疲れが抜ける'),B('週 4 日',0,'伸びは減る')]);
const menu=row([B('いつも通り',1,'一人ずつの設定'),B('基礎中心',0,'四股・すり足'),B('申し合い中心',0,'技・調子'),B('三番稽古中心',0,'格上がいると◎'),B('ぶつかり中心',0,'持久力・とても疲れる'),B('研究(座学)',0,'体は休まる'),B('休養',0,'全員休む'),B('出稽古',0,'関取・幕下')]);
const it=row([B('いつも通り',1,''),B('軽め',0,'疲れ ×0.55'),B('ふつう',0,''),B('強め',0,'伸び ×1.3・けが↑'),B('猛稽古',0,'伸び ×1.6・けが↑↑')]);
const pm=row([B('いつも通り',1,''),B('昼寝',0,'疲れが抜ける・太る'),B('筋トレ',0,'筋肉'),B('治療',0,'けがが早く治る'),B('自由時間',0,'気力が上がる')]);
const who=row([B('全員',1,''),B('関取だけ',0,''),B('幕下以下だけ',0,''),B('若い衆(入門 3 年まで)',0,'')]);
const inj='<label style="display:block;margin-top:6px;font-size:14px"><input type="checkbox" checked> けが人は対象から外し、治療に回す</label>';
const ken=row([B('出さない',1,''),B('式秀親方',0,''),B('中島 颯太(マネージャー)',0,''),B('おかみさん',0,'')]);
const sum='<div style="margin-top:12px;border:1px solid #c9a227;border-radius:6px;padding:8px 10px;background:rgba(201,162,39,.08);font-size:14px;line-height:1.6"><b>この週の予定</b><br>全員(けが人 1 人は治療):<b>申し合い中心・強め</b>、稽古のあとは<b>昼寝</b>、週 6 日<br><span style="opacity:.75">見込み:技と調子がよく伸びる/疲れはやや多め/けがの心配 少し増える</span></div>';
const memo='<h3 style="margin:12px 0 4px">メモ</h3><input value="" placeholder="例:けが明けの○○は軽め" style="width:100%;font-size:15px;padding:6px">';
const btn='<div class="btns" style="margin-top:12px"><button class="btn main">決める</button><button class="btn">予定を消す</button><button class="btn">やめる</button></div>';
const T='<h2>九州場所前 第 6 週(11/5〜)</h2>';
let h='';
if(v===1){h=T+H('だれに','この週の予定を当てはめる力士')+who+inj+H('稽古の日数')+days+H('稽古の中身','部屋全体でそろえるとき')+menu+H('稽古の強さ')+it+H('稽古のあと(午後)')+pm+H('研修に出す')+ken+memo+sum+btn;}
if(v===2){h=T+'<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:18px"><div>'+H('稽古の中身')+menu+H('稽古の強さ')+it+H('稽古のあと(午後)')+pm+H('稽古の日数')+days+'</div><div>'+H('だれに')+who+inj+H('研修に出す')+ken+memo+sum+'</div></div>'+btn;}
if(v===3){const P=(t,d,on)=>'<button class="btn'+(on?' main':'')+'" style="text-align:left;padding:8px 10px;min-width:150px"><b>'+t+'</b><br><small style="opacity:.75">'+d+'</small></button>';
 h=T+H('この週のねらい','1 つ選ぶだけで中身・強さ・午後が決まります')+'<div class="btns" style="flex-wrap:wrap;gap:8px">'+
 P('いつも通り','一人ずつの設定のまま',0)+P('場所前の追い込み','申し合い・強め・昼寝',1)+P('疲れを抜く','基礎・軽め・昼寝・週 5 日',0)+P('若手を鍛える','幕下以下:ぶつかり・強め・筋トレ',0)+P('けが人の回復','けが人:休養・治療',0)+P('出稽古','関取・幕下:出稽古',0)+P('休養の週','全員休む',0)+'</div>'+
 '<details open style="margin-top:10px"><summary style="cursor:pointer;color:#e0b44a">細かく決める(だれに・日数・中身・強さ・午後)</summary>'+H('だれに')+who+inj+H('稽古の日数')+days+H('稽古の強さ')+it+H('稽古のあと(午後)')+pm+'</details>'+H('研修に出す')+ken+memo+sum+btn;}
openM(h);return 1;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1000); pg.evaluate(SETUP); pg.evaluate(JS, v); pg.wait_for_timeout(300)
            el = pg.evaluate_handle("""()=>{const c=[...document.querySelectorAll('h2')].find(h=>/第 6 週/.test(h.textContent)).parentElement;let e=c;while(e&&e!==document.body){e.style.maxHeight='none';e.style.height='auto';e.style.overflow='visible';if(getComputedStyle(e).position==='fixed'){e.style.position='absolute';}e=e.parentElement;}return c;}""")
            pg.wait_for_timeout(200); el.as_element().screenshot(path=os.path.join(out, 'wp%d%s.png' % (v, '' if nm == 'pad' else '_phone')))
            hgt=0
            print('wp%d' % v, nm, errs[:2], hgt); pg.close()
    br.close()
