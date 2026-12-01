# v284 -> v285:取組をリアルに(ダルマさん「取り組み動画 土俵際になりやすい 土俵際で回り込んだり入れ替わったりが欲しい 中央付近で組んで差し手争いがあまりない
#   投げの撃ち合いがない 物言い 際どい試合が少ない」→ 案 →「実施」)。
# 計算(fight):土俵際で残る(回り込み・入れ替わり・残った。1 番に 2 回まで)、四つの序盤の差し手争い(中央で動きが小さい)、投げの打ち合い、
#   際どい決着(res.close)。物言いは際どい一番で 35%、そのほかは土俵際の決まり手で関取 3%・幕下以下 1.5%(推定)。幕下以下でもつく。
# 動き(dhPlanEv・dhAt):向きを取組の中で回す(P の 7 番目=向きの角度。最後の向きからの差)。回り込みは土俵際を回り、入れ替わりは 180 度回る。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=284;\nconst SAVE='sumoManager284',SAVE283", "const APPV=285;\nconst SAVE='sumoManager285',SAVE284='sumoManager284',SAVE283")
rep('[SAVE283,SAVE282', '[SAVE284,SAVE283,SAVE282')
rep('<title>Grand Sumo Manager v284', '<title>Grand Sumo Manager v285')
# ---- 計算 ----
rep("let p=0;const behind=[false,false];", "let p=0;const behind=[false,false];let cls=0,zc=0;/* v285 cls=際どい決着、zc=土俵際で残った回数 */")
rep("hard:x==='hard'||(k2!==k&&!HIGI.includes(k2))};};", "hard:x==='hard'||(k2!==k&&!HIGI.includes(k2)),close:cls};};")
rep("for(let i=1;i<=12;i++){\n  const P=S.map(",
"""for(let i=1;i<=12;i++){
  /* v285 四つの序盤は中央で差し手争い(この回の動きは小さい) */
  let calm=false;
  if(form==='Y'&&i<=3&&Math.random()<.5){calm=true;const sk=r=>gripSk(r,gS)*.5+E(r,'tac')*.2+E(r,'flx')*.3;const x=Math.random()<sig((sk(S[0])+q[0]*2-sk(S[1])-q[1]*2)/2.5)?0:1,y=1-x;q[x]=Math.min(1.5,q[x]+.25);q[y]=Math.max(-.8,q[y]-.15);p*=.6;
   N(pick(['土俵中央で胸を合わせ、差し手を争う。'+S[x].n+'が'+gS+'を差し勝った。',S[y].n+'がおっつけて差させない。それでも'+S[x].n+'がねじ込んだ。','中央で差し手争い。'+S[x].n+'が巻き替えて、もろ差しをねらう。',S[x].n+'が下手を深く差した。'+S[y].n+'は上手が取れない。']));V({e:'sashi',x,p});}
  const P=S.map(""")
rep("p+=BE.k*d+randn()*BE.sd;const vI=ev?ev.length:0;", "p+=(BE.k*d+randn()*BE.sd)*(calm?.35:1);const vI=ev?ev.length:0;")
rep("if(Math.abs(p)>=100){\n   const x=p>0?0:1,y=1-x,X=S[x],Y=S[y];if(ev)ev.splice(vI,0,{e:'r',p:Math.max(-100,Math.min(100,p)),n:nar.length});",
"""if(Math.abs(p)>=100){
   const x=p>0?0:1,y=1-x,X=S[x],Y=S[y];if(ev)ev.splice(vI,0,{e:'r',p:Math.max(-100,Math.min(100,p)),n:nar.length});
   /* v285 土俵際で残る:腰・粘り・柔らかさ。回り込む/体を入れ替える/残った(1 番に 2 回まで) */
   if(zc<2&&Math.random()<(form==='Y'&&q[x]>=.5?.5:1)*sig(((E(Y,'kos')*.35+E(Y,'gam')*.35+E(Y,'flx')*.3)-((form==='O'?E(X,'tsk'):E(X,'yor'))*.5+E(X,'str')*.3+E(X,'exp')*.2))/DV+.6)){zc++;const sgn=x===0?1:-1;const u=Math.random();
    const m=form==='O'?(u<.55?'mawari':u<.65?'swap':'stay'):(u<.3?'mawari':u<.3+(E(Y,'flx')>=11?.25:.12)?'swap':'stay');
    if(m==='swap'){p=-sgn*85;N('土俵際、'+Y.n+'が俵に足をかけて残し、体を入れ替えた!');}else if(m==='mawari'){p=sgn*65;N('土俵際、'+Y.n+'が俵づたいに回り込んだ!');}else{p=sgn*80;N('土俵際、'+Y.n+'が残った、残った!');}
    V({e:'zan',x:y,m,p,s:Math.random()<.5?1:-1});continue;}""")
