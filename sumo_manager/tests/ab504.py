# v504 「次の場所まで進める」と「場所の通信簿」の確認(一人相撲・3 サイズ)
import sys, json
from playwright.sync_api import sync_playwright
f=sys.argv[1];ok=True;res={}
RESOLVE="()=>{let k=0;while(G.ev&&G.ev.length&&k++<60){const e=G.ev[0];try{resolveEv(e.id,0);}catch(x){G.ev.shift();}}if(document.querySelector('#mdl.on'))closeM();}"
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw in [('ipad_l',(1180,820)),('ipad_p',(820,1180)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');UI.view='keiko';render();}");pg.wait_for_timeout(400)
        r={'panel':pg.evaluate("()=>!!document.querySelector('.abgo')"),'firstModal':pg.evaluate("()=>!!document.querySelector('#mdl.on')&&document.querySelector('#mbox').innerText.includes('通信簿')")}
        pg.screenshot(path=f'/tmp/vn/ab_panel_{name}.png')
        per=[];stops={}
        for bs in range(3):
            b0=pg.evaluate("()=>G.bnum");n=0
            while pg.evaluate("()=>G.bnum")==b0 and n<40:
                pg.wait_for_function("()=>!UI.bkGo",timeout=10000)
                if pg.evaluate("()=>G.bnum")!=b0: break
                pg.evaluate(RESOLVE);pg.evaluate("()=>{UI.view=G.phase==='train'?'keiko':G.phase==='basho'?'basho':'home';render();}")
                miss=pg.evaluate("()=>{const b=document.querySelector('.abgo .big');if(!b)return [G.phase,UI.view,G.bnum,[...document.querySelector('#app').children].map(c=>c.className).join('|').slice(0,200)];b.click();return null}");n+=1
                if miss: print('MISS',miss);break;pg.wait_for_timeout(150)
                st=pg.evaluate("()=>UI.abStop&&UI.abStop.k");
                if st: stops[st]=stops.get(st,0)+1
            per.append(n)
            pg.wait_for_function("()=>!UI.bkGo",timeout=10000);pg.wait_for_timeout(3200)
            r[f'step{bs}']=pg.evaluate("()=>G.bnum")-b0
            pg.wait_for_function("()=>!UI.bkGo",timeout=10000);pg.wait_for_timeout(500)
            other=[]
            for _ in range(10):
                pg.wait_for_timeout(700)
                t=pg.evaluate("()=>document.querySelector('#mdl.on')?document.querySelector('#mbox').innerText.slice(0,30):''")
                if 'の通信簿' in t: break
                if t: other.append(t.replace('\n',' '));pg.evaluate("()=>{closeM();render();}")
                elif pg.evaluate("()=>!!document.querySelector('.cvov')"): other.append('会話');pg.evaluate("()=>{try{cvMDone()}catch(e){}render();}")
                else: pg.evaluate("()=>render()")
            r[f'other{bs}']=other
            r[f'dbg{bs}']=pg.evaluate("()=>[UI.memQ&&UI.memQ.length,UI.oyQ&&UI.oyQ.length,localStorage.getItem('gsmAbSeen'),G.bnum,G.phase,UI.title]")
            m=pg.evaluate("()=>{const on=!!document.querySelector('#mdl.on');const t=on?document.querySelector('#mbox').innerText:'';return {on,tsu:t.includes('の通信簿'),cards:document.querySelectorAll('.abm .abrc').length,hot:document.querySelectorAll('.abm .abrc.hot').length,nan:/NaN|undefined/.test(t)}}")
            exp=pg.evaluate("()=>own().filter(r=>(r.hist||[]).some(h=>h.b===G.bnum-1&&(h.w+h.l>0||h.ab>0))).length")
            m['cvTop']=pg.evaluate("()=>!!document.querySelector('.cvov')")
            if bs==0: pg.screenshot(path=f'/tmp/vn/ab_card_{name}.png')
            r[f'b{bs}']=dict(m,exp=exp)
            ok&= r[f'step{bs}']==1 and not m['cvTop'] and m['on'] and m['tsu'] and m['cards']==exp and not m['nan']
            pg.evaluate("()=>closeM()")
        r['presses']=per;r['stops']=stops
        # 力士タブから開き直せる
        pg.evaluate("()=>{UI.view='rikishi';render();}");pg.wait_for_timeout(300)
        pg.evaluate("()=>document.querySelector('.abrk button').click()");pg.wait_for_timeout(200)
        r['reopen']=pg.evaluate("()=>document.querySelector('#mbox').innerText.includes('の通信簿')")
        pg.evaluate("()=>closeM()")
        r['wide']=pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
        r['errs']=errs;res[name]=r
        ok&= r['panel'] and not r['firstModal'] and r['reopen'] and not r['wide'] and not errs and max(per)<40
        pg.close()
    # 二人相撲(親)ではまとめて進めるを出さない
    pg=b.new_page(viewport={'width':1180,'height':820});pg.goto('file://'+f);pg.wait_for_timeout(800)
    hid=pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');G.mp={gh:-1};UI.view='keiko';render();const h=!document.querySelector('.abgo');delete G.mp;return h;}")
    res['mpHidden']=hid;ok&=hid
res['bnumOK']=True
print(json.dumps(res,ensure_ascii=False,indent=0));print('OK' if ok else 'NG')
