# v505 二人相撲の「次の場所まで進める」(fb359 の Firebase のまねを使う)。もとは v356 二人相撲の Firebase 同期の確認:Firebase(匿名ログイン・Realtime Database の REST と EventSource)をこの中でまねて(page.route)、親と子の 2 つのページで遊ぶ。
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

    def both_ab():
        n0=h.evaluate("G.mp.n")
        g.evaluate("()=>{try{closeM()}catch(e){};abGo()}");g.wait_for_timeout(300)
        h.evaluate("()=>{try{closeM()}catch(e){};abGo()}")
        h.wait_for_function("(n)=>G.mp.n>n&&!UI.bkGo",arg=n0,timeout=60000)
        g.wait_for_function("(n)=>MPG.n>n",arg=n0,timeout=60000);g.wait_for_timeout(500)
    def resolve(pg):
        pg.evaluate("()=>{let k=0;while(G.ev&&G.ev.length&&k++<60){const e=G.ev[0];try{resolveEv(e.id,0);}catch(x){G.ev.shift();}}try{closeM()}catch(e){};render();}")
    # 画面:子の稽古タブに ▶▶ の欄と二人相撲の行
    g.evaluate("()=>{UI.view='keiko';render();}");g.wait_for_timeout(300)
    res['guest_panel']=g.evaluate("()=>{const p=document.querySelector('.abgo.ab2');return p?p.querySelector('.p2').innerText:''}")
    g.screenshot(path='/tmp/vn/ab2_guest.png')
    # 子が 1 週、親が ▶▶ → 1 週だけ
    wk0=h.evaluate("[G.phase,G.wk,G.bnum]");n0=h.evaluate("G.mp.n")
    g.evaluate("()=>doWeekUI()");g.wait_for_timeout(300);h.evaluate("()=>abGo()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n0,timeout=60000);g.wait_for_function("(n)=>MPG.n>n",arg=n0,timeout=60000)
    res['short']=[wk0,h.evaluate("[G.phase,G.wk,G.bnum]")]
    # ふたりとも ▶▶ で場所をまたぐ
    b0=h.evaluate("G.bnum");presses=0;stops=[];gstop=0
    while h.evaluate("G.bnum")==b0 and presses<40:
        resolve(h);resolve(g);g.wait_for_timeout(2500)
        both_ab();presses+=1
        s2=h.evaluate("()=>G.abStop2&&[G.abStop2.k,G.abStop2.h===G.mp.gh?'子':'親']")
        if s2: stops.append(s2)
        gs=g.evaluate("()=>{const p=document.querySelector('.abgo.ab2 .abstop');return p?p.innerText:''}")
        if gs and not gstop: gstop=1;res['guest_stop_text']=gs;g.screenshot(path='/tmp/vn/ab2_guest_stop.png')
    res['presses']=presses;res['stops']=stops;res['bnum']=[b0,h.evaluate("G.bnum"),g.evaluate("G.bnum")]
    res['phase']=[h.evaluate("G.phase"),g.evaluate("G.phase")]
    h.evaluate("()=>{UI.view='keiko';render();}");h.wait_for_timeout(300);h.screenshot(path='/tmp/vn/ab2_host.png')
    # 見せ場で止まらないにする(子は差分で親へ)→ 次の場所は見せ場で止まらない
    g.evaluate("()=>abMb(false)");h.evaluate("()=>abMb(false)");g.wait_for_timeout(3000)
    b1=h.evaluate("G.bnum");p2=0;st2=[]
    while h.evaluate("G.bnum")==b1 and p2<40:
        resolve(h);resolve(g);g.wait_for_timeout(2500);both_ab();p2+=1
        s2=h.evaluate("()=>G.abStop2&&G.abStop2.k")
        if s2: st2.append(s2)
    res['pref']=h.evaluate("G.abMb");res['presses2']=p2;res['stops2']=st2
    res['errs']=errs
    b.close()
ok=res['guest_panel'].count('二人相撲')==1 and res['short'][1][1]==res['short'][0][1]+1 and res['bnum'][1]==res['bnum'][0]+1 and res['bnum'][2]==res['bnum'][1] and res['presses']<40 and 'mb' not in res['stops2'] and not errs
print(json.dumps(res,ensure_ascii=False,indent=0));print('OK' if ok else 'NG')
