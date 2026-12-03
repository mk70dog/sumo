# v357 -> v358:二人相撲の「目標を選ぶ」の白い(クリーム色の)枠を、ほかと同じ暗い色に(ダルマさん「白い部分を他とおなじにする サンプル」→見本 samples/sgdark361_b_*→「b」)。中身は patches/sg361.css
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=357;\nconst SAVE='sumoManager357',SAVE356", "const APPV=358;\nconst SAVE='sumoManager358',SAVE357='sumoManager357',SAVE356")
rep('[SAVE356,SAVE355', '[SAVE357,SAVE356,SAVE355')
rep('<title>Grand Sumo Manager v357', '<title>Grand Sumo Manager v358')
css = open(os.path.join(here,'sg361.css'),encoding='utf-8').read()
rep('</body>\n</html>', '<style id="sg361">' + css + '</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
