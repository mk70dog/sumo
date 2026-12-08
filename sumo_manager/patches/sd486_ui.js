/* v483 新弟子タブ「今週の親方の予定」に部屋付き親方も出す(ダルマさん「今週の親方の予定に部屋付き親方も表示する」→ 見本 sd3 →「実施」)。
 1 人 1 行:6 つのます目(外=出かけた日・海=海外・稽=部屋にいる)、外に出られるのはあと何日、出かけた先。いちばん下に稽古への響き(人ごと)。
 部屋付き親方がいなければ親方の 1 行だけ。v473 の sdBand を置きかえる(中は span だけ。v477 の帯の差し込み位置=最後の <span class="s"> のあとの </div> を保つ)。 */
(function(){
 const dots=(L,d,all)=>{let h='',k=0;const seq=[];L.forEach(x=>{for(let i=0;i<x[1];i++)seq.push(/海外/.test(x[0])?'f':'o');});
  for(let i=0;i<6;i++){const c=all?'o':(i<Math.min(6,Math.ceil(d))?(seq[i]||'o'):'');h+='<i class="'+c+'">'+(c==='f'?'海':c==='o'?'外':'稽')+'</i>';}return h;};
 const row=(cls,who,sub,dh,left,why)=>'<span class="pr '+cls+'"><span class="who">'+who+'<small>'+sub+'</small></span><span class="d">'+dh+'</span><span class="l">'+left+'<small>'+why+'</small></span></span>';
 window.sdBand=function(){if(!G||G.phase!=='train')return '';
  const aw=G.tmp&&G.tmp.away||0,od=oyD(),oL=(G.tmp&&G.tmp.oyL)||[];
  const onm=((me().o||'親方').replace(/[((].*$/,''));
  let h=row('oy','親方 '+esc(onm),'目利き '+(me().oy.meki||10),dots(oL,od,aw>0),aw>0?'今週は部屋を空けています':'外に出られるのは <b>あと '+oyLeft()+' 日</b>',oL.length?oL.map(x=>esc(x[0])+' '+x[1]+' 日').join('・'):(aw>0?'外出':'まだ出かけていません'));
  const cos=(G.staff||[]).filter(s=>s.role==='co');const n=Math.max(1,cos.length);const loss=['親方 −'+(Math.round(4*Math.min(3,oyAw())*10)/10)+'%'];
  cos.forEach(s=>{const cL=((G.tmp&&G.tmp.coL)||[]).filter(x=>String(x[0])===String(s.sid)).map(x=>[x[1],x[2]]);const d=coD(s.sid);
   h+=row('co','部屋付き親方 '+esc(s.n),'目利き '+(s.sk.meki||8),dots(cL,d,false),'外に出られるのは <b>あと '+coLeft(s.sid)+' 日</b>',cL.length?cL.map(x=>esc(x[0])+' '+x[1]+' 日').join('・'):'まだ出かけていません');
   if(d>0)loss.push(esc(s.n)+' −'+(Math.round(2*Math.min(3,d/6/n)*10)/10)+'%');});
  return '<div class="pn sdb"><b class="t">今週の親方の予定</b>'+h+'<span class="s">稽古の伸び '+loss.join('・')+'。外に出られるのは 1 人週 4 日まで(海外スカウトは 5 日)。会いに行く日数:近場(関東)1 日・ほかの国内 2 日・遠方(北海道・沖縄・海外)3 日</span></div>';};
 document.head.insertAdjacentHTML('beforeend','<style>.sdb{display:block!important}.sdb .t{display:block;margin-bottom:4px}.sdb .pr{display:grid;grid-template-columns:minmax(120px,170px) auto 1fr;gap:6px 12px;align-items:center;padding:6px 0;border-top:1px solid rgba(255,255,255,.06)}.sdb .pr.oy{border-top:0}.sdb .who{font-size:14px}.sdb .who small,.sdb .l small{display:block;font-size:11px;opacity:.65}.sdb .l{font-size:13px}.sdb .l b{font-size:16px;color:#f2d27a}.sdb .d i.f{background:#7a5ac9;color:#fff}.sdb .s{display:block;font-size:12px;opacity:.7;margin-top:4px}@media(max-width:560px){.sdb .pr{grid-template-columns:1fr}.sdb .d i{width:26px}}</style>');
})();
