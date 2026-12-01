# v283 -> v284:本場所の画面にけがの知らせ(見本 kg1)と明日の一番の札(見本 ad1、勝ち目は fight() を試して数える)。けがの記録に原因を残す。JS は patches/kg287_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=283;\nconst SAVE='sumoManager283',SAVE282", "const APPV=284;\nconst SAVE='sumoManager284',SAVE283='sumoManager283',SAVE282")
rep('[SAVE282,SAVE281', '[SAVE283,SAVE282,SAVE281')
rep('<title>Grand Sumo Manager v283', '<title>Grand Sumo Manager v284')
rep("+L.map(e=>esc(ijLabel(e))+' '+e.p+'('+['','軽','中','重'][e.s]+(e.est?'・推定':'')+')').join('<br>')", "+L.map(e=>esc(ijLabel(e))+' '+e.p+'('+['','軽','中','重'][e.s]+(e.est?'・推定':'')+')'+(e.src?'・'+esc(e.src):'')+(e.c&&e.c.length?'<br>&nbsp;原因:'+e.c.map(esc).join('/'):'')).join('<br>')")
rep('</body>\n</html>', open(os.path.join(here, 'kg287_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
