<script>/* v494 メディアの学生の記事から、その学校とのつきあいへ(見本 ms497 の B。ダルマさん 12-09「メディアの新弟子の情報は新弟子タブとは違うとっておき?」→ 案 →「実施」→「B」)
 学生の記事(amaP 卒業後の進路・amaT 伸びる 1〜2 年生)の札の下に、学校名・関係・帯(20 の線)・紹介まであと いくつ と「親方が挨拶」「出稽古に招く」。
 答えが出た記事・卒業した子・もう新弟子候補にいる子には出さない。記事から手を打った学校は G.relPin に入れ、新弟子タブの「学校とのつきあい」の一覧にも出す。 */
(function(){
const st=document.createElement('style');st.textContent=
'.msi{margin-top:6px;border-top:1px dashed #c9a24a55;padding-top:6px;font:12.5px var(--kaku)}'+
'.msi .r{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.msi .n{color:var(--ink,#f3e7c9);font-weight:700}'+
'.msi .bar{flex:1;min-width:80px;height:7px;border-radius:4px;background:#ffffff1c;position:relative;overflow:hidden}.msi .bar i{position:absolute;left:0;top:0;bottom:0;background:#a8823c}.msi .bar u{position:absolute;left:20%;top:-2px;bottom:-2px;border-left:2px solid #f6d77a}'+
'.msi .st{font-size:11.5px;color:var(--mute,#a99d84)}.msi .st.ok{color:#5cb85c}.msi .bt{display:flex;gap:6px;margin-top:5px;flex-wrap:wrap}';
document.head.appendChild(st);
window.mSchOf=function(x){try{if(!x||x.res||!x.chk||!/^ama(T)?$/.test(x.chk.k)||!G.ama)return null;const a=G.ama.find(q=>q.id===x.chk.aid);if(!a||!a.sch||!schOf(a.sch))return null;
 if((typeof allPK==='function'?allPK('pros'):G.pros).some(p=>p.amaId===a.id))return null;return a;}catch(e){return null;}};
window.mSchHTML=function(x){const a=mSchOf(x);if(!a)return '';const n=a.sch,v=Math.round(G.rel[n]||0),q=String(n).replace(/'/g,"\\'");
 return '<div class="msi"><div class="r"><span class="n">'+esc(schLabel(n))+'</span><span>関係 <b>'+v+'</b></span><span class="bar"><i style="width:'+Math.min(100,v)+'%"></i><u></u></span>'+
  (v>=20?'<span class="st ok">卒業前に紹介してくれる</span>':'<span class="st">紹介まで あと '+(20-v)+'</span>')+'</div>'+
  '<div class="bt"><button class="btn sm" onclick="mSchAct(\''+q+'\',\'aisatsu\')">親方が挨拶<small> +5・5 万円</small></button><button class="btn sm" onclick="mSchAct(\''+q+'\',\'keiko\')">出稽古に招く<small> +7・10 万円</small></button></div></div>';};
window.mSchAct=function(n,k){G.relPin=G.relPin||{};G.relPin[n]=1;relAct(n,k);};
})();
</script>
