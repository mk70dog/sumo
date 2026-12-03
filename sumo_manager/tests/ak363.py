# v356 二人相撲の Firebase 同期の確認:Firebase(匿名ログイン・Realtime Database の REST と EventSource)をこの中でまねて(page.route)、親と子の 2 つのページで遊ぶ。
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
    hc=b.new_context(viewport={'width':1180,'height':820});gc=b.new_context(viewport={'width':1180,'height':820})
    h=page(hc,'H')
    h.evaluate("(r)=>{localStorage.clear();localStorage.setItem('gsmFb_room',r);UI.mpNew=1;newGameReal('式秀');}",ROOM)
    h.wait_for_function("()=>G&&G.mp&&G.mp.id",timeout=20000);gid=h.evaluate("G.mp.id")
    res['id']=gid; res['keys']=sorted((get('/sumo/'+ROOM+'/g/'+gid) or {}).keys())
    # 設定画面
    h.evaluate("()=>{UI.view='sys';render();}");h.wait_for_timeout(300)
    res['setpanel']=h.evaluate("!!document.querySelector('.fbset')&&document.querySelector('.fbset input[readonly]').value.startsWith('●')")
    h.evaluate("()=>fbTest()");h.wait_for_timeout(800);res['test']=h.evaluate("document.querySelector('.fbst').innerText")
    h.screenshot(path='/tmp/vn/fb_set.png');h.evaluate("()=>{UI.view='home';render();}")
    g=page(gc,'G')
    g.evaluate("(r)=>{localStorage.clear();localStorage.setItem('gsmFb_room',r);topMode('two');UI.mpJoin=1;MPL.st='idle';render();}",ROOM)
    g.wait_for_selector('.mpg .btn',timeout=20000);res['list']=g.evaluate("document.querySelector('.mpls h4').innerText");g.click('.mpg .btn')
    g.wait_for_selector('.mphg .hcard',timeout=20000)
    g.evaluate("()=>{const L=[...document.querySelectorAll('.mphg .hcard')];L[3].click();}");g.wait_for_timeout(300)
    g.evaluate("()=>{[...document.querySelectorAll('#hsheet button')].find(b=>b.textContent.includes('受け持つ')).click();}")
    t0=time.time();h.wait_for_function("()=>G.mp.gh>0&&G.P&&G.P.length===2",timeout=30000);res['host_saw_join_s']=round(time.time()-t0,1)
    t0=time.time();g.wait_for_function("()=>mpIsP()",timeout=30000);res['guest_got_world_s']=round(time.time()-t0,1)
    res['band_sync_hidden']=g.evaluate("!document.querySelector('.mpb .sync')")
    for _ in range(3):
        if h.evaluate("G.phase")=='train': break
        n=h.evaluate("G.mp.n");g.evaluate("()=>{try{while(G.ev&&G.ev.length)resolveEv(G.ev[0].id,0);}catch(e){};mpGuestReady(1,'doNext')}");h.evaluate("()=>{while(G.ev&&G.ev.length)resolveEv(G.ev[0].id,0);doNext();}")
        h.wait_for_function("(n)=>G.mp.n>n||G.phase==='train'",arg=n,timeout=30000);g.wait_for_timeout(1500)
    res['phase0']=h.evaluate("[G.phase,G.wk]")
    # 親「初日まで」・子「1 週間」→ 1 週だけ
    w0=h.evaluate("G.wk||0");n0=h.evaluate("G.mp.n");g.evaluate("()=>doWeekUI()");h.evaluate("()=>doToBasho()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n0,timeout=30000);res['short1']=[w0,h.evaluate("G.wk"),h.evaluate("G.phase"),h.evaluate("G.log.find(x=>x.includes('短いほう'))")]
    g.wait_for_function("(n)=>MPG.n>n",arg=n0,timeout=30000)
    # 両方「初日まで」→ 本場所へ
    n1=h.evaluate("G.mp.n");g.evaluate("()=>doToBasho()");h.evaluate("()=>doToBasho()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n1,timeout=30000);res['both_long']=h.evaluate("[G.phase,G.B&&G.B.day]")
    g.wait_for_function("(n)=>MPG.n>n",arg=n1,timeout=30000)
    # 本場所:親「千秋楽まで」・子が準備しない→待たずに進める → 1 日だけ
    d0=h.evaluate("G.B&&G.B.day");n2=h.evaluate("G.mp.n");h.evaluate("()=>{stepAll();}");h.wait_for_timeout(500);h.evaluate("()=>mpGoNow()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n2,timeout=30000);res['late_short']=[d0,h.evaluate("G.B&&G.B.day"),h.evaluate("G.phase")]
    print(json.dumps(res,ensure_ascii=False,indent=1));print('errs',errs[:5])
