# v293 -> v294:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy294.json、元は data/src/oy26/extra/。入れた人:高田川=元安芸乃島・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy294.json'), encoding='utf-8'))
rep("const APPV=293;\nconst SAVE='sumoManager293',SAVE292", "const APPV=294;\nconst SAVE='sumoManager294',SAVE293='sumoManager293',SAVE292")
rep('[SAVE292,SAVE291', '[SAVE293,SAVE292,SAVE291')
rep('<title>Grand Sumo Manager v293', '<title>Grand Sumo Manager v294')
rep('</body>\n</html>', '<script>/* v294 親方の絵(高田川=元安芸乃島・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
