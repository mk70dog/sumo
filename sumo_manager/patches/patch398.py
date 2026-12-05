# v394 -> v395:新弟子の「なじみ」(見本 nb398b、ダルマさん「親方が行った時だけ絆が深まる?」→ 案 →「わかりやすくバッチを表示する?」→ 見本 →「B」12-05)
# 誰が会いに行っても なじみ が深まる(親方 3・部屋付き親方 2・マネージャー 1。0=まだ・1〜2=顔見知り・3〜5=通って少し・6〜=打ち解けた)。
# 決まりやすさ:親方のほか、部屋付き親方 +3/+2/+1%・マネージャー +2/+1%(合わせて +6% まで)。部屋付き親方が行くと、ほかの部屋の関心が 1〜3 下がる。数字は推定。
# 札の「今の力」の上に なじみ の行、会いに行った窓に なじみ と家族・本人とのようす。画面は patches/nj398_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=394;\nconst SAVE='sumoManager394',SAVE393", "const APPV=395;\nconst SAVE='sumoManager395',SAVE394='sumoManager394',SAVE393")
rep('[SAVE393,SAVE392', '[SAVE394,SAVE393,SAVE392')
rep('<title>Grand Sumo Manager v394', '<title>Grand Sumo Manager v395')
js = open(os.path.join(here, 'nj398_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
