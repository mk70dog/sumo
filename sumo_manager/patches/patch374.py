# v370 -> v371:力士の札「能力・状態」タブを見やすく(ダルマさん「能力 状態が分かりにくく見づらい」→ 見本 scr11a・scr11b →「a」12-04)
# 上にひと目でわかる札 7 つ(調子・疲労・気力・けが・信頼・総合・素質)、下を小さいタブ 4 つ(いま/能力/育て方/くらし)に分ける。型づくりの欄の崩れも直す。
# 画面は patches/rs374_ui.js(MODE='tab')。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=370;\nconst SAVE='sumoManager370',SAVE369", "const APPV=371;\nconst SAVE='sumoManager371',SAVE370='sumoManager370',SAVE369")
rep('[SAVE369,SAVE368', '[SAVE370,SAVE369,SAVE368')
rep('<title>Grand Sumo Manager v370', '<title>Grand Sumo Manager v371')
js = open(os.path.join(here, 'rs374_ui.js'), encoding='utf-8').read().replace('__MODE__', 'tab')
rep('</body>\n</html>', '<script>/* v371 */' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
