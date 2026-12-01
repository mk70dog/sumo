# v305 -> v306:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy306.json、元は data/src/oy26/extra/。入れた人:片男波=元玉春日・春日野=元栃乃和歌・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy306.json'), encoding='utf-8'))
rep("const APPV=305;\nconst SAVE='sumoManager305',SAVE304", "const APPV=306;\nconst SAVE='sumoManager306',SAVE305='sumoManager305',SAVE304")
rep('[SAVE304,SAVE303', '[SAVE305,SAVE304,SAVE303')
rep('<title>Grand Sumo Manager v305', '<title>Grand Sumo Manager v306')
rep('</body>\n</html>', '<script>/* v306 親方の絵(片男波=元玉春日・春日野=元栃乃和歌・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