rep("V({e:'rev',x:y});return fin(y,k,'hard');", "V({e:'rev',x:y});if(Math.random()<.6)cls=1;return fin(y,k,'hard');")
rep("V({e:'isami',x});return fin(y,'勇み足');", "V({e:'isami',x});if(Math.random()<.4)cls=1;return fin(y,'勇み足');")
rep("N(X.n+'が'+(form==='O'?'一気に押して':'寄り立てて')+'、'+k+'。');V({e:'out',x});", "N(X.n+'が'+(form==='O'?'一気に押して':'寄り立てて')+'、'+k+'。');V({e:'out',x});if(zc&&Math.random()<.12)cls=1;")
rep("N(X.n+'が豪快な'+k+'! '+Y.n+'の体が土俵に転がった。');V({e:'nage',x:j,ok:1});return fin(j,k,'hard');}",
"""/* v285 投げの打ち合い:相手も投げを打ち返す。際どい決着 */
     if(Math.random()<(E(Y,'nag')>=10?.25:.1)){cls=1;const s2=sig(((E(X,'nag')*.6+E(X,'str')*.4)-(E(Y,'nag')*.6+E(Y,'str')*.4))/DV+.4);const w=Math.random()<s2?j:1-j;const W=S[w],L=S[1-w];
      const k3=w===j?k:(q[1-j]>=0?wpick([['上手投げ',3],['下手投げ',3]]):wpick([['小手投げ',3],['すくい投げ',3]]));N(X.n+'の'+k+'に、'+Y.n+'も投げを打ち返す。投げの打ち合い!');N(W.n+'の体が残り、'+L.n+'が先に落ちた。'+k3+'。');V({e:'uchi',x:w});return fin(w,k3,'hard');}
     N(X.n+'が豪快な'+k+'! '+Y.n+'の体が土俵に転がった。');V({e:'nage',x:j,ok:1});return fin(j,k,'hard');}""")
rep("if(W.d<=1&&L.d<=1&&MONO_K.includes(res.k)&&Math.random()<.075){",
    "if(res.close?Math.random()<.35:(MONO_K.includes(res.k)&&Math.random()<(W.d<=1&&L.d<=1?.03:.015))){/* v285 際どい一番は 35%、ほかは土俵際の決まり手で関取 3%・幕下以下 1.5%(推定) */")
# ---- 動き:向きの角度(P の 7 番目) ----
rep("const cx=a[1]+(b[1]-a[1])*e,cy=a[2]+(b[2]-a[2])*e,d=a[3]+(b[3]-a[3])*e;const dx=pl.dir[0],dy=pl.dir[1];",
    "const cx=a[1]+(b[1]-a[1])*e,cy=a[2]+(b[2]-a[2])*e,d=a[3]+(b[3]-a[3])*e;const ang=(a[6]||0)+((b[6]||0)-(a[6]||0))*e;const dx=pl.dir[0]*Math.cos(ang)-pl.dir[1]*Math.sin(ang),dy=pl.dir[0]*Math.sin(ang)+pl.dir[1]*Math.cos(ang);")
rep(" return pl.winE?{E:W,W:Lo,stance,push:push*(1),fall,lose:'W'}:{E:Lo,W:W,stance,push:-push,fall,lose:'E'};}",
    " return pl.winE?{E:W,W:Lo,stance,push:push*(1),fall,lose:'W',ang}:{E:Lo,W:W,stance,push:-push,fall,lose:'E',ang};}")
