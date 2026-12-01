# 二人相撲の始める画面の見本 sg1〜sg3(目標を増やす・期限と年数・点の数え方に「スカウトした力士だけ」・場所ごとの目標)と、遊ぶ画面の「ふたりの今場所の目標」sgm
# usage: python3 tools/mksgsamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os, json
f=os.path.abspath(sys.argv[1]); out=sys.argv[2] if len(sys.argv)>2 else 'samples'
G=[('すぐ届く','1〜3 年ほど',['幕下に上げる','各段で優勝(幕下以下)','関取を出す(新十両)','十両で勝ち越す']),
   ('ふつう','3〜6 年ほど',['十両優勝','新入幕','関取を同時に 3 人','新十両を 5 人','幕下優勝 3 回']),
   ('むずかしい','6 年〜',['三役を出す','三賞を 5 回','大関を出す','幕内優勝 1 回','関取を同時に 5 人']),
   ('とてもむずかしい','10 年〜',['横綱を出す','幕内優勝 3 回'])]
SEL='十両優勝'
CNT=[('育てた力士だけ','始めたとき幕下以下だった力士と、そのあと入った力士。'),('全員','始めからいる関取・横綱も数えます。部屋の強さの差がそのまま出ます。'),('スカウトした力士だけ','始めたあとに自分で口説いて入れた力士だけ。内弟子も数えません。いちばん公平。')]
TILES="""<div class="tiles">"""+''.join('<button class="tile%s"><i>%s</i><b>%s</b><small>%s</small>%s</button>'%(' on' if k=='旗' else '',k,n,d,'<em>選択中</em>' if k=='旗' else '') for k,n,d in [('点','点数勝負','期間内に点数を多く取ったほうの勝ち'),('旗','目標レース','目標に先に届いたほうの勝ち'),('番','部屋番付','場所ごとに順位。終わりなし'),('録','記録だけ','勝ち負けなし。成績を並べる')])+"</div>"
CSS="""<style>.sgx .row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:5px 0}.sgx .lv{min-width:132px;font-weight:bold;font-size:14px}.sgx .lv small{display:block;font-weight:normal;opacity:.7;font-size:12px}
.sgx .pc{font-size:15px!important;padding:6px 13px!important}
.sgx .stp{display:inline-flex;align-items:center;border:2px solid #8a7040;border-radius:20px;overflow:hidden;background:#fff}.sgx .stp b{padding:5px 14px;font-size:16px}.sgx .stp i{font-style:normal;padding:5px 12px;background:#e9dcc0;font-weight:bold;font-size:18px}
.sgx .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sgx .cd{background:#2a2116;border:2px solid #6b5630;border-radius:10px;padding:8px 10px;color:#e9dcc0;font-size:13px}.sgx .cd b{display:block;font-size:15px;color:#ffe9a8}.sgx .cd.on{background:#f3e7c9;color:#1a140c;border-color:#ffd76a}.sgx .cd.on b{color:#7a1d10}
.sgx .cards.c2{grid-template-columns:1fr 1fr}.sgx .sec{font:bold 15px sans-serif;color:#ffe9a8;margin:12px 0 6px}
.sgx table.gl{width:100%;border-collapse:collapse;font-size:14px}.sgx .gl td,.sgx .gl th{border-bottom:1px solid #d9c9a0;padding:5px 6px;text-align:left}.sgx .gl tr.on td{background:#7a1d10;color:#fff;font-weight:bold}.sgx .gl .st{color:#c9a24a;letter-spacing:1px}.sgx .gl tr.on .st{color:#ffd76a}
.sgx .tabs{display:flex;gap:4px;margin-bottom:8px}.sgx .tabs span{flex:1;text-align:center;padding:7px;border-radius:8px 8px 0 0;background:#d9c9a0;font-weight:bold;font-size:14px}.sgx .tabs span.on{background:#7a1d10;color:#fff}
.sgx .sgg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sgx .sgcx{border:2px solid #c9b48a;border-radius:10px;padding:8px;background:#fff;font-size:14px;font-weight:bold}.sgx .sgcx small{display:block;font-weight:normal;font-size:12px;opacity:.7}.sgx .sgcx.on{border-color:#7a1d10;background:#fbe9d8;box-shadow:0 0 0 2px #7a1d10}
@media(max-width:700px){.sgx .cards,.sgx .sgg{grid-template-columns:1fr}.sgx .lv{min-width:0;width:100%}}</style>"""
def pills(a,sel): return ''.join('<button class="pc%s">%s%s</button>'%(' on' if x==sel else '','✓ ' if x==sel else '',x) for x in a)
cnt=lambda sel:'<div class="cards">'+''.join('<div class="cd%s"><b>%s%s</b>%s</div>'%(' on' if n==sel else '','◉ ' if n==sel else '○ ',n,d) for n,d in CNT)+'</div>'
bas=lambda sel:'<div class="cards c2">'+''.join('<div class="cd%s"><b>%s%s</b>%s</div>'%(' on' if n==sel else '','◉ ' if n==sel else '○ ',n,d) for n,d in [('場所ごとの目標は点にしない','ごほうび(評判・後援会・お金)だけ。今までどおり。'),('場所ごとの目標も点にする','果たすと やさしい 1 点・ふつう 2 点・むずかしい 4 点(推定)。点数勝負・部屋番付のときに効きます。')])+'</div>'
head='<div class="hd"><span class="no">1</span>勝負の形を選ぶ<small>親が決めます。子の画面にも出ます</small></div>'+TILES
tail='<div class="hd" style="margin-top:12px"><span class="no">2</span>始め方を選ぶ<small>下のボタン</small></div>'
lim='<div class="row"><span class="lv">期限</span>'+pills(['なし','5 年','10 年','20 年'],'')+'<span class="stp"><i>−</i><b>8 年</b><i>+</i></span></div>'
summ='<div class="sum">「十両優勝」に先に届いたほうが勝ち。期限 8 年(48 場所)。期限までにどちらも届かなければ、目標に近いほうの勝ち。</div>'
V={}
V[1]=head+'<div class="sumbox"><div class="hd2">選んだ形:<b>目標レース</b></div>'+''.join('<div class="row"><span class="lv">%s<small>%s</small></span>%s</div>'%(a,b,pills(c,SEL)) for a,b,c in G)+lim+summ+'</div>'+'<div class="sec">点の数え方</div>'+cnt('スカウトした力士だけ')+'<div class="sec">場所ごとの目標</div>'+bas('場所ごとの目標も点にする')+tail
rows=''.join('<tr class="%s"><td>%s %s</td><td class="st">%s</td><td>%s</td></tr>'%('on' if g==SEL else '','◉' if g==SEL else '○',g,'★'*(i+1)+'☆'*(3-i) if i<3 else '★★★★',b) for i,(a,b,c) in enumerate(G) for g in c)
V[2]=head+'<div class="sumbox"><div class="hd2">選んだ形:<b>目標レース</b></div><div style="max-height:260px;overflow:auto"><table class="gl"><tr><th>目標</th><th>むずかしさ</th><th>目安</th></tr>'+rows+'</table></div>'+lim+summ+'</div><div class="sumbox"><div class="row"><span class="lv">点の数え方</span>'+pills([x[0] for x in CNT],'スカウトした力士だけ')+'</div><div class="row"><span class="lv">場所ごとの目標</span>'+pills(['点にしない','点にする(推定)'],'点にする(推定)')+'</div><div class="sum" style="font-size:13px">スカウトした力士だけ:始めたあとに自分で口説いて入れた力士だけを数えます。</div></div>'+tail
V[3]=head+'<div class="sumbox"><div class="hd2">目標を選ぶ</div><div class="tabs">'+''.join('<span class="%s">%s<br><small style="font-weight:normal">%s</small></span>'%('on' if a=='ふつう' else '',a,b) for a,b,c in G)+'</div><div class="sgg">'+''.join('<div class="sgcx%s">%s<small>%s</small></div>'%(' on' if g==SEL else '',g,'目安 3〜6 年') for g in G[1][2])+'</div><div class="hd2" style="margin-top:10px">期限</div>'+lim+summ+'</div><div class="sec">点の数え方</div>'+cnt('スカウトした力士だけ')+'<div class="sec">場所ごとの目標</div>'+bas('場所ごとの目標も点にする')+tail
GAME="""<div class="pn" style="max-width:760px"><h2>今場所の目標<span class="sub">2027年 春場所</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
<div style="border:2px solid #b5391f;border-radius:8px;padding:8px 10px"><b style="color:#b5391f">高田川部屋(親・あなた)</b><div style="font-size:15px;margin:4px 0">部屋で 6 人勝ち越す<span class="tag" style="background:#c9a24a;color:#fff;border-radius:6px;padding:0 6px;margin-left:6px;font-size:12px">ふつう</span></div><div class="mute" style="font-size:13px">いま 4 人 勝ち越し・あと 2 人(9 日目)</div><div style="font-size:13px">果たすと:評判 +2・後援会 +25・40 万円・<b>2 点</b></div></div>
<div style="border:2px solid #2c5c8a;border-radius:8px;padding:8px 10px"><b style="color:#2c5c8a">玉ノ井部屋(子)</b><div style="font-size:15px;margin:4px 0">東白龍を勝ち越させる<span class="tag" style="background:#7a9a5a;color:#fff;border-radius:6px;padding:0 6px;margin-left:6px;font-size:12px">やさしい</span></div><div class="mute" style="font-size:13px">いま 5 勝 4 敗(9 日目)</div><div style="font-size:13px">果たすと:評判 +1・後援会 +10・10 万円・<b>1 点</b></div></div></div>
<p class="mute" style="font-size:12px;margin-top:6px">これまで:親 7 回中 5 回 果たした(3 場所続けて)/子 7 回中 4 回</p></div>"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in (1,2,3):
        for vw,suf in ((1180,''),(390,'_phone')):
            pg=b.new_page(viewport={'width':vw,'height':900})
            pg.goto('file://'+f);pg.wait_for_timeout(1200)
            pg.evaluate("(h)=>{localStorage.clear();UI.title=true;topMode('two');document.head.insertAdjacentHTML('beforeend',h[1]);const e=document.querySelector('.sbpick');e.classList.add('sgx');e.innerHTML=h[0];}",[V[n],CSS])
            pg.wait_for_timeout(300);el=pg.query_selector('.sbpick');el.screenshot(path=f'{out}/sg{n}{suf}.png');pg.close()
    pg=b.new_page(viewport={'width':820,'height':600});pg.goto('file://'+f);pg.wait_for_timeout(1200)
    pg.evaluate("(h)=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;document.body.innerHTML='<div id=\"app\" style=\"padding:12px\">'+h+'</div>';}",GAME)
    pg.query_selector('.pn').screenshot(path=f'{out}/sgm.png')
print('ok')
