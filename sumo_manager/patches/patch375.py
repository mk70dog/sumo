# v371 -> v372(12-04 ダルマさん):
# ① 外部との契約をスタッフタブの独立した欄へ(「外部との契約の表示場所がわかりにくい バリエーションを増やす」→ 案 a「a 実施」)
#    ・同じ種類でも相手を選べる(ジム 3・治療院 3・管理栄養士 2・かかりつけ医 2)。得意と料金と効き目の強さがちがう(G.conP、数字は推定)
#    ・新しい種類 3 つ:寝具の貸し替え(高反発マットレス)・睡眠外来(無呼吸の検査と治療)・酸素カプセル
#    ・稽古タブの「ちゃんこと体作り」には、スタッフタブへ飛ぶボタンだけ残す
# ② トップページの背景の絵を差し替え(「トップページ画像差し替え」、錦絵の三枚続)
# ③ 部屋タブの背景の絵を差し替え(「部屋タブ 画像差し替え」、稽古場の絵)。土俵の位置 HB_BOX も新しい絵に合わせる
import sys, os, io, base64
from PIL import Image, ImageFilter
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
def b64(im, q):
    bio = io.BytesIO(); im.convert('RGB').save(bio, 'JPEG', quality=q, optimize=True); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
rep("const APPV=371;\nconst SAVE='sumoManager371',SAVE370", "const APPV=372;\nconst SAVE='sumoManager372',SAVE371='sumoManager371',SAVE370")
rep('[SAVE370,SAVE369', '[SAVE371,SAVE370,SAVE369')
rep('<title>Grand Sumo Manager v371', '<title>Grand Sumo Manager v372')

