# v297 -> v298:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy298.json、元は data/src/oy26/extra/。入れた人:式秀=元北桜・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy298.json'), encoding='utf-8'))
rep("const APPV=297;\nconst SAVE='sumoManager297',SAVE296", "const APPV=298;\nconst SAVE='sumoManager298',SAVE297='sumoManager297',SAVE296")
rep('[SAVE296,SAVE295', '[SAVE297,SAVE296,SAVE295')
rep('<title>Grand Sumo Manager v297', '<title>Grand Sumo Manager v298')
rep('</body>\n</html>', '<script>/* v298 親方の絵(式秀=元北桜・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