rep("const p=dhAt(pl,pt);", "const p=dhAt(pl,pt);if(p.ang){const aD=(Math.atan2(pl.dir[1],pl.dir[0])+p.ang)*180/Math.PI;fxE.fa=pl.winE?aD:aD+180;fxW.fa=pl.winE?aD+180:aD;}")
# 物言い・座布団・懸賞の札は、動きが終わって「勝負あり」が出てから(前は 5.3 秒後に固定で、全画面の前置きがあると取組の途中に出ていた)
rep("const at=(ms,f)=>setTimeout(()=>{if(o._t===T)f();},ms);\n let t=5300;",
    "const at=(ms,f)=>{const w=document.getElementById(id+'w');let n=0;const iv=setInterval(()=>{n++;if(o._t!==T||n>240){clearInterval(iv);return;}const svg=w&&w.querySelector('svg');if(svg&&(svg.querySelector('.sh1')||svg.classList.contains('fin'))){clearInterval(iv);setTimeout(()=>{if(o._t===T)f();},Math.max(0,ms-5300)+500);}},150);};\n let t=5300;")
# 投げられた力士がひっくり返るように(ダルマさん「投げられた力士の動きがイマイチ ひっくり返った感じがない」):回転 90→200 度、裏返り(flip 1→−1、背中の色)、宙に高く
# 倒れ方の型(決まり手で選ぶ。window.DHFALL で固定もできる):1=裏返って大の字(180 度)、2=横倒し(90 度・足をそろえる)、3=大きく回って頭が逆・大の字(300 度)
rep("spin=pl.sd*90*ee;flip=1;air=u2<.75?Math.sin(Math.PI*e2):0;fall=ee;",
    "const FP=window.DHFALL||(/小手|首投げ|捻り|とったり|切り返し|渡し込み|足取り/.test(pl.k)?2:(pl.uchi||/出し投げ|一本背負い|網打ち|掛け投げ|河津|吊り落とし/.test(pl.k))?3:1);/* 倒れ方は決まり手で:ひねる技は横倒し、豪快な技・打ち合いは大きく回る、ほかは裏返って大の字 */spin=pl.sd*(FP===2?90:FP===3?300:180)*ee;flip=FP===2?1-.45*ee:Math.cos(Math.PI*Math.min(1,ee*1.15));air=u2<.75?Math.sin(Math.PI*e2)*(FP===3?2:1.7):0;fall=ee;var LIE=u2<.6?0:Math.min(1,(u2-.6)/.2);")
rep("land:u2>=.75});}", "land:u2>=.75,lie:LIE,lp:FP});}")
rep("if(p.spin!==undefined){lf.spin=p.spin;lf.flip=p.flip;lf.air=p.air;", "if(p.spin!==undefined){lf.spin=p.spin;lf.flip=p.flip;lf.air=p.air;lf.lie=p.lie||0;lf.lp=p.lp||1;")
# 足(倒れたときだけ見える)
rep("<g class=\"bst\" opacity=\"0\"></g></g>'+", "<g class=\"bst\" opacity=\"0\"></g></g><g class=\"legs\" opacity=\"0\"><line class=\"l1\" stroke=\"#c99a6a\" stroke-width=\"'+Math.max(7,s*.2).toFixed(1)+'\" stroke-linecap=\"round\"/><line class=\"l2\" stroke=\"#c99a6a\" stroke-width=\"'+Math.max(7,s*.2).toFixed(1)+'\" stroke-linecap=\"round\"/><ellipse class=\"f1\" rx=\"'+(Math.max(5,s*.12)*1.1).toFixed(1)+'\" ry=\"'+(Math.max(5,s*.12)*.7).toFixed(1)+'\" fill=\"#f0c998\" stroke=\"#5a3a1a\" stroke-width=\"1.5\"/><ellipse class=\"f2\" rx=\"'+(Math.max(5,s*.12)*1.1).toFixed(1)+'\" ry=\"'+(Math.max(5,s*.12)*.7).toFixed(1)+'\" fill=\"#f0c998\" stroke=\"#5a3a1a\" stroke-width=\"1.5\"/></g>'+")
rep("rot.setAttribute('transform','rotate('+(a+(fx.spin||0)+dsp).toFixed(1)+')'+' scale('+sc.toFixed(2)+','+(fy*sc).toFixed(2)+')');",
    "const lie=fx.lie||0;rot.setAttribute('transform','rotate('+(a+(fx.spin||0)+dsp).toFixed(1)+')'+' scale('+(sc*(1+.15*lie)).toFixed(2)+','+(fy*sc).toFixed(2)+')');")
