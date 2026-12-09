# v494 見本:メディアの学生の記事から、その学校とのつきあいへ(ダルマさん 12-09「メディアの新弟子の情報は…とっておき?」→ 案 →「実施」)
# A=札にボタン → 押すと学校の札の窓 / B=札の中に関係の帯と挨拶・出稽古のボタン
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O='samples/img/'
CSS=""".msb{margin-top:6px;display:inline-flex;align-items:center;gap:6px;border:1px solid #c9a24a;color:#e0b44a;background:#1b1408;border-radius:14px;padding:2px 10px;font:12.5px/1.6 var(--kaku);cursor:pointer}
.msb b{color:#f6d77a}.msb small{color:#a99d84}
.msi{margin-top:6px;border-top:1px dashed #c9a24a55;padding-top:6px;font:12.5px var(--kaku)}
.msi .r{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.msi .n{color:#f3e7c9;font-weight:700}
.msi .bar{flex:1;min-width:80px;height:7px;border-radius:4px;background:#ffffff1c;position:relative;overflow:hidden}.msi .bar i{position:absolute;left:0;top:0;bottom:0;background:#a8823c}.msi .bar u{position:absolute;left:20%;top:-2px;bottom:-2px;border-left:2px solid #f6d77a}
.msi .st{font-size:11.5px;color:#a99d84}.msi .st.ok{color:#5cb85c}
.msi .bt{display:flex;gap:6px;margin-top:5px;flex-wrap:wrap}"""
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
SETUP="""()=>{localStorage.clear();newGameReal('大鳴戸');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);for(let k=0;k<5;k++){try{closeM()}catch(e){}}
 if(!G.ama)amaInit();const U=G.ama.filter(a=>a.kind==='大'&&a.yr<=2).sort((x,y)=>y.T-x.T)[0],H=G.ama.filter(a=>a.kind==='高'&&a.yr>=3).sort((x,y)=>y.T-x.T)[0];
 G.rel[U.sch]=6;G.rel[H.sch]=23;
 mAdd('loc','近所の'+schLabel(U.sch)+'の'+U.n+'('+U.age+' 歳)は伸びる。全国大会でも上位に入る力がある。',{k:'amaT',aid:U.id,n:U.n,due:G.bnum+6},'答え合わせは 1 年のうち(全国 8 強以上)');
 mAdd('sp',schLabel(H.sch)+'の'+H.n+'('+H.age+' 歳)、複数の部屋が勧誘。本人は角界入りに前向き。',{k:'ama',aid:H.id,c:1},'答え合わせは卒業のとき');
 window._S=[[U.n,U.sch,U.yr,'大'],[H.n,H.sch,H.yr,'高']];UI.krT='med';go('kiroku');return window._S;}"""
INJ="""(mode)=>{const S=window._S;const cards=[...document.querySelectorAll('.mit')];
 S.forEach(([nm,sch,yr,k])=>{const c=cards.find(x=>x.querySelector('.mt').textContent.includes(nm));if(!c)return;const x=Math.round(G.rel[sch]||0);const lab=schLabel(sch);
  const st=x>=20?'<span class="st ok">卒業前に紹介してくれる</span>':'<span class="st">紹介まで あと '+(20-x)+'</span>';
  if(mode==='A')c.insertAdjacentHTML('beforeend','<div><span class="msb">🏫 <b>'+lab+'</b>とつきあう <small>関係 '+x+'</small></span></div>');
  else c.insertAdjacentHTML('beforeend','<div class="msi"><div class="r"><span class="n">'+lab+'</span><span>関係 <b>'+x+'</b></span><span class="bar"><i style="width:'+Math.min(100,x)+'%"></i><u></u></span>'+st+'</div><div class="bt"><button class="btn sm">親方が挨拶<small> +5・5 万円</small></button><button class="btn sm">出稽古に招く<small> +7・10 万円</small></button></div></div>');});}"""
POP="""()=>{const [nm,sch,yr,k]=window._S[0];const x=Math.round(G.rel[sch]||0);const c=schOf(sch);
 openM('<h2>'+schLabel(sch)+'とのつきあい</h2><div class="skc"><div class="grid" style="grid-template-columns:1fr"><div class="cd"><div class="hd"><div><div class="nmx">'+schLabel(sch)+'</div><div class="subx">'+c[2]+(c[1]==='大'?'・大学':'・高校')+'</div></div><span class="st far">あと '+(20-x)+'</span></div><div class="rlrow"><span class="num">'+x+'</span><div class="rb"><i class="lo" style="width:'+x+'%"></i><u></u></div></div><div class="act"><button class="btn sm">親方が挨拶<small>関係 +5・5 万円</small></button><button class="btn sm">出稽古に招く<small>関係 +7・10 万円</small></button></div></div></div></div>'+
 '<p class="kaku" style="font-size:13px">記事に出た子:<b>'+nm+'</b>('+yr+' 年生)。関係が <b>20 以上</b>なら、卒業の前に監督が紹介してくれます(新弟子タブに出ます)。関係は 1 場所ごとに少しずつ下がります。</p><p class="kaku mute" style="font-size:12px">学校とのつきあいの一覧(新弟子タブ)にも、この学校が出るようになります。</p><div class="btns"><button class="btn main">閉じる</button></div>');}"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    for mode in ['A','B']:
      pg=b.new_page(viewport={'width':w,'height':h})
      pg.goto('file://'+f);pg.wait_for_timeout(1500)
      print(pg.evaluate(SETUP));pg.wait_for_timeout(700);shut(pg)
      pg.add_style_tag(content=CSS);pg.evaluate(INJ,mode);pg.wait_for_timeout(200)
      pg.evaluate("()=>{document.querySelector('.mgrid').id='shotm'}")
      el=pg.locator('#shotm');bx=el.bounding_box()
      pg.evaluate("()=>{const g=document.querySelector('.mgrid');[...g.children].slice(4).forEach(x=>x.remove())}")
      pg.locator('#shotm').screenshot(path=O+'ms497_%s_%s.png'%(mode,nm))
      if mode=='A':
        pg.evaluate(POP);pg.wait_for_timeout(400);pg.screenshot(path=O+'ms497_Apop_%s.png'%nm)
      pg.close()
  b.close()