# ---- ① 外部との契約 ----
rep("const CONN={gym:'トレーニングジム',clinic:'治療院(整体・鍼灸)',diet:'管理栄養士',doc:'かかりつけ医(整形外科)',mental:'メンタルトレーニング(関取)'};",
"""const CONN={gym:'トレーニングジム',clinic:'治療院(整体・鍼灸)',diet:'管理栄養士',doc:'かかりつけ医(整形外科)',mental:'メンタルトレーニング(関取)',bed:'寝具の貸し替え',sleep:'睡眠外来',o2:'酸素カプセル'};
/* v372 外部との契約の相手(G.conP)。f=効き目の強さ(標準 1)、c=1 場所の費用(万円)、n=弟子 1 人ごとの費用。数字はすべて推定 */
const CONP={gym:[{k:'std',n:'老舗のトレーニングジム',t:'筋力づくり・力士の扱いに慣れている',f:1,c:20,pn:1},{k:'core',n:'体幹・けが予防のジム',t:'体幹と柔らかさ。稽古のけがが 1 割ほど減る(筋力づくりは控えめ)',f:.8,c:24,pn:1,inj:.9},{k:'top',n:'一流トレーナーの個人指導',t:'メニューを一人ずつ組む。効き目が大きい',f:1.3,c:45,pn:2}],
 clinic:[{k:'town',n:'町の整骨院',t:'安いが、効き目は控えめ',f:.75,c:18},{k:'std',n:'治療院(整体・鍼灸)',t:'けがの治りと疲れの抜け方',f:1,c:30},{k:'sp',n:'スポーツ専門の治療院',t:'アスリートを多く診る。効き目が大きい',f:1.25,c:45}],
 diet:[{k:'std',n:'管理栄養士',t:'献立を見て、筋肉の付き方を良くする',f:1,c:15},{k:'sp',n:'公認スポーツ栄養士',t:'一人ずつ食べ方を指導。効き目が大きい',f:1.3,c:25}],
 doc:[{k:'std',n:'かかりつけ医(整形外科)',t:'けがを早く見つけ、重くなりにくい',f:1,c:15},{k:'sp',n:'スポーツドクター',t:'アスリートの治療に詳しい。効き目が大きい',f:1.3,c:25}],
 mental:[{k:'std',n:'メンタルトレーニング(関取)',t:'大一番の重圧と負けたあとの落ち込みが小さくなる。費用は本人',f:1,c:0}],
 bed:[{k:'std',n:'寝具の貸し替え(高反発マットレス)',t:'力士は重く布団がすぐへたる。定期的に替えると疲れが抜けやすい',f:1,c:3,pn:.3}],
 sleep:[{k:'std',n:'睡眠外来(無呼吸の検査と治療)',t:'太った力士に多い睡眠時無呼吸を見つけて治す。調子の落ち込みが小さくなる',f:1,c:5,heavy:1}],
 o2:[{k:'std',n:'酸素カプセル(借りて部屋に置く)',t:'疲れの回復を少し早める',f:1,c:10}]};
const CONK=['gym','clinic','diet','doc','mental','bed','sleep','o2'];
function conPick(k,P){const L=CONP[k]||[];const id=(P||G.conP||{})[k];return L.find(x=>x.k===id)||L.find(x=>x.k==='std')||L[0];}
function conF(k,c,P){c=c||G.con||{};if(!c[k])return 0;const x=conPick(k,P);return x?x.f:1;}
function conHeavy(){return own().filter(r=>r.w/Math.pow(r.ht/100,2)>=45).length;}
function conCostK(k,n){const x=conPick(k);if(!x)return 0;return Math.round(x.c+(x.pn||0)*n+(x.heavy?conHeavy():0));}
/* 週ごと:寝具・睡眠外来・酸素カプセルの効き目(推定) */
function conWeek(r){const c=G.con||{};if(c.bed)r.fat=cl(r.fat-.6,0,100);if(c.o2)r.fat=cl(r.fat-.8,0,100);if(c.sleep&&r.w/Math.pow(r.ht/100,2)>=45&&r.cond<60)r.cond=cl(r.cond+.8,0,100);}""")
rep("function setCon(k){G.con[k]=G.con[k]?0:1;save();render();}",
    "function setCon(k,p){G.conP=G.conP||{};if(p){const was=G.con[k]&&(G.conP[k]||'std')===p;G.conP[k]=p;G.con[k]=was?0:1;}else G.con[k]=G.con[k]?0:1;save();render();}")
# 効き目
rep("const iry=(con.clinic?11:3)", "const iry=(con.clinic?3+8*conF('clinic',con):3)")
rep("const cnd=con.clinic?10:4;", "const cnd=con.clinic?4+6*conF('clinic',con):4;")
rep("(con.diet?2:0)", "(con.diet?2*conF('diet',con):0)")
rep("gym*(c.gym?1.4:.8)", "gym*(c.gym?.8+.6*conF('gym',c):.8)")
rep("const pro=MEALK[m.k].p+(m.ex?.12:0)+(c.diet?.1:0);", "const pro=MEALK[m.k].p+(m.ex?.12:0)+(c.diet?.1*conF('diet',c):0);")
rep("(isOwn&&r.pm==='治'?(G.con&&G.con.clinic?.35:.12):0)+(isOwn&&G.con&&G.con.doc?.05:0)",
    "(isOwn&&r.pm==='治'?(G.con&&G.con.clinic?.12+.23*conF('clinic'):.12):0)+(isOwn&&G.con&&G.con.doc?.05*conF('doc'):0)")
