# 投げられた力士の倒れ方の見本 fall1〜fall3(ダルマさん「もう何パターンかサンプル作成 ひっくり返って頭の位置を変える 手足を大の字に広げる」)
# 同じ一番(上手投げ・下手投げ)を、倒れ方の型 window.DHFALL=1/2/3 で撮る。動画(mp4)と、倒れたあとの止め絵(png)。
from playwright.sync_api import sync_playwright
import sys, os, subprocess, glob, shutil, json
f=os.path.abspath(sys.argv[1]); out=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else 'samples')
SETUP="()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}"
FIND=r"""()=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<20000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;
 const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});if(/^(上手|下手)投げ$/.test(f.k)&&!f.ev.some(x=>x.e==='uchi')&&f.ev.length<=7)return JSON.stringify({w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false});}return null;}"""
with sync_playwright() as p:
    br=p.chromium.launch();B=None
    CASES=[(1,.35,'limb1'),(1,.55,'limb2'),(1,.75,'limb3'),(2,.55,'limb2_side'),(3,.55,'limb2_big')] if len(sys.argv)>3 and sys.argv[3]=='limb' else [(1,.55,'head1'),(2,.55,'head2'),(3,.55,'head3')] if len(sys.argv)>3 and sys.argv[3]=='head' else [(i,None,'fall%d'%i) for i in (1,2,3)]
    for fp,lk,nm in CASES:
        tmp='/tmp/vf'+str(fp);shutil.rmtree(tmp,ignore_errors=True)
        ctx=br.new_context(viewport={'width':1180,'height':820},device_scale_factor=2,record_video_dir=tmp,record_video_size={'width':1180,'height':820})
        pg=ctx.new_page();pg.goto('file://'+f);pg.wait_for_timeout(1000);pg.evaluate(SETUP)
        if B is None:B=pg.evaluate(FIND);print(B[:200])
        pg.evaluate("(a)=>{window.DHFALL=a[1];if(a[2])window.DHLIMB=a[2];UI.dhO=[JSON.parse(a[0])];fsOpen('o',0);}",[B,fp,lk]);pg.wait_for_timeout(15500)
        bb=pg.evaluate("()=>{const g=[...document.querySelectorAll('#fsov svg g[data-h]')].find(x=>x.querySelector('.legs')&&+x.querySelector('.legs').getAttribute('opacity')>0);const r=(g||document.querySelector('#fsov svg')).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];}");pg.screenshot(path=os.path.join(out,nm+'.png'),clip={'x':bb[0]-150,'y':bb[1]-150,'width':300,'height':300})
        ctx.close();v=glob.glob(tmp+'/*.webm')[0]
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5.8','-i',v,'-vf','scale=1180:-2','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p',os.path.join(out,nm+'.mp4')])
    print('ok')
