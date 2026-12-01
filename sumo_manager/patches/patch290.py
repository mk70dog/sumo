# v286 -> v287:ジェミニの新しい絵(親方・おかみさん・スタッフ・タニマチ・後援会長・記者・商店街の人・かかりつけ医・場面 14 枚・力士 2 組目)を入れる(ダルマさん「実施」)。
# 絵は data/pic287.json(tools/mkpic287.py で作る)。前の絵は同じ場所で置きかえる(ファイルが大きくなりすぎないように)。JS は patches/pic290_ui.js。
import sys, os, re, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
def lit(name, end):
    i = s.index('const %s=' % name); j = s.index(end, i); return s[i:j+len(end)]
N = json.load(open(os.path.join(here, '..', 'data', 'pic287.json')))
rep("const APPV=286;\nconst SAVE='sumoManager286',SAVE285", "const APPV=287;\nconst SAVE='sumoManager287',SAVE286='sumoManager286',SAVE285")
rep('[SAVE285,SAVE284', '[SAVE286,SAVE285,SAVE284')
rep('<title>Grand Sumo Manager v286', '<title>Grand Sumo Manager v287')
J = lambda o: json.dumps(o, ensure_ascii=False)
o = lit('FACE', '};'); F = json.loads(o[len('const FACE='):-1]); F['oy'] = N['oy']; rep(o, 'const FACE=' + J(F) + ';')
o = lit('OKIMG', '];'); rep(o, 'const OKIMG=' + J(N['ok']) + ';')
o = lit('STF', '};'); rep(o, 'const STF=' + J({'ura': N['ura'], 'mg': N['mg'], 'tm': N['tm'], 'kai': N['kai'], 'ki': N['ki'], 'sh': N['sh']}) + ';')
o = lit('TRIMG', '};'); rep(o, 'const TRIMG=' + J(N['tr']) + ';')
o = lit('SCENE', '};'); rep(o, 'const SCENE=' + J(N['sc']) + ';')
o = lit('FACE2', '}};'); F2 = json.loads(o[len('const FACE2='):-1])
F2['zb'] += N['zb']; F2['sk'] += N['sk']
for i in range(3): F2['cm'][i] += N['cm'][i]
for k, v in N['fr'].items(): F2['fr'].setdefault(k, []).extend(v)
for k, v in N['frz'].items(): F2['frz'].setdefault(k, []).extend(v)
rep(o, 'const FACE2=' + J(F2) + ';')
rep('</body>\n</html>', open(os.path.join(here, 'pic290_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
