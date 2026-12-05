# 見本 ktab5:稽古タブの上の 4 つ(今週の稽古など)の「選んでいるとき」の見た目 5 通り。#v1〜#v5
base=open('sumo_manager_v386.html',encoding='utf-8').read()
V={
'v1':('金の下線','.ktabs button.on{background:#2a2116;border-color:#6b5630;color:#ffd76a;box-shadow:inset 0 -5px 0 #e0b44a}.ktabs button.on small{color:#e9dcc0}'),
'v2':('金の塗り','.ktabs button.on{background:linear-gradient(#f4d37c,#c9a24a);border-color:#fff3c4;color:#1a140c;box-shadow:0 2px 10px #0008}.ktabs button.on small{opacity:.85}'),
'v3':('金の枠と光+下向きの印','.ktabs button{position:relative}.ktabs button.on{background:#3a2d1a;border:2px solid #ffd76a;color:#ffe9a8;box-shadow:0 0 12px #ffd76a66}.ktabs button.on:after{content:"";position:absolute;left:50%;bottom:-9px;margin-left:-8px;border:8px solid transparent;border-bottom:0;border-top-color:#ffd76a}'),
'v4':('下の欄とつながるタブ','.ktabs{margin-bottom:0!important;border-bottom:2px solid #c9a24a;gap:4px}.ktabs button{border-radius:10px 10px 0 0;border-bottom:0;opacity:.6;background:#1e1810}.ktabs button.on{opacity:1;background:#3a2d1a;border:2px solid #c9a24a;border-bottom:0;color:#ffd76a;margin-bottom:-2px;padding-bottom:12px}'),
'v5':('ほかをうすく+左の金の帯','.ktabs button{opacity:.55}.ktabs button.on{opacity:1;background:#3a2d1a;border-color:#c9a24a;color:#ffe9a8;box-shadow:inset 6px 0 0 #e0b44a}'),
}
CSS=''.join('<style id="ks%s" media="not all">%s</style>'%(k,c) for k,(n,c) in V.items())
NM={k:n for k,(n,c) in V.items()}
JS='''<script>(function(){const T=(location.hash||'#v1').slice(1);const NM=%s;
const st=document.getElementById('ks'+T);if(st)st.media='all';
window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];save();UI.view='keiko';render();
document.getElementById('kslab').textContent='見本 ktab5 '+T.slice(1)+':'+(NM[T]||'');window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();</script>'''%__import__('json').dumps(NM,ensure_ascii=False)
s=base.replace('</body>',CSS+JS+'<div id="kslab" style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:15px sans-serif;padding:6px 10px;border-radius:6px;z-index:9999"></div></body>',1)
s=s.replace('<title>Grand Sumo Manager v386</title>','<title>見本 ktab5</title>',1)
open('samples/ktab5.html','w',encoding='utf-8').write(s);print('ok')
