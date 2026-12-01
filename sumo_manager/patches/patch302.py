# v298 -> v299:親方の和服・全身の絵を足す(ダルマさんが Gemini で作り、年寄名と下の名前を添えて送った)。元の四股名で PIMGO に入れる。
# 絵は data/oy299.json、元は data/src/oy26/extra/。入れた人:浜風=元五城楼・佐渡ヶ嶽=元琴ノ若・
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy299.json'), encoding='utf-8'))
rep("const APPV=298;\nconst SAVE='sumoManager298',SAVE297", "const APPV=299;\nconst SAVE='sumoManager299',SAVE298='sumoManager298',SAVE297")
rep('[SAVE297,SAVE296', '[SAVE298,SAVE297,SAVE296')
rep('<title>Grand Sumo Manager v298', '<title>Grand Sumo Manager v299')
rep('</body>\n</html>', '<script>/* v299 親方の絵(浜風=元五城楼・佐渡ヶ嶽=元琴ノ若・) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
