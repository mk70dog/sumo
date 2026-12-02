# v337 -> v338:稽古タブの「部屋の育つ環境」を「力士が育つ環境」にして、わかりやすくする(見本 env1。ダルマさん「env1 部屋の育つ環境 力士が育つ環境?」)。中身は patches/ev341_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=337;\nconst SAVE='sumoManager337',SAVE336", "const APPV=338;\nconst SAVE='sumoManager338',SAVE337='sumoManager337',SAVE336")
rep('[SAVE336,SAVE335', '[SAVE337,SAVE336,SAVE335')
rep('<title>Grand Sumo Manager v337', '<title>Grand Sumo Manager v338')
a = s.index("const panel=V===1?'<div class=\"pn\"><h2>部屋の育つ環境")
end = "下がります。</p></div>'"
b = s.index(end, a) + len(end)
s = s[:a] + "const panel=V===1?envPanel1(p,e,low,L,envParts,envTot)" + s[b:]
rep("full.indexOf('<div class=\"pn\"><h2>部屋の育つ環境')", "full.indexOf('<div class=\"pn ev1\"><h2>力士が育つ環境')")
rep('</body>\n</html>', open(os.path.join(here, 'ev341_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
