<script>/* v512 師匠の取り口(親方の得意)を選ぶ欄を出さない(ダルマさん 12-18「親方の得意は実際に得意にするので非表示 既存の2人相撲でも非表示」)
 ・実在の部屋で始める:今の師匠の現役時代の取り口(前からの「現役時代に合わせる」)。
 ・独立する(一人相撲・二人相撲の親と子):その親方の能力でいちばん高い指導(v319 から最初に選ばれていたもの)。
 ・作った部屋で始める(架空の親方)は今まで通り選ぶ。 */
(function(){
 function hide(v){const sh=document.getElementById('hsheet');const sel=sh&&sh.querySelector('select#r_t');if(!sel)return;
  const lb=sel.previousElementSibling;if(lb&&lb.tagName==='LABEL'&&/取り口/.test(lb.textContent))lb.remove();
  const i=document.createElement('input');i.type='hidden';i.id='r_t';i.value=v;sel.replaceWith(i);}
 const hs=heyaSheet;heyaSheet=function(n){const r=hs.apply(this,arguments);try{hide('');}catch(e){}return r;};window.heyaSheet=heyaSheet;
 const ds=dokSheet;dokSheet=function(n){const r=ds.apply(this,arguments);try{const sk=dokSk(n)||{};hide([['押',sk.osh||0],['四',sk.yot||0],['技',sk.waz||0]].sort((a,b)=>b[1]-a[1])[0][0]);}catch(e){}return r;};window.dokSheet=dokSheet;
 document.head.insertAdjacentHTML('beforeend','<style id="oy515">.omk .oyc{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:6px 0 4px}'+
  '.omk .oy{position:relative;border:1px solid #6b5a33;border-radius:6px;padding:8px 10px 40px;background:#1d1a16;cursor:pointer}.omk .oy.on{border-color:#e0b44a;background:#2b2416;box-shadow:0 0 0 1px #e0b44a inset}'+
  '.omk .oy .t{display:flex;align-items:center;gap:8px}.omk .oy .t b{font:bold 18px var(--min);color:#f2e6c8}.omk .oy .ck{margin-left:auto;font-size:12px;color:#e0b44a}.omk .oy .s{font-size:13px;opacity:.85;margin-top:2px}'+
  '.omk .oy .ddb{position:absolute;right:10px;bottom:8px;background:transparent;border:1px solid #c9a24a;color:#e0b44a;border-radius:4px;padding:3px 14px;font:14px var(--kaku);cursor:pointer}'+
  '.omk h3 small{font-weight:normal;font-size:12px;margin-left:6px}.oyd .ddo{display:flex;gap:14px;align-items:flex-start}.oyd .ddo>img,.oyd .ddo>.ph{width:110px;height:156px;object-fit:cover;object-position:top;border:1px solid #c9a24a;border-radius:4px;flex:none;background:#3a332a}.oyd dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:3px 12px;font-size:14px}.oyd dt{opacity:.7}.oyd dd{margin:0}.oyd h2 .sub{margin-left:10px;font-size:13px;font-weight:normal;opacity:.7}'+
  '@media (max-width:600px){.oyd .ddo{flex-direction:column}}</style>');
})();
</script>
