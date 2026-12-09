# v487 始めるときの選ぶ欄が、はじめは何も選ばれていない(4 サイズ)。二人相撲の親の各段・一人相撲の実在の部屋と独立の「師匠の取り口」。
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
with sync_playwright() as p:
  b=p.chromium.launch();bad=0
  for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(2000);R={}
    on=lambda:pg.evaluate("()=>document.querySelectorAll('.c3side .c3on1').length")
    pg.locator('.c3side button',has_text='二人相撲').first.click();pg.wait_for_timeout(400)
    pg.locator('.c3side button',has_text='親になる').first.click();pg.wait_for_timeout(400)
    R['k0']=on();R['k0t']=pg.evaluate("()=>document.querySelector('.c3side .c3st span').textContent")
    if nm=='ipadL':pg.screenshot(path=out+'/uns487_two_'+nm+'.png')
    pg.locator('.c3side button',has_text='点数勝負').first.click();pg.wait_for_timeout(400)
    R['y0']=on();pg.locator('.c3side button',has_text='10 年').first.click();pg.wait_for_timeout(300)
    R['c0']=on();pg.locator('.c3side .c3b').first.click();pg.wait_for_timeout(300)
    R['yBack']=on();pg.locator('.c3side .c3b').first.click();pg.wait_for_timeout(300);R['kBack']=on()
    R['kBt']=pg.evaluate("()=>document.querySelector('.c3side .c3st span').textContent")
    # 一人相撲:実在の部屋
    pg.evaluate("()=>{topMode(null)}");pg.wait_for_timeout(300)
    pg.locator('.c3side button',has_text='一人').first.click();pg.wait_for_timeout(300)
    pg.locator('.c3side button',has_text='実在の部屋').first.click();pg.wait_for_timeout(700)
    pg.locator('.hcard',has_text='高田川').first.click();pg.wait_for_timeout(600)
    R['rv']=pg.evaluate("()=>document.querySelector('#hsheet #r_t').value");R['rdis']=pg.evaluate("()=>document.querySelector('#hsheet button.btn.main').disabled")
    if nm in('ipadL','phone'):pg.screenshot(path=out+'/uns487_real_'+nm+'.png')
    pg.select_option('#hsheet #r_t','押');pg.wait_for_timeout(200)
    R['rdis2']=pg.evaluate("()=>document.querySelector('#hsheet button.btn.main').disabled")
    pg.locator('#hsheet button.btn.main').click();pg.wait_for_timeout(1200)
    R['started']=pg.evaluate("()=>!!(typeof G!=='undefined'&&G&&G.R)")
    # 独立
    pg.evaluate("()=>{localStorage.clear();G=null;UI.title=true;UI.mode=null;UI.start=null;render();}");pg.wait_for_timeout(500)
    pg.locator('.c3side button',has_text='一人').first.click();pg.wait_for_timeout(300)
    pg.locator('.c3side button',has_text='独立する').first.click();pg.wait_for_timeout(700)
    pg.locator('.hcard,.dkc,div',has_text='大鳴戸').last.click() if False else pg.evaluate("()=>dokSheet('大鳴戸')");pg.wait_for_timeout(600)
    R['dv']=pg.evaluate("()=>document.querySelector('#hsheet #r_t').value")
    pg.locator('#hsheet .dkw input').first.check();pg.wait_for_timeout(300)
    R['ddis']=pg.evaluate("()=>document.querySelector('#dkgo').disabled")
    if nm in('ipadL','phone'):pg.screenshot(path=out+'/uns487_dok_'+nm+'.png')
    pg.select_option('#hsheet #r_t','四');pg.wait_for_timeout(300)
    R['ddis2']=pg.evaluate("()=>document.querySelector('#dkgo').disabled")
    ov=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    ok=R['k0']==0 and R['y0']==0 and R['c0']==0 and R['yBack']==1 and R['kBack']==1 and R['rv']=='?' and R['rdis'] and not R['rdis2'] and R['started'] and R['dv']=='?' and R['ddis'] and not R['ddis2'] and ov and not errs
    bad+=0 if ok else 1;print('OK' if ok else 'NG',nm,R,ov,errs[:3]);pg.close()
  b.close();print('bad',bad)
