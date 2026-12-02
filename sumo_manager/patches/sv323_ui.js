<script>/* v320 保存データをファイルで書き出す・読み込む(見本 sv1・svc・svt。ダルマさん「1」)
 ・書き出し svExport:GrandSumo_部屋名_場所_v版.json。中身は今の保存データ(saveStr)の頭に svMeta{v:版,t:書き出した日時,h:部屋,b:場所}を足したもの。
   iPad などで共有の画面が使えるときは共有(「ファイルに保存」・AirDrop・メール)、使えないときはダウンロード。
 ・読み込み svPick:ファイルを選ぶ → 確認の窓(読み込むファイルといまのデータを並べる)→「いまのデータを書き出してから読み込む」「そのまま読み込む」「やめる」。
   前の版のファイル・今までの「ファイルで保存」(.txt)・文字の書き出しも読める(migrate で今の版に合わせる)。
 ・スタート画面の設定(ゲームを始める前)にも「ファイルから読み込む」「貼り付けて読み込む」。 */
(function(){
const fnOf=()=>'GrandSumo_'+me().n+'部屋_'+bname(G.bnum).replace(/\s/g,'')+'_v'+APPV+'.json';
const pad=n=>String(n).padStart(2,'0');
const nowS=()=>{const d=new Date();return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+' '+pad(d.getHours())+':'+pad(d.getMinutes());};
const bnOf=g=>{const n=g.bnum||1;const y=Math.floor((n-1)/6)+1,b=(n-1)%6;return (g.y0?(g.y0+y-1)+'年 ':y+'年目 ')+BASHO[b]+'場所';};
const sumOf=g=>{const L=Object.values(g.R||{}).filter(r=>r&&r.h===0&&!r.ret);return {h:(g.heya&&g.heya[0]?g.heya[0].n+'部屋':'—'),b:bnOf(g),n:L.length,s:L.filter(r=>r.d<=1).length,m:g.money};};
window.svStr=function(){const s=saveStr();const meta={v:APPV,t:nowS(),h:me().n+'部屋',b:bname(G.bnum)};return '{"svMeta":'+JSON.stringify(meta)+','+s.slice(1);};
window.svExport=async function(){if(!G)return;try{save();}catch(e){}const name=fnOf(),text=svStr();
 try{const file=new File([text],name,{type:'application/json'});
  if(navigator.canShare&&navigator.share&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:name});toast('書き出しました');return true;}catch(e){if(e&&e.name==='AbortError')return false;}}}catch(e){}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},1500);toast('書き出しました('+name+')');return true;};
const inp='<input type="file" accept=".json,.txt,application/json,text/plain" style="display:none" onchange="svPick(this)">';
window.svPick=function(el){const f=el.files&&el.files[0];el.value='';if(!f)return;const rd=new FileReader();
 rd.onload=()=>{let g=null;const t=String(rd.result||'');try{g=JSON.parse(t.replace(/^﻿/,'').trim());}catch(e){}
  if(!g||typeof g!=='object'){alertM('読み込めませんでした','このファイルは保存データではないか、こわれています(「'+esc(f.name)+'」)。');return;}
  if(!g.order||!g.R){alertM('読み込めませんでした','このファイルは Grand Sumo Manager の保存データではないようです(「'+esc(f.name)+'」)。');return;}
  window._svT=t;window._svN=f.name;svConfirm(g);};
 rd.onerror=()=>alertM('読み込めませんでした','ファイルを開けませんでした。');rd.readAsText(f);};
window.svConfirm=function(g){const a=sumOf(g),M=g.svMeta||{};const c=G?sumOf(JSON.parse(saveStr())):null;
 const row=(k,x,y)=>'<tr><td>'+k+'</td><td>'+x+'</td>'+(c?'<td>'+y+'</td>':'')+'</tr>';
 openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>このファイルを読み込みますか?</h2><p class="kaku svsm" style="margin:0 0 6px">'+esc(window._svN||'')+'</p>'+
  '<table class="svt"><tr><th></th><th>読み込むファイル</th>'+(c?'<th>いまのデータ</th>':'')+'</tr>'+
  row('部屋','<b>'+esc(a.h)+'</b>',c?esc(c.h):'')+row('場所',esc(a.b),c?esc(c.b):'')+row('力士',a.n+' 人(関取 '+a.s+' 人)',c?c.n+' 人(関取 '+c.s+' 人)':'')+row('資金',a.m!=null?man(a.m):'—',c?man(c.m):'')+
  row('書き出した日',esc(M.t||'分かりません'),c?'—':'')+row('版',M.v?('v'+M.v+(M.v!==APPV?'(v'+APPV+' に合わせて直します)':'')):'分かりません(今の版に合わせて直します)',c?'v'+APPV:'')+'</table>'+
  (c?'<p class="kaku svwarn">いまのデータは上書きされて消えます。</p><div class="btns"><button class="btn main" onclick="svDo(1)">いまのデータを書き出してから読み込む</button><button class="btn" onclick="svDo(0)">そのまま読み込む</button><button class="btn" onclick="closeM()">やめる</button></div>'
     :'<div class="btns" style="margin-top:10px"><button class="btn main" onclick="svDo(0)">読み込んで続きから遊ぶ</button><button class="btn" onclick="closeM()">やめる</button></div>'));};
