# v473 親方・部屋付き親方の外出を日数で(会いに行く 近場1・国内2・遠方3 日、週 4 日まで)。手がかりは誰が確かめに行くかを選ぶ。patches/sd476_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=472;","const APPV=473;")
rep("const SAVE='sumoManager472',SAVE471","const SAVE='sumoManager473',SAVE472='sumoManager472',SAVE471")
rep("[SAVE471,SAVE470","[SAVE472,SAVE471,SAVE470")
rep("<title>sumo's world v472</title>","<title>sumo's world v473</title>")
# 会いに行く:週まるごとの留守 → 日数(sd476_ui.js の trackPros で足す)
rep("if(V.k==='oy'){G.tmp.away=(G.tmp.away||0)+1;","if(V.k==='oy'){/* v473 日数は sd476 */")
rep("'(今週は親方が部屋を空けるので、稽古の指導が少し手薄になります)'","'(親方は '+(typeof vDaysL==='function'?vDaysL(vDays(p)):'')+'の留守。その日は稽古の指導が少し手薄になります)'")
rep("if(isFar(p)){G.awayN=(G.awayN||0)+1;oyTxt+='遠方なので、親方は来週も部屋を空けます。';}","if(isFar(p)){oyTxt+='遠方なので、行き来に 3 日かかりました。';}")
rep("(isFar(p)?'・遠方(親方は 2 週空ける)':'')","(isFar(p)?'・遠方(行き来に 3 日)':'')")
rep("'会いに行く('+vCost(p)+'万円)'","'会いに行く('+(typeof vDaysL==='function'&&G.phase==='train'?vDaysL(vDays(p))+'・':'')+vCost(p)+'万円)'")
# 親に会う:1 週 → 2 日
rep("if(G.money<A.c)return '資金が足りません。';G.money-=A.c;m.act[k]=G.bnum;","if(k==='oya'&&G.phase==='train'&&typeof oyLeft==='function'&&oyLeft()<2)return '今週は親方はもう外に出られません(あと '+oyLeft()+' 日)。来週また行けます。';if(G.money<A.c)return '資金が足りません。';G.money-=A.c;m.act[k]=G.bnum;")
rep("if(k==='oya'){G.awayN=(G.awayN||0)+1;","if(k==='oya'){if(G.phase==='train')addOyD(2,'親に会いに行く('+m.p.n+')');delete m.nosee;")
rep("A.away?'親方が 1 週留守':'無料'","A.away?'親方が 2 日留守':'無料'")
rep("'親方が 1 週留守')","'親方が 2 日留守')")
# 稽古への響き:週の留守+日数/6
rep("(1-.04*Math.min(3,G.tmp.away||0))*(1-.02*Math.min(3,G.tmp.coAway||0))","(1-.04*Math.min(3,typeof oyAw==='function'?oyAw():(G.tmp.away||0)))*(1-.02*Math.min(3,typeof coAw==='function'?coAw():(G.tmp.coAway||0)))")
rep("const loss=Math.round(4*Math.min(3,G.tmp&&G.tmp.away||0)+2*Math.min(3,G.tmp&&G.tmp.coAway||0));","const loss=Math.round(4*Math.min(3,typeof oyAw==='function'?oyAw():(G.tmp&&G.tmp.away||0))+2*Math.min(3,typeof coAw==='function'?coAw():(G.tmp&&G.tmp.coAway||0)));")
rep("function meSlots(){return (G.tmp.away>0||G.post===2)?1:2;","function meSlots(){return (G.tmp.away>0||(G.tmp.oyD||0)>=3||G.post===2)?1:2;")
rep("G.tmp.away=0;G.tmp.coAway=0;","G.tmp.away=0;G.tmp.coAway=0;G.tmp.oyD=0;G.tmp.coD={};G.tmp.oyL=[];G.tmp.coL=[];")
# 素質 ?(マネージャーが確かめた子)
rep("function card(m,off){const p=m.p,r=p.r,g=grade(p);","function card(m,off){const p=m.p,r=p.r,g=m.nosee?'?':grade(p);")
js=open('patches/sd476_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
