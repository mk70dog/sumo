# v340:親方の能力の新しい決め方を測る。usage: python3 oy343.py 本体.html
import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
    r=pg.evaluate("""()=>{const K=['osh','yot','waz','tai','sei','meki'];const out=[];
     ['伊勢ヶ濱','二所ノ関','八角','玉ノ井','湊川','九重','高田川','安治川','追手風','式秀','音羽山','武蔵川'].forEach(h=>{localStorage.clear();newGameReal(h);const o=G.heya[0].oy;out.push(h+'('+G.heya[0].o+') '+G.heya[0].oyT+' '+K.map(k=>o[k]).join('・'));});
     const st=G.staff.filter(s=>s.role==='co').map(s=>s.n+' '+K.map(k=>s.sk[k]).join('・')+' 人柄'+s.hito+' 教え方'+s.tch);
     const all=TOSHI.map(t=>oySkByMyo(t[0]));const avg={};K.forEach(k=>{avg[k]=Math.round(all.reduce((a,x)=>a+x[k],0)/all.length*10)/10;});
     const mx={};K.forEach(k=>{mx[k]=[Math.min(...all.map(x=>x[k])),Math.max(...all.map(x=>x[k]))];});
     return {out,st,avg,mx};}""")
    print(json.dumps(r,ensure_ascii=False,indent=1),errs)
