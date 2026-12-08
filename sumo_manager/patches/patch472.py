# v469 型づくり:二つ目の型と達人(ダルマさん「完成した型を戻すと土台になる」→「器用な力士は 2 つ目の型、そうでない力士は 1 つの型が 120% 達人」→「実施」)
# ・不具合 1:v364 で同じ名前の関数 tkWeek(徳と心の不満)ができ、型の完成度が週ごとに伸びていなかった(入門のときの値のまま)。
#   型の伸びの関数を tkGrowWeek に改名して、doWeek から呼ぶ(不満の関数はいままでどおり)。
# ・不具合 2:型を変えるたびに「いまの完成度 × 0.4」で、前の型を覚えていなかった。型ごとに覚え、戻すと前の 9 割 − 離れた場所数(推定)。
#   すでに下がってしまった力士(型を変えたことがあり、いまの型が体格に合う型)は、年齢と土俵歴からの値の 9 割まで戻す(1 回だけ)。
# ・器用さ(mgOf、v72 からある生まれつきの数字)で 3 つ:器用(+0.2 以上)/ふつう/一本気(−0.2 以下)。
# ・主の型が完成(90 以上)したら:
#   二つ目の型を覚える(器用は伸び 1 倍、ふつうは 0.7 倍、一本気は覚えない)。40(型の柱)から始める(土台は共通)。
#   この型を極める(100 を超えて、器用・ふつう 110、一本気 120 まで。伸びは 0.4 倍)。110 以上が「達人」。
#   おまかせのときは、器用 → 二つ目(体格にいちばん合う別の型)、ほか → 極める。
# ・取組:形ごとに、主の型と二つ目の型の上乗せの大きいほう。二つ目も完成なら +0.05(読まれにくい)。
#   100 を超えた分:自分の形での上乗せが増える(.45×v/100)うえに、自分の形でないときも持ち込む力 最大 +0.25(120)。数字はすべて推定。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=468;", "const APPV=469;")
rep("const SAVE='sumoManager468',SAVE467", "const SAVE='sumoManager469',SAVE468='sumoManager468',SAVE467")
rep('[SAVE467,SAVE466,SAVE465', '[SAVE468,SAVE467,SAVE466,SAVE465')
rep("<title>It's a Sumo World v468", "<title>It's a Sumo World v469")
# 不具合 1
rep("function tkWeek(){own().forEach(r=>{const t=tkOf(r);","function tkGrowWeek(){own().forEach(r=>{const t=tkOf(r);")
rep("forP(tkWeek)","forP(function(){tkGrowWeek();tkWeek();})")
# 不具合 2・二つ目の型・達人
rep("function tkSet(r,p){const t=tkOf(r);r.tkP=p||null;const np=p||tkAuto(r);if(np!==t.p){t.p=np;t.v=Math.round(t.v*.4);t.ch=G.bnum;}}",
"""function tkSet(r,p){const t=tkOf(r);r.tkP=p||null;const np=p||tkAuto(r);if(np!==t.p){t.m=t.m||{};t.m[t.p]={v:Math.round(t.v),b:G.bnum};
 const o=t.m[np];const back=o?Math.round(o.v*.9-Math.max(0,G.bnum-o.b)):0;t.p=np;t.v=Math.min(100,Math.max(Math.round(t.v*.4),back));t.ch=G.bnum;
 if(t.p2===np){t.p2=null;t.v2=0;if(t.md==='k2')t.md=null;}if(t.v<90&&t.md)t.md=null;}}
/* v469 器用さ・二つ目の型・極める */
function tkKy(r){const m=mgOf(r);return m>=.2?'ky':m<=-.2?'ip':'fu';}
const TKKY={ky:'器用',fu:'ふつう',ip:'一本気'};
function tkCap(r,t){return t.md==='kw'?(tkKy(r)==='ip'?120:110):100;}
function tkIncW(r,p,v){if(r.inj&&r.inj.s>=2)return 0;if(r.lw==='休')return 0;
 const age=r.age<=22?1.15:r.age<=27?1:r.age<=31?.8:.6;let k=1;try{const c=kcCoach(r).kc;const s=tkStage(v);if(c==='kiso'&&s===0)k=1.2;else if(c==='jis'&&s>=1)k=1.15;else if(c==='mou')k=1.05;}catch(e){}k*=coTkFit(r,p);
 return .75*tkFit(r,p)*age*k*(r.lw==='基'?(tkStage(v)===0?1.3:.8):1);}
function tkPick2(r){const t=r.tk;let best=null,bf=-1;Object.keys(TKPN).forEach(p=>{if(p===t.p)return;const f=tkFit(r,p);if(f>bf){bf=f;best=p;}});return best;}
function tkExtra(r){const t=tkOf(r);if(t.v<90)return;
 if(!r.tkP&&!t.md){if(tkKy(r)==='ky'){t.md='k2';t.p2=tkPick2(r);t.v2=Math.max(t.v2||0,40);}else t.md='kw';}
 if(t.md==='kw'&&t.v>=100){const c=tkCap(r,t);if(t.v<c)t.v=Math.min(c,t.v+tkIncW(r,t.p,t.v)*.4);}
 if(t.md==='k2'&&t.p2&&tkKy(r)!=='ip'&&(t.v2||0)<100)t.v2=Math.min(100,(t.v2||40)+tkIncW(r,t.p2,t.v2||40)*(tkKy(r)==='ky'?1:.7));}""")
