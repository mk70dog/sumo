# v259 -> v260:平戸海・佐田の海・西ノ龍・琴櫻・琴勝峰・琴栄峰・阿炎・朝乃山・朝紅龍・朝翠龍・朝白龍・輝・竜電・湘南乃海・大辻・白鷹山・豪ノ山・高安・明生・豊昇龍の絵(ジェミニの絵を tools/restyle_bg.py で紺の背景・古紙の枠に)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=259;\nconst SAVE='sumoManager259',SAVE258", "const APPV=260;\nconst SAVE='sumoManager260',SAVE259='sumoManager259',SAVE258")
rep('[SAVE258,SAVE257', '[SAVE259,SAVE258,SAVE257')
rep('<title>Grand Sumo Manager v259', '<title>Grand Sumo Manager v260')
ui = open(os.path.join(here, 'pi260_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
