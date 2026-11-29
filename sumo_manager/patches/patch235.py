# v231 -> v232:「更新する」を押しても何も表示しない(ダルマさん)。
#   更新は 保存 → 新しい本体(約 13.7MB)を読み込む。読み込み中は何も出ず、止まって見えていた。保存で失敗すると読み込みに進まない作りでもあった。
#   → 押したらすぐ「新しい版を読み込んでいます…」を出す。保存が失敗しても読み込みに進む。20 秒たっても切り替わらなければ「もう一度」と「入口から開く」のボタンを出す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=231;\nconst SAVE='sumoManager231',SAVE230", "const APPV=232;\nconst SAVE='sumoManager232',SAVE231='sumoManager231',SAVE230")
rep('[SAVE230,SAVE229', '[SAVE231,SAVE230,SAVE229')
rep('<title>Grand Sumo Manager v231', '<title>Grand Sumo Manager v232')
rep("function doUpd(){if(G)save();location.replace(UI.upd.file+'?t='+Date.now());}",
    "function doUpd(){const u=UI.upd;openM('<h2>新しい版 v'+u.v+' を読み込んでいます…</h2><p class=\"kaku\">保存データは保存しました。本体が大きいので、通信によっては 10〜30 秒ほどかかります。そのままお待ちください。</p><div class=\"bkd\"><i></i><i></i><i></i></div><div id=\"updMore\"></div>');"
    "try{if(G)save();}catch(e){console.error(e);}const go=()=>location.replace(u.file+'?t='+Date.now());setTimeout(go,150);"
    "setTimeout(()=>{const m=document.getElementById('updMore');if(m)m.innerHTML='<p class=\"kaku mute\" style=\"font-size:13px\">まだ切り替わらないときは、もう一度押すか、入口(https://mk70dog.github.io/sumo/)から開き直してください。保存データはそのままです。</p><div class=\"btns\"><button class=\"btn main\" onclick=\"location.replace(\\''+u.file+'?t=\\'+Date.now())\">もう一度読み込む</button><button class=\"btn\" onclick=\"location.replace(\\'index.html?t=\\'+Date.now())\">入口から開く</button></div>';},20000);}")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
