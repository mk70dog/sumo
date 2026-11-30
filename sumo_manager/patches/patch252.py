# v248 -> v249:取組の再生で、文字(実況)が動きより先に進むのを直す(ダルマさん「画像よりも早く文字が進む 画像と文字の進行を合わせる」)。
#   1. 決まり手の文(最後の文)は、負けた力士が土俵を出る(倒れる)瞬間に出す。
#   2. 同じ時に重なった文は、次の文までの間に順番に出す(前の文がすぐ消えて飛ばないように)。
#   3. 動きの区切りでない時に出ていた文(組み手など)は、次の動きの区切り(動きが終わったところ)に合わせる。
#   動きの速さは変えない。dhPlanEv の結果の ph(文と出す時)だけを直す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=248;\nconst SAVE='sumoManager248',SAVE247", "const APPV=249;\nconst SAVE='sumoManager249',SAVE248='sumoManager248',SAVE247")
rep('[SAVE247,SAVE246', '[SAVE248,SAVE247,SAVE246')
rep('<title>Grand Sumo Manager v248', '<title>Grand Sumo Manager v249')
js = r'''<script>/* v249 実況の文を動きに合わせる */
(function(){const o=dhPlanEv;
window.dhOutT=function(pl){const f=pl.fin;let r0=null;for(let t=f+.004;t<1;t+=.004){let p;try{p=dhAt(pl,t);}catch(e){break;}const L=p.lose==='E'?p.E:p.W;const r=Math.hypot(L[0],L[1]);if(r0===null)r0=r;if(p.land||r>Math.max(1.12,r0+.15))return t;}return f+(1-f)*.6;};
window.dhSync=function(pl){const ph=pl.ph;if(!ph||ph.length<2)return pl;const n=ph.length;const kt=pl.P.map(x=>x[0]).filter(t=>t<=pl.fin+1e-9);
 const outT=dhOutT(pl);
 /* 1. 決まり手の文(決まり手の名前が入った最後の文。なければ最後の文)は土俵を出る瞬間。その後の文(物言いなど)はその後に */
 let ki=n-1;for(let i=n-1;i>0;i--){if(pl.k&&ph[i][1].indexOf(pl.k)>=0){ki=i;break;}}
 ph[ki][0]=outT;for(let i=ki+1;i<n;i++)ph[i][0]=Math.min(.999,outT+.06*(i-ki));
 /* 3. 区切りでない時の文は次の区切りへ(最後の文は除く) */
 for(let i=1;i<n-1;i++){if(i>=ki)break;const t=ph[i][0];if(kt.some(k=>Math.abs(k-t)<1e-6))continue;const nx=kt.find(k=>k>t);ph[i][0]=nx!==undefined&&nx-t<=.15?nx:t;}
 /* 順番を守る */
 for(let i=1;i<n;i++)if(ph[i][0]<ph[i-1][0])ph[i][0]=ph[i-1][0];
 /* 2. 続けて出る文は、前の文から少なくとも約 0.8 秒(進み 0.15)あける。決まり手の文より後ろにははみ出さない */
 const M=.15;for(let i=2;i<ki;i++)if(ph[i][0]<ph[i-1][0]+M)ph[i][0]=Math.min(ph[i-1][0]+M,outT-.04*(ki-i));
 for(let i=2;i<ki;i++)if(ph[i][0]<ph[i-1][0])ph[i][0]=ph[i-1][0];
 return pl;};
dhPlanEv=function(){const pl=o.apply(this,arguments);try{if(pl)dhSync(pl);}catch(e){console.error(e);}return pl;};window.dhPlanEv=dhPlanEv;})();
</script>
'''
rep('</body>\n</html>', js + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