rep("function tkGrowWeek(){own().forEach(r=>{const t=tkOf(r);","function tkGrowWeek(){own().forEach(r=>{try{tkExtra(r);}catch(e){}});own().forEach(r=>{const t=tkOf(r);")
rep("t.v=Math.min(100,t.v+.75*tkFit(r,t.p)*age*k*(r.lw==='基'?(tkStage(t.v)===0?1.3:.8):1));});}",
    "if(t.v<100)t.v=Math.min(100,t.v+.75*tkFit(r,t.p)*age*k*(r.lw==='基'?(tkStage(t.v)===0?1.3:.8):1));});}")
# tkOf:1 回だけの戻し
rep("function tkOf(r){if(!r.tk){const p=r.tkP||tkAuto(r);r.tk={p:p,v:Math.round(tkBase(r)*(p===tkNat(r)?1:.4))};}return r.tk;}",
"function tkOf(r){if(!r.tk){const p=r.tkP||tkAuto(r);r.tk={p:p,v:Math.round(tkBase(r)*(p===tkNat(r)?1:.4)),f9:1};}else if(!r.tk.f9){const t=r.tk;t.f9=1;if(t.ch&&!t.m&&t.p===tkNat(r))t.v=Math.max(t.v,Math.min(100,Math.round(tkBase(r)*.9)));}return r.tk;}")
# 取組
rep("function tkB(r,form,gS){let p,v;if(r.tk){p=r.tk.p;v=r.tk.v;}else{p=tkNat(r);v=tkBase(r);}",
"""function tkB(r,form,gS){if(r.tk&&(r.tk.v>100||(r.tk.md==='k2'&&r.tk.p2))){const t=r.tk;
  const own=tkB0(t.p,Math.min(100,t.v),form,gS);let b=own;
  if(t.md==='k2'&&t.p2){b=Math.max(b,tkB0(t.p2,t.v2||0,form,gS));if((t.v2||0)>=90)b+=.05;}
  if(t.v>100){const m0=.45*Math.min(100,t.v)/100;const full=tkB0(t.p,100,form,gS)>=.45*.99;b+=full?.45*(t.v-100)/100:.25*(t.v-100)/20;}
  return b;}
 return tkB0(r.tk?r.tk.p:tkNat(r),r.tk?r.tk.v:tkBase(r),form,gS);}
function tkB0(p,v,form,gS){""")
rep(" if(v<=0)return 0;const m=.45*v/100;\n if(p==='O')return form==='O'?m:0;"," if(v<=0)return 0;const m=.45*Math.min(100,v)/100;\n if(p==='O')return form==='O'?m:0;")
# 伸びやすさ:二つ目を覚えているときは二つ目の段階
rep("function tkTilt(r,k){const t=r.tk;if(!t||!isPH(r.h))return 1;const s=tkStage(t.v),c=CAT[k],p=t.p;",
    "function tkTilt(r,k){let t=r.tk;if(!t||!isPH(r.h))return 1;if(t.md==='k2'&&t.p2&&t.v>=90&&(t.v2||0)<100)t={p:t.p2,v:t.v2||40};const s=tkStage(t.v),c=CAT[k],p=t.p;")
