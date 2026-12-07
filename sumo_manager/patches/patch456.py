# v453 スタッフの「マネージャー・世話人」のタブに「若者頭・世話人」の欄(見本 sw_A・sw_B。ダルマさん「実施」)
# ・いるときは若者頭と世話人を絵つきで並べ、効き目と協会の定員(いま何人)を書く。いないときも欄を出し、なり方(条件)を書く。
# ・v451 の消し忘れ:マネージャーの研修の選択肢「目利き undefined」(KENK.sc)と、スタッフの説明の「会いに行けて(目利きで見立てが正確に)」を直す。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=452;", "const APPV=453;")
rep("const SAVE='sumoManager452',SAVE451", "const SAVE='sumoManager453',SAVE452='sumoManager452',SAVE451")
rep('[SAVE451,SAVE450,SAVE449', '[SAVE452,SAVE451,SAVE450,SAVE449')
rep("<title>It's a Sumo World v452", "<title>It's a Sumo World v453")
rep("sc:['meki','net','jim','eig'],ok:['chk','koen','keiri','hito']};", "sc:['net','jim','eig'],ok:['chk','koen','keiri','hito']};")
rep("候補に会いに行けて(目利きで見立てが正確に)、人脈で情報が少し増える。", "人脈で新弟子候補の話が増える(力の見立ては親方が会いに行って確かめる)。")
old=("const rtSt0=staffHTML;staffHTML=function(){const h=rtSt0();const L=G.sewa||[];if(!L.length)return h;\n return h+'<div class=\"pn\"><h2>世話人<span class=\"sub\">'+L.length+' 人(協会の嘱託・給与は協会から)</span></h2><table class=\"tb\">'+L.map(s=>'<tr><td class=\"nm\">'+esc(s.n)+'</td><td>元'+esc(s.rk||'')+'</td><td>'+Math.floor(s.age)+'歳</td></tr>').join('')+'</table><p class=\"mute kaku\" style=\"font-size:12px\">若い衆の面倒を見ています(幕下以下の気力・信頼が少しずつ上がる(信頼 +0.1/場所)。推定)。65 歳で退きます。</p></div>';};")
new=("const rtSt0=staffHTML;staffHTML=function(){const h=rtSt0();return h+swPanel();};\n"
 "/* v453 若者頭・世話人の欄(見本 sw_A・sw_B) */\n"
 "function swPanel(){const P=[];const pic=(k,n)=>{try{const u=typeof st4Pic==='function'?st4Pic(k,n):'';return u?'<img class=\"st4i\" src=\"'+u+'\" alt=\"\">':'';}catch(e){return '';}};\n"
 " const row=(k,role,n,rk,age)=>'<tr><td class=\"nm\">'+pic(k,n)+'<span class=\"mute\" style=\"font-size:12px;margin-right:6px\">'+role+'</span>'+esc(n)+'</td><td>'+(rk?'元'+esc(String(rk).replace(/^元/,'')):'')+'</td><td>'+(age!=null?Math.floor(age)+'歳':'')+'</td></tr>';\n"
 " const W=G.wkg;if(W)P.push(row('wkg','若者頭',W.n,W.mo,W.age));\n"
 " (G.ura||[]).filter(u=>u.k==='世話人'&&u.heya===me().n).forEach(u=>P.push(row('sewa','世話人',u.n,u.mo||'',u.age)));\n"
 " (G.sewa||[]).forEach(x=>P.push(row('sewa','世話人',x.n,x.rk,x.age)));\n"
 " const wN=(typeof wkgOthers==='function'?wkgOthers():0)+(W?1:0),sN=typeof swAll==='function'?swAll():0;\n"
 " const teiin='協会の定員:若者頭 8 人(いま '+wN+' 人)・世話人 13 人(いま '+sN+' 人)。';\n"
 " let b='<div class=\"pn\"><h2>若者頭・世話人<span class=\"sub\">'+P.length+' 人(協会の嘱託・給与は協会から)</span></h2>';\n"
 " if(P.length)b+='<table class=\"tb\">'+P.join('')+'</table><p class=\"mute kaku\" style=\"font-size:12px\">若者頭:幕下以下の稽古と暮らしを見る(入門 2 年以内にやめる人 −15%)。世話人:用具の係と若い衆の世話(稽古の疲れ −3%・気力と信頼が少しずつ上がる)。どちらも 65 歳で退きます。<br>'+teiin+'世話人は 1 部屋 2 人まで。引退する十両・幕下の弟子を「引退後の道」で推薦するとなれます。</p>';\n"
 " else b+='<p class=\"kaku\">まだいません。</p><p class=\"mute kaku\" style=\"font-size:12px\">引退する十両・幕下の弟子を、「引退後の道」で師匠として推薦するとなれます。<br>・若者頭:25 歳以上・師匠への信頼 50 以上。1 部屋 1 人。幕下以下の稽古と暮らしを見る(入門 2 年以内にやめる人 −15%)。<br>・世話人:24 歳以上・師匠への信頼 40 以上。1 部屋 2 人まで。用具の係と若い衆の世話(稽古の疲れ −3%・気力と信頼が少しずつ上がる)。<br>'+teiin+'どちらも給与は協会から(部屋の出費はなし)。</p>';\n"
 " return b+'</div>';}")
rep(old,new)
rep("+'</div>'+same(/^世話人/);", "+'</div>'+same(/^(若者頭・)?世話人/);")
rep("const known=/^(部屋の人の図|親方|おかみさん|部屋のスタッフ|部屋付き親方の人物|研修に出す|世話人)/;", "const known=/^(部屋の人の図|親方|おかみさん|部屋のスタッフ|部屋付き親方の人物|研修に出す|世話人|若者頭・世話人)/;")
open(dst,'w',encoding='utf-8').write(s)