rep("if(s===3&&r.h===ME()&&G.con&&G.con.doc&&Math.random()<.2)s=2;", "if(s===3&&r.h===ME()&&G.con&&G.con.doc&&Math.random()<.2*conF('doc'))s=2;")
rep("*H.injMul*injProne(r)*(isOwn?dsInj(r):1);", "*H.injMul*injProne(r)*(isOwn?dsInj(r):1)*(isOwn&&G.con&&G.con.gym&&(conPick('gym').inj)?conPick('gym').inj:1);")
rep("r.inj.wk-=.05*(con.clinic?1.5:1)", "r.inj.wk-=.05*(con.clinic?1+.5*conF('clinic',con,pv(r.h,'conP')):1)")
rep("if(isOwn)bodyWeek(r,mk,I,H);", "if(isOwn){bodyWeek(r,mk,I,H);conWeek(r);}")
rep("if(mtOn(r))d*=p==='繊細'?.5:.7;", "if(mtOn(r))d*=p==='繊細'?.5:.7;")
rep("const k=(c.gym?20+n:0)+(c.clinic?30:0)+(c.diet?15:0)+(c.doc?15:0);if(k)F.out.push(['外部との契約('+['gym','clinic','diet','doc','mental'].filter(x=>c[x]).map(x=>CONN[x]).join('・')+')',k]);",
    "const k=CONK.filter(x=>c[x]&&x!=='mental').reduce((t,x)=>t+conCostK(x,n),0);if(k)F.out.push(['外部との契約('+CONK.filter(x=>c[x]&&x!=='mental').map(x=>conPick(x).n).join('・')+')',k]);")
# 稽古タブの欄はボタンだけに
i = s.index("'<h3>外部との契約</h3>"); j = s.index("</p>", i) + len("</p>")
old = s[i:j]
rep(old, "'<h3>外部との契約</h3><div class=\"btns\"><button class=\"btn sm\" onclick=\"go(\\'staff\\');setTimeout(()=>{const e=document.getElementById(\\'conpn\\');if(e)e.scrollIntoView({behavior:\\'smooth\\'});},80)\">外部との契約は「スタッフ」タブへ('+(CONK.filter(k=>G.con&&G.con[k]).length?'契約中 '+CONK.filter(k=>G.con&&G.con[k]).length+' 件':'まだ契約なし')+')</button></div><p class=\"kaku mute\" style=\"font-size:13px\">'+(wakaOn()?'弟子が 20 人以上なので、協会の若者頭が生活指導を手伝っています。':'')+'</p>")
rep("'稽古の画面の「外部との契約」で契約できます。'", "'「スタッフ」タブの「外部との契約」で契約できます。'")
# スタッフタブの欄(画面)
js = open(os.path.join(here, 'cn375_ui.js'), encoding='utf-8').read()

# ---- ② トップページの背景 ----
top = Image.open(os.path.join(root, 'img/v372/top_src.jpg')); w, h = top.size
top = top.resize((1800, round(1800 * h / w)), Image.LANCZOS); TOP = b64(top, 74)
for old_c in ['背景:一恵斎芳幾「勧進大相撲土俵入之図」ほか(江戸〜明治の錦絵)']:
    rep(old_c, '背景:勧進大相撲の土俵入りを描いた錦絵(江戸時代)ほか', 3)
# ---- ③ 部屋タブの背景 ----
hm = Image.open(os.path.join(root, 'img/v372/home_src.jpg')).convert('RGB').resize((1376, 768), Image.LANCZOS); HM = b64(hm, 80)
HB = b64(hm.resize((344, 192), Image.LANCZOS), 60)
rep("const HB_BOX={x0:225,x1:1035,y0:255,W:1376,H:768};", "const HB_BOX={x0:330,x1:1030,y0:290,W:1376,H:768};/* v372 新しい稽古場の絵:土俵は横 330〜1030・取組の頭は 290 あたり */")
rep('背景:相撲部屋の稽古場(Gemini で作成した絵)', '背景:相撲部屋の稽古場(浮世絵風の絵)')
CSS = ('<style>/* v372 背景の絵の差し替え */.st-bg1{background-image:url(' + TOP + ')!important;background-position:center 45%!important}'
       '.hbs .hbimg{background-image:url(' + HM + ')!important}.hbs .hbblur{background-image:url(' + HB + ')!important}</style>')
rep('</body>\n</html>', CSS + '<script>/* v372 */' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
