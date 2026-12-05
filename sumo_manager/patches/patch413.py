# v409 -> v410:二人相撲で、どちらかが「次へ進む」を押したら、もう片方に知らせと右下の数え下げ(見本 cd418m1・cd417a。ダルマさん 12-05「1 a」)
# 中身は patches/cd417_ui.js。待つ時間のふつうを 10 分 → 5 分に(mpWaitMs・親の画面の「相手を待つ時間」・部屋日誌の文)。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=409;\nconst SAVE='sumoManager409',SAVE408", "const APPV=410;\nconst SAVE='sumoManager410',SAVE409='sumoManager409',SAVE408")
rep('[SAVE408,SAVE407', '[SAVE409,SAVE408,SAVE407')
rep('<title>Grand Sumo Manager v409', '<title>Grand Sumo Manager v410')
rep('function mpWaitMs(){const w=G&&G.mp&&G.mp.wait;if(w===0)return Infinity;return (w||10)*60*1000;}', 'function mpWaitMs(){const w=G&&G.mp&&G.mp.wait;if(w===0)return Infinity;return (w||5)*60*1000;}')
rep('(m.wait||10)', '(m.wait||5)', 2)
rep('const w=m.wait==null?10:m.wait;', 'const w=m.wait==null?5:m.wait;')
js = open(os.path.join(here, 'cd417_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
