<script>/* v282 部屋の画面の注目選手の札(見本 os2。ダルマさん「部屋の注目の力士パネルの表示を変更 コンディション やる気なども表示」→「2」)。
   注目選手(3 人まで)を全員並べ、顔の絵と、調子・やる気・疲れ・けがを色の札で出す(緑=よい・黄=ふつう・赤=気をつける)。
   その下に今週の稽古(本場所中は今場所の成績)と次の目標。名前を押すと力士の画面。 */
(function(){
const lv=(v,inv)=>{const x=inv?100-v:v;return x>=65?'g':x>=40?'m':'b';};
const mW=r=>r.mor>=80?'やる気満々':r.mor>=60?'やる気十分':r.mor>=40?'やる気ふつう':r.mor>=25?'元気がない':'やる気なし';
function now(r){if(G.phase==='basho'&&G.B&&G.B.rec[r.id]){const c=G.B.rec[r.id];return '今場所:'+c.w+'勝'+c.l+'敗'+(c.ab?c.ab+'休':'')+(c.ky?'(休場)':'');}
 if(G.phase==='train'){const m=(MENU[r.menu]||{}).n;return '今週:'+(m?m.replace(/\(.*$/,''):'—')+'・'+INT[r.it==null?1:r.it].n;}return '';}
hbOshi=function(){const L=oshiL();if(!L.length)return '';
 return '<div class="hbp hbo"><div class="hbk">★ 注目選手 <small>'+oshiIds().length+'/3 人</small><button class="chg" onclick="oshiPick()">選ぶ</button></div>'+L.map(r=>{const p=typeof piOfR==='function'?piOfR(r):null;
  return '<div class="osq">'+(p?'<img src="'+p+'" alt="" onclick="showR('+r.id+')">':'')+'<div class="osqb"><h3><a onclick="showR('+r.id+')">'+esc(r.n)+'</a><small>'+esc(r.rk)+'・'+Math.floor(r.age)+' 歳</small></h3>'+
   '<div class="osqd"><span class="'+lv(r.cond)+'">調子 '+condWord(r)+'</span><span class="'+lv(r.mor)+'">'+mW(r)+'</span><span class="'+lv(r.fat,1)+'">'+fatWord(r)+'</span><span class="'+(r.inj?'b':'g')+'">けが '+(r.inj?esc(r.inj.p)+'・'+SEV[r.inj.s]:'なし')+'</span></div>'+
   '<div class="osqs">'+esc(now(r))+(now(r)?'<br>':'')+oshiGoal(r)+'</div></div></div>';}).join('')+'</div>';};
document.head.insertAdjacentHTML('beforeend','<style id="os285">.osq{display:flex;gap:8px;border-top:1px solid rgba(128,128,128,.3);padding:6px 0}.osq:first-of-type{border-top:0}.osq img{width:54px;height:66px;object-fit:cover;border-radius:4px;border:1px solid #c9a24a;cursor:pointer;flex:none}.osqb{flex:1;min-width:0}.osq h3{margin:0 0 4px;font-size:16px}.osq h3 small{font-size:11px;opacity:.7;margin-left:6px;font-weight:normal}'+
 '.osqd{display:flex;flex-wrap:wrap;gap:3px}.osqd span{font-size:11px;padding:1px 6px;border-radius:8px;color:#fff;line-height:1.5}.osqd .g{background:#3f7a4b}.osqd .m{background:#8a6d25}.osqd .b{background:#9a3524}.osqs{font-size:11px;opacity:.85;margin-top:3px;line-height:1.4}</style>');
})();
</script>
