# v340 -> v341:①注目選手の札で、今日の星だけ下にずれる(iPad)のを直す。②2 人相撲のとき、相手のプレイヤーの部屋の力士と当たりやすくする(同じ段・番付が近い・幕下以下は星も近いときだけ。ゲームだけの決まり)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=340;\nconst SAVE='sumoManager340',SAVE339", "const APPV=341;\nconst SAVE='sumoManager341',SAVE340='sumoManager340',SAVE339")
rep('[SAVE339,SAVE338', '[SAVE340,SAVE339,SAVE338')
rep('<title>Grand Sumo Manager v340', '<title>Grand Sumo Manager v341')
# ② 2 人相撲:ふつうの割の前に、プレイヤーどうしの一番を先に組む
rep("  for(let i=0;i<pool.length;i++){const a=pool[i];if(used[a])continue;const fa=opps(a);let b=null;\n",
    "  if(typeof pvpPairs==='function')pvpPairs(d,day,pool,used,pairs,ok,opps);\n  for(let i=0;i<pool.length;i++){const a=pool[i];if(used[a])continue;const fa=opps(a);let b=null;\n")
pv = r"""
/* v341 ② 2 人相撲:相手のプレイヤーの部屋の力士と当たりやすくする(ゲームだけの決まり)
   同じ段で、番付が近い(幕内・十両は 5 枚以内、幕下以下は 15 枚以内)、幕下以下は勝ち星の差が 1 つまで。
   当てられる相手がいる日の半分くらいで組む。横綱・大関は前の割のまま(上位どうしを後半に回すため)。
   同じ部屋・親戚・2 回目の対戦はふだんと同じく組まない。 */
window.PVP_P=.5;
function pvpPairs(d,day,pool,used,pairs,ok,opps){
 if(!G||!G.P||G.P.length<2||!G.B)return;
 const idx={};divIds(d).forEach((id,i)=>idx[id]=i);
 const lim=d<=1?10:30; // 東西で 1 枚に 2 人
 const B=G.B;const big=id=>{const t=G.R[id].t;return d===0&&(t==='Y'||t==='O');};
 const mine=pool.filter(id=>!used[id]&&isPH(G.R[id].h)&&!big(id));
 mine.sort((a,b)=>idx[a]-idx[b]);
 mine.forEach(a=>{if(used[a])return;const fa=opps(a);const ra=B.rec[a];
  const cs=mine.filter(c=>c!==a&&!used[c]&&G.R[c].h!==G.R[a].h&&Math.abs(idx[c]-idx[a])<=lim&&ok(a,c,fa)&&
   (d<=1||Math.abs(B.rec[c].w-ra.w)<=1)).sort((x,y)=>Math.abs(idx[x]-idx[a])-Math.abs(idx[y]-idx[a]));
  if(!cs.length||Math.random()>=PVP_P)return;
  const c=cs[0];used[a]=used[c]=1;pairs.push(Object.assign([a,c],{day:day}));});
}
"""
rep("function makePairs(day){\n", pv.strip()+"\nfunction makePairs(day){\n")
js = r"""
/* v341 ① 注目選手の札の星:今日の星を包む入れ物の高さを 0 にして、ほかの星と高さをそろえる */
(function(){const st=document.createElement('style');st.textContent='.dots{align-items:center}.dots>span{line-height:0;font-size:0}.dots>span>i{vertical-align:middle}';document.head.appendChild(st);})();
"""
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
