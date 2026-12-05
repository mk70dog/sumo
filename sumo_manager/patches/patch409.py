# v405 -> v406:力士タブの大部屋の絵を細く(見本 rb409a、ダルマさん 12-05「画像を細くする サンプル3段階」→「A」)
# ・最初の画面の左の帯(mn407_ui.js)を丈夫にした mn409_ui.js に差し替え(ダルマさん 12-05 20:19「アプリ更新や再起動後に前のバージョンの画面が出る」=iPad で古い形のまま出た)。
#   画面(#app)の変化を見張って直す・読み込み/表示のたびにも確かめる・:scope や … を使わない・エラーは sysLog に残す。
# 高さ clamp(150px,24vw,260px) → clamp(110px,17vw,190px)(iPad mini で 260 → 190)。見本の道具 tools/mkrb409samples.py
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=405;\nconst SAVE='sumoManager405',SAVE404", "const APPV=406;\nconst SAVE='sumoManager406',SAVE405='sumoManager405',SAVE404")
rep('[SAVE404,SAVE403', '[SAVE405,SAVE404,SAVE403')
rep('<title>Grand Sumo Manager v405', '<title>Grand Sumo Manager v406')
rep('.rkban{display:block;width:100%;height:clamp(150px,24vw,260px);', '.rkban{display:block;width:100%;height:clamp(110px,17vw,190px);')
old = open(os.path.join(here, 'mn407_ui.js'), encoding='utf-8').read()
new = open(os.path.join(here, 'mn409_ui.js'), encoding='utf-8').read()
rep('<script>' + old + '</script>', '<script>' + new + '</script>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
