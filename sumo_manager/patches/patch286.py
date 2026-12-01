# v282 -> v283:スキンは「漆黒・金」「漆黒・銀」の 2 つだけ。始めは漆黒・金(ダルマさん「スキン 漆黒 金 漆黒 銀 2種類にする デフォルト 黒きん」→ 見本 sk2_kin/sk2_gin →「実施」)。
# ほかのスキンを選んでいた端末は、開いたときに漆黒・金になる(SKINS は class を外すために残す)。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=282;\nconst SAVE='sumoManager282',SAVE281", "const APPV=283;\nconst SAVE='sumoManager283',SAVE282='sumoManager282',SAVE281")
rep('[SAVE281,SAVE280', '[SAVE282,SAVE281,SAVE280')
rep('<title>Grand Sumo Manager v282', '<title>Grand Sumo Manager v283')
rep("function skinNow(){try{return localStorage.getItem('sumoSkin')||'std';}catch(e){return 'std';}}",
    "const SKIN_OK=['urushik','urushig'];/* v283 選べるのは漆黒・金と漆黒・銀だけ。始めは漆黒・金 */\nfunction skinNow(){let k='urushik';try{k=localStorage.getItem('sumoSkin')||'urushik';}catch(e){}return SKIN_OK.includes(k)?k:'urushik';}")
rep("SKINS.map(x=>'<button class=\"'+(x[0]===c?'on':'')+'\" onclick=\"setSkin(", "SKINS.filter(x=>SKIN_OK.includes(x[0])).map(x=>'<button class=\"'+(x[0]===c?'on':'')+'\" onclick=\"setSkin(")
rep("SKINS.map(x=>'<button class=\"'+(x[0]===c?'on':'')+'\" onclick=\"skinPick(", "SKINS.filter(x=>SKIN_OK.includes(x[0])).map(x=>'<button class=\"'+(x[0]===c?'on':'')+'\" onclick=\"skinPick(")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
