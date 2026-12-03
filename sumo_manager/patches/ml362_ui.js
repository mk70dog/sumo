/* v359 二人相撲の「参加する」の一覧は、いちばん新しく動いたゲームだけを出す(ダルマさん「最新だけを表示する」→見本 samples/mplist362_*→「実施」)。
   ほかは「前のゲーム ○ 件は隠しています」「前のゲームも見る」で出す(入り直すとき用)。「もう一度探す」で、また最新だけに戻る。GitHub と Firebase の両方。 */
{const l0=mpListHTML;mpListHTML=function(){if(MPL.st!=='ok'||MPL.all||!(MPL.L&&MPL.L.length>1))return l0.apply(this,arguments);
  const L=MPL.L,n=L.length-1;MPL.L=L.slice(0,1);let h;try{h=l0.apply(this,arguments);}finally{MPL.L=L;}
  const note='<p class="sub mphid">前のゲーム '+n+' 件は隠しています <button class="btn sm" onclick="MPL.all=1;render()">前のゲームも見る</button></p>';
  const i=h.indexOf('<div class="or">');return i<0?h+note:h.slice(0,i)+note+h.slice(i);};}
{const ld0=mpListLoad;mpListLoad=async function(){MPL.all=0;return ld0.apply(this,arguments);};}
(function(){const st=document.createElement('style');st.textContent='.mpls .mphid{text-align:center;margin:10px 0}.mpls .mphid .btn{white-space:nowrap;width:auto;display:inline-block;margin-left:8px}';document.head.appendChild(st);})();
