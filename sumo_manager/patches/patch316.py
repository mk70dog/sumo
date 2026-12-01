# v312 -> v313:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy313.json、元は data/src/oy26/extra/。入れた人:千賀ノ浦=元里山・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy313.json'), encoding='utf-8'))
rep("const APPV=312;\nconst SAVE='sumoManager312',SAVE311", "const APPV=313;\nconst SAVE='sumoManager313',SAVE312='sumoManager312',SAVE311")
rep('[SAVE311,SAVE310', '[SAVE312,SAVE311,SAVE310')
rep('<title>Grand Sumo Manager v312', '<title>Grand Sumo Manager v313')
rep('</body>\n</html>', '<script>/* v313 親方の絵(千賀ノ浦=元里山・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
