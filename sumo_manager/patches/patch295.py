# v291 -> v292:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy292.json、元は data/src/oy26/extra/。入れた人:立浪=元旭豊・玉ノ井=元栃東・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy292.json'), encoding='utf-8'))
rep("const APPV=291;\nconst SAVE='sumoManager291',SAVE290", "const APPV=292;\nconst SAVE='sumoManager292',SAVE291='sumoManager291',SAVE290")
rep('[SAVE290,SAVE289', '[SAVE291,SAVE290,SAVE289')
rep('<title>Grand Sumo Manager v291', '<title>Grand Sumo Manager v292')
rep('</body>\n</html>', '<script>/* v292 親方の絵(立浪=元旭豊・玉ノ井=元栃東・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
