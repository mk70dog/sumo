# v313 -> v314:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy314.json、元は data/src/oy26/extra/。入れた人:阿武松=元大道・追手風=元大翔山・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy314.json'), encoding='utf-8'))
rep("const APPV=313;\nconst SAVE='sumoManager313',SAVE312", "const APPV=314;\nconst SAVE='sumoManager314',SAVE313='sumoManager313',SAVE312")
rep('[SAVE312,SAVE311', '[SAVE313,SAVE312,SAVE311')
rep('<title>Grand Sumo Manager v313', '<title>Grand Sumo Manager v314')
rep('</body>\n</html>', '<script>/* v314 親方の絵(阿武松=元大道・追手風=元大翔山・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
