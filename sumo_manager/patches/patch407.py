# v403 -> v404:最初の画面を見本 mn407c3(藍色の左の帯)に・部屋の画面の上の段に「アプリを更新」(ダルマさん 12-05「C3」「設定に右にアプリ更新を追加」)
# 最初の画面は patches/mn407_ui.js(render の後でまとめ直す)。見本は tools/mkmn406samples.py・mkmn407samples.py
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=403;\nconst SAVE='sumoManager403',SAVE402", "const APPV=404;\nconst SAVE='sumoManager404',SAVE403='sumoManager403',SAVE402")
rep('[SAVE402,SAVE401', '[SAVE403,SAVE402,SAVE401')
rep('<title>Grand Sumo Manager v403', '<title>Grand Sumo Manager v404')
# 部屋の画面の上の段:「⚙ 設定」の右に「アプリを更新」(新しい版があるときは「v○○ に更新」)
rep("""<button class="hbtn gear" onclick="go(\\'sys\\')">⚙ 設定</button><button class="hbtn" onclick="saveNow()">保存</button>""",
    """<button class="hbtn gear" onclick="go(\\'sys\\')">⚙ 設定</button>'+(UI.upd?'<button class="hbtn hupd new" onclick="askUpd()">v'+UI.upd.v+' に更新</button>':'<button class="hbtn hupd" onclick="checkUpd(1)"><span class="hu1">アプリを更新(v'+APPV+')</span><span class="hu2">更新</span></button>')+'<button class="hbtn" onclick="saveNow()">保存</button>""")
rep('.hbtn.gear{font-size:15px}', '.hbtn.gear{font-size:15px}.hbtn.hupd.new{border-color:#e7c165;color:#f6d77a;background:rgba(231,193,101,.15)}')
js = open(os.path.join(here, 'mn407_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
