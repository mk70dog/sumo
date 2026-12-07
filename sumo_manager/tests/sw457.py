# 使い方: mkdir -p /tmp/srv && ln -sfn リポジトリ /tmp/srv/sumo && python3 sumo_manager/tests/sw457.py  (v457 の名前は最新版に合わせて書き換える)
# sw.js のテスト:2 回目に開いたとき、本体をネットから取り直さないか(サーバーはこのスクリプトの中で立てて、終わったら止める)
import threading,functools,time,http.server,socketserver
from playwright.sync_api import sync_playwright
hits=[]
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):hits.append(self.path)
Hd=functools.partial(H,directory='/tmp/srv')
srv=socketserver.ThreadingTCPServer(('127.0.0.1',8766),Hd);srv.daemon_threads=True
threading.Thread(target=srv.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  b=p.chromium.launch();ctx=b.new_context();pg=ctx.new_page()
  t=time.time();pg.goto('http://127.0.0.1:8766/sumo/');pg.wait_for_url('**/sumo_manager_v457.html',timeout=90000);pg.wait_for_function("typeof G!=='undefined'",timeout=90000);print('1st',round(time.time()-t,1))
  pg.evaluate("navigator.serviceWorker.register('/sumo/sw.js',{scope:'/sumo/'})");pg.reload();pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.controller",timeout=90000);pg.wait_for_timeout(10000)
  print('cache',pg.evaluate("caches.open('sumo-manager-1').then(c=>c.keys()).then(k=>k.map(r=>r.url.replace(/^.*\\/sumo\\//,'')))"))
  n1=sum('v457.html' in h for h in hits);pg.close();pg=ctx.new_page()
  t=time.time();pg.goto('http://127.0.0.1:8766/sumo/');pg.wait_for_url('**/sumo_manager_v457.html',timeout=90000);pg.wait_for_function("typeof G!=='undefined'",timeout=90000);print('2nd',round(time.time()-t,1))
  print('v457 requests: before 2nd',n1,'after',sum('v457.html' in h for h in hits))
  b.close()
finally:
  srv.shutdown()
