/* v508 システムログ → Claude(ダルマさん 12-12「ログと画像を同じように github の sumo に転送してクロードが確認できるように設定」→ 案 →「実行」)
   aslsk の「システムログ → Claude」「Claude に送る設定」と同じ形。設定の「不具合の報告」の中の v354 の「GitHub に送る」を置きかえる。
   ・トークン:localStorage gsmClTok(空なら二人相撲の鍵 gsmTok)。保存すると repos/mk70dog/sumo を読んで permissions.push を確かめ、帯を緑/赤に(gsmClOk)。
   ・送り先は mk70dog/sumo の reports 枝だけ(Gist には回さない)。reports/日時_v版.txt(コメント+記録)・_shot.jpg(スクリーンショット、長い辺 1600px の JPEG)・_save.txt(保存データ)。
   ・Claude は tools/readlog.py で読む(画像は /tmp/sumo_report_shot.jpg)。 */
(function(){
const LS=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k)||'';if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v);}catch(e){return '';}};
window.clTok=function(){return LS('gsmClTok')||(typeof mpTok==='function'?mpTok():'');};
const H=()=>({Authorization:'Bearer '+clTok(),Accept:'application/vnd.github+json','Content-Type':'application/json'});
const API='https://api.github.com/repos/'+LGR.owner+'/'+LGR.repo;
async function put(path,b64,msg){const u=API+'/contents/'+path;const body=JSON.stringify({message:msg||('不具合の報告 '+path),content:b64,branch:LGR.br});
 let r=await fetch(u,{method:'PUT',headers:H(),body:body});
 if(r.status===404||r.status===422){const m=await fetch(API+'/git/ref/heads/main',{headers:H(),cache:'no-store'});
  if(m.ok){const sha=(await m.json()).object.sha;const c=await fetch(API+'/git/refs',{method:'POST',headers:H(),body:JSON.stringify({ref:'refs/heads/'+LGR.br,sha:sha})});
   if(c.ok||c.status===422)r=await fetch(u,{method:'PUT',headers:H(),body:body});}}
 return r;}
window.clCheck=async function(quiet){if(!clTok()){LS('gsmClOk','');if(!quiet)render();return '';}
 let st='no';try{const r=await fetch(API+'?t='+Date.now(),{headers:H(),cache:'no-store'});if(r.ok){const j=await r.json();st=(j.permissions&&j.permissions.push)?'ok':'ro';}else st=r.status===401?'bad':'no';}catch(e){st='net';}
 LS('gsmClOk',st);if(!quiet){render();toast(st==='ok'?'Claude に送れます':'このトークンでは sumo に書けません');}return st;};
function band(){const t=clTok(),st=LS('gsmClOk');const own=!!LS('gsmClTok');
 const tail=t?'<span class="cltk">'+esc(t.slice(0,11))+'…'+esc(t.slice(-4))+(own?'':'(二人相撲の鍵)')+'</span>':'';
 if(!t)return '<div class="clband no">トークンがありません。下の「Claude に送る設定」で入れてください</div>';
 if(st==='ok')return '<div class="clband ok">✓ Claude に送れます'+tail+'</div>';
 if(st==='ro'||st==='no')return '<div class="clband no">このトークンでは sumo に書けません(Contents の書き込み許可がない)'+tail+'</div>';
 if(st==='bad')return '<div class="clband no">トークンが使えません(期限切れ・まちがい)'+tail+'</div>';
 if(st==='net')return '<div class="clband wa">GitHub につながりませんでした。電波のよいところで「確かめる」'+tail+'</div>';
 return '<div class="clband wa">まだ確かめていません'+tail+' <button class="btn sm" onclick="clCheck()">確かめる</button></div>';}
function rep(){const cm=(UI.lgCm||'').trim();let r='';try{r=sysReport();}catch(e){r='(報告を作れませんでした:'+e+')';}
 return '■ コメント\n'+(cm||'(なし)')+'\n'+(UI.lgImg?'■ スクリーンショット あり('+UI.lgImg.w+'×'+UI.lgImg.h+')\n':'')+'\n'+r;}
window.clPick=function(){let f=document.getElementById('climg');if(!f){f=document.createElement('input');f.type='file';f.accept='image/*';f.id='climg';f.style.display='none';document.body.appendChild(f);
  f.onchange=()=>{const x=f.files&&f.files[0];f.value='';if(!x)return;const rd=new FileReader();rd.onload=()=>{const im=new Image();im.onload=()=>{const k=Math.min(1,1600/Math.max(im.width,im.height));const w=Math.round(im.width*k),h=Math.round(im.height*k);
    const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(im,0,0,w,h);const u=c.toDataURL('image/jpeg',.82);UI.lgImg={u:u,w:w,h:h};render();};im.src=rd.result;};rd.readAsDataURL(x);};}
 f.click();};