# 画面
rep("function tkPick(id,p){const r=G.R[id];if(!r)return;tkSet(r,p);save();showR(id);}",
"""function tkPick(id,p){const r=G.R[id];if(!r)return;tkSet(r,p);save();showR(id);}
function tkMd(id,md,p){const r=G.R[id];if(!r)return;const t=tkOf(r);if(t.v<90)return;if(md==='k2'){if(tkKy(r)==='ip')return;if(p&&p!==t.p){if(t.p2!==p){t.m2=t.m2||{};if(t.p2)t.m2[t.p2]=t.v2||0;t.p2=p;t.v2=Math.max(40,(t.m2[p]||0));}}t.md='k2';}else if(md==='kw')t.md='kw';else t.md=null;save();showR(id);}
function tkLv(v){return v>=110?'達人':v>100?'極め中':TKPS[tkStage(v)];}
function tkSecHTML(r){const t=tkOf(r);const ky=tkKy(r);
 const head='<p class="kaku" style="margin:8px 0 2px"><b>器用さ</b> '+TKKY[ky]+' <span class="mute" style="font-size:12px">('+(ky==='ky'?'二つ目の型を覚えやすい':ky==='fu'?'二つ目の型は少しゆっくり':'二つ目の型は覚えない。一つの型を 120 まで極められる')+')</span></p>';
 if(t.v<90)return head+'<p class="mute" style="font-size:12px;margin:2px 0">主の型が完成(90)したら、二つ目の型を覚えるか、この型を極めるかを選べます。</p>';
 const btn=(on,js,l)=>'<button class="pc'+(on?' on':'')+'" onclick="'+js+'">'+l+'</button>';
 let h=head+'<div class="tk2">';
 h+='<div class="tk2r"><b>この型を極める</b> 上限 '+tkCap(r,{md:'kw'})+'。'+(t.v>100?'いま '+Math.round(t.v)+'・'+tkLv(t.v):'')+' '+btn(t.md==='kw','tkMd('+r.id+',\\'kw\\')',t.md==='kw'?'極めている':'極める')+'</div>';
 if(ky!=='ip'){h+='<div class="tk2r"><b>二つ目の型</b> '+(t.p2?TKPN[t.p2]+' '+tkBar(t.v2||0)+' '+Math.round(t.v2||0)+'・'+TKPS[tkStage(t.v2||0)]:'まだ')+'<div>'+Object.keys(TKPN).filter(p=>p!==t.p).map(p=>btn(t.md==='k2'&&t.p2===p,'tkMd('+r.id+',\\'k2\\',\\''+p+'\\')',TKPN[p]+'<span class="tkf">'+tkFitW(r,p)+'</span>')).join('')+'</div></div>';}
 h+='</div><p class="mute" style="font-size:12px;margin:2px 0">主の型はほかの型を覚えても下がりません。二つ目の型は取組で、主の型と強いほうが出ます。極めると 110 から「達人」:自分の形でなくても持ち込む力が出ます。'+(r.tkP?'':'おまかせのときは親方が選びます。')+'数字は推定。</p>';
 return h;}""")
rep("""'</p>'+tkBtns(r)+'</div>';}
const tkK0=kcCard;""","""'</p>'+tkBtns(r)+tkSecHTML(r)+'</div>';}
const tkK0=kcCard;""")
rep("""型を変えると、完成度は 4 割に下がります(型を作り直すには年単位かかります)。""","""主の型を変えると、完成度は 4 割に下がります(型を作り直すには年単位かかります)。前に身につけた型に戻すと、その型の 9 割から(離れていた場所の数だけ少し減る)。""")
rep("function tkNext(t){const s=tkStage(t.v);return s>=3?'完成':","function tkNext(t){const s=tkStage(t.v);return t.v>100?tkLv(t.v)+'('+Math.round(t.v)+')':s>=3?'完成':")
rep("function tkBar(v){return '<span class=\"tkbar\"><i style=\"width:'+Math.round(v)+'%\"></i></span>';}",
    "function tkBar(v){return '<span class=\"tkbar\"><i style=\"width:'+Math.round(Math.min(100,v))+'%\"></i></span>';}")
rep("</body>","""<style>/* v469 二つ目の型・極める */
.tk2{display:flex;flex-direction:column;gap:6px;margin:4px 0}
.tk2r{border:1px solid #4a3c26;border-radius:8px;padding:6px 10px;font-size:14px}
.tk2r b{color:#d9b25e;font-weight:700;margin-right:6px}
</style>
</body>""")
open(dst,'w',encoding='utf-8').write(s)
