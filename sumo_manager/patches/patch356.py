# v352 -> v353:新弟子の名前を豊かに(名字 約 520・下の名前 約 500・出身地・外国は国ごと)。中身は patches/nm356_ui.js、データは data/names356.json
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=352;\nconst SAVE='sumoManager352',SAVE351", "const APPV=353;\nconst SAVE='sumoManager353',SAVE352='sumoManager352',SAVE351")
rep('[SAVE351,SAVE350', '[SAVE352,SAVE351,SAVE350')
rep('<title>Grand Sumo Manager v352', '<title>Grand Sumo Manager v353')
data = open(os.path.join(here,'..','data','names356.json'), encoding='utf-8').read()
js = open(os.path.join(here, 'nm356_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>var NAMES356=' + data + ';\n' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
