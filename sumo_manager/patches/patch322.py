# v318 -> v319:独立する親方の札に「詳細」(見本 dd4。ダルマさん「詳しく 詳細に変更」「親方のスキルを追加」「同郷 出身校など」→「実施」)。
# 札を div にして右下に「詳細」ボタン。詳細の窓・親方の能力・ついて来る見込みの新しい決め方は patches/dd322_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=318;\nconst SAVE='sumoManager318',SAVE317", "const APPV=319;\nconst SAVE='sumoManager319',SAVE318='sumoManager318',SAVE317")
rep('[SAVE317,SAVE316', '[SAVE318,SAVE317,SAVE316')
rep('<title>Grand Sumo Manager v318', '<title>Grand Sumo Manager v319')
rep("""L.map(x=>'<button class="hcard" onclick="dokSheet(\\''+x.n+'\\')">""", """L.map(x=>'<div class="hcard dd" role="button" onclick="dokSheet(\\''+x.n+'\\')">""")
rep("""内弟子の候補 '+dokWs(x).length+' 人</div></button>').join('')""", """内弟子の候補 '+dokWs(x).length+' 人</div><button class="ddb" onclick="event.stopPropagation();dokDet(\\''+x.n+'\\',0)">詳細</button></div>').join('')""")
rep('押すと詳しい説明と、連れて行く内弟子を選ぶ画面が出ます。', '札を押すと連れて行く内弟子を選ぶ画面が、「詳細」を押すと親方の能力と内弟子の候補のくわしい情報が出ます。')
rep('</body>\n</html>', open(os.path.join(here, 'dd322_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
