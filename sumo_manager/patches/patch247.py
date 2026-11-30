# v243 -> v244:全画面の再生で観客席を左右に広げ(見本 ws2)、東西の力士の札を重ねる(見本 wc1)。ダルマさん「両サイドをワイドにする サンプル3」→「ws2 重ねて左右に東西の力士の札を置く サンプル3」→「1」。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=243;\nconst SAVE='sumoManager243',SAVE242", "const APPV=244;\nconst SAVE='sumoManager244',SAVE243='sumoManager243',SAVE242")
rep('[SAVE242,SAVE241', '[SAVE243,SAVE242,SAVE241')
rep('<title>Grand Sumo Manager v243', '<title>Grand Sumo Manager v244')
ui = open(os.path.join(here, 'wc244_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
