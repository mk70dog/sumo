# v335 -> v336:画面の色と文字の形を固定し、選ぶ欄をなくす(ダルマさん 設定の写真「スキン 文字 を選択しているものに固定 選択を廃止」)。
# 画面の色=漆黒・金(urushik)、文字の形=Zen 丸ゴシック(maru)。localStorage の sumoSkin・sumoFont は見ない。設定の「画面の色(スキン)」「文字の形」の欄を出さない。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=335;\nconst SAVE='sumoManager335',SAVE334", "const APPV=336;\nconst SAVE='sumoManager336',SAVE335='sumoManager335',SAVE334")
rep('[SAVE334,SAVE333', '[SAVE335,SAVE334,SAVE333')
rep('<title>Grand Sumo Manager v335', '<title>Grand Sumo Manager v336')
rep("<p class=\"kaku mute\">画面の色・文字の形・GitHub の鍵・保存データ・不具合の報告・アプリの更新をまとめています。", "<p class=\"kaku mute\">GitHub の鍵・保存データ・不具合の報告・アプリの更新をまとめています。")
rep("保存データ・画面の色・文字の形・アプリの更新は、画面の上の「⚙ 設定」にまとめました。", "保存データ・アプリの更新は、画面の上の「⚙ 設定」にまとめました。")
js = """<script>/* v336 画面の色=漆黒・金、文字の形=Zen 丸ゴシックに固定(ダルマさん「選択を廃止」) */
skinNow=function(){return 'urushik';};fontNow=function(){return 'maru';};
skinPanel=function(){return '';};fontPanel=function(){return '';};
setSkin=function(){applySkin('urushik');render();};setFont=function(){applyFont('maru');render();};
try{applySkin('urushik');applyFont('maru');render();}catch(e){}
</script>
"""
rep('</body>\n</html>', js + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
