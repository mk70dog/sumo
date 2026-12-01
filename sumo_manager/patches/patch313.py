# v309 -> v310:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy310.json、元は data/src/oy26/extra/。入れた人:陸奥=元霧島・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy310.json'), encoding='utf-8'))
rep("const APPV=309;\nconst SAVE='sumoManager309',SAVE308", "const APPV=310;\nconst SAVE='sumoManager310',SAVE309='sumoManager309',SAVE308")
rep('[SAVE308,SAVE307', '[SAVE309,SAVE308,SAVE307')
rep('<title>Grand Sumo Manager v309', '<title>Grand Sumo Manager v310')
rep('</body>\n</html>', '<script>/* v310 親方の絵(陸奥=元霧島・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
