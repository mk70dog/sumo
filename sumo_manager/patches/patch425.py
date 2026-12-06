# v421 -> v422:二人相撲の画面の手直し(ダルマさん 12-06「既存の部屋 既の文字が細い」「普通をデフォに」「育てた力士 に短縮」「独立する に変更」)
# ・左の帯の太い字(Dela)は字を絞って入れてあり「既」などがない → 足りない字は端末の太いゴシック(ヒラギノ角ゴ W8/W7・Noto Sans CJK Black)で出す。
# ・目標レースの目標は、はじめは「ふつう」のタブの最初の目標。・「育てた力士だけ」→「育てた力士」。・「独立して開始」→「独立する」。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=421;\nconst SAVE='sumoManager421',SAVE420", "const APPV=422;\nconst SAVE='sumoManager422',SAVE421='sumoManager421',SAVE420")
rep('[SAVE420,SAVE419', '[SAVE421,SAVE420,SAVE419')
rep('<title>Grand Sumo Manager v421', '<title>Grand Sumo Manager v422')
rep("try{if(typeof SBC_T==='object')SBC_T.sc='新弟子力士';}catch(e){}", "try{if(typeof SBC_T==='object'){SBC_T.sc='新弟子力士';SBC_T.ik='育てた力士';}}catch(e){}")
rep("function sbDef(){const o=UI.mpSb;if(!o.v424){o.v424=1;o.k=2;o.c='sc';if(!o.g||!(typeof SBG==='object'&&SBG[o.g]))o.g='yok';if(o.y==null)o.y=10;if(o.lim==null)o.lim=0;o.go='dok';}return o;}",
    "function sbDef(){const o=UI.mpSb;if(!o.v424){o.v424=1;o.k=2;o.c='sc';if(o.y==null)o.y=10;if(o.lim==null)o.lim=0;o.go='dok';}if(!o.v425){o.v425=1;try{const g=Object.keys(SBG).find(k=>SBG[k][1]==='n');if(g){o.g=g;UI.sgTab='n';}}catch(e){}}return o;}")
rep("function cName(c){return c==='sc'?'新弟子力士':c==='ik'?'育てた力士だけ':'全員';}", "function cName(c){return c==='sc'?'新弟子力士':c==='ik'?'育てた力士':'全員';}")
rep("['ik','育てた力士だけ',", "['ik','育てた力士',")
rep("opt(o.go!=='real','独立して開始',", "opt(o.go!=='real','独立する',")
rep("opt(0,'独立して開始(ランダム)',", "opt(0,'独立する(ランダム)',")
rep("alertM('独立できる親方がいません','「独立して開始」から選んでください。')", "alertM('独立できる親方がいません','「独立する」から選んでください。')")
rep("'.c3side .c3key{", "'@font-face{font-family:JPH;src:local(\"HiraginoSans-W8\"),local(\"Hiragino Sans W8\"),local(\"HiraginoSans-W7\"),local(\"Hiragino Sans W7\"),local(\"HiraKakuStdN-W8\"),local(\"NotoSansCJKjp-Black\"),local(\"Noto Sans CJK JP Black\")}.c3side .c3l>button:not(.c3b) b{font-family:Dela,JPH,\"Hiragino Sans\",sans-serif!important}'+'.c3side .c3key{")
rep(".c3side .c3tabs span.on{background:rgb(18,32,58);color:#f6d77a}", ".c3side .c3tabs span.on{background:rgba(231,193,101,.15);border-color:#e7c165;color:#f6d77a;font-weight:700}")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
