# v509 おまかせ二人相撲(親が部屋を選んで独立して始める・子も部屋を選んで独立して参加・スカウト比べ・目標の続き)。ab505 の Firebase のまねを使う。
# もとは v505 二人相撲の「次の場所まで進める」(fb359 の Firebase のまねを使う)。もとは v356 二人相撲の Firebase 同期の確認:Firebase(匿名ログイン・Realtime Database の REST と EventSource)をこの中でまねて(page.route)、親と子の 2 つのページで遊ぶ。
# EventSource は、つなぐたびに今の値を put で 1 回送って閉じ、retry: 700 でつなぎ直させる(本物はつなぎっぱなし)。
# usage: python3 tests/fb359.py 新しい版.html
import sys, json, time
from playwright.sync_api import sync_playwright
f=sys.argv[1]
DB={}; LOG=[]
URL='https://aslsk-sync-default-rtdb.asia-southeast1.firebasedatabase.app'
ROOM='testroomabcdefghijkmnpq'
CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Content-Type','Access-Control-Allow-Methods':'GET, POST, PATCH, PUT, OPTIONS'}
def seg(p): return [x for x in p.split('/') if x]
def get(p):
    o=DB
    for k in seg(p):
        if not isinstance(o,dict) or k not in o: return None
        o=o[k]
    return o
def put(p,v):
    s=seg(p); o=DB
    for k in s[:-1]: o=o.setdefault(k,{})
    if v is None: o.pop(s[-1],None)
    else: o[s[-1]]=v
def auth(route,req):
    LOG.append(('auth',req.url.split('?')[0][-30:]))
    if 'signUp' in req.url: b={'idToken':'tok1','refreshToken':'rt1','expiresIn':'3600'}
    else: b={'id_token':'tok2','refresh_token':'rt2','expires_in':'3600'}
    route.fulfill(status=200,headers=dict(CORS,**{'Content-Type':'application/json'}),body=json.dumps(b))
def handler(who):
    def h(route,req):
        m=req.method
        if m=='OPTIONS': return route.fulfill(status=204,headers=CORS)
        u=req.url[len(URL):]; path,q=(u.split('?')+[''])[:2]
        path=path[:-5]  # .json
        if 'auth=' not in q: return route.fulfill(status=401,headers=CORS,body='{"error":"Permission denied"}')
        if not path.startswith('/sumo/'+ROOM): return route.fulfill(status=401,headers=CORS,body='{"error":"Permission denied"}')
        hd=dict(CORS);hd['Content-Type']='application/json'
        if req.headers.get('accept','').startswith('text/event-stream'):
            v=get(path); LOG.append((who,'SSE',path,len(json.dumps(v))))
            hd['Content-Type']='text/event-stream'
            return route.fulfill(status=200,headers=hd,body='retry: 700\nevent: put\ndata: '+json.dumps({'path':'/','data':v})+'\n\n')
        if m=='GET':
            v=get(path)
            if 'shallow=true' in q and isinstance(v,dict): v={k:True for k in v}
            b=json.dumps(v)
        elif m=='PUT':
            v=json.loads(req.post_data); put(path,v); b=json.dumps(v)
        elif m=='PATCH':
            v=json.loads(req.post_data)
            for k,x in v.items(): put(path+'/'+k,x)
            b=json.dumps(v)
        LOG.append((who,m,path,len(b)))
        route.fulfill(status=200,headers=hd,body=b)
    return h
