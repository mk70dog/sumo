# v355 -> v356:二人相撲の同期を Firebase Realtime Database でも(aslsk と共用の aslsk-sync。置き場所 /sumo/<ルーム鍵>/)。見本 samples/fbsync359_*。
# あわせて「親との通信不具合で新弟子が消える」を直す(子の決定をすぐ送る・親が先に進めたら新弟子を新しい週に移す)。中身は patches/fb359_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=355;\nconst SAVE='sumoManager355',SAVE354", "const APPV=356;\nconst SAVE='sumoManager356',SAVE355='sumoManager355',SAVE354")
rep('[SAVE354,SAVE353', '[SAVE355,SAVE354,SAVE353')
rep('<title>Grand Sumo Manager v355', '<title>Grand Sumo Manager v356')
FB="(typeof fbOn==='function'&&fbOn())"
rep("!mpTok()&&!MPT.mock", "!mpTok()&&!MPT.mock&&!"+FB, 5)
rep("(mpTok()||MPT.mock?'':", "(mpTok()||MPT.mock||"+FB+"?'':")
rep("⚙ 設定で GitHub の鍵を読み込んでください。", "⚙ 設定の「二人相撲の同期」でルーム鍵を入れるか、GitHub の鍵を読み込んでください。", 3)
js = open(os.path.join(here,'fb359_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
