# v478 部屋タブの「親方の悩みごと」の窓が空になる不具合を直す(ダルマさんの iPad の画面:窓に「あとで」しか出ない)。
# 原因:窓は部屋タブの悩みごとの欄を写して作るが、その欄は部屋タブでは隠してある(display:none・hm7n)ので、写した窓の中身も隠れていた。写すときに隠しを外す。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=477;","const APPV=478;")
rep("const SAVE='sumoManager477',SAVE476","const SAVE='sumoManager478',SAVE477='sumoManager477',SAVE476")
rep("[SAVE476,SAVE475","[SAVE477,SAVE476,SAVE475")
rep("<title>sumo's world v477</title>","<title>sumo's world v478</title>")
rep("""'+p.outerHTML+'<div class="btns" style="margin-top:10px"><button class="btn" onclick="UI.evM=0;""",
    """'+(()=>{const q=p.cloneNode(true);q.style.display='';q.classList.remove('hm7n');q.querySelectorAll('[style*="display: none"],[style*="display:none"]').forEach(x=>{if(x.querySelector('button[onclick^="doEv"]'))x.style.display='';});return q.outerHTML;})()+'<div class="btns" style="margin-top:10px"><button class="btn" onclick="UI.evM=0;""")
open(dst,'w',encoding='utf-8').write(s)
