# v351 同期回数の確認(sy352.py のもと。参加の受け付けと週の受け取りは「同期する」を押す)
# v349 二人相撲の同期の確認:GitHub の Gist API をこの中でまねて(page.route)、親と子の 2 つのページで遊ぶ。
# usage: python3 tests/sy352.py 新しい版.html [前の版.html]
import sys, json, time, random, string
from playwright.sync_api import sync_playwright
f=sys.argv[1]; old=sys.argv[2] if len(sys.argv)>2 else None
G={}; LOG=[]
def nid(): return ''.join(random.choice('0123456789abcdef') for _ in range(32))
def etag(g): return '"'+str(hash(json.dumps(g['files'],sort_keys=True))&0xffffffff)+'"'
def gjson(i):
    g=G[i]; return {'id':i,'description':g['d'],'updated_at':g['u'],'files':{k:{'filename':k,'content':v,'truncated':False,'raw_url':'https://gist.githubusercontent.com/x/'+i+'/raw/'+k} for k,v in g['files'].items()}}
CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Authorization, Content-Type, Accept, If-None-Match','Access-Control-Allow-Methods':'GET, POST, PATCH, OPTIONS','Access-Control-Expose-Headers':'ETag'}
def handler(who):
    def h(route,req):
        u=req.url; m=req.method
        if m=='OPTIONS': return route.fulfill(status=204,headers=CORS)
        path=u.split('api.github.com')[1].split('?')[0]
        body=''; st=200; hd=dict(CORS)
        if m=='POST' and path=='/gists':
            d=json.loads(req.post_data); i=nid(); G[i]={'d':d.get('description',''),'files':{k:v['content'] for k,v in d['files'].items()},'u':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
            body=json.dumps(gjson(i)); st=201
        elif m=='GET' and path=='/gists':
            L=sorted(G.keys(),key=lambda k:G[k]['u'],reverse=True); body=json.dumps([{'id':k,'description':G[k]['d'],'updated_at':G[k]['u'],'files':{n:{'filename':n,'raw_url':'https://gist.githubusercontent.com/x/'+k+'/raw/'+n} for n in G[k]['files']}} for k in L])
        elif path.startswith('/gists/'):
            i=path.split('/')[2]
            if i not in G: st=404; body='{}'
            elif m=='GET':
                e=etag(G[i]); hd['ETag']=e
                if req.headers.get('if-none-match')==e: st=304; body=''
                else: body=json.dumps(gjson(i))
            elif m=='PATCH':
                d=json.loads(req.post_data)
                for k,v in d['files'].items():
                    if v is None: G[i]['files'].pop(k,None)
                    else: G[i]['files'][k]=v['content']
                G[i]['u']=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
                body=json.dumps(gjson(i))
        LOG.append((who,m,path,st,len(body)))
        hd['Content-Type']='application/json'
        route.fulfill(status=st,headers=hd,body=body)
    return h
def raw(route,req):
    p=req.url.split('/raw/');i=p[0].split('/')[-1];k=p[1]
    v=G.get(i,{}).get('files',{}).get(k,'')
    LOG.append(('raw','GET',k,200,len(v)))
    route.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=v)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    def page(ctx,who,file):
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(who+':'+str(e)[:200]))
        pg.route('https://api.github.com/**',handler(who));pg.route('https://gist.githubusercontent.com/**',raw)
        pg.goto('file://'+file);pg.wait_for_timeout(700);return pg
    hc=b.new_context(viewport={'width':1180,'height':820});gc=b.new_context(viewport={'width':1180,'height':820})
    res={}
    hostfile=old or f
    h=page(hc,'H',hostfile)
    h.evaluate("()=>{localStorage.clear();localStorage.setItem('gsmTok','ghp_test1234');UI.mpNew=1;newGameReal('式秀');}")
    h.wait_for_function("()=>G&&G.mp&&G.mp.id",timeout=20000);sid=h.evaluate("G.mp.id")
    res['status_has_world_at_start']='world.txt' in G[sid]['files']
    if old:
        h.close();h=page(hc,'H',f)
        h.evaluate("()=>{mpHostCont();}");h.wait_for_timeout(2500)
    g=page(gc,'G',f)
    g.evaluate("()=>{localStorage.clear();localStorage.setItem('gsmTok','ghp_test1234');topMode('two');UI.mpJoin=1;MPL.st='idle';render();}")
    g.wait_for_selector('.mpg .btn',timeout=20000);g.click('.mpg .btn')
    g.wait_for_selector('.mphg .hcard',timeout=20000)
    g.evaluate("()=>{const L=[...document.querySelectorAll('.mphg .hcard')];L[3].click();}");g.wait_for_timeout(300)
    g.evaluate("()=>{[...document.querySelectorAll('#hsheet button')].find(b=>b.textContent.includes('受け持つ')).click();}")
    g.wait_for_timeout(1500);h.evaluate("()=>mpSyncNow()");h.wait_for_function("()=>G.mp.gh>0&&G.P&&G.P.length===2",timeout=30000)
    h.wait_for_timeout(1500);g.evaluate("()=>mpSyncNow()");g.wait_for_function("()=>mpIsP()",timeout=40000)
    res['migrated_status_has_world']='world.txt' in G[sid]['files']; res['wid']=json.loads(G[sid]['files'].get('wid.json','{}')).get('wid')
    res['world_gist_size']=len(G.get(res['wid'],{}).get('files',{}).get('world.txt','')) if res['wid'] else 0
    res['status_size']=sum(len(v) for v in G[sid]['files'].values())
    # 1 週進める
    n0=h.evaluate("G.mp.n")
    g.evaluate("()=>doWeekUI()");h.evaluate("()=>doWeekUI()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n0,timeout=40000)
    g.wait_for_timeout(1500);g.evaluate("()=>mpSyncNow()");g.wait_for_function("(n)=>MPG.n>n",arg=n0,timeout=40000)
    # しばらく何もしないで読みの量を見る
    res['flow_api']={'H':sum(1 for x in LOG if x[0]=='H'),'G':sum(1 for x in LOG if x[0]=='G')};res['counter']=[h.evaluate("synCount()"),g.evaluate("synCount()")]
    LOG.clear();h.wait_for_timeout(130000)
    gets=[x for x in LOG if x[1]=='GET' and x[2].startswith('/gists/')]
    res['idle150s']={'requests':len(LOG),'gets':len(gets),'304':sum(1 for x in gets if x[3]==304),'bytes':sum(x[4] for x in LOG)}
    LOG.clear();n1=h.evaluate("G.mp.n");g.evaluate("()=>doWeekUI()");h.wait_for_timeout(800);h.evaluate("()=>doWeekUI()")
    h.wait_for_function("(n)=>G.mp.n>n",arg=n1,timeout=40000);g.wait_for_timeout(1500);g.evaluate("()=>mpSyncNow()");g.wait_for_function("(n)=>MPG.n>n",arg=n1,timeout=40000)
    res['week2_api']={'H':[x[1]+x[2][:12]+str(x[3]) for x in LOG if x[0]=='H'],'G':[x[1]+x[2][:12]+str(x[3]) for x in LOG if x[0]=='G']}
    res['band']=g.evaluate("document.querySelector('.mpb .sync')&&document.querySelector('.mpb .sync').innerText");g.screenshot(path='/tmp/vn/sn_band.png',clip={'x':0,'y':0,'width':1180,'height':200})
    res['guest_n']=g.evaluate("MPG.n");res['host_n']=h.evaluate("G.mp.n")
    res['list_has_data_gist']=any(G[k]['d'].endswith('(データ)') for k in G)
    print(json.dumps(res,ensure_ascii=False));print('errs',errs[:5])