window.svDo=async function(first){if(first&&G){const ok=await svExport();if(ok===false){toast('書き出しをやめたので、読み込みもやめました');return;}}
 let g=null;try{g=JSON.parse(String(window._svT||'').replace(/^﻿/,'').trim());if(g)delete g.svMeta;g=migrate(g);}catch(e){g=null;}
 if(!g){alertM('読み込めませんでした','この保存データは今の版に合わせられませんでした(v1 の記録は読み込めません)。');return;}
 G=g;applyMode(!!G.real);if(!G.ama)amaInit();UI.title=false;UI.start=null;save();window._svT=null;closeM();UI.view='home';render();toast('読み込みました('+(G.heya[0].n)+'部屋・'+bname(G.bnum)+')');};
/* 文字の読み込みも、ゲームを始める前から使えるように */
const di0=doImport;doImport=function(){const t=($('#imp')||{}).value||'';try{const g=JSON.parse(t);if(g&&g.svMeta)delete g.svMeta;$('#imp').value=JSON.stringify(g);}catch(e){}di0();if(G){UI.title=false;UI.start=null;render();}};
/* 設定の「保存データ」の欄(見本 sv1) */
sysSaveHTML=function(){const sv=(()=>{try{return (localStorage.getItem(SAVE)||'').length;}catch(e){return 0;}})();
 return '<div class="pn"><h2>保存データ</h2><p class="kaku mute" style="font-size:13px">進み具合はこの端末に自動で保存されます(いまの大きさ '+(sv/1024).toFixed(0)+' KB)。別の端末へ移すときや、念のために取っておくときは、ファイルに書き出してください。</p>'+
  '<div class="svi"><b>'+esc(me().n)+'部屋</b>・'+bname(G.bnum)+'・力士 '+own().length+' 人・資金 '+man(G.money)+'</div>'+
  '<div class="btns"><button class="btn" onclick="saveNow()">いま保存</button><button class="btn main" onclick="svExport()">ファイルに書き出す</button><label class="btn main">ファイルから読み込む'+inp+'</label><button class="btn" onclick="confirmReset()">はじめからやり直す</button></div>'+
  '<p class="kaku svsm" style="margin:6px 0 0">ファイル名の例:<span class="svfn">'+esc(fnOf())+'</span>。iPad では「ファイル」アプリ・AirDrop・メールなどに送れます。</p>'+
  '<details style="margin-top:6px"><summary class="kaku svsm" style="cursor:pointer">文字で書き出す・貼り付けて読み込む(今までのやり方)</summary><div class="btns"><button class="btn sm" onclick="exportG()">文字で書き出す</button><button class="btn sm" onclick="importG()">貼り付けて読み込む</button></div></details></div>';};
window.svStartHTML=function(){const has=(()=>{try{return !!localStorage.getItem(SAVE);}catch(e){return false;}})();
 return '<div class="pn"><h2>保存データ</h2><p class="kaku mute" style="font-size:13px">'+(has?'この端末の保存データは「続きから」で遊べます。ほかの端末で書き出したファイルを読み込むこともできます(この端末の保存データは上書きされます)。':'この端末にはまだ保存データがありません。ほかの端末で書き出したファイルがあれば、ここから読み込んで続きから遊べます。')+'</p>'+
  '<div class="btns"><label class="btn main">ファイルから読み込む'+inp+'</label><button class="btn" onclick="importG()">貼り付けて読み込む</button></div></div>';};
const sb0=setBody;setBody=function(){const h=sb0();if(G)return h;const i=h.indexOf('<div class="pn"',h.indexOf('<div class="pn"')+1);const j=h.indexOf('<div class="pn"',i+1);
 /* 画面の色・文字の形のあと(GitHub の鍵の前)に入れる */const k=h.search(/<div class="pn"[^>]*><h2>GitHub/);return k>=0?h.slice(0,k)+svStartHTML()+h.slice(k):h+svStartHTML();};
})();
</script><style>.svi{font:14px/1.6 var(--kaku);margin:4px 0}.svfn{font:12px monospace;opacity:.8;word-break:break-all}.svsm{font-size:12px;opacity:.75}
.svt{width:100%;border-collapse:collapse}.svt td{padding:4px 8px;border-bottom:1px solid #4a3f2c;font:14px var(--kaku)}.svt th{padding:4px 8px;text-align:left;color:#e0b44a;font:13px var(--kaku);border-bottom:1px solid #c9a24a}
.svwarn{font-size:14px;color:#e8a080;margin:8px 0 4px}label.btn{cursor:pointer}</style>
