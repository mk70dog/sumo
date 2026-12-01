# v314 -> v315:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy315.json、元は data/src/oy26/extra/。入れた人:不知火=元若荒雄・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy315.json'), encoding='utf-8'))
rep("const APPV=314;\nconst SAVE='sumoManager314',SAVE313", "const APPV=315;\nconst SAVE='sumoManager315',SAVE314='sumoManager314',SAVE313")
rep('[SAVE313,SAVE312', '[SAVE314,SAVE313,SAVE312')
rep('<title>Grand Sumo Manager v314', '<title>Grand Sumo Manager v315')
rep('</body>\n</html>', '<script>/* v315 親方の絵(不知火=元若荒雄・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
