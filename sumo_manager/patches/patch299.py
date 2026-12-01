# v295 -> v296:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy296.json、元は data/src/oy26/extra/。入れた人:芝田山=元大乃国・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy296.json'), encoding='utf-8'))
rep("const APPV=295;\nconst SAVE='sumoManager295',SAVE294", "const APPV=296;\nconst SAVE='sumoManager296',SAVE295='sumoManager295',SAVE294")
rep('[SAVE294,SAVE293', '[SAVE295,SAVE294,SAVE293')
rep('<title>Grand Sumo Manager v295', '<title>Grand Sumo Manager v296')
rep('</body>\n</html>', '<script>/* v296 親方の絵(芝田山=元大乃国・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
