# v240 -> v241:結果を伏せる(オン)で今日の取組をまだ見ていないとき、本場所の小タブを切り替えると中身がぼやけたまま理由が出なかった(ダルマさん「こうなる」)。
#  今日の結果以外のタブの上に「まだ見ていません」の知らせと「今日の結果へ」「全部の結果を見る」ボタンを出す(ぼかしは今までどおり)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=240;\nconst SAVE='sumoManager240',SAVE239", "const APPV=241;\nconst SAVE='sumoManager241',SAVE240='sumoManager240',SAVE239")
rep('[SAVE239,SAVE238', '[SAVE240,SAVE239,SAVE238')
rep('<title>Grand Sumo Manager v240', '<title>Grand Sumo Manager v241')
# 知らせを結果の欄のすぐ後ろに置く(v218 の wait() が後ろの欄に fzw を付けるので、知らせは fzw のときだけ見せる)
rep("const head=kids[0];head.insertAdjacentHTML('afterend','<div class=\"bsbar\">",
    "if(resP)resP.insertAdjacentHTML('afterend','<div class=\"bsnote'+(UI.bsec==='res'?' hid':'')+'\"><span>今日の取組の結果をまだ見ていません。見終わると、ここが見られます。</span><button class=\"btn sm\" onclick=\"bsGo(\\'res\\')\">今日の結果へ</button><button class=\"btn sm\" onclick=\"fzAll()\">全部の結果を見る</button></div>');\n const head=kids[0];head.insertAdjacentHTML('afterend','<div class=\"bsbar\">")
rep("window.bsGo=function(k){UI.bsec=k;", "window.bsGo=function(k){UI.bsec=k;document.querySelectorAll('.bsnote').forEach(e=>e.classList.toggle('hid',k==='res'));")
rep("'.bsbar{position:sticky;", "'.bsnote{display:none}.bsnote.fzw:not(.hid){display:flex;gap:8px;align-items:center;flex-wrap:wrap;filter:none!important;pointer-events:auto!important;user-select:auto!important;margin:0 0 8px;padding:10px 12px;border-radius:8px;border:1px solid #c9a24a;background:rgba(201,162,74,.15);font-size:14px;position:relative;z-index:3}'+\n '.bsbar{position:sticky;")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
