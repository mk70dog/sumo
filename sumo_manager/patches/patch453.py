# v450 稽古の「まとめて選ぶ」4 つと、週の予定のねらい 2 つを見直す(ダルマさん「実施」)
# 試した結果(tests/kpre450.py、伊勢ヶ濱 32 人・6 回):いまのおすすめ(鍛える 4+仕上げ 2)は ずっと「ふつう」より 伸び 0.15 対 0.18・初日の調子 64 対 74。
#  原因 ①仕上げが「基礎だけ」で調子が上がらない ②しっかり鍛えるで三段目以下が基礎だけ・午後の筋トレで疲れる。
# ・しっかり鍛える:全員 申し合い・強め・午後は昼寝(トレーニングジムと契約しているときだけ筋トレ)
# ・ふつう:そのまま
# ・仕上げ:申し合い・軽め・昼寝
# ・休ませる:けが人と、とても疲れている人(疲労 60 以上)だけ休養・治療。ほかの人はそのまま
# ・週の予定のねらい「疲れを抜く」:基礎 → 申し合い・軽め・週 5 日。「若手を鍛える」:午後の筋トレ → 昼寝
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=449;", "const APPV=450;")
rep("const SAVE='sumoManager449',SAVE448", "const SAVE='sumoManager450',SAVE449='sumoManager449',SAVE448")
rep('[SAVE448,SAVE447,SAVE446', '[SAVE449,SAVE448,SAVE447,SAVE446')
rep("<title>It's a Sumo World v449", "<title>It's a Sumo World v450")
rep("ktPre=function(p){const L=ownAll();L.forEach(r=>{if(p==='go'){r.menu=r.d<=2?'申':'基';r.it=2;r.pm='筋';}if(p==='fin'){r.menu='基';r.it=0;r.pm='昼';}if(p==='rest'){r.menu='休';r.it=0;r.pm='治';}if(p==='std'){r.menu='申';r.it=1;r.pm='昼';}});",
    "ktPre=function(p){const L=ownAll();const gym=!!(G.con&&G.con.gym);L.forEach(r=>{if(p==='go'){r.menu='申';r.it=2;r.pm=gym?'筋':'昼';}if(p==='fin'){r.menu='申';r.it=0;r.pm='昼';}if(p==='rest'&&kpRestT(r)){r.menu='休';r.it=0;r.pm='治';}if(p==='std'){r.menu='申';r.it=1;r.pm='昼';}});")
rep("const M={go:r=>r.menu===(r.d<=2?'申':'基')&&r.it===2&&r.pm==='筋',std:r=>r.menu==='申'&&r.it===1&&r.pm==='昼',fin:r=>r.menu==='基'&&r.it===0&&r.pm==='昼',rest:r=>r.menu==='休'&&r.it===0&&r.pm==='治'};",
    "const M={go:r=>r.menu==='申'&&r.it===2&&r.pm===(G.con&&G.con.gym?'筋':'昼'),std:r=>r.menu==='申'&&r.it===1&&r.pm==='昼',fin:r=>r.menu==='申'&&r.it===0&&r.pm==='昼',rest:r=>!kpRestT(r)||(r.menu==='休'&&r.it===0&&r.pm==='治')};")
rep("const on=L.length>0&&L.every(M[k]);", "const on=L.length>0&&L.every(M[k])&&(k!=='rest'||L.some(kpRestT));")
rep("<small>幕下以上は申し合い・下は基礎、強め、午後は筋トレ</small>", "<small>全員 申し合い・強め・昼寝(ジムと契約していれば午後は筋トレ)</small>", 2)
rep("<small>基礎だけ・軽め・昼寝。初日前の 2 週に</small>", "<small>申し合い・軽め・昼寝。疲れを抜きながら調子を保つ。初日前の 2 週に</small>", 2)
rep("<small>休養・治療</small>", "<small>けが人と、とても疲れている人(疲労 60 以上)だけ休養・治療</small>", 2)
rep("tsu:{n:'疲れを抜く',d:'基礎・軽め・昼寝・週 5 日',s:{menu:'基',it:0,pm:'昼',kd:5}}", "tsu:{n:'疲れを抜く',d:'申し合い・軽め・昼寝・週 5 日',s:{menu:'申',it:0,pm:'昼',kd:5}}")
rep("wak:{n:'若手を鍛える',d:'幕下以下:ぶつかり・強め・筋トレ',s:{who:'low',menu:'ぶ',it:2,pm:'筋'}}", "wak:{n:'若手を鍛える',d:'幕下以下:ぶつかり・強め・昼寝',s:{who:'low',menu:'ぶ',it:2,pm:'昼'}}")
rep("window.ktPre=function(p){if(typeof kcSetMan==='function')kcSetMan(ownAll().map(r=>r.id));const x=P0.apply(this,arguments);if(PN[p]&&typeof toast==='function')toast('全員を「'+PN[p]+'」にしました');return x;};",
    "window.ktPre=function(p){if(typeof kcSetMan==='function')kcSetMan(ownAll().filter(r=>p!=='rest'||kpRestT(r)).map(r=>r.id));const x=P0.apply(this,arguments);if(PN[p]&&typeof toast==='function')toast(kpMsg(p));return x;};")
rep("toast('「'+(KPN[p]||p)+'」を部屋の全員に当てました');", "toast(p==='rest'?kpMsg(p):'「'+(KPN[p]||p)+'」を部屋の全員に当てました');")
js="<script>/* v450 休ませる相手:けが人と疲労 60 以上 */function kpRestT(r){return !!(r&&(r.inj||r.fat>=60));}function kpMsg(p){if(p!=='rest')return '全員を「'+({go:'しっかり鍛える',std:'ふつう',fin:'仕上げ'}[p]||p)+'」にしました';const n=ownAll().filter(kpRestT).length;return n?'けが人と疲れている人 '+n+' 人を休ませました(ほかの人はそのまま)':'休ませる人はいません(けが人も、疲労 60 以上の人もいません)';}</script>"
head='</head>'
assert s.count(head)>=1
i=s.index(head);s=s[:i]+js+s[i:]
open(dst,'w',encoding='utf-8').write(s)
