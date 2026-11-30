# v244 -> v245:全画面の再生の東西の札を小さく(ダルマさん「札を小さくする サンプル3」→ 見本 sm1〜sm3(`tools/mksmsamples.py`)→「3」)。
#   上の隅に横長の小さな札:左に絵、右に東西・四股名・番付・成績(部屋は省く)。懸賞の札に重ならないよう上から 11%。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=244;\nconst SAVE='sumoManager244',SAVE243", "const APPV=245;\nconst SAVE='sumoManager245',SAVE244='sumoManager244',SAVE243")
rep('[SAVE243,SAVE242', '[SAVE244,SAVE243,SAVE242')
rep('<title>Grand Sumo Manager v244', '<title>Grand Sumo Manager v245')
rep("""+'<div class="sd">'+side+'</div><div class="nm">'+esc(r.n)+'</div><div class="ln">'+esc(r.rkS||'')+'<br>'+esc(h?h.n:'')+'<br><b>'+recTo(id)+'</b></div></div>';}""",
    """+'<div class="tx"><div class="sd">'+side+'</div><div class="nm">'+esc(r.n)+'</div><div class="ln">'+esc(r.rkS||'')+'<br><b>'+recTo(id)+'</b></div></div></div>';}""")
css = '<style>/* v245 東西の札を小さく(見本 sm3):上の隅に横長 */#fsov .wcc{width:13%;padding:5px 6px;top:11%;transform:none;display:flex;gap:6px;align-items:center;text-align:left}#fsov .wcc img,#fsov .wcc .noimg{width:38%;margin:0;flex:none}#fsov .wcc .noimg{font-size:22px}#fsov .wcc .tx{flex:1;min-width:0}#fsov .wcc .nm{font-size:clamp(11px,1.35vw,16px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#fsov .wcc .ln{font-size:clamp(9px,.95vw,11px)}#fsov .wcc .sd{font-size:10px;padding:0 5px}</style>\n'
rep('</body>\n</html>', css + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
