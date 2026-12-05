/* v402 画面:力士の設計の欄と稽古の画面に「おまかせの腕前」 */
(function(){
function line(r){const d=coachQ(r,true);const K={osh:'押し',yot:'四つ',waz:'技'}[d.k];return 'おまかせの腕前 <b class="'+(d.q>=.6?'kin':d.q<.3?'shu':'')+'">'+Math.round(d.q*10)+' 割</b> <span class="mute" style="font-size:11px">(師匠 '+d.op+(d.co?'・担当 '+esc(d.co.n)+' '+d.co.v:'・部屋付き親方なし')+'。'+K+'の子)</span>';}
function fix(){document.querySelectorAll('.dsp .dsf').forEach(e=>{if(e.dataset.om)return;const sl=e.closest('.dsp').querySelector('select');const m=sl&&(sl.getAttribute('onchange')||'').match(/(\d+)/);const r=m?G.R[+m[1]]:null;if(!r)return;e.dataset.om=1;e.insertAdjacentHTML('afterend','<div class="omk">'+line(r)+'</div>');});}
document.head.insertAdjacentHTML('beforeend','<style id="omkcss">.omk{font-size:12px;margin:2px 0 6px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{fix();}catch(e){console.error(e)}return x;};
document.addEventListener('click',()=>setTimeout(()=>{try{fix();}catch(e){}},40),true);
})();
