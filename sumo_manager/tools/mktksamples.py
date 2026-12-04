# 見本 tk1・tk2:親方の徳と弟子の心(ダルマさん「適当にあしらうと後でひどい目に」「親方の徳か弟子第一か」「不満がちらほら」)。
# v363 に見本用の表示だけを足す(中身の計算はまだない。数字は見本用の仮の値)。
# 使い方: python3 tools/mktksamples.py → samples/tk1.html・tk2.html と samples/img/tk*_*.png
import os, subprocess
base = open('sumo_manager_v363.html', encoding='utf-8').read()
CSS = r'''<style>
.tkm{display:inline-flex;align-items:center;gap:4px;margin:0 4px;font-size:12px;vertical-align:middle;white-space:nowrap}
.tkm b{font-weight:600}.tkm .g{display:inline-block;width:34px;height:8px;border-radius:4px;background:#ffffff22;overflow:hidden}
.tkm .g i{display:block;height:100%;background:#d8b35a}.tkm .g.h i{background:#7fb0d8}
.evh{display:block;font-size:11px;opacity:.75;margin-top:3px;font-weight:400;letter-spacing:0}
.btn.sm.tkc{display:inline-flex;flex-direction:column;align-items:flex-start;text-align:left}
.tkar{font-size:11px;margin-left:6px;white-space:nowrap}.tkar .u{color:#e0a94a}.tkar .d{color:#7fb0d8}
.fu{display:inline-block;font-size:11px;padding:0 5px;border-radius:3px;border:1px solid #c0503c;color:#e07a62;margin-left:6px}
.fu.m{border-color:#a8873e;color:#d8b35a}
.tkp{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:center}
.tkp .sc{display:flex;flex-direction:column;align-items:center}
.tkl{margin:6px 0 0;padding:0;list-style:none;font-size:13px}.tkl li{padding:5px 0;border-bottom:1px dashed #ffffff22}
.tkl small{opacity:.7}
.ayu{list-style:none;margin:0;padding:0;font-size:13px}.ayu li{padding:6px 0;border-bottom:1px solid #ffffff18}
.ayu .r{display:block;margin-top:2px;font-size:12px}.ayu .r.bad{color:#e07a62}.ayu .r.good{color:#8fc98f}.ayu .r.wait{opacity:.7}
</style>'''
JS = r'''<script>
(function(){const V='__V__';
 const TOKU=62,KOKORO=44;
 EVT.smp={t:'後援会長からの頼み',d:()=>'後援会長の大塚さんから「秋の祝賀会と年末の会、それに取引先の宴席にも、関取はみんな毎回出てほしい。そのぶん後援は厚くする」と言われました。関取たちは稽古で疲れがたまっています。',
  c:()=>['引き受ける(関取は毎回出す)','月に一度だけ出す、とお願いする','関取は稽古が大事と、きっぱり断る']};
 const H1=['後援会は喜ぶ。関取は疲れ、不満がたまりそう','どちらにも少しずつ。あとで何か言われるかも','関取は喜ぶ。後援会長の顔をつぶすことに'];
 const H2=[['徳','u'],['心','d']];
 const A2=[[['徳','u'],['心','d'],['心','d']],[['どっちつかず','m']],[['心','u'],['徳','d'],['徳','d']]];
 const RH=homeHTML;
 homeHTML=function(){let h=RH();
  h=h.replace(/onclick="doEv\('(\w+)',(\d)\)">([^<]*)<\/button>/g,(m,id,i,t)=>{const e=G.ev.find(x=>x.id===id);if(!e||e.k!=='smp')return m;
   if(V==='tk1')return 'onclick="0">'+t+'<span class="evh">'+H1[+i]+'</span></button>';
   const a=A2[+i].map(x=>x[1]==='m'?'<span class="d">どっちつかず</span>':x[0]+'<span class="'+x[1]+'">'+(x[1]==='u'?'↑':'↓')+'</span>').join(' ');return 'onclick="0">'+t+'<span class="tkar">'+a+'</span></button>';});
  h=h.replace(/class="btn sm( ai)?" onclick="0"/g,'class="btn sm$1 tkc" onclick="0"');
  if(V==='tk2'){const p='<div class="pn"><h2>親方の天秤<span class="sub">外の信用と、部屋の中の心</span></h2><div class="tkp"><div class="sc">'+scale()+'</div><div><div style="font-size:13px">徳(角界・後援者からの信用) <b>'+TOKU+'</b></div><div style="font-size:13px">弟子の心(部屋の中で慕われている) <b>'+KOKORO+'</b></div><div class="mute" style="font-size:12px;margin-top:4px">外の顔を立てすぎています。若い衆に不満が出始めています。</div></div></div>'+
   '<h3 style="margin-top:10px">あとで返ってくるかもしれないこと</h3><ul class="tkl"><li>タニマチの佐伯さんの頼みを、若い衆で済ませた<small>(2 場所前)</small></li><li>一意の「帰省したい」を、場所が終わるまで待たせた<small>(1 場所前)</small></li><li>一門の親方に、稽古相手を 2 週間貸した<small>(今場所)</small></li></ul></div>';
   h=h.replace(/<div class="pn( todo)?"><h2>親方の悩みごと/,m=>p+m);}
  return h;};
 function scale(){const t=(TOKU-KOKORO)/100*24;return '<svg viewBox="0 0 200 110" width="180"><g stroke="#d8b35a" stroke-width="2" fill="none"><line x1="100" y1="20" x2="100" y2="98"/><line x1="70" y1="100" x2="130" y2="100"/><g transform="rotate('+(-t)+' 100 22)"><line x1="30" y1="22" x2="170" y2="22"/><line x1="30" y1="22" x2="18" y2="58"/><line x1="30" y1="22" x2="42" y2="58"/><path d="M14 58 h32 a16 8 0 0 1 -32 0z" fill="#d8b35a33"/><line x1="170" y1="22" x2="158" y2="58"/><line x1="170" y1="22" x2="182" y2="58"/><path d="M154 58 h32 a16 8 0 0 1 -32 0z" fill="#7fb0d833" stroke="#7fb0d8"/><text x="30" y="88" fill="#d8b35a" stroke="none" font-size="13" text-anchor="middle">徳</text><text x="170" y="88" fill="#7fb0d8" stroke="none" font-size="13" text-anchor="middle">弟子の心</text></g></g></svg>';}
 const RC=cardHTML;
 cardHTML=function(r,p){let h=RC(r,p);const f=r.__fu;if(!f)return h;
  const tag=V==='tk1'?'<span class="fu'+(f<2?' m':'')+'">'+(f<2?'少し不満':'不満')+'</span>':'<span class="fu'+(f<2?' m':'')+'">不満 '+'●'.repeat(f)+'○'.repeat(3-f)+'</span>';
  return h.replace(/(<div class="rk">[^<]*)<\/div>/,'$1'+tag+'</div>');};
 const RK=kirokuHTML;
 kirokuHTML=function(){const a='<div class="pn"><h2>親方の歩み<span class="sub">大きな決断と、そのあと返ってきたこと</span></h2><ul class="ayu">'+
  '<li>2026年 九州場所後:後援会長の頼みを引き受け、関取を毎回宴席に出す<span class="r bad">→ 2027年 春場所:美ノ海「宴席続きで体が重い」。不満がたまり、稽古を休みがちに</span></li>'+
  '<li>2026年 九州場所後:引退を考えた宇良に「もう一場所」と約束させる<span class="r good">→ 2027年 初場所:勝ち越して現役続行。「親方に救われた」と信頼が上がる</span></li>'+
  '<li>2027年 初場所後:タニマチの佐伯さんの頼みを若い衆で済ませる<span class="r wait">→ まだ何も起きていない</span></li>'+
  '<li>2027年 春場所後:一門の親方からの理事選のお願いを断る<span class="r bad">→ 2027年 夏場所:一門の合同稽古に呼ばれなくなる</span></li></ul></div>';
  return a+RK();};
 const RR=render;
 render=function(){RR.apply(this,arguments);if(V!=='tk1')return;const st=document.querySelector('.stat');if(!st||st.querySelector('.tkm'))return;
  const el=[...st.children].find(x=>/評判/.test(x.textContent));const s=document.createElement('span');s.className='tkm';s.innerHTML='<b>徳</b><span class="g"><i style="width:'+TOKU+'%"></i></span><b>心</b><span class="g h"><i style="width:'+KOKORO+'%"></i></span>';st.insertBefore(s,el?el.nextSibling:null);};
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;
  G.ev=[{k:'smp',id:'smp1'}];const o=own();o.forEach((r,i)=>{if(i===0)r.__fu=3;else if(i===3)r.__fu=1;else if(i===6)r.__fu=2;});
  UI.view=location.hash.slice(1)||'home';render();}catch(e){console.error(e)}},300));})();
</script>'''
NOTE = {'tk1': 'tk1:上の帯に「徳」と「弟子の心」の 2 本の目盛り。選択肢の下に、ことばでの見通し',
        'tk2': 'tk2:部屋の画面に「親方の天秤」と「あとで返ってくるかもしれないこと」。選択肢の横に 徳↑ 心↓'}
for k, n in NOTE.items():
    s = base.replace('</body>', CSS + JS.replace('__V__', k) + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v363</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
