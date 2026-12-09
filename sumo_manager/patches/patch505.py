# v502 不具合の報告:欄の説明を実際の送り先に合わせる・記録の行から Gist の番号を外す
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=501;","const APPV=502;")
rep("const SAVE='sumoManager501',SAVE500","const SAVE='sumoManager502',SAVE501='sumoManager501',SAVE500")
rep("[SAVE500,SAVE499","[SAVE501,SAVE500,SAVE499")
rep("<title>sumo's world v501</title>","<title>sumo's world v502</title>")
rep("""sysLog('操作','GitHub に送った '+name+(kind==='gist'?'(Gist '+id+')':''));""","""sysLog('操作','GitHub に送った '+name+(kind==='gist'?'(Gist)':''));""")
rep("""<p class="kaku" style="font-size:13px;margin:6px 0">記録を GitHub の sumo の置き場所(reports)に送ります。送ったら Claude に「ログを見て」と伝えるだけで、Claude が読んで調べます。</p>""",
"""<p class="kaku" style="font-size:13px;margin:6px 0">'+(last&&last.k==='gist'?'記録を GitHub に送ります(今の鍵では、非公開の Gist〈いつも同じ置き場所〉に入ります)。':'記録を GitHub に送ります(sumo の置き場所 reports へ。書けない鍵のときは、非公開の Gist〈いつも同じ置き場所〉に入ります)。')+'送ったら Claude に「ログを見て」と伝えてください。</p>""")
open(dst,'w',encoding='utf-8').write(s)
