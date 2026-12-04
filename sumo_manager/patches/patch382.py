# v378 -> v379:番付表を本物の紙の番付の形に(ダルマさん「番付表をこのスタイルにする サンプル」→ 見本 scr13a・scr13b →「b」12-04)
# 段ごとのタブのまま、白い紙・黒い縦書き。右半分が東・左半分が西、外側が上位、真ん中に蒙御免。各列は 地位(続きは「同」)・出身地・四股名・成績。
# 自分の部屋は朱。読める大きさで折り返す(幕内は 1 段)。画面は patches/bz381_ui.js(MODE='div')
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=378;\nconst SAVE='sumoManager378',SAVE377", "const APPV=379;\nconst SAVE='sumoManager379',SAVE378='sumoManager378',SAVE377")
rep('[SAVE377,SAVE376', '[SAVE378,SAVE377,SAVE376')
rep('<title>Grand Sumo Manager v378', '<title>Grand Sumo Manager v379')
js = open(os.path.join(here, 'bz381_ui.js'), encoding='utf-8').read().replace('__MODE__', 'div')
rep('</body>\n</html>', '<script>/* v379 */' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
