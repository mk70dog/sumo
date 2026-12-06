# v426 二人相撲:相手の知らせの「準備完了」は相手と同じ進め方で準備する(初日まで・千秋楽まで も)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=425;\nconst SAVE='sumoManager425',SAVE424", "const APPV=426;\nconst SAVE='sumoManager426',SAVE425='sumoManager425',SAVE424")
rep('[SAVE424,SAVE423', '[SAVE425,SAVE424,SAVE423')
rep('<title>Grand Sumo Manager v425', '<title>Grand Sumo Manager v426')
# 準備完了 = 相手が選んだ進め方(なければ今までどおり)
rep("function readyNow(){closeBox();try{if(UI.mpGuest)mpGuestReady(1,act());else mpHostReady(act());}",
    "function readyNow(){closeBox();const a=(CD.st&&CD.st.a&&typeof MP_ACT!=='undefined'&&MP_ACT[CD.st.a])?CD.st.a:act();/* v426 相手と同じ進め方 */try{if(UI.mpGuest)mpGuestReady(1,a);else mpHostReady(a);}")
rep("function tick(){let st=null;try{st=state();}catch(e){st=null;}\n badge(st);",
    "function tick(){let st=null;try{st=state();}catch(e){st=null;}\n CD.st=st;badge(st);")
# 知らせの文にも書く
rep("'<p>'+min+' 分たつと、こちらの部屋は<b>今の稽古・作戦のまま</b>'+what()+'へ進みます。決めることがあれば、今のうちにどうぞ。</p>",
    "'<p>'+min+' 分たつと、こちらの部屋は<b>今の稽古・作戦のまま</b>'+what()+'へ進みます。決めることがあれば、今のうちにどうぞ。</p>'+(an!=='「次へ進む」'?'<p>「準備完了」を押すと、相手と同じ'+an+'で進みます。</p>':'')+'")
open(dst,'w',encoding='utf-8').write(s)
