# v354 「GitHub に送る」の確認:GitHub の API を page.route でまねる。① sumo の reports 枝に書ける ② 書けない(403)→ 非公開の Gist
import sys, json, base64
from playwright.sync_api import sync_playwright
f=sys.argv[1]
CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Authorization, Content-Type, Accept','Access-Control-Allow-Methods':'GET, POST, PUT, PATCH, OPTIONS'}
def run(mode):
    ST={'branch':False,'files':{},'gists':{},'log':[]}
    def h(route,req):
        if req.method=='OPTIONS': return route.fulfill(status=204,headers=CORS)
        u=req.url.split('api.github.com')[1].split('?')[0];m=req.method;ST['log'].append(m+' '+u)
        def J(st,o): route.fulfill(status=st,headers=dict(CORS,**{'Content-Type':'application/json'}),body=json.dumps(o))
        if u.startswith('/repos/mk70dog/sumo/contents/'):
            if mode=='deny': return J(403,{'message':'Resource not accessible'})
            d=json.loads(req.post_data)
            if not ST['branch']: return J(404,{'message':'Branch reports not found'})
            ST['files'][u.split('/contents/')[1]]=base64.b64decode(d['content']).decode('utf-8');return J(201,{})
        if u=='/repos/mk70dog/sumo/git/ref/heads/main': return J(200,{'object':{'sha':'abc'}})
        if u=='/repos/mk70dog/sumo/git/refs': ST['branch']=True;return J(201,{})
        if u=='/gists' and m=='POST':
            d=json.loads(req.post_data);ST['gists']['g1']={k:v['content'] for k,v in d['files'].items()};return J(201,{'id':'g1'})
        return J(404,{})
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.route('https://api.github.com/**',h);pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();localStorage.setItem('gsmTok','ghp_test');newGameReal('式秀');UI.view='sys';render();}")
        has=pg.evaluate("()=>!!document.querySelector('.lgbox')")
        pg.evaluate("()=>sysSendGH()");pg.wait_for_timeout(2500)
        modal=pg.evaluate("()=>{const m=document.querySelector('#mbox');return m?m.innerText.slice(0,120):''}")
        pg.screenshot(path='/tmp/vn/lg_'+mode+'.png')
        return {'panel':has,'files':{k:len(v) for k,v in ST['files'].items()},'gist':{k:len(v) for k,v in ST['gists'].get('g1',{}).items()},'modal':modal,'reportHead':(list(ST['files'].values()) or list(ST['gists'].get('g1',{}).values()) or [''])[0][:60],'errs':errs}
print(json.dumps(run('ok'),ensure_ascii=False));print(json.dumps(run('deny'),ensure_ascii=False))
