# 今場所の目標のボタンにごほうびを出す見本 mo1〜mo3(ダルマさん「ごほうびを大きくする案…」→ 案 3)
# usage: python3 tools/mkmosamples.py 本体(v255 以上).html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
SETUP = """()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let g=0;
 while(!G.ev.some(e=>e.k==='mok')&&g++<60){G.ev=G.ev.filter(e=>e.k==='mok');if(G.ev.some(e=>e.k==='mok'))break;if(G.phase==='train')doWeek();else if(G.phase==='basho'){UI.bouts=advanceDay();}else nextCycle();}
 G.ev=G.ev.filter(e=>e.k==='mok');omH().mokS=2;UI.view='home';try{applySkin('urushik');}catch(e){}render();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}"""
JS = r"""(v)=>{const h=omH(),M=h.mok,sk=(h.mokS||0)+1;
 const rw=g=>{const W0=OMRW[g.lv],m=omMul(g.lv,sk);return {rep:Math.round(W0.rep*m*10)/10,sup:Math.round(W0.sup*m),m:Math.round(W0.m*m),mul:m};};
 const bs=[...document.querySelectorAll('.ev button')].filter(b=>/やさしい:|ふつう:|むずかしい:/.test(b.textContent));const ev=bs[0].closest('.ev');
 const st=document.createElement('style');document.head.appendChild(st);
 const nx=omMul('n',sk);
 if(v===1){bs.forEach((b,i)=>{const r=rw(M.opts[i]);b.textContent+='(評判+'+r.rep+'・後援会+'+r.sup+'・'+r.m+'万円)';});
  ev.querySelector('.sdq').insertAdjacentHTML('afterend','<div style="color:#e0b44a;font-size:13px;margin:6px 0 2px">いま '+(sk-1)+' 場所続けて達成中。次に果たすと '+nx+' 倍(やさしい目標は倍率なし)</div>');}
 if(v===2){st.textContent='.ev .btns button{display:inline-flex;flex-direction:column;align-items:flex-start;gap:3px;text-align:left}.ev .btns button small{font-size:11px;opacity:.75;letter-spacing:0}.mos{float:right;font-size:12px;color:#1a140c;background:#e0b44a;border-radius:10px;padding:1px 10px;margin-left:8px}';
  bs.forEach((b,i)=>{const r=rw(M.opts[i]);b.innerHTML='<span>'+b.textContent+'</span><small>ごほうび 評判 +'+r.rep+'・後援会 +'+r.sup+' 人・ご祝儀 '+r.m+' 万円'+(r.mul>1?'('+r.mul+' 倍)':'')+'</small>';});
  ev.querySelector('.sdh').insertAdjacentHTML('beforeend','<span class="mos">'+(sk-1)+' 場所連続で達成中 → 次は '+nx+' 倍</span>');}
 if(v===3){st.textContent='.mochip{display:flex;gap:4px;margin-top:5px}.mochip i{font-style:normal;font-size:11px;padding:1px 7px;border-radius:9px;background:#2a2116;border:1px solid #6b5530;color:#e8dcc0}.mochip i.x{background:#e0b44a;color:#1a140c;border-color:#e0b44a;font-weight:700}.ev .btns{align-items:flex-start}.ev .btns>div{display:inline-flex;flex-direction:column}.momt{display:flex;align-items:center;gap:8px;margin:6px 0;font-size:13px;color:#e8dcc0}.momt b{color:#e0b44a;letter-spacing:3px;font-size:15px}';
  bs.forEach((b,i)=>{const r=rw(M.opts[i]);const w=document.createElement('div');b.parentNode.insertBefore(w,b);w.appendChild(b);w.insertAdjacentHTML('beforeend','<div class="mochip"><i>評判 +'+r.rep+'</i><i>後援会 +'+r.sup+'</i><i>'+r.m+' 万円</i>'+(r.mul>1?'<i class="x">×'+r.mul+'</i>':'')+'</div>');});
  const dots=[1,2,3,4,5].map(k=>k<=sk-1?'●':'○').join('');ev.querySelector('.sdq').insertAdjacentHTML('afterend','<div class="momt">続けて達成 <b>'+dots+'</b> '+(sk-1)+' 場所(2 場所 1.2 倍・3 場所 1.4 倍・5 場所 1.6 倍)</div>');}
 ev.scrollIntoView({block:'center'});const r=ev.getBoundingClientRect();return [r.x,r.y,r.width,r.height];}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1000); pg.evaluate(SETUP)
            x, y, w, hh = pg.evaluate(JS, v); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, 'mo%d%s.png' % (v, '' if nm == 'pad' else '_phone')), clip={'x': 0, 'y': max(0, y - 10), 'width': vp[0], 'height': min(vp[1] - max(0, y - 10), hh + 20)})
            print('mo%d' % v, nm, errs[:2]); pg.close()
    br.close()
