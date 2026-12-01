# v285 -> v286:作戦の「変化」を現実に近づける・寄り切りを現実の割合に・取り直しのとき 1 番目の一番も見せる・際どい一番の物言いが本場所で効いていなかったのを直す
#  (ダルマさん「実施」「取り直し1回目の取り組みは?」)。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=285;\nconst SAVE='sumoManager285',SAVE284", "const APPV=286;\nconst SAVE='sumoManager286',SAVE285='sumoManager285',SAVE284")
rep('[SAVE284,SAVE283', '[SAVE285,SAVE284,SAVE283')
rep('<title>Grand Sumo Manager v285', '<title>Grand Sumo Manager v286')
# ---- 変化:決まりにくく・外れると大きく不利・同じ場所で続けると読まれる ----
rep("""  const s=sig(((E(X,'exp')*.5+E(X,'flx')*.2+E(X,'hik')*.3)-(E(Y,'rei')*.5+E(Y,'tac')*.2+E(Y,'flx')*.3))/(DV*1.1)+(Y.a.tac>13?.25:0)-.15);""",
"""  /* v286 変化は奇襲:決まる率を下げ(前は約 6 割→約 3 割、推定)、同じ場所で使うほど読まれる(1 回ごとに −0.45) */
  const hkB=(typeof G!=='undefined'&&G&&G.B&&!G._adSim)?G.B:null;const hc=hkB&&hkB.hk?(hkB.hk[X.id]||0):0;if(hkB){hkB.hk=hkB.hk||{};hkB.hk[X.id]=hc+1;}
  const s=sig(((E(X,'exp')*.5+E(X,'flx')*.2+E(X,'hik')*.3)-(E(Y,'rei')*.5+E(Y,'tac')*.2+E(Y,'flx')*.3))/(DV*1.1)+(Y.a.tac>13?.25:0)-1.85-hc*.45);""")
rep("N('立ち合い、'+X.n+'が変化。しかし'+Y.n+'は落ち着いて見ていた。');p+=(x===0?-1:1)*60;behind[y]=true;V({e:'henka',x,ok:0,p});",
    "N('立ち合い、'+X.n+'が変化。しかし'+Y.n+'は落ち着いて見ていた。');p+=(x===0?-1:1)*80;behind[y]=true;V({e:'henka',x,ok:0,p});")
# ---- 寄り切り:四つになりやすく(現実は押し出しと寄り切りがほぼ同じ) ----
rep("(E(O,'tsk')*.5+E(O,'exp')*.3+E(O,'mae')*.2))/2.4+pos/45+(tac[y].ta==='張'?.35:0));",
    "(E(O,'tsk')*.5+E(O,'exp')*.3+E(O,'mae')*.2))/2.4+pos/45+(tac[y].ta==='張'?.35:0)+.3);")
rep("""  let calm=false;""",
"""  let calm=false;
  /* v286 突き押しの途中で組み止める(四つになる) */
  if(form==='O'&&i>=2&&Math.random()<.06){const x=Math.random()<sig((gripSk(S[0],sd[0])+E(S[0],'yor')*.5-gripSk(S[1],sd[1])-E(S[1],'yor')*.5)/3)?0:1;form='Y';gS=sd[x];q[x]=.4;q[1-x]=-.3;N('突き合いから、'+S[x].n+'が'+gS+'を差して組み止めた。');V({e:'form',f:'Y',g:x,moro:-1});}""")
# ---- 本場所の一番に「際どい」を渡す(v285 は渡っておらず、際どい一番の物言いが効いていなかった) ----
rep("return {w:W.id,l:L.id,k:f.k,day:day,nar:f.nar,ev:f.ev,a:a,big:ctx.big,", "return {w:W.id,l:L.id,k:f.k,day:day,nar:f.nar,ev:f.ev,a:a,big:ctx.big,close:f.close,")
# ---- 取り直し:1 番目の一番(同体)を作って残す。横綱・大関の変化への批判 ----
rep("if(res.mono!=='g'&&isPH(W.h))inP(W.h,()=>omSx(W,",
    "if(res.mono==='t'){try{const A=G.R[res.a],B=G.R[res.a===res.w?res.l:res.w];let t1=null;for(let k=0;k<12&&!t1;k++){const f1=fight(A,B,{day:day,big:res.big,tA:null,tB:null,nar:true});if(f1.close||k===11)t1=f1;}if(t1)res.tn={w:t1.w.id,l:t1.l.id,k:t1.k,nar:t1.nar,ev:t1.ev,a:res.a};}catch(e){}}if(res.mono!=='g'&&isPH(W.h))inP(W.h,()=>omSx(W,")
rep("if(L.t==='Y'&&W.d===0&&!W.t)res.zab=1;",
    "if(L.t==='Y'&&W.d===0&&!W.t)res.zab=1;if(res.ev&&res.ev.some(x=>x.e==='henka'&&x.ok)&&(W.t==='Y'||W.t==='O')){/* v286 横綱・大関の変化は批判される */const t=(W.t==='Y'?'横綱':'大関')+'の'+W.n+'が立ち合いで変化して'+L.n+'に勝ちました。「'+(W.t==='Y'?'横綱':'大関')+'らしくない」と批判の声が上がっています。';if(isPH(W.h))inP(W.h,()=>{G.rep=cl(G.rep-1,0,100);addNews(t+'(部屋の評判 −1)');});else addNews(t);}")
# ---- 動き:途中で四つになったら構えを変える。取り直しは 1 番目を見せてから ----
pl = open(os.path.join(here, 'dh288_plan.js'), encoding='utf-8').read()
i = s.index('function dhPlanEv(b,pk){'); j = s.index('\nfunction ', i+10)
s = s[:i] + pl.rstrip('\n') + s[j:]
s = s.replace("const form=(ev.find(x=>x.e==='form')||{}).f||'Y';const st=form==='O'?'oshi':'yotsu';const DD=st==='oshi'?.25:.2;",
              "const form=(ev.find(x=>x.e==='form')||{}).f||'Y';let st=form==='O'?'oshi':'yotsu';let DD=st==='oshi'?.25:.2;/* v286 途中で四つになると構えが変わる */", 1)
s = s.replace("else if(x.e==='form'){if(form==='Y'){","else if(x.e==='form'){if(x.f==='Y'&&st!=='yotsu'){st='yotsu';DD=.2;}if(x.f==='Y'){", 1)
rep('</body>\n</html>', open(os.path.join(here, 'tn289_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
