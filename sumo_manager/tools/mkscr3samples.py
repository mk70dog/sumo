# 見本 scr3・scr4:新弟子集め 第2弾(ダルマさん「親方 おかみさん 部屋付き親方 弟子 マネージャーなど全ての人が関わる？」→ 案 →「実施」)。
# 部屋のみんなが関わる・手がかりのカード・学校とのつながり・体験入門・話し合いに誰を連れて行くか。v365 に見本用の表示だけを足す(人・数字は見本用の仮のもの、名前は架空)。
# scr3=行動のたびに「誰が行くか」を選ぶ / scr4=子ごとに「担当」を決めて任せる(親方は大事な場面だけ)
# 使い方: python3 tools/mkscr3samples.py → samples/scr3.html・scr4.html(#list / #pick / #kaku / #talk / #taiken で開く画面を変える)
base = open('sumo_manager_v365.html', encoding='utf-8').read()
CSS = r'''<style>
.tg{display:inline-block;font-size:11px;padding:1px 6px;border-radius:4px;border:1px solid #c9a24a88;margin:0 3px 0 0}
.tg.ok{border-color:#8fc98f;color:#8fc98f}.tg.ng{border-color:#e07a62;color:#e07a62}
.who{display:flex;align-items:center;gap:8px;margin-top:6px;padding:6px 8px;border-radius:8px;background:#c9a24a14;font-size:12px}
.who .av{width:30px;height:30px;border-radius:50%;background:#3a3226;display:flex;align-items:center;justify-content:center;font-size:14px;border:1px solid #c9a24a88;flex:none}
.who b{color:#e8c46a}.who .ch{margin-left:auto;white-space:nowrap;flex:none}
.pk{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 0}
.pk button{text-align:left;padding:8px 10px;border-radius:10px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;font-size:13px;display:flex;gap:8px;align-items:flex-start}
.pk button.on{background:#c9a24a33;border-color:#f3c64a}.pk button .av{width:34px;height:34px;border-radius:50%;background:#3a3226;display:flex;align-items:center;justify-content:center;flex:none;border:1px solid #c9a24a88}
.pk button small{display:block;font-size:11px;opacity:.8;margin-top:2px}.pk .gd{color:#8fc98f}.pk .bd{color:#e07a62}
.kk{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.kc{border:1px dashed #c9a24a99;border-radius:10px;padding:10px;background:#c9a24a0a;position:relative}
.kc .src{font-size:11px;opacity:.8}.kc .tx{font-size:14px;margin:6px 0}.kc .q{font-size:12px;opacity:.85}.kc .q i{font-style:normal;color:#e8c46a}
.kc .st{position:absolute;right:8px;top:8px;font-size:11px;padding:1px 6px;border-radius:4px;background:#ffffff14}
.kc button{margin-top:6px;font-size:12px;padding:5px 8px;border-radius:6px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0}
.sch{width:100%;border-collapse:collapse;font-size:13px}.sch td,.sch th{padding:6px;border-bottom:1px solid #ffffff1a;text-align:left}.sch .bar{display:inline-block;width:80px;height:8px;border-radius:4px;background:#ffffff18;vertical-align:middle;overflow:hidden}.sch .bar i{display:block;height:100%;background:#d8b35a}
.tk{border:1px solid #ffffff2a;border-radius:10px;padding:10px}.tk .day{display:flex;gap:8px;margin:5px 0;font-size:13px}.tk .day b{flex:none;width:52px;color:#e8c46a}
.tk .ev{border-left:3px solid #8fc98f;padding-left:6px}.tk .ev.ng{border-color:#e07a62}
.tasks{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.tasks span{font-size:12px;padding:3px 7px;border-radius:6px;border:1px solid #ffffff2a}
@media (max-width:600px){.pk{grid-template-columns:1fr}}
</style>'''
JS = r'''<script>
(function(){const V='__V__';const T=location.hash.slice(1)||'list';
let MM,CO,MG;const OY=()=>me().n+'親方',OK='おかみさん';function setup(){CO='部屋付き親方 '+(G.staff.find(s=>s.role==='co')||{n:'元・若嵐'}).n.replace('元・',''),MG='マネージャー '+((G.staff.find(s=>s.role==='sc')||{n:'田中 誠'}).n);

 MM=[
  {n:'大河内 颯太',yr:'中学3年',loc:'青森',hd:'168→176cm・108kg',g:'B',me:62,rv:'伊勢ヶ濱 70・二所ノ関 35',nw:'伊勢ヶ濱部屋の親方が、夏の大会を見に来ていた',tan:[MG,'📋','人脈 14・手紙と大会の見回り','毎場所 縁 +2'],tags:[['同じ青森の弟子(若青葉)がいる','ok']]},
  {n:'金城 海斗',yr:'高校2年',loc:'沖縄',hd:'182cm・136kg',g:'A',me:41,rv:'追手風 20',nw:'野球部の監督が熱心に誘っている',tan:[CO,'🥋','教え方:押し。この子も押し相撲','教室の効き目 ×1.5'],tags:[['取り口が合う','ok']]},
  {n:'佐藤 健吾',yr:'中学2年',loc:'石川',hd:'170cm・84kg',g:'B',me:28,rv:'ほかの部屋は来ていない',nw:'母親が「相撲の世界は心配」と反対している',tan:[OK,'👘','人あたり 15','母親の不安をやわらげる'],tags:[['母親が反対','ng']]}];}
 function card(p){const tan=V==='scr4'?'<div class="who"><span class="av">'+p.tan[1]+'</span><div><b>担当:'+p.tan[0]+'</b><br>'+p.tan[2]+' → <span class="grow">'+p.tan[3]+'</span></div><button class="ch btn sm">替える</button></div>':'';
  const acts=V==='scr4'?'<div class="acts"><button>体験入門に招く<small>夏・3 日</small></button><button>親方が会いに行く<small>1 週留守</small></button><button>名簿から外す</button></div>'
   :'<div class="acts"><button onclick="openM(pickH())">相撲教室に誘う<small>誰が教える?</small></button><button onclick="openM(pickH())">夏合宿に招く<small>誰が指導?</small></button><button onclick="openM(pickH())">家を訪ねる<small>誰が行く?</small></button><button>年賀状・手紙</button><button onclick="location.hash=\'taiken\';location.reload()">体験入門に招く<small>夏・3 日</small></button></div>';
  return '<div class="mmc"><h4>'+p.n+' <span class="yr">'+p.yr+'</span><small>'+p.loc+'</small><span class="yr">素質 '+p.g+'</span></h4><div class="row"><span>体:'+p.hd+'</span></div><div style="margin-top:4px">'+p.tags.map(t=>'<span class="tg '+t[1]+'">'+t[0]+'</span>').join('')+'</div>'+
   '<div class="en">縁の深さ<div class="enb"><i style="width:'+p.me+'%"></i></div><div class="rvl"><span>'+me().n+' '+p.me+'</span><span>'+p.rv+'</span></div></div><div class="nw">'+p.nw+'</div>'+tan+acts+'</div>';}
 function kaku(){const K=[
   ['📋 '+MG+'の人脈','「熊本の中学に、130kg を超える 1 年生がいるらしい」','体は大きい。動きは<i>?</i>・性格は<i>?</i>','うわさ','確かめに行く(マネージャー 1 週)'],
   ['🧑‍🦲 弟子 若青葉(青森出身)','「地元の後輩に、すごく足腰の強い子がいます」','足腰<i>強い</i>・体は<i>?</i>・素質は<i>?</i>','弟子の話','会ってみる(若青葉の帰省に同行)'],
   ['👘 '+OK+'(後援会の奥さま会)','「知り合いの息子さんが、相撲を習いたがっているそうよ」','やる気<i>あり</i>・経験<i>なし</i>','うわさ','おかみさんが会う'],
   ['🏫 鳥取の高校(つながり 70)','「うちの 2 年に、来年プロを考えている子がいます」','高校 2 年・県大会 3 位。監督のおすすめ','学校から','名簿に入れる']];
  return '<div class="pn"><h2>手がかり<span class="sub">うわさは確かめるまで中身がはっきりしない。誰から来たかで当たりやすさが違う</span></h2><div class="kk">'+K.map(k=>'<div class="kc"><span class="st">'+k[3]+'</span><div class="src">'+k[0]+'</div><div class="tx">'+k[1]+'</div><div class="q">'+k[2]+'</div><button>'+k[4]+'</button></div>').join('')+'</div></div>'+
   '<div class="pn"><h2>学校とのつながり<span class="sub">縁が縁を呼ぶ。送り出した子が活躍すると、次の子が来やすい</span></h2><table class="sch"><tr><th>学校</th><th>つながり</th><th>うちの OB</th><th>ひとこと</th></tr>'+
   '<tr><td>鳥取の高校</td><td><span class="bar"><i style="width:70%"></i></span> 70</td><td>2 人(関取 1)</td><td>監督が毎年、有望な子を紹介してくれる</td></tr><tr><td>青森の中学</td><td><span class="bar"><i style="width:45%"></i></span> 45</td><td>1 人</td><td>若青葉の母校。帰省のたびに顔を出している</td></tr><tr><td>熊本の高校</td><td><span class="bar"><i style="width:15%"></i></span> 15</td><td>なし</td><td>伊勢ヶ濱部屋とつながりが強い</td></tr></table></div>';}
 function mimi(){return '<div class="pn"><h2>見守りの名簿<span class="sub">'+(V==='scr4'?'子ごとに担当を決めて任せる。親方は大事な場面だけ':'行動のたびに、誰が行くかを選ぶ')+'(3/6 人)</span></h2><div class="mm">'+MM.map(card).join('')+'</div></div>'+kaku();}
 window.pickH=function(){const P=[[OY(),'👴','元・肥後ノ海','縁 +11','1 週留守。全員の伸び −4%',0],[OK,'👘','人あたり 15','縁 +8・母親の不安 ↓↓','部屋の家事が回らない(気力 −1)',0],[CO,'🥋','教え方:押し(この子も押し)','縁 +12','その週の稽古の指導が手薄',1],[MG,'📋','人脈 14・目利き 11','縁 +6・素質の見立てが正確に','事務が遅れる',0],['弟子 若青葉(幕下)','🧑‍🦲','同じ青森・先輩','本人の気持ち ↑↑','稽古を 1 週休む。不満 30 なので口が悪い','bd']];
  return '<h2>相撲教室に誘う:大河内 颯太</h2><p class="kaku" style="font-size:13px">誰が教えに行くかで、効き目と部屋への影響が変わります。</p><div class="pk">'+P.map((x,i)=>'<button class="'+(i===2?'on':'')+'"><span class="av">'+x[1]+'</span><span><b>'+x[0]+'</b><small>'+x[2]+'</small><small class="gd">'+x[3]+'</small><small class="bd">'+x[4]+'</small></span></button>').join('')+'</div><div class="btns"><button class="btn main" onclick="closeM()">この人に頼む(10 万円)</button><button class="btn" onclick="closeM()">やめる</button></div>';};
 function talk(){const W=[['親方だけ','👴','いつもどおり',1],['親方+おかみさん','👴👘','母と父の気持ち ↑。母親の反対に強い',0],['親方+部屋付き親方','👴🥋','監督の気持ち ↑。稽古の話に説得力',0],['親方+先輩の弟子','👴🧑‍🦲','本人の気持ち ↑↑。弟子が失言することも',0]];
  return '<h2>話し合い:大河内 颯太(中学3年・青森)</h2><p class="kaku" style="font-size:13px">誰を連れて行くかを決めてから、話し合いの席につきます。</p><div class="pk">'+W.map(x=>'<button class="'+(x[3]?'':'')+'"><span class="av" style="width:auto;padding:0 6px;border-radius:17px">'+x[1]+'</span><span><b>'+x[0]+'</b><small class="gd">'+x[2]+'</small></span></button>').join('')+'</div>'+
   '<div class="mmt"><div class="q"><b>父</b>「預ける以上、しっかりした部屋でないと」</div><div class="q"><b>母</b>「相撲の世界は、やっぱり心配で…」</div><div class="q me"><b>'+OK+'</b>「うちの子たちは、私がご飯も体調も毎日見ています。いつでも様子を見に来てください」</div><div class="q"><b>母</b>「……それなら、少し安心です」</div></div><div class="btns"><button class="btn main" onclick="closeM()">席につく</button></div>';}
 function taiken(){return '<h2>体験入門:大河内 颯太(中学3年)・夏休みの 3 日間</h2><p class="kaku" style="font-size:13px">部屋に泊まって、朝稽古とちゃんこを体験します。部屋の雰囲気と弟子たちの振る舞いが、そのまま伝わります。</p><div class="tk">'+
   '<div class="day"><b>1 日目</b><span class="ev">兄弟子の若青葉が、同じ青森の言葉で話しかけてくれた。緊張がほぐれた様子(本人 ↑)</span></div>'+
   '<div class="day"><b>2 日目</b><span class="ev ng">稽古のあと、不満をためている三段目の弟子が「こんな部屋、やめとけ」とこぼすのを聞いてしまった(本人 ↓)</span></div>'+
   '<div class="day"><b>3 日目</b><span class="ev">'+OK+'のちゃんこを 3 杯おかわり。帰り際「また来たいです」(本人 ↑・母 ↑)</span></div></div>'+
   '<div class="tasks"><span>部屋の雰囲気 70</span><span>不満の大きい弟子 1 人</span><span>同郷の先輩 1 人</span><span>費用 5 万円</span></div><p class="mute" style="font-size:12px">縁 +15(悪い出来事がなければ +22)</p><div class="btns"><button class="btn main" onclick="closeM()">OK</button></div>';}
 const RS=scoutHTML;
 scoutHTML=function(){return '<div class="srt"><button>今年の候補</button><button class="on">見守りの名簿 <small>3</small></button></div>'+mimi();};
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();setup();UI.view='scout';render();
  if(T==='kaku')setTimeout(()=>{const e=document.querySelector('.kk');if(e)e.scrollIntoView();},100);
  if(T==='pick')openM(pickH());if(T==='talk')openM(talk());if(T==='taiken')openM(taiken());window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();
</script>'''
NOTE = {'scr3': 'scr3:行動のたびに「誰が行くか」を選ぶ(細かく采配)',
        'scr4': 'scr4:子ごとに「担当」を決めて任せる(親方は大事な場面だけ)'}
for k, n in NOTE.items():
    s = base.replace('</body>', CSS + JS.replace('__V__', k) + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v365</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
