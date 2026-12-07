# v458 若者頭・世話人の絵を大きく(見本 wk_A。ダルマさん「若者頭 画像が小さすぎ」→「a」)
# スタッフの「マネージャー・世話人」タブの「若者頭・世話人」の欄:表をやめ、マネージャーと同じ大きさの札(絵 64×114)に。役目・年齢・元の番付・働き・65 歳まであと何年。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=457;", "const APPV=458;")
rep("const SAVE='sumoManager457',SAVE456", "const SAVE='sumoManager458',SAVE457='sumoManager457',SAVE456")
rep('[SAVE456,SAVE455,SAVE454', '[SAVE457,SAVE456,SAVE455,SAVE454')
rep("<title>It's a Sumo World v457", "<title>It's a Sumo World v458")
rep("""function swPanel(){const P=[];const pic=(k,n)=>{try{const u=typeof st4Pic==='function'?st4Pic(k,n):'';return u?'<img class="st4i" src="'+u+'" alt="">':'';}catch(e){return '';}};
 const row=(k,role,n,rk,age)=>'<tr><td class="nm">'+pic(k,n)+'<span class="mute" style="font-size:12px;margin-right:6px">'+role+'</span>'+esc(n)+'</td><td>'+(rk?'元'+esc(String(rk).replace(/^元/,'')):'')+'</td><td>'+(age!=null?Math.floor(age)+'歳':'')+'</td></tr>';""",
"""function swPanel(){const P=[];const pic=(k,n)=>{try{const u=typeof st4Pic==='function'?st4Pic(k,n):'';return u?'<img src="'+u+'" alt="">':'<span class="wkN"></span>';}catch(e){return '';}};
 const SWD={若者頭:'幕下以下の稽古と暮らしを見る ・ 入門 2 年以内にやめる人 −15%',世話人:'用具の係と若い衆の世話 ・ 稽古の疲れ −3% ・ 気力と信頼が少しずつ上がる'};
 const row=(k,role,n,rk,age)=>{const a=age!=null?Math.floor(age):null;const rkt=rk?'元'+String(rk).replace(/^元/,'').replace(/(\\d+)枚目/,' $1 枚目'):'';
  return '<div class="wkA">'+pic(k,n)+'<div><span class="r">'+role+'</span><span class="n">'+esc(n)+'</span> <span class="mute">'+(a!=null?a+'歳':'')+(a!=null&&rkt?'・':'')+esc(rkt)+'</span><div class="s">'+SWD[role]+(a!=null?' ・ 65 歳で退く'+(a<65?'(あと '+(65-a)+' 年)':''):'')+'</div></div></div>';};""")
rep("""if(P.length)b+='<table class="tb">'+P.join('')+'</table><p class="mute kaku" style="font-size:12px">""","""if(P.length)b+=P.join('')+'<p class="mute kaku" style="font-size:12px">""")
rep("""</script><style>
.rtp .pc{""","""</script><style>
.wkA{display:flex;gap:14px;align-items:flex-start;border:1px solid #6b5a33;border-radius:8px;padding:10px;margin:6px 0}.wkA img,.wkA .wkN{width:64px;height:114px;flex:none;object-fit:cover;border:2px solid #c9a24a;border-radius:4px;background:#e8dcc0}
.wkA .n{font-size:20px;font-weight:bold}.wkA .r{display:inline-block;background:#d8b45a;color:#1a140c;border-radius:10px;padding:1px 10px;font-size:13px;margin-right:6px}.wkA .s{font-size:13px;color:#c9b28a;margin-top:6px}
.rtp .pc{""")
open(dst,'w',encoding='utf-8').write(s)
