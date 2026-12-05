# v408 -> v409:稽古タブの選んでいる所だけ藍色に(見本 kb414f → kb415h。ダルマさん 12-05「ブラウンの部分をトップページと同じ青にする」→「この先の予定はボタンのみ青」→「選択中のボタンのみ」→「h」)
# ・上の小さなタブ(.ktabs)の選んでいるもの:茶色(#3a2d1a)→ 藍色(18,32,58)。金の縁はそのまま。
# ・「この先の予定」:「いま」の週の札(.cwk.now)だけ藍色。本場所の札(.cwk.bs)のうすい赤はなくして、ほかの週と同じ色(本場所の最中は「いま」なので藍色)。
# 見本の道具 tools/mkkb412samples.py〜mkkb415samples.py
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=408;\nconst SAVE='sumoManager408',SAVE407", "const APPV=409;\nconst SAVE='sumoManager409',SAVE408='sumoManager408',SAVE407")
rep('[SAVE407,SAVE406', '[SAVE408,SAVE407,SAVE406')
rep('<title>Grand Sumo Manager v408', '<title>Grand Sumo Manager v409')
css = ('<style id="kb412">/* v409 稽古タブの選んでいる所だけ藍色(見本 kb415h) */'
  'html body .ktabs button.on{background:rgb(18,32,58)!important}'
  'html body .kcst .cwk.now{background:rgb(18,32,58)!important;opacity:1!important}'
  'html body .kcst .cwk.bs:not(.now){background:var(--paper)!important}'
  '</style>')
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
