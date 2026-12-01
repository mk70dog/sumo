# v302 -> v303:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy303.json、元は data/src/oy26/extra/。入れた人:佐ノ山=元千代の国・谷川=元北勝力・九重=元千代大海・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy303.json'), encoding='utf-8'))
rep("const APPV=302;\nconst SAVE='sumoManager302',SAVE301", "const APPV=303;\nconst SAVE='sumoManager303',SAVE302='sumoManager302',SAVE301")
rep('[SAVE301,SAVE300', '[SAVE302,SAVE301,SAVE300')
rep('<title>Grand Sumo Manager v302', '<title>Grand Sumo Manager v303')
rep('</body>\n</html>', '<script>/* v303 親方の絵(佐ノ山=元千代の国・谷川=元北勝力・九重=元千代大海・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
