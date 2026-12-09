# v502(v501 のテスト+記録の行に番号なし) 不具合の報告を Gist に送るとき番号を出さない・別の iPad でも同じ Gist に足す(GitHub の API を page.route でまねる。鍵はダミー)
import sys, json
from playwright.sync_api import sync_playwright
f=sys.argv[1]
CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Authorization, Content-Type, Accept','Access-Control-Allow-Methods':'GET, POST, PUT, PATCH, OPTIONS'}
def run(pre):
    ST={'gists':dict(pre),'log':[]}
    def h(route,req):
        if req.method=='OPTIONS': return route.fulfill(status=204,headers=CORS)
        u=req.url.split('api.github.com')[1].split('?')[0];m=req.method;ST['log'].append(m+' '+u)
        def J(st,o): route.fulfill(status=st,headers=dict(CORS,**{'Content-Type':'application/json'}),body=json.dumps(o))
        if u.startswith('/repos/'): return J(403,{'message':'Resource not accessible'})
        if u=='/gists' and m=='GET':
            return J(200,[{'id':k,'description':v['d'],'updated_at':v['u']} for k,v in ST['gists'].items()])
        if u=='/gists' and m=='POST':
            d=json.loads(req.post_data);ST['gists']['new1']={'d':d['description'],'u':'2026-12-09','f':list(d['files'])};return J(201,{'id':'new1'})
        if u.startswith('/gists/') and m=='PATCH':
            i=u.split('/')[2]
            if i not in ST['gists']: return J(404,{})
            ST['gists'][i].setdefault('f',[]);ST['gists'][i]['f']+=list(json.loads(req.post_data)['files']);return J(200,{'id':i})
        return J(404,{})
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.route('https://api.github.com/**',h);pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();localStorage.setItem('gsmTok','ghp_dummy');newGameReal('式秀');UI.view='sys';render();}")
        out=[]
        for k in range(2):
            pg.evaluate("()=>sysSendGH()");pg.wait_for_timeout(2500)
            modal=pg.evaluate("()=>{const m=document.querySelector('#mbox');return m?m.innerText:''}")
            out.append(modal);pg.screenshot(path='/tmp/vn/lg501_%d.png'%k);pg.evaluate("()=>closeM()");pg.wait_for_timeout(1500)
        panel=pg.evaluate("()=>{const e=document.querySelector('.lgbox');return e?e.innerText:''}")
        logt=pg.evaluate("()=>{try{return sysReport()}catch(e){return ''}}")
        b.close()
        return {'modals':out,'panel':panel,'gists':{k:len(v.get('f',[])) for k,v in ST['gists'].items()},'posts':sum(1 for x in ST['log'] if x=='POST /gists'),'errs':errs,'logHasId':any(x in logt for x in ('new1','g9'))}
ok=True
# ① Gist がない → 1 つ作り、2 回目は同じものに足す
r1=run({});print(json.dumps(r1,ensure_ascii=False))
ok&= r1['posts']==1 and r1['gists'].get('new1')==4
# ② 別の iPad で前に作った Gist がある(この iPad は覚えていない)→ 新しく作らず、新しいほうに足す
r2=run({'old':{'d':'Grand Sumo Manager 不具合の報告','u':'2026-12-01'},'g9':{'d':"It's a Sumo World 不具合の報告",'u':'2026-12-09'},'mp':{'d':"It's a Sumo World 二人相撲",'u':'2026-12-10'}})
print(json.dumps(r2,ensure_ascii=False))
ok&= r2['posts']==0 and r2['gists'].get('g9')==4 and r2['gists'].get('old',0)==0 and r2['gists'].get('mp',0)==0
for r in (r1,r2):
    for m in r['modals']: ok&= ('番号' not in m) and ('new1' not in m) and ('g9' not in m) and ('ログを見て' in m)
    ok&= ('Gist 番号' not in r['panel']) and ('new1' not in r['panel']) and not r['errs'] and (len(sys.argv)<3 or not r['logHasId'])
print('OK' if ok else 'NG')
