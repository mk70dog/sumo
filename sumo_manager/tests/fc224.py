# v224:顔の絵と場面の絵を確かめる。usage: python3 fc224.py 本体.html 写真の出し先
import sys, json
from playwright.sync_api import sync_playwright
f = sys.argv[1]; out = sys.argv[2]
JS = r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const R={};const o=own();const r=o.find(x=>x.d>=3)||o[o.length-1];
 // 入門したて
 r.join=G.bnum;r.joinReal=0;r.fr=false;r.d=4;R.zb=genPic(r)===FACE.zb[r.id%4];
 G.bnum+=12;R.cm=genPic(r)===FACE.cm[r.id%4];
 const d0=r.d;r.d=1;R.sk=genPic(r)===FACE.sk[r.id%4];r.d=d0;
 r.fr=true;r.home='ジョージア';R.fr=genPic(r)===FACE.fr[2];r.home='ウクライナ';R.fr2=genPic(r)===FACE.fr[3];r.fr=false;G.bnum-=12;
 R.oy=!!piOy('元・架空山');R.oyS=!!piOfS({role:'co',n:'元・架空川'});
 // 場面:入門 → 髷 → 関取
 scInit();r.join=G.bnum;r.sc1=0;r.zbOn=0;r.sc2=0;scScan();R.q1=(UI.scQ||[]).map(x=>x.k).join(',');
 G.bnum+=12;scScan();R.q2=(UI.scQ||[]).map(x=>x.k).join(',');
 r.d=1;scScan();R.q3=(UI.scQ||[]).map(x=>x.k).join(',');
 r.yu[0]=(r.yu[0]||0)+1;scScan();R.q4=(UI.scQ||[]).map(x=>x.k).join(',');
 return R;}"""
with sync_playwright() as p:
    b = p.chromium.launch(); res = {}
    for name, (w, h) in {'ipad_l': (1180, 820), 'phone': (390, 844)}.items():
        pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto('file://' + f); pg.wait_for_timeout(500)
        R = pg.evaluate(JS)
        shots = []
        for i in range(6):
            pg.evaluate("()=>{closeM();scShow();}"); pg.wait_for_timeout(250)
            if pg.evaluate("()=>!!document.querySelector('#mdl.on .scimg')"):
                k = pg.evaluate("()=>document.querySelector('#mdl.on .memk').textContent")
                sw = pg.evaluate("()=>document.documentElement.scrollWidth")
                pg.screenshot(path='%s/fc224_%s_%d.png' % (out, name, i)); shots.append([k, sw])
        # 会見と断髪式
        pg.evaluate("()=>{closeM();const r=own()[1];scPush({k:'kaiken',id:r.id});scPush({k:'danpatsu',id:r.id});scShow();}"); pg.wait_for_timeout(250)
        k1 = pg.evaluate("()=>document.querySelector('#mdl.on .memk')&&document.querySelector('#mdl.on .memk').textContent")
        pg.screenshot(path='%s/fc224_%s_kaiken.png' % (out, name))
        pg.evaluate("()=>{closeM();scShow();}"); pg.wait_for_timeout(250)
        k2 = pg.evaluate("()=>document.querySelector('#mdl.on .memk')&&document.querySelector('#mdl.on .memk').textContent")
        # 番付編成会議の新十両の画面に絵が入るか
        pg.evaluate("()=>{closeM();openM('<div class=\"memx\"><div class=\"memk\">番付編成会議</div><h2>試験山 新十両!</h2><p class=\"kaku\">x</p></div>');}"); pg.wait_for_timeout(200)
        bk = pg.evaluate("()=>!!document.querySelector('#mbox .memx .scimg')&&!!(UI.bkSh||{})['試験山']")
        # 力士の窓・部屋の画面
        pg.evaluate("()=>{closeM();const r=own().find(x=>!PIMG[x.n]);showR(r.id);}"); pg.wait_for_timeout(200)
        pg.screenshot(path='%s/fc224_%s_showR.png' % (out, name))
        res[name] = {'R': R, 'shots': shots, 'kaiken': k1, 'danpatsu': k2, 'bk': bk, 'errors': errs}
    print(json.dumps(res, ensure_ascii=False))
