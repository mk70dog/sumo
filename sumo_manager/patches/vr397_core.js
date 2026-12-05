/* v394 会いに行った知らせ(見本 vr397):見立ての等級・見た人の口ぶり・何通りもの文 */
function vrSay(p,V,cur,prev,first,d){
 const r=p.r,A=r.a||{};const L=AT.filter(a=>a[2]!=='心'&&a[2]!=='隠'&&A[a[0]]!=null).sort((x,y)=>A[y[0]]-A[x[0]]);
 const best=L.length?L[Math.floor(Math.random()*Math.min(3,L.length))][1]:'体',weak=L.length?L[L.length-1-Math.floor(Math.random()*Math.min(3,L.length))][1]:'技';
 const big=r.ht>=185||r.w>=130,small=r.w<95,fr=!!r.fr,room=(p.ep||0)-(p.eo||0),hiG=/^[SA]/.test(cur.g),loG=/^D/.test(cur.g),hot=(p.int||0)>=40;
 const narrow=!first&&(cur.phi-cur.plo)<(prev.phi-prev.plo)-.3;
 p.vSaid=p.vSaid||[];const used=new Set(p.vSaid);
 const one=(arr)=>{const c=arr.filter(t=>!used.has(t));const t=(c.length?c:arr)[Math.floor(Math.random()*(c.length?c:arr).length)];used.add(t);p.vSaid.push(t);if(p.vSaid.length>14)p.vSaid.shift();return t;};
 /* ① 目についたところ */
 const G1=[best+'は本物だ',best+'がいい。思っていたより使える',best+'が目についた。そこは教えてできるものではない',...(/^(中学|高校|大学)$/.test(p.kind||'')?[best+'は、もう'+p.kind+'生の域を超えている']:[]),best+'に光るものがある',best+'だけなら、今すぐ稽古場に入れても負けん',
  '立ち合いの踏み込みに迷いがない','組んだときの腰の落とし方がいい','負けても顔を上げて戻ってくる。気持ちが強い','稽古を見ていて、目が離せなかった','相手をよく見て取っている。頭がいい','足の運びがやわらかい'];
 const GB=['あの体はそれだけで武器だ','あれだけ大きいのに、動きが重くない','胸を合わせたら、まず動かんだろう','体の厚みが違う。相撲取りの体だ'];
 const GS=['体は小さいが、よく動く','小さい分、懐に入るのがうまい','軽いが、足腰はしっかりしている'];
 const GF=['言葉はまだ片言だが、相撲への気持ちはまっすぐだ','向こうの格闘技で鍛えた体幹がある','家族の期待を背負って来ている。目が違う'];
 /* ② 気になるところ */
 const W1=['ただ、'+weak+'はまだ弱い','ただ、'+weak+'が甘い。そこは稽古次第だ','まだ押されると下がる癖がある','息が上がるのが早い',''+weak+'は鍛えないと上では苦しい','まだ体が細い。食べさせないといかん','稽古の量はまだ全然足りていないようだ','気が優しすぎるところがある'];
 /* ③ 先の見通し */
 const OF=['もう一度見てみたい','一度見ただけでは、まだ何とも言えん','次は稽古の様子をじっくり見たい','面白い子だ。もう少し見させてもらいたい'];
 const OU=['うちで鍛えれば、化けるかもしれん','前に見たときとは別人だ。伸び盛りなんだろう','この調子なら、関取も夢ではない','見るたびに良くなっている'];
 const OD=['前に聞いた話ほどではなかった','この前は調子が良かったのかもしれん','上ではちょっと苦しいかもしれん','急いで決める子ではないな'];
 const ON=['見立てどおりだ','前に見たときと印象は変わらん。確かな子だ','だいぶ見えてきた'];
 const OR=['のびしろは底が見えん','まだ相撲は粗いが、伸びる余地が大きい','育て方によっては、大きく化ける'];
 const OH=['ほかの部屋に取られる前に、決めたほうがいいかもしれん','ほかの部屋もかなり熱心に通っているらしい','早めに話をまとめたい'];
 const OL=['相撲を続けるなら、時間がかかるだろう','本人がやる気なら、預かってもいいが'];
 const S=[];
 S.push(one(big&&Math.random()<.6?GB:small&&Math.random()<.5?GS:fr&&Math.random()<.5?GF:G1));
 if(d<0||loG||Math.random()<.55)S.push(one(big?W1.filter(t=>!/細い/.test(t)):W1));
 let o;if(first)o=room>5&&Math.random()<.5?OR:OF;else if(d>0)o=room>4&&Math.random()<.4?OR:OU;else if(d<0)o=OD;else if(narrow)o=ON;else o=room>5?OR:ON;
 S.push(one(o));if(hiG&&hot&&!first&&d>=0&&Math.random()<.7)S.push(one(OH));else if(loG&&!first&&Math.random()<.4)S.push(one(OL));
 /* 口ぶり:親方=言い切る/部屋付き親方=親方に話す/マネージャー=ていねい(目利きが低いと自信なさげ) */
 const role=V.k==='oy'?'oy':((G.staff||[]).find(s=>String(s.sid)===String(V.k))||{}).role||'sc';
 const pol=t=>t.replace(/動かんだろう$/,'動かないでしょう').replace(/だろう$/,'でしょう').replace(/なかった$/,'なかったです').replace(/てきた$/,'てきました').replace(/うまい$/,'うまいです').replace(/らしい$/,'らしいです').replace(/[良多]い$/,m=>m+'です').replace(/かもしれん$/,'かもしれません').replace(/いかん$/,'いけません').replace(/言えん$/,'言えません').replace(/変わらん。/,'変わりません。').replace(/見えん$/,'見えません').replace(/負けん$/,'負けません').replace(/だ$/,'です').replace(/だ。/g,'です。').replace(/いい$/,'いいです').replace(/たい$/,'たいですね').replace(/いる$/,'います').replace(/ない$/,'ないです').replace(/ある$/,'あります').replace(/な$/,'ね').replace(/([^せ])ん$/,'$1ません').replace(/([^でな])い。/g,'$1いです。').replace(/える$/,'えます').replace(/化ける$/,'化けますよ').replace(/([^いな])い$/,'$1いです');
 let out=S.map(t=>role==='oy'?t:pol(t));
 if(role==='co'&&!first&&prev.who==='親方'&&d===0&&Math.random()<.6){out=out.filter(t=>!/見立てどおり/.test(t));out.unshift('親方の見立てどおりですね');}
 if(role==='co'&&!/^親方/.test(out[0])&&Math.random()<.3)out[0]='親方、'+out[0];
 if(role==='sc'&&(V.mk||8)<10)out.push(one(['ただ、私の見立てなので……','親方に一度見ていただいたほうがいいかもしれません','私には良し悪しがまだよくわからなくて……']));
 return '「'+out.join('。')+'」';}
