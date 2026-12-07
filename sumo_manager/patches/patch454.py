# v451 マネージャーから目利きをなくす(ダルマさん「マネージャーに目利き能力は現実的ではない?」「世話役とかは?」→「実施」)
# 本物:新弟子のスカウト・見きわめは師匠や部屋付き親方(先代荒汐親方が内モンゴルへスカウトに行った話など)。マネージャーは部屋が自分で雇う裏方(事務・後援会・予定)。
#  世話人は用具の管理と若者頭の助手、若者頭は幕下以下の指導・監督と事務(どちらも見抜く係ではない)→ いまのまま。部屋の事務は行司もする。
# ・マネージャーの力は 人脈・事務・営業 の 3 つ。得意「スカウト上手」は「顔が広い」(人脈)にまとめ、そのとき目利きの高さを人脈に移す。
# ・会いに行く人は師匠と部屋付き親方だけ(マネージャーは外す)。マネージャーの担当・かけ話は力の見立てを付けない(話の確かさは人脈で)。
# ・営業が 8 より低いマネージャーが後援会を減らしていたのを直す(増やせないだけ)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=450;", "const APPV=451;")
rep("const SAVE='sumoManager450',SAVE449", "const SAVE='sumoManager451',SAVE450='sumoManager450',SAVE449")
rep('[SAVE449,SAVE448,SAVE447', '[SAVE450,SAVE449,SAVE448,SAVE447')
rep("<title>It's a Sumo World v450", "<title>It's a Sumo World v451")
rep("sc:{n:'マネージャー',max:3,sk:['meki','net','jim','eig'],b:6,m:1.4}", "sc:{n:'マネージャー',max:3,sk:['net','jim','eig'],b:6,m:1.4}")
rep("meki:['スカウト上手',['元幕下','元三段目','元高校の相撲部の監督']],", "")
rep("net:['顔が広い',['元力士','元相撲記者','元タニマチの会社員']]", "net:['顔が広い',['元力士','元幕下','元三段目','元高校の相撲部の監督','元相撲記者','元タニマチの会社員']]")
rep("(s.sk.meki+s.sk.net)/2", "((s.sk.meki!=null?s.sk.meki:s.sk.net)+s.sk.net)/2", 2)
rep("if(!s.tok){const ks=['meki','net','jim','eig'];", "/* v451 目利きは親方だけ:前のスカウト上手は顔が広い(人脈)へ */if(s.tok==='meki'){s.tok='net';if(s.sk.meki!=null)s.sk.net=Math.max(s.sk.net,s.sk.meki);}if(s.sk.meki!=null)delete s.sk.meki;\n if(!s.tok){const ks=['net','jim','eig'];")
rep("const av=ks.reduce((t,x)=>t+s.sk[x],0)/4;", "const av=ks.reduce((t,x)=>t+s.sk[x],0)/ks.length;")
rep("G.staff.filter(s=>s.role==='co'||s.role==='sc').forEach(s=>L.push({k:s.sid,n:s.n,mk:s.sk.meki-(s.role==='sc'?1:0)}))", "G.staff.filter(s=>s.role==='co').forEach(s=>L.push({k:s.sid,n:s.n,mk:s.sk.meki}))")
rep("d:'人脈 '+s.sk.net+'・目利き '+s.sk.meki,g:'毎場所 縁 +'+(1+s.sk.net/10).toFixed(1)+'・見立てが正確に'", "d:'人脈 '+s.sk.net,g:'毎場所 縁 +'+(1+s.sk.net/10).toFixed(1)+'(力の見立ては親方が会いに行って)'")
rep("v=1+s.sk.net/10;viewPros(m.p,s.sk.meki);if(m.p.v>6)m.p.v=6;", "v=1+s.sk.net/10;")
rep("rel=.45+x.sk.meki*.025;", "rel=.45+x.sk.net*.015;")
rep("up(s.sk,['meki','net','jim','eig'],.4,", "up(s.sk,['net','jim','eig'],.4,")
rep("const mgPow=s=>['meki','net','jim','eig'].reduce", "const mgPow=s=>['net','jim','eig'].reduce")
rep("mgPow(s)>=46", "mgPow(s)>=35")
rep("腕のいいマネージャー(4 つの合計 46 以上=平均 11.5、推定)", "腕のいいマネージャー(v451 から 3 つの合計 35 以上=平均 11.7、推定)")
rep("eig:M.reduce((t,s)=>t+(s.sk.eig-8)*f(s),0)", "eig:M.reduce((t,s)=>t+Math.max(0,s.sk.eig-8)*f(s),0)")
rep("eig:M.reduce((t,s)=>t+(s.sk.eig-8),0)", "eig:M.reduce((t,s)=>t+Math.max(0,s.sk.eig-8),0)")
rep("<li><b>マネージャー</b>:部屋が自分で契約する人(協会員ではない)。給料は部屋。</li>", "<li><b>マネージャー</b>:部屋が自分で契約する人(協会員ではない)。給料は部屋。人脈で新弟子候補の話を集め、事務と営業を受け持つ。素質を見抜くのは親方の仕事なので、目利きはない(会いに行くのは親方)。</li>")
js="<script>/* v451 前の版のマネージャーの目利きを人脈へ(読み込んだとき) */(function(){const L0=typeof load==='function'?load:null;if(!L0)return;load=function(){const x=L0.apply(this,arguments);try{const fx=o=>{if(!o)return;(o.staff||[]).concat(o.market||[]).forEach(s=>{if(s&&s.role==='sc'&&s.sk)mgSpec(s,0);});};if(x){fx(x);(x.P||[]).forEach(fx);}}catch(e){console.error(e);}return x;};})();</script>"
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,js+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
