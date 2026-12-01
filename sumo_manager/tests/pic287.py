# v287 の絵の確認:場面・出来事の札・部屋の声・窓の上の絵・ざんばらの顔。python3 tests/pic287.py sumo_manager_v287.html
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f)
    pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.view='home';render();}")
    def shot(n,js):
        pg.evaluate("()=>{try{closeM()}catch(e){}}");pg.wait_for_timeout(100)
        pg.evaluate(js);pg.wait_for_timeout(700);pg.screenshot(path='/tmp/p287_'+n+'.png')
    o=pg.evaluate("()=>own().map(r=>[r.id,r.n,r.d])")
    rid=o[0][0]
    for k in ['dentatsu','zabuton','goshugi','kensa','yusho']:
        shot('sc_'+k,"()=>{UI.scQ=[{k:'%s',id:%d,t:'幕下で勝ち越す',ns:['テスト']}];scShow();}"%(k,rid) if k!='goshugi' else "()=>{UI.scQ=[{k:'goshugi',t:'幕下で勝ち越す'}];scShow();}")
    shot('ev_party',"()=>{G.ev=[{k:'party',id:'p1'}];UI.view='home';render();}")
    shot('scout',"()=>{alertM('スカウト','会いに行きました。素質の見立てが少し正確になりました。')}")
    shot('nyumon',"()=>{alertM('入門が決まりました','テストが入門します。')}")
    n=pg.evaluate("()=>koePeople().map(p=>p.role)");print('koe',n)
    for i,r in enumerate(n):
        if r in('仲の良い記者','となりの商店街','後援会','部屋付きの床山','一門の呼出'):
            shot('koe_'+str(i),"()=>{koeModal(%d)}"%i)
    zb=pg.evaluate("()=>{const r=Object.values(G.R).find(r=>!r.fr&&inZB(r));return r?[r.id,FACE2.zb.indexOf(genPic(r))]:null}");print('zb',zb)
    print('sizes',pg.evaluate("()=>[FACE2.zb.length,FACE2.cm.map(x=>x.length),FACE2.sk.length,Object.keys(SCENE).length,Object.keys(STF)]"))
    print('errs',errs[:5]);b.close()