function vrGrade(cur,prev,first,d){const gp=gradeOf(cur.phi),gl=gradeOf(cur.plo);const rg=gp===gl?gp:gp+'〜'+gl;
 cur.rg=first?rg:cur.g;if(first)return {big:rg,t:'はじめて見た見立て'};
 const pg=gradeOf(prev.phi),pl=gradeOf(prev.plo);const prg=prev.rg||(prev.first?(pg===pl?pg:pg+'〜'+pl):prev.g);
 if(d>0)return {big:cur.g+' <span class="vrup">↑</span>',t:esc(prg)+' → <em>'+cur.g+'</em>(前より良く見えた)'};
 if(d<0)return {big:cur.g+' <span class="vrdn">↓</span>',t:esc(prg)+' → <em>'+cur.g+'</em>(前より物足りなく見えた)'};
 const nr=/〜/.test(prg)||(cur.phi-cur.plo)<(prev.phi-prev.plo)-.3;
 return {big:cur.g,t:(prg!==cur.g?esc(prg)+' → <em>'+cur.g+'</em>':'<em>'+cur.g+'</em> のまま')+(nr?'(見立てが絞れてきた)':'(印象は変わらず)')};}
function vrBar(cur,prev,first){const x=v=>Math.max(0,Math.min(100,(v-1)/19*100));let h='<div class="vrbar">';
 if(!first)h+='<u style="left:'+x(prev.plo).toFixed(0)+'%;width:'+Math.max(2,x(prev.phi)-x(prev.plo)).toFixed(0)+'%"></u>';
 return h+'<i style="left:'+x(cur.plo).toFixed(0)+'%;width:'+Math.max(2,x(cur.phi)-x(cur.plo)).toFixed(0)+'%"></i></div>';}
