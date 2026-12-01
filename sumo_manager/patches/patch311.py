# v307 -> v308:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy308.json、元は data/src/oy26/extra/。入れた人:岩友=元碧山・清見潟=元栃煌山・三保ヶ関=元栃栄・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy308.json'), encoding='utf-8'))
rep("const APPV=307;\nconst SAVE='sumoManager307',SAVE306", "const APPV=308;\nconst SAVE='sumoManager308',SAVE307='sumoManager307',SAVE306")
rep('[SAVE306,SAVE305', '[SAVE307,SAVE306,SAVE305')
rep('<title>Grand Sumo Manager v307', '<title>Grand Sumo Manager v308')
rep('</body>\n</html>', '<script>/* v308 親方の絵(岩友=元碧山・清見潟=元栃煌山・三保ヶ関=元栃栄・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
