# v399 -> v400:マネージャーも取り合いに(ダルマさん「マネージャーも実施する」12-05)。v399 の部品 st402_ui.js を mg403_ui.js(マネージャー対応)に置きかえる
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=399;\nconst SAVE='sumoManager399',SAVE398", "const APPV=400;\nconst SAVE='sumoManager400',SAVE399='sumoManager399',SAVE398")
rep('[SAVE398,SAVE397', '[SAVE399,SAVE398,SAVE397')
rep('<title>Grand Sumo Manager v399', '<title>Grand Sumo Manager v400')
old = open(os.path.join(here, 'st402_ui.js'), encoding='utf-8').read()
new = open(os.path.join(here, 'mg403_ui.js'), encoding='utf-8').read()
rep('<script>' + old + '</script>', '<script>' + new + '</script>')
rep("'</tr><tr><td>'+(o.st?'話した回数':'なじみ')+'</td>'+T.map(z=>'<td>'+z.nj+'</td>').join('')+'</tr><tr><td>'+(o.st?'迎える支度':'支度金の条件')+'</td>'+T.map(z=>'<td>'+['ふつう','手厚く','最高'][z.lv]+'</td>')",
    "'</tr><tr><td>'+(o.st?'話した回数':'なじみ')+'</td>'+T.map(z=>'<td>'+z.nj+'</td>').join('')+'</tr><tr><td>'+(o.mg?'給与の条件':o.st?'迎える支度':'支度金の条件')+'</td>'+T.map(z=>'<td>'+(o.mg?['今のまま','2 割増し','5 割増し']:['ふつう','手厚く','最高'])[z.lv]+'</td>')")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
