/* v372 スタッフタブ「外部との契約」(ダルマさん「外部との契約の表示場所がわかりにくい バリエーションを増やす」→ a) */
(function(){
document.head.insertAdjacentHTML('beforeend','<style id="cncss">#conpn .cng{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(330px,100%),1fr));gap:10px}'+
'#conpn .cnc{background:#16110c;border:1px solid #4a3c26;border-radius:12px;padding:10px 12px}#conpn .cnc.on{border-color:#c9a24a;box-shadow:inset 0 0 0 1px #c9a24a55}'+
'#conpn .cnh{display:flex;align-items:center;gap:10px}#conpn .cnh img{width:48px;height:60px;object-fit:cover;object-position:center top;border-radius:6px;border:1px solid #c9a24a88;flex:none}#conpn .cnh .cni{width:48px;height:60px;border-radius:6px;border:1px dashed #4a3c26;flex:none;display:flex;align-items:center;justify-content:center;font-size:22px;color:#8a7a5a}'+
'#conpn .cnh b{font-size:16px;color:#f3e7c9}#conpn .cnh .st{margin-left:auto;font-size:12px;padding:2px 8px;border-radius:9px;white-space:nowrap}#conpn .st.y{background:#c9a24a;color:#2a1c00}#conpn .st.n{border:1px solid #4a3c26;color:#8a7a5a}'+
'#conpn .cnd{font-size:12px;color:#a8987a;margin:6px 0 4px;line-height:1.6}#conpn .cnp{display:flex;flex-direction:column;gap:6px;margin-top:6px}'+
'#conpn .cnp button{display:flex;align-items:center;gap:8px;text-align:left;background:#1d1610;border:1px solid #4a3c26;border-radius:8px;padding:7px 10px;color:#e9dcc0;cursor:pointer;font-size:13px}'+
'#conpn .cnp button.on{border-color:#f3c64a;background:#2a2010}#conpn .cnp button small{display:block;color:#8a7a5a;font-size:11px;margin-top:2px}#conpn .cnp button em{margin-left:auto;font-style:normal;color:#f3c64a;white-space:nowrap;font-size:12px}'+
'#conpn .cnp button .ck{width:16px;height:16px;border-radius:50%;border:2px solid #8a7a5a;flex:none}#conpn .cnp button.on .ck{border-color:#f3c64a;background:#f3c64a}'+
'#conpn .cnt{font-size:11px;color:#c9a24a;margin-top:4px}</style>');
const D={gym:'筋トレの効果(筋肉の付き方)。体の項目を測って数字で出してもらえる',clinic:'けがの治りと疲れの抜け方',diet:'筋肉の付き方と脂肪の付きにくさ',doc:'けがを早く見つける。重いけがになりにくく、隠したけがにも気づく',mental:'関取が個人で契約。費用は本人が 1 場所 8 万円(部屋の負担なし)',bed:'弟子みんなの疲れが毎週少し抜けやすくなる',sleep:'太った力士(体格指数 45 以上)の調子の落ち込みが小さくなる',o2:'弟子みんなの疲れの回復が少し早くなる'};
const IC={bed:'🛏',sleep:'💤',o2:'🫧'};
function panel(){const c=G.con||{},n=own().length;const on=CONK.filter(k=>c[k]);
 const tot=CONK.filter(k=>c[k]&&k!=='mental').reduce((t,k)=>t+conCostK(k,n),0);
 let h='<div class="pn" id="conpn"><h2>外部との契約<span class="sub">契約中 '+on.length+' 件・部屋の負担 1 場所 '+tot+' 万円(推定)</span></h2>'+
 '<p class="kaku mute" style="font-size:13px;margin:0 0 10px">相撲部屋は、ふつう専属のトレーナーや栄養士を置きません。必要な部屋は外部と契約します。相手を押すと契約、契約中の相手をもう一度押すとやめます。費用と効き目は推定です。</p><div class="cng">';
 CONK.forEach(k=>{const L=CONP[k]||[];const cur=conPick(k);const img=(typeof TRIMG!=='undefined'&&TRIMG[k])?'<img src="'+TRIMG[k]+'" alt="">':'<span class="cni">'+(IC[k]||'・')+'</span>';
  const tk=(c[k]&&typeof trTok==='function'&&typeof TRTOK!=='undefined'&&TRTOK[k])?trTok(k):[];
  h+='<div class="cnc'+(c[k]?' on':'')+'"><div class="cnh">'+img+'<div><b>'+esc(CONN[k])+'</b></div><span class="st '+(c[k]?'y':'n')+'">'+(c[k]?'契約中':'契約なし')+'</span></div>'+
   '<div class="cnd">'+D[k]+'</div>'+(tk.length?'<div class="cnt">'+tk.map(x=>'得意 '+esc(x)).join('・')+'</div>':'')+'<div class="cnp">'+
   L.map(x=>{const sel=c[k]&&cur&&cur.k===x.k;const cost=k==='mental'?'本人 8 万円':(x.c+' 万円'+(x.pn?'+1 人 '+x.pn+' 万円':'')+(x.heavy?'+太った力士 1 人 1 万円':''));
    return '<button class="'+(sel?'on':'')+'" onclick="setCon(\''+k+'\',\''+x.k+'\')"><span class="ck"></span><span>'+esc(x.n)+'<small>'+esc(x.t)+'</small></span><em>'+cost+'</em></button>';}).join('')+'</div></div>';});
 return h+'</div></div>';}
function put(){if(!UI||UI.view!=='staff')return;const old=document.getElementById('conpn');if(old)return;
 const h2=[...document.querySelectorAll('.pn>h2')].find(e=>e.textContent.trim().startsWith('部屋のスタッフ'));let at=h2?h2.parentElement:null;if(at&&at.closest('.kacc'))at=at.closest('.kacc');
 const app=document.getElementById('app');if(!app)return;const w=document.createElement('div');w.innerHTML=panel();const el=w.firstChild;
 if(at)at.after(el);else app.appendChild(el);}
window.conPanel=panel;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{put();}catch(e){console.error(e)}return x;};
})();
