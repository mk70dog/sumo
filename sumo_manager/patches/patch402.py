# v398 -> v399:部屋付き親方の取り合い・移籍の申し入れ(見本 st402、ダルマさん「実施」12-05)。中身は patches/st402_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=398;\nconst SAVE='sumoManager398',SAVE397", "const APPV=399;\nconst SAVE='sumoManager399',SAVE398='sumoManager398',SAVE397")
rep('[SAVE397,SAVE396', '[SAVE398,SAVE397,SAVE396')
rep('<title>Grand Sumo Manager v398', '<title>Grand Sumo Manager v399')
# 取り合いの結果の窓は新弟子と同じ形(st のときは表を部屋付き親方向けの言葉に)
rep("'</tr><tr><td>なじみ</td>'+T.map(z=>'<td>'+z.nj+'</td>').join('')+'</tr><tr><td>支度金の条件</td>'", "'</tr><tr><td>'+(o.st?'話した回数':'なじみ')+'</td>'+T.map(z=>'<td>'+z.nj+'</td>').join('')+'</tr><tr><td>'+(o.st?'迎える支度':'支度金の条件')+'</td>'")
rep("(function(){const H=G.heya[ME()];const t=H&&H.tori;return t?", "(function(){const H=G.heya[ME()];const t=H&&(o.st?H.stori:H.tori);return o.xf?'':t?")
js = open(os.path.join(here, 'st402_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
