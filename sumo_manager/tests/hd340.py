# v337:上の帯がはみ出さないか(字を大きくした iPad をまねる)。usage: python3 hd340.py 本体.html
import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in [1180,1024,820,390]:
      for zoom in [1,1.3]:
        pg=b.new_page(viewport={'width':w,'height':800});pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
        r=pg.evaluate("""(z)=>{localStorage.clear();newGameReal('式秀');UI.title=false;UI.start=null;document.documentElement.style.fontSize=(16*z)+'px';
          const st=document.createElement('style');st.textContent='#hdr .row{zoom:'+z+'}';document.head.appendChild(st);
          go('sys');const h=document.getElementById('hdr');h.querySelector('.cal').textContent='2029年 名古屋場所・稽古 第1週';hdrFit();
          const r=h.querySelector('.row');const R=r.getBoundingClientRect();const mx=Math.max(...[...r.querySelectorAll('*')].map(e=>e.getBoundingClientRect().right));
          return {cls:h.className,over:Math.round(mx-R.right),h:Math.round(h.getBoundingClientRect().height)}}""",zoom)
        print(w,zoom,r);pg.screenshot(path='/tmp/hd340_%d_%s.png'%(w,zoom),clip={'x':0,'y':0,'width':w,'height':140});pg.close()
