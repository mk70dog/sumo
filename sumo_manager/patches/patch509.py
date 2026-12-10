# v506 二人相撲で画面のスクロールが戻されないように(patches/sc509_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=505;","const APPV=506;")
rep("const SAVE='sumoManager505',SAVE504","const SAVE='sumoManager506',SAVE505='sumoManager505',SAVE504")
rep("[SAVE504,SAVE503","[SAVE505,SAVE504,SAVE503")
rep("<title>sumo's world v505</title>","<title>sumo's world v506</title>")
# 通信のたびに描き直さない(変わったときだけ)
rep("MP.first=false;const r=await t0.apply(this,arguments);MP.lastSync=Date.now();MP.wasW=mpWaiting();try{if(!UI.title)render();}catch(e){}return r;};}",
    "MP.first=false;const r=await t0.apply(this,arguments);MP.lastSync=Date.now();MP.wasW=mpWaiting();try{if(!UI.title){const sg=window.mpSig?mpSig():'';if(!sg||sg!==MP.sig0){MP.sig0=sg;render();}}}catch(e){}return r;};}")
js=open('patches/sc509_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
