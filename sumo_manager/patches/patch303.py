# v299 -> v300:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy300.json、元は data/src/oy26/extra/。入れた人:尾車=元琴恵光・荒磯=元琴勇輝・粂川=元琴稲妻・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy300.json'), encoding='utf-8'))
rep("const APPV=299;\nconst SAVE='sumoManager299',SAVE298", "const APPV=300;\nconst SAVE='sumoManager300',SAVE299='sumoManager299',SAVE298")
rep('[SAVE298,SAVE297', '[SAVE299,SAVE298,SAVE297')
rep('<title>Grand Sumo Manager v299', '<title>Grand Sumo Manager v300')
rep('</body>\n</html>', '<script>/* v300 親方の絵(尾車=元琴恵光・荒磯=元琴勇輝・粂川=元琴稲妻・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
