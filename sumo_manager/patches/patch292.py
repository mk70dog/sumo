# v288 -> v289:本物の親方 26 人の絵を、背広・胸から上から、和服・全身の新しい作風に置きかえる(ダルマさん「実施」)。
# 絵は data/oy289.json(tools/mkoy289.py。元は data/src/oy26/done/、依頼書 docs/gemini_oyakata26.txt)。
# 前の絵は同じ場所で置きかえる(PIMGO の 25 人と、元宝富士=桐山親方の PIMG['桐山'])。小さな枠は上の端から切り抜く。
import sys, os, re, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy289.json'), encoding='utf-8'))
rep("const APPV=288;\nconst SAVE='sumoManager288',SAVE287", "const APPV=289;\nconst SAVE='sumoManager289',SAVE288='sumoManager288',SAVE287")
rep('[SAVE287,SAVE286', '[SAVE288,SAVE287,SAVE286')
rep('<title>Grand Sumo Manager v288', '<title>Grand Sumo Manager v289')
j = s.index('const PIMG={'); P = json.loads(s[j+11:s.index('}', j)+1])
rep('"桐山": "' + P['桐山'] + '"', '"桐山": "' + N['宝富士'] + '"')
done = 1
for k, v in N.items():
    if k == '宝富士': continue
    m = re.search(r'"' + re.escape(k) + r'": "(data:image[^"]+)"', s[s.index('const PIMGO='):])
    old = '"%s": "%s"' % (k, m.group(1))
    rep(old, '"%s": "%s"' % (k, v)); done += 1
print('置きかえ', done)
rep('</body>\n</html>', '<style>/* v289 本物の親方も全身の絵になったので、小さな枠は上の端から */.pih{height:56px;object-fit:cover;object-position:center top}.dpbig img,.dprow img,.kmi{object-position:center top}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
