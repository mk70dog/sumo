# 影響する場所の洗い出し(v481。ダルマさん「今回のようなバグはクロードのチェックでは見つけられない?」→「実施」)
# 仕組みを変えるときは、変える前の値を読んでいる場所を本体の中から全部さがして、一つずつ確かめる。
# usage: python3 tools/impact.py sumo_manager_vNN.html 'G.tmp.away' 'awW' ...
# 出力:見つかった場所ごとに、いちばん近い前の「/* vNNN …」の印(どの版で入ったか)と前後の文字。
import sys, re
f = sys.argv[1]; pats = sys.argv[2:]
s = open(f, encoding='utf-8').read()
s = re.sub(r'data:[^"\')\s]{200,}', 'D', s)  # 絵の中身は飛ばす
vers = [(m.start(), m.group(1)) for m in re.finditer(r'/\*\s*(v\d+)', s)]
def ver(i):
    v = '?'
    for p, n in vers:
        if p > i: break
        v = n
    return v
for pat in pats:
    hits = [m.start() for m in re.finditer(re.escape(pat), s)]
    print('==== %s : %d か所' % (pat, len(hits)))
    for i in hits:
        a = s[max(0, i - 70):i + 90].replace('\n', ' ')
        print('  [%s] …%s…' % (ver(i), a))