window.clNoImg=function(){UI.lgImg=null;render();};
window.clCopy=function(){const t=rep();(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>toast('コピーしました。Claude に貼り付けてください'),()=>openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>不具合の報告</h2><textarea style="width:100%;height:260px;font-size:12px">'+esc(t)+'</textarea>'));};
window.clFile=function(){sysFile('sumo_log_v'+APPV+'_'+lgStamp()+'.txt',rep());};
window.clTokSave=function(){const i=document.getElementById('cltok');const v=(i&&i.value||'').trim();if(v){LS('gsmClTok',v);}else{LS('gsmClTok',null);}LS('gsmClOk','');UI.clTokShow=0;clCheck();};
window.clTokShow=function(){UI.clTokShow=!UI.clTokShow;render();};
window.clExport=function(){const t=LS('gsmClTok');if(!t){alertM('トークンがありません','先にトークンを保存してください。');return;}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({app:'sumo',kind:'claude-send',gsmClTok:t},null,1)],{type:'application/json'}));a.download='sumo_claude_settings.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);};
window.clImport=function(){const f=document.createElement('input');f.type='file';f.accept='.json,application/json,text/plain';f.onchange=()=>{const x=f.files&&f.files[0];if(!x)return;const rd=new FileReader();rd.onload=()=>{try{const j=JSON.parse(rd.result);const t=j.gsmClTok||j.token||j.githubToken||j.gsmTok||'';if(!t)throw 0;LS('gsmClTok',t);LS('gsmClOk','');clCheck();}catch(e){alertM('読み込めませんでした','「書き出す」で作ったファイルを選んでください。');}};rd.readAsText(x);};f.click();};
window.sysSendGH=async function(){if(!clTok()){alertM('トークンがありません','下の「Claude に送る設定」で、sumo に書けるトークンを入れてください。');return;}
 const withSave=!!(document.getElementById('lgsv')&&document.getElementById('lgsv').checked);const name=lgStamp()+'_v'+APPV;
 let sv='';if(withSave){try{const s=(G&&typeof saveStr==='function')?saveStr():(localStorage.getItem(SAVE)||'');sv=await mpEnc(s);}catch(e){}}
 const img=UI.lgImg;toast('Claude に送っています…');let msg='';
 try{const r=await put('reports/'+name+'.txt',lgB64(rep()));
  if(!r.ok){if([401,403,404].includes(r.status)){LS('gsmClOk',r.status===401?'bad':'no');render();alertM('送れませんでした','このトークンでは sumo に書けません('+r.status+')。GitHub のトークンの Repository access に mk70dog/sumo を入れ、Contents を Read and write にしてください。');return;}throw new Error('GitHub に送れませんでした('+r.status+')');}
  LS('gsmClOk','ok');
  if(img){const r2=await put('reports/'+name+'_shot.jpg',img.u.split(',')[1],'スクリーンショット '+name);if(!r2.ok)msg+='(画像は送れませんでした '+r2.status+')';}
  if(sv){const r3=await put('reports/'+name+'_save.txt',lgB64(sv));if(!r3.ok)msg+='(保存データは送れませんでした '+r3.status+')';}
  try{const L=JSON.parse(localStorage.getItem('gsmRepLog')||'[]');L.unshift({t:Date.now(),n:name,k:'repo',img:!!img});localStorage.setItem('gsmRepLog',JSON.stringify(L.slice(0,20)));}catch(e){}
  try{sysLog('操作','Claude に送った '+name+(img?'(画像つき)':''));}catch(e){}
  UI.lgCm='';UI.lgImg=null;alertM('Claude に送りました','「'+name+'」を送りました'+msg+'。Claude のチャットで「ログを見て」と伝えてください。');render();}
 catch(e){alertM('送れませんでした',String(e.message||e)+'。電波のよいところで、もう一度押してください。「コピー」で貼り付けても大丈夫です。');}};