errs=[]; res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    def page(ctx,who):
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(who+':'+str(e)[:200]))
        pg.route(URL+'/**',handler(who));pg.route('https://identitytoolkit.googleapis.com/**',auth);pg.route('https://securetoken.googleapis.com/**',auth)
        pg.route('https://api.github.com/**',lambda r,q:(errs.append(who+': GitHub に行った '+q.url[:60]),r.fulfill(status=500,body='')))
        pg.goto('file://'+f);pg.wait_for_timeout(700);return pg
    import os
    os.makedirs('/tmp/vn',exist_ok=True)
    hc=b.new_context(viewport={'width':1180,'height':820});gc=b.new_context(viewport={'width':1180,'height':820})
    h=page(hc,'H')
    h.evaluate("(r)=>{localStorage.clear();localStorage.setItem('gsmFb_room',r);topMode('two');render();}",ROOM);h.wait_for_timeout(400)
    res['menu']=h.evaluate("!!document.querySelector('.c3side .omkb')")
    h.screenshot(path='/tmp/vn/omk_menu.png')
    h.evaluate("()=>{omkOpen();}");h.wait_for_timeout(400)
    res['list_h']=h.evaluate("()=>document.querySelectorAll('.omkl .hcard').length")
    h.evaluate("()=>omkPick('h','清見潟')");h.wait_for_timeout(300)
    res['oyas_h']=h.evaluate("()=>UI.omk.plan.oyas.map(c=>c.en)")
    res['no_tsel']=h.evaluate("()=>!document.getElementById('omk_t')&&!!document.querySelector('#mbox .omk .kids')")
    h.evaluate("()=>omkOyaDet('h',UI.omk.plan.oyas[1].en)");h.wait_for_timeout(200)
    res['det_h']=h.evaluate("()=>!!document.querySelector('.oyd .ddsk')")
    h.evaluate("()=>omkOya('h',UI.omk.plan.oyas[1].en)");h.wait_for_timeout(200)
    res['plan_host']=h.evaluate("()=>{const p=UI.omk.plan;return p&&[p.en,!!p.syn,p.ws.map(w=>w.n+':'+w.rk)]}")
    h.screenshot(path='/tmp/vn/omk_win.png')
    h.evaluate("()=>omkGo()")
    h.wait_for_function("()=>G&&G.mp&&G.mp.id",timeout=20000)
    res['host']=h.evaluate("()=>{const sb=G.mp.sb;return {oyT:G.heya[0].oyT,omk:sb.omk,g:sb.g,c:sb.c,lim:sb.lim,name:G.heya[0].n,from:G.dok&&G.dok.from,n:own().length,ret:own().map(r=>r.n+':'+r.rkS)}}")
    g=page(gc,'G')
    g.evaluate("(r)=>{localStorage.clear();localStorage.setItem('gsmFb_room',r);topMode('two');UI.mpJoin=1;MPL.st='idle';render();}",ROOM)
    g.wait_for_selector('.mpg .btn',timeout=20000);g.click('.mpg .btn')
    g.wait_for_selector('.omkl .hcard',timeout=20000)
    res['guest_opts_has_host_from']=g.evaluate("()=>[...document.querySelectorAll('.omkl .hcard')].some(c=>/春日野部屋の/.test(c.textContent))")
    g.evaluate("()=>omkPick('g','振分')");g.wait_for_timeout(300)
    res['oyas_g']=g.evaluate("()=>UI.omkG.plan.oyas.map(c=>c.en)")
    g.evaluate("()=>omkOyaDet('g',UI.omkG.plan.oyas[1].en)");g.wait_for_timeout(200)
    res['det_g']=g.evaluate("()=>!!document.querySelector('.oyd .ddsk')")
    g.evaluate("()=>omkOya('g',UI.omkG.plan.oyas[1].en)");g.wait_for_timeout(200)
    res['plan_guest']=g.evaluate("()=>{const p=UI.omkG.plan;return p&&[p.en,!!p.syn,p.ws.map(w=>w.n+':'+w.rk)]}")
    g.screenshot(path='/tmp/vn/omk_guest.png')
    g.evaluate("()=>omkGGo()")
    t0=time.time();h.wait_for_function("()=>G.mp.gh>0&&G.P&&G.P.length===2",timeout=40000);res['host_saw_join_s']=round(time.time()-t0,1)
    g.wait_for_function("()=>mpIsP()",timeout=40000)
    res['guest_heya']=h.evaluate("()=>{const k=G.mp.gh;return [G.heya[k].n,G.order.map(id=>G.R[id]).filter(r=>r&&r.h===k&&!r.ret).map(r=>r.n+':'+r.rkS)]}")
    for pg in (h,g):
        pg.evaluate("()=>{let k=0;while(G.ev&&G.ev.length&&k++<60){const e=G.ev[0];try{resolveEv(e.id,0);}catch(x){G.ev.shift();}}for(let i=0;i<6;i++){try{closeM()}catch(e){}}document.querySelectorAll('.cvov').forEach(e=>e.remove());UI.view='home';render();window.scrollTo(0,0);}")
    h.wait_for_timeout(500);g.wait_for_timeout(500)
    res['band_h']=h.evaluate("()=>{const b=document.querySelector('.skb');return b?b.innerText.slice(0,200):''}")
    res['band_g']=g.evaluate("()=>{const b=document.querySelector('.skb');return b?b.innerText.slice(0,200):''}")
    h.screenshot(path='/tmp/vn/omk_band_h.png');g.screenshot(path='/tmp/vn/omk_band_g.png')
    # スカウトした子をまねて入れる:新弟子を 1 人入門させたことにする → 数え・おすすめ作戦
    res['sc']=h.evaluate("()=>{const sb=G.mp.sb;const p=mkProspect(1);const r=p.r;r.h=0;r.id=Object.keys(G.R).length+90000;G.R[r.id]=r;G.order.push(r.id);r.d=5;render();return {ik:sbIk(sb,r.id),recT:r.recT,band:document.querySelector('.skb .pl.me').innerText.split(String.fromCharCode(10)).join(' ')}}")
    # 目標に届いたことにする
    res['done']=h.evaluate("()=>{const sb=G.mp.sb;sbDone('a','テストで届いたことに。');render();return {w:sb.omW,g:sb.g,P:sb.omP,done:!!sb.done,btn:!!document.querySelector('.skb button')}}")
    h.evaluate("()=>omkPickWin()");h.wait_for_timeout(300);h.screenshot(path='/tmp/vn/omk_pick.png')
    h.evaluate("()=>omkNext('san')")
    res['next']=h.evaluate("()=>[G.mp.sb.g,!!G.mp.sb.omP.ch,!!document.querySelector('.skb button')]")
    # 進める(場所をまたいでも勝負が終わらない)
    res['wk']=h.evaluate("()=>{for(let i=0;i<3;i++){let k=0;while(G.ev&&G.ev.length&&k++<60){try{resolveEv(G.ev[0].id,0)}catch(x){G.ev.shift()}}doWeek();}return [G.phase,G.wk,!!G.mp.sb.done]}")
    res['errs']=errs
    b.close()
ok=res['list_h']>=40 and res['no_tsel'] and res['det_h'] and res['det_g'] and res['host']['name']==res['oyas_h'][1] and res['guest_heya'][0]==res['oyas_g'][1] and res['host']['oyT'] in ('押','四','技') and res['menu'] and res['plan_host'] and res['host']['omk']==1 and res['host']['n']==3 and not res['guest_opts_has_host_from'] and res['plan_guest'] and len(res['guest_heya'][1])>=1 and 'スカウト比べ' in res['band_h'] and 'スカウト比べ' in res['band_g'] and res['sc']['ik'] and res['sc']['recT']==1 and res['done']['w']['a']==1 and res['done']['g']=='nm1' and not res['done']['done'] and res['next'][0]=='san' and not res['wk'][2] and not errs
print(json.dumps(res,ensure_ascii=False,indent=0));print('OK' if ok else 'NG');sys.exit(0 if ok else 1)
