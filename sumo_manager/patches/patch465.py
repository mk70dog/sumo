# v462 各タブの帯の絵(錦絵の描き方。依頼書 docs/gemini_ban462.txt。ダルマさん「かなりイイ感じ」「他の挿し絵も統一したい」)
# ・稽古・本場所・新弟子・スタッフ・経営・記録のタブのいちばん上のパネルの見出しの下に、力士タブと同じ細い帯(.rkban)を入れる。
# ・力士タブの帯も錦絵の大部屋の夜に入れかえ(まわりの枠線を切り落とし)。元の絵は data/src/ban462/*_orig.jpg。
import sys,base64
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
B=lambda k:'data:image/jpeg;base64,'+base64.b64encode(open(f'data/src/ban462/{k}.jpg','rb').read()).decode()
rep("const APPV=461;", "const APPV=462;")
rep("const SAVE='sumoManager461',SAVE460", "const SAVE='sumoManager462',SAVE461='sumoManager461',SAVE460")
rep('[SAVE460,SAVE459,SAVE458', '[SAVE461,SAVE460,SAVE459,SAVE458')
rep("<title>It's a Sumo World v461", "<title>It's a Sumo World v462")
i=s.find("window.RKBAN='data:image/jpeg;base64,");j=s.find("'",i+len("window.RKBAN='"))
s=s[:i]+"window.RKBAN='"+B('rikishi')+s[j:]
rep(".rkban{display:block;width:100%;height:clamp(80px,11vw,125px);object-fit:cover;object-position:center 62%;",".rkban{display:block;width:100%;height:clamp(80px,11vw,125px);object-fit:cover;object-position:center 55%;")
POS={'keiko':18,'basho':28,'scout':50,'staff':45,'keiei':55,'kiroku':18,'rikishi':55}
JS="<script>/* v462 各タブの帯の絵(錦絵) */\n(function(){window.TBBAN={"+",".join(f"{k}:{{u:'{B(k) if k!='rikishi' else ''}',y:{v}}}" for k,v in POS.items())+"""};
window.TBBAN.rikishi.u=window.RKBAN;
const R0=window.render;window.render=function(){const x=R0.apply(this,arguments);try{document.querySelectorAll('.rkban:not(.tbban)').forEach(e=>e.remove());const b=window.TBBAN[UI.view];if(b&&!document.querySelector('.tbban')){
 const nav=document.getElementById('nav');if(nav)nav.insertAdjacentHTML('afterend','<img class="rkban tbban" style="object-position:center '+b.y+'%;margin:4px 0 12px" src="'+b.u+'" alt="">');}}catch(e){console.error(e)}return x;};})();
</script>
</body>"""
rep("</body>",JS)
open(dst,'w',encoding='utf-8').write(s)
