/* v514 おまかせ二人相撲:親方は「独立する親方を選ぶ」と同じ画面(札・一門で絞る・詳細)で選ぶ。札を押すと連れて行く弟子と目標の窓(ダルマさん 12-18「おまかせ2人もこの画面で部屋を選択させる」) */
function omkO(who){return who==='g'?(UI.omkG=UI.omkG||{}):(UI.omk=UI.omk||{});}
function omkCands(who){const ex=who==='g'?[(G.dok||{}).from].concat(G.heya.filter((h,i)=>isPH(i)).map(h=>h.n)):[];
 const used=who==='g'?(G.toshi||[]).filter(t=>t.shi).map(t=>t.n).concat(G.heya.map(h=>h.n)):[];
 const ok=who==='g'?(n=>{const tt=G.toshi&&G.toshi.find(t=>t.n===n);return !!(tt&&!tt.shi&&!tt.left);}):null;
 const L=[];REALH.forEach(h=>{if(ex.includes(h[0]))return;TOSHI.filter(t=>t[2]===h[0]&&t[3]!==1&&realAge(t[6])<64&&!REALH.some(x=>x[0]===t[0])&&!used.includes(t[0])&&(!ok||ok(t[0])))
  .forEach(t=>L.push({en:t[0],sh:t[4],top:t[5],age:Math.floor(realAge(t[6])),post:t[1],since:t[7],syn:null,P:h[0],ic:h[1]}));});
 const none=REALH.filter(h=>!ex.includes(h[0])&&!L.some(c=>c.P===h[0])).map(h=>h[0]);return {L:L,none:none};}
function omkListHTML(who){const o=omkO(who);const fi=o.fi==null?-1:o.fi;const C=omkCands(who);const L=C.L.filter(c=>fi<0||c.ic===fi);
 const back=who==='g'?'':'<button class="bk" onclick="goStart(null)">← もどる</button>';
 return '<div class="hsbar">'+back+'<h2>独立する親方を選ぶ</h2><span class="sl"><select aria-label="一門" onchange="omkF(\''+who+'\',+this.value)"><option value="-1">一門:すべて</option>'+ICR.map((n,i)=>'<option value="'+i+'"'+(fi===i?' selected':'')+'>'+n+'一門</option>').join('')+'</select></span></div>'+
 (who==='h'&&G?'<div class="hswarn">いまの保存データ('+E(me().n)+'部屋)は消えて、新しく始まります。</div>':'')+
 '<div class="hsnote"><b>おまかせ二人相撲</b>:2026 年九州場所の部屋付き親方(65 歳の定年前・部屋を持っていない人)'+C.L.length+' 人から、独立する親方を選びます。親方のいる部屋から独立し、幕下以下の弟子 3 人を連れて行きます。札を押すと連れて行く弟子と最初の目標の窓が、「詳細」を押すと親方の能力が出ます。'+(who==='g'?'親が選んだ部屋('+E((G.dok||{}).from||'')+')の親方は選べません。':'ふたりとも別々の部屋から独立します。')+'</div>'+
 '<div class="hgrid">'+L.map(c=>'<div class="hcard dd" role="button" onclick="omkPick(\''+who+'\',\''+E(c.en)+'\')"><div class="t"><b>'+E(c.en)+'</b>'+hIc(c)+'</div><div class="s">元'+E(c.sh)+'('+E(c.top)+')・'+c.age+' 歳</div><div class="s">いま '+E(c.P)+'部屋の部屋付き親方'+(window.OYTORI&&OYTORI[c.sh]?'・現役は'+OYTRN[OYTORI[c.sh]]:'')+'</div><button class="ddb" onclick="event.stopPropagation();omkOyaDet(\''+who+'\',\''+E(c.en)+'\')">詳細</button></div>').join('')+'</div>'+
 (C.none.length?'<div class="hsnote" style="margin-top:14px">部屋付き親方がいない部屋から独立する(空いている名跡の架空の親方):<select onchange="this.value&&omkPickSyn(\''+who+'\',this.value)"><option value="">部屋を選ぶ</option>'+C.none.map(n=>'<option value="'+E(n)+'">'+E(n)+'部屋</option>').join('')+'</select></div>':'');}
window.omkF=function(who,v){omkO(who).fi=v;const y=window.scrollY;render();window.scrollTo(0,y);};
function omkConf(who){const o=omkO(who);const x=withOya(o.plan,o.Y);
 if(!x){openM('<div class="omk"><h2>この部屋からは独立できません</h2><div class="mute">連れて行ける幕下以下の力士がいない など。ほかの親方を選んでください。</div><div class="btns" style="margin-top:12px"><button class="btn" onclick="closeM()">もどる</button></div></div>');return;}
 openM('<div class="omk"><h2>'+E(x.en)+'親方で独立する</h2>'+(planHTML(x)+GOAL1+AUTO).replace('<span class="no">3</span>','<span class="no">1</span>').replace('<span class="no">4</span>','<span class="no">2</span>').replace('<span class="no">5</span>','<span class="no">3</span>')+
  '<div class="btns" style="margin-top:12px"><button class="btn main" onclick="'+(who==='g'?'closeM();omkGGo()':'omkGo()')+'">'+(who==='g'?'この形で独立して参加する':'この形で始める')+'</button><button class="btn" onclick="closeM()">ほかの親方を選ぶ</button></div></div>');}
window.omkPick=function(who,en){const c=omkCands(who).L.find(c=>c.en===en);if(!c)return;const o=omkO(who);
 if(o.P!==c.P||!o.plan){o.P=c.P;o.plan=who==='g'?planGuest(c.P):planHost(c.P);}o.Y=en;omkConf(who);};
window.omkPickSyn=function(who,P){const o=omkO(who);o.P=P;o.plan=who==='g'?planGuest(P):planHost(P);o.Y=o.plan&&o.plan.oyas&&o.plan.oyas[0]?o.plan.oyas[0].en:'';omkConf(who);};
window.omkOya=function(who,n){omkPick(who,n);};
window.omkOyaDet=function(who,n){if(!n){closeM();return;}const c=omkCands(who).L.find(c=>c.en===n);if(!c)return;openM(oyaDetHTML({P:c.P,oyas:[c]},n,who));};
