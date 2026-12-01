# v306 -> v307:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy307.json、元は data/src/oy26/extra/。入れた人:竹縄=元栃乃洋・二十山=元栃乃花・富士ヶ根=元大善・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy307.json'), encoding='utf-8'))
rep("const APPV=306;\nconst SAVE='sumoManager306',SAVE305", "const APPV=307;\nconst SAVE='sumoManager307',SAVE306='sumoManager306',SAVE305")
rep('[SAVE305,SAVE304', '[SAVE306,SAVE305,SAVE304')
rep('<title>Grand Sumo Manager v306', '<title>Grand Sumo Manager v307')
rep('</body>\n</html>', '<script>/* v307 親方の絵(竹縄=元栃乃洋・二十山=元栃乃花・富士ヶ根=元大善・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