window.lgPanel=function(){let L=[];try{L=JSON.parse(localStorage.getItem('gsmRepLog')||'[]');}catch(e){}const last=L[0];const p=n=>('0'+n).slice(-2);const d=last?new Date(last.t):null;
 const img=UI.lgImg;const tk=LS('gsmClTok');
 return '<div class="clbox"><div class="clh">🤖 システムログ <small>→ Claude</small></div>'+band()+
 '<div class="clrow"><div class="cll"><b>📷 スクリーンショット</b><small>写真から選んで一緒に送る。なくても OK</small></div><div class="clr"><button class="btn'+(img?'':' on')+'" onclick="clNoImg()">なし</button><button class="btn'+(img?' on':'')+'" onclick="clPick()">選択</button></div></div>'+
 (img?'<div class="climg"><img src="'+img.u+'" alt=""><span>'+img.w+'×'+img.h+'</span></div>':'')+
 '<div class="clrow"><div class="cll"><b>💬 コメント</b><small>どこで・何が起きたか。なくても OK</small></div></div>'+
 '<textarea class="clcm" placeholder="例:二人相撲で週を進めたら、画面がいちばん上に戻った" oninput="UI.lgCm=this.value">'+esc(UI.lgCm||'')+'</textarea>'+
 '<label class="clsv"><input type="checkbox" id="lgsv" checked> 保存データもいっしょに送る(同じ場面を Claude が開けます)</label>'+
 '<div class="clrow"><div class="cll"><b>ⓘ この iPad に残す</b><small>記録をコピー、またはファイルに書き出す</small></div><div class="clr"><button class="btn" onclick="clCopy()">📋 コピー</button><button class="btn" onclick="clFile()">💾 ファイル出力</button></div></div>'+
 '<div class="clgo"><button class="clsend" onclick="sysSendGH()">送信<small>'+(img?'ログ+画像':'ログだけ')+'</small></button></div>'+
 (last?'<div class="mute cllast">前に送った:'+p(d.getMonth()+1)+'/'+p(d.getDate())+' '+p(d.getHours())+':'+p(d.getMinutes())+(last.k==='gist'?'(Gist)':'')+'・'+L.length+' 件</div>':'')+
 '<details class="clset"'+(clTok()&&LS('gsmClOk')==='ok'?'':' open')+'><summary>🔑 Claude に送る設定</summary>'+
 '<div class="clrow"><div class="cll"><b>トークン</b><small>GitHub の Fine-grained token(mk70dog/sumo・Contents 読み書き)。空なら二人相撲の鍵を使います</small></div></div>'+
 '<div class="cltkr"><input id="cltok" type="'+(UI.clTokShow?'text':'password')+'" autocomplete="off" value="'+esc(tk)+'" placeholder="github_pat_…"><button class="btn" onclick="clTokShow()">'+(UI.clTokShow?'隠す':'表示')+'</button><button class="btn on" onclick="clTokSave()">保存</button></div>'+
 '<div class="clrow"><div class="cll"><b>設定の書き出し・読み込み</b><small>もう 1 台の iPad にトークンを写すときに使う(ファイル)</small></div><div class="clr"><button class="btn" onclick="clExport()">書き出す</button><button class="btn" onclick="clImport()">読み込む</button></div></div>'+
 '<div class="clrow"><div class="cll"><b>確かめる</b><small>sumo に書けるかを GitHub に聞きます</small></div><div class="clr"><button class="btn" onclick="clCheck()">確かめる</button></div></div>'+
 '</details></div>';};
const st=document.createElement('style');st.id='cl511';st.textContent=
 '.clbox{margin:10px 0;padding:12px 14px;border:1px solid #c9a24a;border-radius:10px;background:linear-gradient(180deg,#141a28,#0f1320)}'+
 '.clh{font:700 18px var(--min,serif);color:#f6d77a;margin-bottom:8px}.clh small{font-size:13px;color:#c8d3ea;font-weight:400}'+
 '.clband{border-radius:8px;padding:9px 12px;font-weight:700;margin:6px 0 10px;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}'+
 '.clband.ok{background:#173a26;border:1px solid #2f7a4a;color:#8fe0a8}.clband.no{background:#3a1717;border:1px solid #8a3a3a;color:#f0a8a8}.clband.wa{background:#3a3217;border:1px solid #8a7a3a;color:#f0dca8}'+
 '.cltk{font:400 12px ui-monospace,monospace;color:#c8d3ea;opacity:.85}'+
 '.clrow{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 0;border-top:1px solid #ffffff14;flex-wrap:wrap}'+
 '.cll{min-width:0}.cll b{display:block;color:#e9dcc0}.cll small{display:block;color:#9aa6bf;font-size:12px}.clr{display:flex;gap:6px}'+
 '.clbox .btn.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}'+
 '.climg{display:flex;align-items:flex-end;gap:8px;margin:0 0 8px}.climg img{max-width:220px;max-height:140px;border:1px solid #c9a24a;border-radius:4px}.climg span{font-size:11px;color:#9aa6bf}'+
 '.clcm{width:100%;min-height:90px;box-sizing:border-box;background:#0b0e16;color:#e9dcc0;border:1px solid #33405e;border-radius:8px;padding:8px 10px;font-size:14px}'+
 '.clsv{display:block;font-size:13px;margin:8px 0}'+
 '.clgo{display:flex;justify-content:flex-end;margin:8px 0 4px}.clsend{min-width:240px;border-radius:30px;border:1px solid #3f6fb8;background:rgb(18,32,58);color:#f6d77a;font:700 18px var(--min,serif);padding:10px 20px;cursor:pointer}'+
 '.clsend small{display:block;font-size:12px;color:#c8d3ea;font-weight:400}.cllast{font-size:12px;text-align:right}'+
 '.clset{margin-top:10px;border-top:1px solid #c9a24a55;padding-top:6px}.clset summary{cursor:pointer;color:#f6d77a;font-weight:700;padding:4px 0}'+
 '.cltkr{display:flex;gap:6px;margin:0 0 6px}.cltkr input{flex:1;min-width:0;background:#0b0e16;color:#e9dcc0;border:1px solid #33405e;border-radius:8px;padding:8px 10px;font:13px ui-monospace,monospace}'+
 '@media(max-width:500px){.clsend{width:100%}.clr{width:100%}.clr .btn{flex:1}}';
document.head.appendChild(st);
})();