rep("else{h1=[h,-h-10];h2=[h,h+10];}",
    """else{h1=[h,-h-10];h2=[h,h+10];}
 /* v285 倒れて手足を広げる(大の字)/横倒し */
 {const lie=fx.lie||0,lg=g.querySelector('.legs');if(lg){lg.setAttribute('opacity',lie>0?Math.min(1,lie*1.5).toFixed(2):0);if(lie>0){const side=fx.lp===2;const mx=(v,w)=>[v[0]+(w[0]-v[0])*lie,v[1]+(w[1]-v[1])*lie];
  const LK=window.DHLIMB||.55;/* 手足の長さ(見本で選ぶ) */if(side){h1=mx(h1,[h*(1+.6*LK),-h*.5]);h2=mx(h2,[h*(1+.4*LK),h*.7]);}else{h1=mx(h1,[h*.9,-h*(1+1.8*LK)]);h2=mx(h2,[h*.9,h*(1+1.8*LK)]);}
  const L1=lg.querySelector('.l1'),L2=lg.querySelector('.l2');const e1=side?[-h*(1+1.3*LK),-h*.25]:[-h*(1+1.5*LK),-h*(.4+1.2*LK)],e2=side?[-h*(1+1.2*LK),h*.35]:[-h*(1+1.5*LK),h*(.4+1.2*LK)];const s1=[-h*.5,-h*.4],s2=[-h*.5,h*.4];const k=Math.min(1,lie*1.3);
  L1.setAttribute('x1',s1[0]);L1.setAttribute('y1',s1[1]);L1.setAttribute('x2',(s1[0]+(e1[0]-s1[0])*k).toFixed(1));L1.setAttribute('y2',(s1[1]+(e1[1]-s1[1])*k).toFixed(1));
  L2.setAttribute('x1',s2[0]);L2.setAttribute('y1',s2[1]);L2.setAttribute('x2',(s2[0]+(e2[0]-s2[0])*k).toFixed(1));L2.setAttribute('y2',(s2[1]+(e2[1]-s2[1])*k).toFixed(1));const F1=lg.querySelector('.f1'),F2=lg.querySelector('.f2');if(F1){F1.setAttribute('cx',L1.getAttribute('x2'));F1.setAttribute('cy',L1.getAttribute('y2'));F2.setAttribute('cx',L2.getAttribute('x2'));F2.setAttribute('cy',L2.getAttribute('y2'));}}}}""")
# 倒れたとき頭を体の端(足と反対側)へ(ダルマさんの印:体の右端の四角の位置)
rep("'<ellipse cx=\"'+(h*.4)+'\" rx=\"'+(s*.2)+'\" ry=\"'+(s*.18)+'\" fill=\"#2b2420\"/><ellipse cx=\"'+(h*.15)+'\"", "'<ellipse class=\"hd\" cx=\"'+(h*.4)+'\" rx=\"'+(s*.2)+'\" ry=\"'+(s*.18)+'\" fill=\"#2b2420\"/><ellipse class=\"mg\" cx=\"'+(h*.15)+'\"")
rep("const lie=fx.lie||0;rot.setAttribute(", "const lie=fx.lie||0;{const hd=g.querySelector('.hd'),mg=g.querySelector('.mg');if(hd){hd.setAttribute('cx',(h*(.4+.62*lie)).toFixed(1));mg.setAttribute('cx',(h*(.15+.72*lie)).toFixed(1));}}rot.setAttribute(")
# dhPlanEv を差し替え
i = s.index('function dhPlanEv(b,pk){'); j = s.index('\nfunction ', i+10)
s = s[:i] + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dh288_plan.js'), encoding='utf-8').read().rstrip('\n') + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
