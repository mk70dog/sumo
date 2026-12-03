/* v354 不具合の報告を GitHub に送る(ダルマさん「ログをgithubに転送してクロードが解析できる仕組みを追加」→見本 samples/logsend356_*→「両方実施」)
   設定 →「不具合の報告」の「GitHub に送る」。中身は「記録をコピー」と同じ報告(sysReport)。「保存データもいっしょに送る」なら保存データ(圧縮)も。
   送り先:① mk70dog/sumo の reports 枝の reports/日時_v版.txt(と _save.txt)。枝がなければ main から作る。
          ②書けない(鍵に sumo の中身の書き込みの許可がない:401/403/404)ときは、非公開の Gist「Grand Sumo Manager 不具合の報告」に足し、その番号を出す。
   Claude の読み方は CLAUDE.md と引き継ぎ資料の「ログを見て」。 */
const LGR={owner:'mk70dog',repo:'sumo',br:'reports'};
function lgStamp(){const d=new Date(),p=n=>('0'+n).slice(-2);return d.getFullYear()+p(d.getMonth()+1)+p(d.getDate())+'-'+p(d.getHours())+p(d.getMinutes())+p(d.getSeconds());}
function lgB64(str){const b=new TextEncoder().encode(str);let s='';for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode.apply(null,b.subarray(i,i+8192));return btoa(s);}
function lgH(){return {Authorization:'Bearer '+mpTok(),Accept:'application/vnd.github+json','Content-Type':'application/json'};}
async function lgRepoPut(path,text){const u='https://api.github.com/repos/'+LGR.owner+'/'+LGR.repo+'/contents/'+path;
 const body=JSON.stringify({message:'不具合の報告 '+path,content:lgB64(text),branch:LGR.br});
 let r=await fetch(u,{method:'PUT',headers:lgH(),body:body});
 if(r.status===404||r.status===422){/* 枝がない → main から作る */
  const m=await fetch('https://api.github.com/repos/'+LGR.owner+'/'+LGR.repo+'/git/ref/heads/main',{headers:lgH(),cache:'no-store'});
  if(m.ok){const sha=(await m.json()).object.sha;const c=await fetch('https://api.github.com/repos/'+LGR.owner+'/'+LGR.repo+'/git/refs',{method:'POST',headers:lgH(),body:JSON.stringify({ref:'refs/heads/'+LGR.br,sha:sha})});
   if(c.ok||c.status===422)r=await fetch(u,{method:'PUT',headers:lgH(),body:body});}}
 return r;}
async function lgGist(files){let id='';try{id=localStorage.getItem('gsmRepGist')||'';}catch(e){}const w={};for(const k in files)w[k]={content:files[k]};
 if(id){const r=await fetch('https://api.github.com/gists/'+id,{method:'PATCH',headers:lgH(),body:JSON.stringify({files:w})});if(r.ok)return id;}
 const r=await fetch('https://api.github.com/gists',{method:'POST',headers:lgH(),body:JSON.stringify({description:'Grand Sumo Manager 不具合の報告',public:false,files:w})});
 if(!r.ok)throw new Error('GitHub に送れませんでした('+r.status+')');id=(await r.json()).id;try{localStorage.setItem('gsmRepGist',id);}catch(e){}return id;}
async function sysSendGH(){if(!mpTok()){alertM('GitHub の鍵がありません','⚙ 設定の「GitHub の鍵」で鍵を読み込んでから送ってください。');return;}
 const withSave=!!($('#lgsv')&&$('#lgsv').checked);const name=lgStamp()+'_v'+APPV;let rep='';try{rep=sysReport();}catch(e){rep='(報告を作れませんでした:'+e+')';}
 let sv='';if(withSave){try{const s=(G&&typeof saveStr==='function')?saveStr():(localStorage.getItem(SAVE)||'');sv=await mpEnc(s);}catch(e){}}
 toast('GitHub に送っています…');let msg='';
 try{const r=await lgRepoPut('reports/'+name+'.txt',rep);
  if(r.ok){if(sv){const r2=await lgRepoPut('reports/'+name+'_save.txt',sv);if(!r2.ok)msg='(保存データは送れませんでした '+r2.status+')';}
   lgDone('repo',name,msg);return;}
  if(![401,403,404].includes(r.status))throw new Error('GitHub に送れませんでした('+r.status+')');
  const f={};f[name+'.txt']=rep;if(sv)f[name+'_save.txt']=sv;const id=await lgGist(f);lgDone('gist',name,'',id);}
 catch(e){alertM('送れませんでした',String(e.message||e)+'。電波のよいところで、もう一度押してください。「記録をコピー」で貼り付けても大丈夫です。');}}
function lgDone(kind,name,msg,id){try{const L=JSON.parse(localStorage.getItem('gsmRepLog')||'[]');L.unshift({t:Date.now(),n:name,k:kind,id:id||''});localStorage.setItem('gsmRepLog',JSON.stringify(L.slice(0,20)));}catch(e){}
 try{sysLog('操作','GitHub に送った '+name+(kind==='gist'?'(Gist '+id+')':''));}catch(e){}
 if(kind==='repo')alertM('GitHub に送りました','「'+name+'」を送りました'+msg+'。Claude のチャットで「ログを見て」と伝えてください。');
 else openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>GitHub に送りました(Gist)</h2><p class="kaku">今の GitHub の鍵では sumo の置き場所に書けなかったので、非公開の Gist に送りました。Claude のチャットで「ログを見て」と、この番号を伝えてください。</p><div class="code" style="word-break:break-all;background:#f3e7c9;color:#1a140c;padding:6px 8px;border-radius:6px;font-family:monospace">'+esc(id)+'</div><div class="btns" style="margin-top:8px"><button class="btn main" onclick="try{navigator.clipboard.writeText(\''+esc(id)+'\');toast(\'コピーしました\')}catch(e){}">番号をコピー</button></div>');
 render();}
function lgPanel(){let L=[];try{L=JSON.parse(localStorage.getItem('gsmRepLog')||'[]');}catch(e){}const last=L[0];
 const d=last?new Date(last.t):null;const p=n=>('0'+n).slice(-2);
 return '<div class="hl lgbox"><b class="lgt">GitHub に送る(Claude が読めます)</b><p class="kaku" style="font-size:13px;margin:6px 0">記録を GitHub の sumo の置き場所(reports)に送ります。送ったら Claude に「ログを見て」と伝えるだけで、Claude が読んで調べます。</p>'+
  '<label style="font-size:13px"><input type="checkbox" id="lgsv" checked> 保存データもいっしょに送る(同じ場面を Claude が開けます)</label>'+
  '<div class="btns" style="margin-top:8px"><button class="btn main" onclick="sysSendGH()">GitHub に送る</button>'+(last?'<span class="mute" style="font-size:12px;margin-left:8px">前に送った:'+p(d.getMonth()+1)+'/'+p(d.getDate())+' '+p(d.getHours())+':'+p(d.getMinutes())+'('+L.length+' 件'+(last.k==='gist'?'・Gist '+esc(last.id.slice(0,8))+'…':'')+')</span>':'')+'</div></div>';}
{const s0=sysLogHTML;sysLogHTML=function(){let h=s0.apply(this,arguments);try{const i=h.indexOf('<div class="btns">');if(i>=0)h=h.slice(0,i)+lgPanel()+h.slice(i);}catch(e){}return h;};}
(function(){const st=document.createElement('style');st.textContent='.lgbox{margin:8px 0;padding:10px;border:1px solid #c9a24a;border-radius:8px;background:#15110d}.lgbox .lgt{color:#f0c75e}';document.head.appendChild(st);})();
