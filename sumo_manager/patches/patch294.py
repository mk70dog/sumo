# v290 -> v291:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy291.json、元は data/src/oy26/extra/。入れた人:高崎=元金開山・中立=元小城錦・出羽海=元小城ノ花・枝川=元蒼樹山・時津風=元土佐豊・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy291.json'), encoding='utf-8'))
rep("const APPV=290;\nconst SAVE='sumoManager290',SAVE289", "const APPV=291;\nconst SAVE='sumoManager291',SAVE290='sumoManager290',SAVE289")
rep('[SAVE289,SAVE288', '[SAVE290,SAVE289,SAVE288')
rep('<title>Grand Sumo Manager v290', '<title>Grand Sumo Manager v291')
rep('</body>\n</html>', '<script>/* v291 親方の絵(高崎=元金開山・中立=元小城錦・出羽海=元小城ノ花・枝川=元蒼樹山・時津風=元土佐豊・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
