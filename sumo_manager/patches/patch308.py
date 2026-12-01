# v304 -> v305:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy305.json、元は data/src/oy26/extra/。入れた人:稲川=元普天王・若藤=元皇司・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy305.json'), encoding='utf-8'))
rep("const APPV=304;\nconst SAVE='sumoManager304',SAVE303", "const APPV=305;\nconst SAVE='sumoManager305',SAVE304='sumoManager304',SAVE303")
rep('[SAVE303,SAVE302', '[SAVE304,SAVE303,SAVE302')
rep('<title>Grand Sumo Manager v304', '<title>Grand Sumo Manager v305')
rep('</body>\n</html>', '<script>/* v305 親方の絵(稲川=元普天王・若藤=元皇司・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
