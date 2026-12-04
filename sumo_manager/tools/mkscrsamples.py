# 見本 scr1・scr2:新弟子集めの作り直し 第1弾(ダルマさん「新弟子スカウトはこのゲームの核。面白くリニューアル」→ 設計案 →「実施」)。
# 見守りの名簿(青田買い)・縁を深める・話し合い(約束)・入門先の発表。v364 に見本用の表示だけを足す(人・数字は見本用の仮のもの、名前は架空)。
# 使い方: python3 tools/mkscrsamples.py → samples/scr1.html・scr2.html(#mimamori / #hanashi / #happyo で開く画面を変える)
base = open('sumo_manager_v364.html', encoding='utf-8').read()
CSS = r'''<style>
.srt{display:flex;gap:8px;margin:0 0 10px}.srt button{flex:1;padding:8px;border:1px solid #c9a24a;background:#1d1a16;color:#e8dcc0;border-radius:8px;font-size:14px}.srt button.on{background:#c9a24a;color:#1a1408;font-weight:700}
.mm{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:10px}
.mmc{border:1px solid #ffffff2a;border-radius:10px;padding:10px 12px;background:#ffffff08}
.mmc h4{margin:0;font-size:17px;display:flex;align-items:center;gap:8px}.mmc h4 small{font-size:12px;opacity:.75;font-weight:400}
.mmc .yr{font-size:12px;padding:1px 6px;border-radius:4px;background:#c9a24a33;color:#e8c46a}
.mmc .row{display:flex;justify-content:space-between;font-size:13px;margin-top:4px}
.mmc .grow{color:#8fc98f}.mmc .down{color:#e07a62}
.en{margin-top:6px;font-size:12px}.en .enb{position:relative;height:10px;border-radius:5px;background:#ffffff18;overflow:hidden;margin:3px 0}
.en .enb i{position:absolute;top:0;bottom:0;left:0;background:#d8b35a}.en .rv{display:flex;justify-content:space-between;opacity:.85}
.rope{position:relative;height:26px;margin:6px 0 2px;border-radius:13px;background:linear-gradient(90deg,#d8b35a55,#7fb0d855)}
.rope b{position:absolute;top:2px;width:22px;height:22px;border-radius:50%;background:#f3e7c9;border:2px solid #c9a24a;transform:translateX(-50%)}
.rope span{position:absolute;top:4px;font-size:12px}.rope .l{left:8px}.rope .r{right:8px}
.nw{margin-top:6px;font-size:12px;border-left:3px solid #c9a24a;padding-left:6px;opacity:.9}
.acts{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.acts button{font-size:12px;padding:5px 8px;border-radius:6px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0}
.acts button small{opacity:.7;margin-left:3px}
.hn{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0}
.hp{border:1px solid #ffffff2a;border-radius:10px;padding:8px;text-align:center;font-size:13px}.hp .f{font-size:30px}.hp .g{height:8px;border-radius:4px;background:#ffffff18;overflow:hidden;margin:4px 0}.hp .g i{display:block;height:100%;background:#8fc98f}
.hp .w{display:inline-block;font-size:11px;padding:1px 5px;margin:2px;border-radius:3px;border:1px solid #c9a24a88}
.pr{display:grid;grid-template-columns:1fr 1fr;gap:6px}.pr button{text-align:left;font-size:13px;padding:7px 9px;border-radius:8px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0}
.pr button small{display:block;font-size:11px;opacity:.75;margin-top:2px}.pr button .k{color:#e07a62}
.talk{max-height:300px;overflow:auto;margin:8px 0}.talk .q{margin:6px 0;padding:7px 10px;border-radius:10px;background:#ffffff10;font-size:13px}.talk .q b{color:#e8c46a}.talk .q.me{background:#c9a24a22;margin-left:40px}
.hap{text-align:center}.hap .t1{font-size:14px;opacity:.85}.hap .t2{font-size:34px;letter-spacing:.2em;margin:10px 0;color:#f3c64a;font-family:Dela,serif}
.hap .why{font-size:13px;margin:8px auto;max-width:520px;text-align:left;border-top:1px dashed #ffffff33;padding-top:6px}
.hap .rl{display:flex;justify-content:center;gap:8px;margin:8px 0;font-size:12px}.hap .rl span{padding:3px 8px;border-radius:6px;border:1px solid #ffffff33}.hap .rl .win{border-color:#f3c64a;color:#f3c64a}
@media (max-width:600px){.hn{grid-template-columns:1fr}.pr{grid-template-columns:1fr}}
</style>'''
JS = r'''<script>
(function(){const V='__V__';const T=location.hash.slice(1)||'mimamori';
 const MM=[
  {n:'大河内 颯太',yr:'中学3年',loc:'青森・つがる市',ht:[168,176],wt:[92,108],tx:'今年は背が 8cm 伸びた。県大会で優勝',me:62,rv:[['伊勢ヶ濱',70],['二所ノ関',35]],nw:'伊勢ヶ濱部屋の親方が、夏の大会を見に来ていたそうです。',left:'あと 1 年'},
  {n:'金城 海斗',yr:'高校2年',loc:'沖縄・うるま市',ht:[181,182],wt:[128,136],tx:'体は大きいが、最近は野球部の誘いも',me:41,rv:[['追手風',20]],nw:'野球部の監督が熱心に誘っているようです。',left:'あと 2 年',down:1},
  {n:'佐藤 健吾',yr:'中学2年',loc:'石川・七尾市',ht:[163,170],wt:[70,84],tx:'わんぱく相撲で全国 8 強。母親は入門に反対',me:28,rv:[],nw:'わんぱく相撲で親方が審判を手伝ったとき、目を輝かせていました。',left:'あと 2 年'},
  {n:'ドルジ オチル',yr:'高校3年',loc:'モンゴル・ウランバートル',ht:[186,188],wt:[118,126],tx:'日本の高校に留学中。外国出身の枠は 1 つ',me:55,rv:[['宮城野',50],['湊',45]],nw:'外国出身の枠(1 部屋 1 人)が、今は空いています。',left:'今年の春'}];
 function card(p){const rope=V==='scr2';const tot=p.me+p.rv.reduce((s,x)=>s+x[1],0)||1;
  let en=rope?'<div class="rope"><span class="l">木瀬</span><span class="r">'+(p.rv.length?p.rv.map(x=>x[0]).join('・'):'ほかの部屋なし')+'</span><b style="left:'+Math.round(100-p.me/tot*100)+'%"></b></div><div style="font-size:11px;opacity:.75">真ん中の玉が左に寄るほど、木瀬部屋に気持ちが向いています</div>'
   :'<div class="en">縁の深さ<div class="enb"><i style="width:'+p.me+'%"></i></div><div class="rv"><span>木瀬 '+p.me+'</span><span>'+(p.rv.length?p.rv.map(x=>x[0]+' '+x[1]).join('・'):'ほかの部屋は来ていない')+'</span></div></div>';
  return '<div class="mmc"><h4>'+p.n+' <span class="yr">'+p.yr+'</span><small>'+p.loc+'</small></h4>'+
   '<div class="row"><span>体:'+p.ht[0]+'→<b class="'+(p.down?'':'grow')+'">'+p.ht[1]+'cm</b>・'+p.wt[0]+'→'+p.wt[1]+'kg</span><span>卒業まで '+p.left+'</span></div>'+
   '<div class="row"><span class="'+(p.down?'down':'')+'">'+p.tx+'</span></div>'+en+'<div class="nw">'+p.nw+'</div>'+
   '<div class="acts"><button>相撲教室に誘う<small>10 万円</small></button><button>夏合宿に招く<small>30 万円</small></button><button>親に会いに行く<small>親方が 1 週留守</small></button><button>年賀状・手紙<small>無料</small></button><button>名簿から外す</button></div></div>';}
 function mimamori(){return '<div class="pn"><h2>見守りの名簿<span class="sub">何年も先の入門を見すえて、縁を深める(4/6 人)</span></h2><p class="mute" style="font-size:12px;margin:0 0 8px">中学・高校の有望な子に早くから目を付けます。毎年、背が伸びたり、ほかの競技に気持ちが移ったりします。卒業の年に入門先を決めます。</p><div class="mm">'+MM.map(card).join('')+'</div></div>';}
 const RS=scoutHTML;
 scoutHTML=function(){const bar='<div class="srt"><button class="'+(T!=='mimamori'?'on':'')+'">今年の候補</button><button class="'+(T==='mimamori'?'on':'')+'">見守りの名簿 <small>4</small></button></div>';
  if(T==='mimamori')return bar+mimamori();return bar+RS.apply(this,arguments);};
 function hanashi(){const P=[['本人','🙂',70,['早く関取に','強い先輩と稽古したい']],['父','😐',45,['大学は出てほしい','けがが心配']],['監督','🙂',60,['うちの OB がいる部屋なら']]];
  const ppl=P.map(x=>'<div class="hp"><div class="f">'+x[1]+'</div><b>'+x[0]+'</b><div class="g"><i style="width:'+x[2]+'%"></i></div>'+x[3].map(w=>'<span class="w">'+w+'</span>').join('')+'</div>').join('');
  const pro=[['「3 年で関取にする」','本人の気持ち ↑↑',1],['「大学を出るまで待つ」','父の気持ち ↑↑・入門は 4 年後',0],['「付け人は少なめにする」','本人 ↑・兄弟子の不満 ↑',1],['「けがをさせない稽古を約束する」','父 ↑・稽古は軽めに',1],['「うちには同じ高校の先輩がいる」','監督 ↑(本当のことなので約束ではない)',0],['「支度金をはずむ」','父 ↑・徳 ↓',0]];
  const btn=pro.map(x=>'<button>'+x[0]+'<small>'+x[1]+(x[2]?' <span class="k">守れないと不満</span>':'')+'</small></button>').join('');
  if(V==='scr1')return '<h2>話し合い:大河内 颯太(中学3年)</h2><p class="kaku" style="font-size:13px">本人・父・監督の 3 人が、それぞれ気にしていることがあります。親方の約束で、気持ちを動かします。約束は覚えられています。</p><div class="hn">'+ppl+'</div><h3>親方の約束(2 つまで)</h3><div class="pr">'+btn+'</div><div class="btns" style="margin-top:8px"><button class="btn main">これで話をまとめる</button><button class="btn">今日はここまで</button></div>';
  return '<h2>話し合い:大河内 颯太(中学3年)</h2><div class="talk"><div class="q"><b>父</b>「正直、大学は出てほしいんです。けがも心配で…」</div><div class="q"><b>本人</b>「おれは早く強くなりたい。強い先輩と稽古がしたいです」</div><div class="q"><b>監督</b>「うちの OB がいる部屋なら、安心して送り出せるんですがね」</div><div class="q me"><b>木瀬親方</b>「……」(何と答えるか)</div></div><div class="hn">'+ppl+'</div><div class="pr">'+btn+'</div>';}
 function happyo(){if(V==='scr1')return '<div class="hap"><div class="t1">大河内 颯太(中学3年・青森)の入門先は…</div><div class="t2">木瀬部屋</div><div class="rl"><span class="win">木瀬 縁 78</span><span>伊勢ヶ濱 縁 70</span><span>二所ノ関 縁 35</span></div><div class="why">決め手:「親方が 3 年間、何度も通ってくれた」「強い先輩と稽古ができると約束してくれた」<br><span class="mute">約束「3 年で関取にする」は覚えられています(期限 2030 年 春場所)。</span></div><div class="btns"><button class="btn main" onclick="closeM()">OK</button></div></div>';
  return '<div class="hap"><div class="t1">入門会見の会場で、大河内くんがマイクの前に座りました。</div><div class="q" style="margin:10px auto;max-width:520px;text-align:left">「いろいろな部屋からお話をいただきました。最後は、3 年間ずっと見に来てくれた木瀬親方のところで、強くなりたいと思いました」</div><div class="t2">木瀬部屋</div><div class="rl"><span class="win">木瀬</span><span>伊勢ヶ濱(あと少し)</span><span>二所ノ関</span></div><div class="why"><span class="mute">約束「3 年で関取にする」(期限 2030 年 春場所)。守れないと本人と父の不満に。</span></div><div class="btns"><button class="btn main" onclick="closeM()">OK</button></div></div>';}
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='scout';render();
  if(T==='hanashi')openM(hanashi());if(T==='happyo')openM(happyo());window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();
</script>'''
NOTE = {'scr1': 'scr1:縁は目盛り。話し合いは 3 人の気持ちと約束のボタン。発表は結果と決め手',
        'scr2': 'scr2:縁は綱引きの玉。話し合いは会話の形。発表は入門会見のひとこと'}
for k, n in NOTE.items():
    s = base.replace('</body>', CSS + JS.replace('__V__', k) + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v364</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
