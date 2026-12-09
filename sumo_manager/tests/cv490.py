# v490 会話:マネージャーの新弟子の話に、親方が合う返事をするか(一般の話に「その子」と言わない・○○君の話に帳簿の返事をしない)
import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(1500)
  r=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const a={role:'マネージャー',who:'高橋 亨'};
   const L=['入門の希望者が少なくて、どの部屋も苦労しているようです。','今年は新弟子が少ない年です。どこの部屋も、いい子の取り合いです。','中学を卒業する子の話が、いくつか入っています。','佐藤 翔君は身長 188cm。もう一度見に行きたいです。','知り合いの紹介の話です。埼玉の高校の子(18 歳)がいるそうです。','候補の子の家に、手紙を出しておきました。'];
   const out={};L.forEach(l=>{const S=new Set();for(let sd=0;sd<60;sd++){const r=cvReply(a,l,sd);S.add(Array.isArray(r)?r.join('/'):String(r&&r.t||r));}out[l.slice(0,14)]=[...S];});return JSON.stringify(out,null,0);}""")
  import json as J;d=J.loads(r);bad=0
  SP=('その子','縁があれば','親御さん','何度か会い')
  for k,v in d.items():
    gen=k.startswith(('入門の希望','今年は新弟子','中学を卒業'))
    for x in v:
      if gen and any(w in x for w in SP): bad+=1;print('NG 一般の話に決まった子の返事',k,x)
      if not gen and not any(w in x for w in SP): bad+=1;print('NG 決まった子の話に合わない返事',k,x)
  print('cv490 bad',bad);b.close()
