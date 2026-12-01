# v301 -> v302:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy302.json、元は data/src/oy26/extra/。入れた人:振分=元妙義龍・山科=元豊響・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy302.json'), encoding='utf-8'))
rep("const APPV=301;\nconst SAVE='sumoManager301',SAVE300", "const APPV=302;\nconst SAVE='sumoManager302',SAVE301='sumoManager301',SAVE300")
rep('[SAVE300,SAVE299', '[SAVE301,SAVE300,SAVE299')
rep('<title>Grand Sumo Manager v301', '<title>Grand Sumo Manager v302')
rep('</body>\n</html>', '<script>/* v302 親方の絵(振分=元妙義龍・山科=元豊響・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
