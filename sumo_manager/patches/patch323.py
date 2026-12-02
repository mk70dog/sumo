# v319 -> v320:保存データをファイルで書き出す・読み込む(見本 sv1・svc・svt。ダルマさん「1」)。中身は patches/sv323_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=319;\nconst SAVE='sumoManager319',SAVE318", "const APPV=320;\nconst SAVE='sumoManager320',SAVE319='sumoManager319',SAVE318")
rep('[SAVE318,SAVE317', '[SAVE319,SAVE318,SAVE317')
rep('<title>Grand Sumo Manager v319', '<title>Grand Sumo Manager v320')
rep('保存データの書き出し・読み込みは、ゲームを始めてから「⚙ 設定」で行えます。', '保存データのファイルの読み込みは「⚙ 設定」の「保存データ」から。')
rep('</body>\n</html>', open(os.path.join(here, 'sv323_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
