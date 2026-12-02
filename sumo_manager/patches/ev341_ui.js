<style>/* v338 力士が育つ環境(見本 env1) */
.ev1 .sum{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:6px 0 4px}
.ev1 .big{font-size:34px;font-weight:700;line-height:1}.ev1 .big small{font-size:14px;margin-left:4px}
.ev1 .scale{position:relative;flex:1;min-width:240px;height:14px;border-radius:7px;margin:18px 4px 20px;background:linear-gradient(90deg,#7a2a1e 0%,#7a2a1e 42%,#6b5a2a 42%,#6b5a2a 56%,#2f6b32 56%,#2f6b32 100%)}
.ev1 .scale i{position:absolute;top:-5px;width:4px;height:24px;background:#fff;border-radius:2px;margin-left:-2px}
.ev1 .scale b{position:absolute;top:18px;font-size:11px;color:#cfc6b0;font-weight:400;transform:translateX(-50%);white-space:nowrap}
.ev1 .scale .ln{position:absolute;top:-4px;height:22px;border-left:2px dashed #fff8}
.ev1 .yg{font-size:13px;background:#1f1b15;border-radius:6px;padding:6px 10px;margin:4px 0 10px}
.ev1 .rows{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ev1 .row{border:1px solid #3a3224;border-radius:6px;padding:8px 10px;background:#1a1712}
.ev1 .row .t{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.ev1 .row .t b{font-size:15px}.ev1 .row .t .w{font-size:11px;color:#a8a08c}
.ev1 .row .t .v{margin-left:auto;font-size:18px;font-weight:700}
.ev1 .bar{height:8px;border-radius:4px;background:#0006;overflow:hidden;margin:4px 0}.ev1 .bar i{display:block;height:100%}
.ev1 .row .d{font-size:12px;color:#cfc6b0}.ev1 .row .a{font-size:12px;margin-top:4px}
.ev1 .row.low{border-color:#e0674f;box-shadow:0 0 0 1px #e0674f inset}
.ev1 .go{border:1px solid #d9b25e;color:#e0b44a;background:none;border-radius:4px;padding:1px 8px;font-size:12px;margin-left:6px;cursor:pointer}
.ev1 .cg{color:#5cb85c}.ev1 .cr{color:#e0674f}.ev1 .cy{color:#e0b44a}
@media(max-width:700px){.ev1 .rows{grid-template-columns:1fr}}
</style><script>/* v338 稽古タブの「部屋の育つ環境」を「力士が育つ環境」にして、わかりやすく(見本 env1。ダルマさん「env1 部屋の育つ環境 力士が育つ環境?」)
 大きな点数とひとこと・目盛り(56 点の線)・若い弟子の伸びる/下がる人数・4 つの札(何のことか・重さ・上げ方・タブへのボタン)。計算は前と同じ(envParts・envTot・ENV)。 */
window.envPanel1=function(p,e,low,L,fParts,fTot){
 const E0=ENV.E0,W=ENV.w,pc=x=>Math.round(x*100);const c=v=>v>=E0?'cg':v>=.42?'cy':'cr';const bc=v=>v>=E0?'#2f7d32':v>=.42?'#a8823c':'#c0392b';
 const wd=e>=.7?'とても良い':e>=.56?'良い':e>=.42?'ふつう':e>=.28?'悪い':'とても悪い';
 const msg=e>=E0?'若い弟子の素質(のびしろ)が伸びていきます':'まだ若い弟子の素質を伸ばすには足りません';
 const yg=L.filter(r=>(G.bnum-(r.join==null?-99:r.join))<ENV.yrs||r.age<=ENV.age);let up=0,dn=0;yg.forEach(r=>{(fTot(fParts(r))>=E0)?up++:dn++;});
 const D={sh:['指導力','親方と部屋付き親方の教える力。弟子が多すぎると下がる。','指導の得意な部屋付き親方を雇う',"go('staff');stTab('co')",'スタッフへ'],
  pa:['稽古相手','番付が少し上の兄弟子がいるか。出稽古の週は高くなる。','出稽古に行かせる(この画面の稽古の種類で選ぶ)','',''],
  fa:['施設と体づくり','稽古場・食堂・医務室の広さと、ジム・管理栄養士などとの契約。','稽古場を広げる、ジムや管理栄養士と契約する',"go('keiei');keTab('fac')",'経営へ'],
  ke:['稽古の中身','稽古の強さ・疲れ・やる気・親方への信頼。','稽古を強めにする(疲れに注意)、信頼を上げる','','']};
 const row=k=>{const v=p[k],d=D[k];return '<div class="row'+(k===low?' low':'')+'"><div class="t"><b>'+d[0]+'</b><span class="w">重さ '+Math.round(W[k]*100)+'%</span><span class="v '+c(v)+'">'+pc(v)+'</span>'+(k===low?'<span class="cr" style="font-size:12px">← いちばん弱い</span>':'')+'</div><div class="bar"><i style="width:'+Math.max(2,pc(v))+'%;background:'+bc(v)+'"></i></div><div class="d">'+d[1]+'</div><div class="a">上げるには:'+d[2]+(d[3]?'<button class="go" onclick="'+d[3]+'">'+d[4]+'</button>':'')+'</div></div>';};
 const need=pc(E0)-pc(e);
 return '<div class="pn ev1"><h2>力士が育つ環境 <span class="sub">若い弟子の素質(のびしろ)が伸びるか下がるかを決めます</span></h2>'+
  '<div class="sum"><div class="big '+c(e)+'">'+pc(e)+'<small>点</small></div><div><b class="'+c(e)+'">'+wd+'</b> … '+msg+'<br><span class="mute" style="font-size:12px">弟子の平均。'+pc(E0)+' 点から上で、若い弟子の素質が伸びはじめます'+(need>0?'(あと '+need+' 点)':'')+'</span></div>'+
  '<div class="scale"><span class="ln" style="left:'+pc(E0)+'%"></span><i style="left:'+Math.min(99,Math.max(1,pc(e)))+'%"></i><b style="left:21%">下がる</b><b style="left:49%">ふつう</b><b style="left:78%">伸びる</b><b style="left:'+pc(E0)+'%;top:-18px">'+pc(E0)+'</b></div></div>'+
  '<div class="yg">'+(yg.length?'若い弟子(入門 6 年以内か 24 歳まで) <b>'+yg.length+' 人</b>:素質が伸びている <b class="cg">'+up+' 人</b>・下がっている <b class="cr">'+dn+' 人</b>(ひとりずつの点は、力士の画面の「育つ環境」)':'いまは若い弟子(入門 6 年以内か 24 歳まで)がいません。素質の上限は動きませんが、点が高いほど稽古で早く伸びます。')+'</div>'+
  '<div class="rows">'+['sh','pa','fa','ke'].map(row).join('')+'</div></div>';};
</script>
