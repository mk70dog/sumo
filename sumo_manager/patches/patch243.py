# v239 -> v240:本場所と取組の見せ方をまとめて直す(ダルマさん「実施」。見本 s241_*)。
#  ① 場内:両サイドと上下を広げる・観客を少し大きく・土俵だまり・審判 5 人(正面に審判長、東西に 1 人ずつ、向正面に 2 人=東寄りは時計係)・呼出(東西、推定)・放送席を両サイド(推定)・東西の札(極太)。
#     審判の位置は東京スポーツ「秀ノ山親方・がぶりトーク」より。
#  ② 軍配:ひょうたん型・黒塗り・紫の房(案 1)。③ 力士の名札:極太の字(案 1)。
#  ④ 勝敗掲示板(テレビの形)を土俵の上に。いま見ている一番は金の枠、終わると勝った方がオレンジ・決まり手・勝ち負けの数。
#  ⑤ 土俵を真ん中に(掲示板 → 土俵 → 実況)。⑥ 結果の札の「▶ 土俵で見る」はその場で広げて再生。⑦ 自動再生をやめる。
#  ⑧ 注目選手の取組を大きな札で上に。⑨ 星取表(新聞の形)に幕下・三段目・序二段・序ノ口。⑩ 掲示板の幕内・東西・勝敗を極太の字。
#  ⑪ 字体に入っていない字(猫など)だけ太い字体で描く。⑫ 稽古のおすすめを押すと「✓ いまの稽古」と知らせ。⑬ 本場所タブを小さなタブで分ける。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=239;\nconst SAVE='sumoManager239',SAVE238", "const APPV=240;\nconst SAVE='sumoManager240',SAVE239='sumoManager239',SAVE238")
rep('[SAVE238,SAVE237', '[SAVE239,SAVE238,SAVE237')
rep('<title>Grand Sumo Manager v239', '<title>Grand Sumo Manager v240')
# ⑦ 自動再生をやめる
rep("let dhBig=-1;ob.forEach((x,i)=>{if(dhBig<0&&x.b.big)dhBig=i;});", "let dhBig=-1;")
# ② 軍配
rep('<line x1="0" y1="8" x2="-8" y2="2" stroke="#5a3a1a" stroke-width="3"/><ellipse rx="9" ry="7" fill="#1d1d1d" stroke="#c9a24a" stroke-width="2.5"/>',
    '<line x1="0" y1="9" x2="-9" y2="3" stroke="#3a2410" stroke-width="3"/><path d="M0,-12 C6,-12 7,-7 4,-4 C10,-2 11,8 0,10 C-11,8 -10,-2 -4,-4 C-7,-7 -6,-12 0,-12Z" fill="#2a1a10" stroke="#d4a838" stroke-width="2"/><circle cy="3" r="3.2" fill="none" stroke="#d4a838" stroke-width="1.2"/><path d="M-9,3 q-3,6 -1,11 M-9,3 q0,7 3,11" stroke="#7b3fa0" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
# ③ 名札:極太の字(svg の text は inherit!important なので、text に直接 important を付ける)
rep("const w=[...String(nm)].length*12.5+14;", "const w=[...String(nm)].length*14+16;")
rep('<text y="3" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">\'+esc(nm)',
    '<text y="4" text-anchor="middle" font-size="13" fill="#fff" style="font-family:Dela,sans-serif!important;font-weight:400!important">\'+esc(nm)')
# ⑨ 星取表のタブに幕下以下の各段
rep("""(st.v==='news'?'<b class="'+(st.d===9?'on':'')+'" onclick="hsSet(\\'d\\',9)">幕下以下(部屋の力士)</b>':'')""",
    """(st.v==='news'?[[2,'幕下'],[3,'三段目'],[4,'序二段'],[5,'序ノ口'],[9,'部屋の幕下以下']].map(x=>'<b class="'+(st.d===x[0]?'on':'')+'" onclick="hsSet(\\'d\\','+x[0]+')">'+x[1]+'</b>').join(''):'')""")
rep("if(st.v==='board'){if(st.d===9)st.d=0;", "if(st.v==='board'){if(st.d>1)st.d=0;")
rep("window.hsSet=function(k,v){const st=S();st[k]=v;if(k==='d'&&v===9)st.v='news';", "window.hsSet=function(k,v){const st=S();st[k]=v;if(k==='d'&&v>1)st.v='news';")
rep("window.hsJump=function(){const e=document.getElementById('hsP');if(e)e.scrollIntoView({behavior:'smooth',block:'start'});};",
    "window.hsJump=function(){if(typeof bsGo==='function'&&document.querySelector('[data-bs=\"hs\"]')){bsGo('hs');return;}const e=document.getElementById('hsP');if(e)e.scrollIntoView({behavior:'smooth',block:'start'});};")

JS = open(__file__.replace('patch243.py', 'patch243_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + JS + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
