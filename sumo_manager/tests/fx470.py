# v470 設定の効き目テスト。使い方: python3 tests/fx470.py 本体.html [出力.json]
import sys,json
from playwright.sync_api import sync_playwright
F=sys.argv[1];OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/fx.json'
ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
js=open(__file__.replace('.py','.js'),encoding='utf-8').read()
with sync_playwright() as p:
  br=p.chromium.launch();pg=br.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+F);pg.wait_for_timeout(1500);pg.evaluate("(js)=>{(0,eval)(js);FX.prep();}",js)
  n=pg.evaluate("FX.tests.length");res=[]
  ids=pg.evaluate("FX.tests.map(t=>t.id)")
  for i in range(n):
    if ONLY and not any(ids[i].startswith(o) for o in ONLY):continue
    try:r=pg.evaluate("(i)=>{const t=FX.tests[i];const x=FX.run(t,t.sd||[11,22,33]);x.c=t.c;x.n=t.n;x.e=t.e;return x;}",i)
    except Exception as e: r={'id':i,'err':str(e)[:200],'ok':False}
    res.append(r);print(('OK ' if r.get('ok') else 'NG ')+json.dumps(r,ensure_ascii=False),flush=True)
  br.close()
json.dump({'res':res,'errs':errs},open(OUT,'w'),ensure_ascii=False,indent=0)
print('OK',sum(1 for r in res if r.get('ok')),'/',len(res),'pageerrors',len(errs))
