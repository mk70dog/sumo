# v452 世話人・若者頭が出てこない(ダルマさん「世話人と若者頭が出てこない」→ 1〜3「実施」)
# ① 不具合:引退の道で「世話人として部屋に残す」を選んでも(G.sewa)、部屋の人の図は G.ura だけを見て「いません」だった。
#    → 図にも G.sewa を出し、効き目を 1 つに:世話人の人数 swN()= G.ura の自分の部屋の分 + G.sewa。若い衆の気力 +0.5・信頼 +0.1/場所(人数分)と、稽古の疲れ −3%。
# ② 引退の道に「若者頭として部屋に残す(師匠として推薦する)」を足す(元十両・幕下、25 歳以上、師匠への信頼 50 以上、部屋に若者頭がいない)。
#    前の「引退したとき 35% で勝手に若者頭・12% で世話人」は、自分の部屋では選ぶ形にしたのでやめる。
# ③ 協会の定員:世話人 13 人(2004 年 1 月から。Wikipedia「世話人」の写し ja.wikid.org)、若者頭 8 人(定員は推定。ほかの部屋の若者頭は「弟子 25 人以上の部屋」に 1 人ずつと見なす。推定)。
#    空きがないと選べず、理由を出す。世話人は 1 部屋 2 人まで(前のまま)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=451;", "const APPV=452;")
rep("const SAVE='sumoManager451',SAVE450", "const SAVE='sumoManager452',SAVE451='sumoManager451',SAVE450")
rep('[SAVE450,SAVE449,SAVE448', '[SAVE451,SAVE450,SAVE449,SAVE448')
rep("<title>It's a Sumo World v451", "<title>It's a Sumo World v452")
rep("function swN(){return (G.ura||[]).filter(u=>u.k==='世話人'&&u.heya===me().n).length;}",
    "function swN(){return (G.ura||[]).filter(u=>u.k==='世話人'&&u.heya===me().n).length+(G.sewa||[]).length;}\n"
    "/* v452 協会の定員:世話人 13 人(2004 年 1 月から)。若者頭 8 人(推定)。ほかの部屋の若者頭は弟子 25 人以上の部屋に 1 人と見なす(推定) */\n"
    "function swAll(){return (G.ura||[]).filter(u=>u.k==='世話人').length+(G.sewa||[]).length;}\n"
    "function swFree(){return swAll()<13;}\n"
    "function wkgOthers(){const c={};G.order.forEach(id=>{const r=G.R[id];if(r&&!r.ret&&r.h!==ME())c[r.h]=(c[r.h]||0)+1;});return Math.min(8,Object.keys(c).filter(h=>c[h]>=25&&!(G.heya[h]&&G.heya[h].closed)).length);}\n"
    "function wkgFree(){return wkgOthers()<8;}")
rep(" if(G.sewa.length)own().forEach(r=>{if(r.d>=2){r.mor=cl(r.mor+.5*G.sewa.length,0,100);r.tr=cl((r.tr==null?50:r.tr)+.1*G.sewa.length,0,100);}});}",
    " {const n=swN();if(n)own().forEach(r=>{if(r.d>=2){r.mor=cl(r.mor+.5*n,0,100);r.tr=cl((r.tr==null?50:r.tr)+.1*n,0,100);}});}}")
rep(" if((e.lv===1||e.lv===2)&&e.age>=24&&e.tr>=40&&G.sewa.length<2)L.push('世話人として部屋に残す(師匠として推薦する)');",
    " if((e.lv===1||e.lv===2)&&e.age>=25&&e.tr>=50&&!G.wkg&&wkgFree())L.push('若者頭として部屋に残す(師匠として推薦する)');\n"
    " if((e.lv===1||e.lv===2)&&e.age>=24&&e.tr>=40&&swN()<2&&swFree())L.push('世話人として部屋に残す(師匠として推薦する)');")
rep("   if(c.indexOf('世話人')>=0){G.sewa.push({n:e.n,b:G.bnum,age:e.age,rk:e.rk});return e.n+'は世話人として部屋に残り、若い衆の面倒を見ることになりました。';}",
    "   if(c.indexOf('若者頭')>=0){G.wkg={n:e.n,mo:e.rk,age:e.age,own:1};return e.n+'は若者頭として部屋に残り、幕下以下の若い衆の稽古と暮らしを見ることになりました(給与は協会から)。';}\n"
    "   if(c.indexOf('世話人')>=0){G.sewa.push({n:e.n,b:G.bnum,age:e.age,rk:e.rk});return e.n+'は世話人として部屋に残り、用具の係と若い衆の面倒を見ることになりました(給与は協会から)。';}")
rep("function wkgRetire(r){if(r.h!==ME()", "function wkgRetire(r){/* v452 自分の部屋は引退の道で選ぶ */return;if(r.h!==ME()")
rep("名跡がなくても、引退した十両・幕下の力士は、師匠の推薦で世話人(協会の嘱託)として残る道があります。'",
    "名跡がなくても、引退した十両・幕下の力士は、師匠の推薦で若者頭・世話人(協会の嘱託・給与は協会)として残る道があります。'+rtSeat(e)")
rep("const sw=U.filter(u=>u.k==='世話人'),yb=U.filter(u=>u.k!=='世話人');",
    "const sw=U.filter(u=>u.k==='世話人').concat((G.sewa||[]).map(x=>({n:x.n}))),yb=U.filter(u=>u.k!=='世話人');")
rep("bx('世話人',sw.length?sw.map(u=>esc(u.n)).join('、'):'いません',sw.length?'若い衆の雑用が減る(疲れ −3%)':'用具と雑務の係')",
    "bx('世話人',sw.length?sw.map(u=>esc(u.n)).join('、'):'いません',sw.length?'若い衆の雑用が減る(疲れ −3%)・気力と信頼が少しずつ上がる':'引退する十両・幕下の弟子を推薦するとなれる')")
rep("W?'入門 2 年以内にやめる人 −15%':'弟子が多い部屋に置かれる')",
    "W?'入門 2 年以内にやめる人 −15%':'引退する十両・幕下の弟子を推薦するとなれる')")
js="""<script>/* v452 引退の道:若者頭・世話人の空き */function rtSeat(e){if(!(e&&(e.lv===1||e.lv===2)))return '';const a=[];
 if(G.wkg)a.push('若者頭はもう部屋にいます');else if(!wkgFree())a.push('若者頭は協会の定員(8 人)がいっぱいです');else if(e.age<25||e.tr<50)a.push('若者頭は 25 歳以上・師匠への信頼 50 以上で推薦できます');
 if(swN()>=2)a.push('世話人は 1 部屋 2 人までです');else if(!swFree())a.push('世話人は協会の定員(13 人)がいっぱいです');else if(e.age<24||e.tr<40)a.push('世話人は 24 歳以上・師匠への信頼 40 以上で推薦できます');
 return a.length?'(今回:'+a.join('。')+'。)':'';}</script>"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,js+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
