/* v404(v406 で丈夫に)最初の画面を見本 mn407c3(藍色の左の帯)に。背景の錦絵はそのまま。部屋の画面の上の段の「⚙ 設定」の右に「アプリを更新」
   (ダルマさん 12-05「メニューをリニューアル 画像はそのまま使用する」→「C3」、「設定に右にアプリ更新を追加」)
   作り:render の後で、最初の画面の .st-title・.st-go・.st-tr を左の帯 .c3side にまとめ直す(ボタンはそのまま動かすので押したときの動きは変わらない)。
   二人相撲の設定(.st-go2、大きな表)は今までの形のまま。 */
(function(){
var css=`<style>
body.c3on .st-title{display:none}
.c3side{position:fixed;left:0;top:0;bottom:0;z-index:4;width:min(400px,40vw);padding:calc(34px + env(safe-area-inset-top)) 60px 26px 36px;display:flex;flex-direction:column;color:#fff;
 background:linear-gradient(90deg,rgba(18,32,58,.96) 0%,rgba(18,32,58,.92) 75%,rgba(18,32,58,0));overflow-y:auto}
.c3side .logo b{display:block;font-family:Dela,sans-serif;font-size:72px;line-height:1;background:linear-gradient(180deg,#f6d77a,#b8862c);-webkit-background-clip:text;background-clip:text;color:transparent}
.c3side .logo i{display:block;font-style:normal;font-family:Dela,sans-serif;font-size:15px;margin-top:8px;color:#e7c165}
.c3side .c3l{margin-top:auto;display:flex;flex-direction:column;padding-top:18px}
.c3side .c3l>button{all:unset;box-sizing:border-box;cursor:pointer;border-top:1px solid rgba(220,230,255,.3);padding:12px 4px;display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;font-family:var(--min);min-height:0;height:auto;margin:0}
.c3side .c3l>button small{flex:1 1 130px}
.c3side .c3l>button:before{content:'';width:8px;height:8px;background:#e7c165;transform:rotate(45deg);flex:none}
.c3side .c3l>button b{font-family:Dela,sans-serif;font-size:min(34px,2.6vw);color:#fff;white-space:nowrap;font-weight:400}
.c3side .c3l>button small{font-size:13px;color:#c8d3ea;line-height:1.5}
.c3side .c3l>button.c3s b{font-size:22px}
.c3side .c3l>button.c3b b{font-size:18px;font-family:var(--min);font-weight:700}
.c3side .c3l>button.c3b:before{display:none}
.c3side .c3l>button:active{background:rgba(255,255,255,.08)}
.c3side .c3l>button[disabled]{opacity:.55;cursor:default}
.c3side .c3sm{display:flex;flex-wrap:wrap;gap:8px;border-top:1px solid rgba(220,230,255,.3);padding-top:12px}
.c3side .c3sm button{all:unset;cursor:pointer;border:1px solid #c8d3ea;border-radius:16px;padding:6px 12px;font-size:13px;color:#fff;font-family:var(--kaku)}
.c3side .c3sm button.new{border-color:#e7c165;color:#f6d77a;background:rgba(231,193,101,.12)}
#hdr .hbtn{white-space:nowrap}.hupd .hu2{display:none}
@media(max-width:700px){.hupd .hu1{display:none}.hupd .hu2{display:inline}.c3side{width:100%;padding:calc(24px + env(safe-area-inset-top)) 22px 34px;background:linear-gradient(0deg,rgba(18,32,58,.96) 55%,rgba(18,32,58,.25))}.c3side .logo b{font-size:56px}.c3side .c3l>button b{font-size:28px}}
</style>`;
document.head.insertAdjacentHTML('beforeend',css);
function kids(el,cls){var o=[];for(var i=0;i<el.children.length;i++){var c=el.children[i];if(!cls||c.classList.contains(cls))o.push(c);}return o;}
function c3Top(){var app=document.getElementById('app');if(!app)return;
 var t=kids(app,'st-title')[0],g=kids(app,'st-go')[0],tr=kids(app,'st-tr')[0];
 var on=!!(t&&g&&!g.classList.contains('st-go2'));if(!on){if(!app.querySelector('.c3side'))document.body.classList.remove('c3on');return;}
 document.body.classList.add('c3on');
 var side=document.createElement('div');side.className='c3side';
 side.innerHTML='<div class="logo"><b>sumo</b><i>相撲部屋経営 × 力士育成</i></div><div class="c3l"></div>';
 var L=side.querySelector('.c3l'),sg=null;
 kids(g).forEach(function(el){if(el.classList.contains('st-sg')){var b=el.querySelector('button');if(b){b.className='c3s';b.innerHTML='<b>続きを選ぶ</b><small>GitHub に置いた保存データから</small>';sg=b;}return;}
  if(el.tagName==='BUTTON'){el.className=el.classList.contains('st-back2')?'c3b':'';}L.appendChild(el);});
 if(sg)L.appendChild(sg);
 if(tr){var sm=document.createElement('div');sm.className='c3sm';var bs=tr.querySelectorAll('button');for(var i=0;i<bs.length;i++)sm.appendChild(bs[i]);L.appendChild(sm);tr.parentNode.removeChild(tr);}
 g.parentNode.removeChild(g);t.parentNode.removeChild(t);app.appendChild(side);}
function c3Safe(){try{c3Top();}catch(e){try{console.error(e);if(typeof sysLog==='function')sysLog('エラー',e);}catch(_){}}}
window.c3Top=c3Top;c3Safe();
var R0=render;render=function(){var x=R0.apply(this,arguments);c3Safe();return x;};
/* v406:どの道から最初の画面が描かれても(iPad で再起動・更新のあとに古い形のまま出た。ダルマさん 12-05)、画面の変化を見張って直す */
try{var app=document.getElementById('app');if(app&&window.MutationObserver)new MutationObserver(function(){var t=null;for(var i=0;i<app.children.length;i++)if(app.children[i].classList.contains('st-title')){t=1;break;}if(t)c3Safe();}).observe(app,{childList:true});}catch(e){}
document.addEventListener('DOMContentLoaded',c3Safe);window.addEventListener('load',c3Safe);window.addEventListener('pageshow',c3Safe);setTimeout(c3Safe,500);setTimeout(c3Safe,2000);
})();
