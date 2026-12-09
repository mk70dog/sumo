/* v500 Firebase だけの設定ファイル(ダルマさん「ファイヤーベースも同様にする」→「Firebase だけの設定ファイル」)。
 ⚙ 設定「二人相撲の同期」に「Firebase の設定だけ書き出す/読み込む」。中身はデータベースの URL・ウェブ API キー・ルーム鍵だけ(GitHub の鍵は入れない)。
 ファイル名 gsm_firebase_settings.json。読み込みは、このファイルでも全部入りの設定ファイル(gsm_gist_settings)でも、Firebase の分だけを使う。 */
(function(){
 window.fbExport=function(){try{fbRead&&fbRead();}catch(e){}
  const o={type:'gsm_firebase_settings',version:1,exportedAt:new Date().toISOString(),fbUrl:fbGet('url')||FB_DEF.url,fbKey:fbGet('key')||FB_DEF.key,fbRoom:fbRoomOK(fbGet('room'))?fbGet('room'):''};
  const b=new Blob([JSON.stringify(o,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='gsm_firebase_settings.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},500);
  toast(o.fbRoom?'Firebase の設定を書き出しました。ルーム鍵が入っているので、人に渡さないでください':'Firebase の設定を書き出しました(ルーム鍵はまだありません)');};
 window.fbApplyTxt=function(txt){let o=null;try{o=JSON.parse(txt);}catch(e){}
  if(!o||typeof o!=='object'||!(o.fbUrl||o.fbKey||o.fbRoom)){alertM('読み込めませんでした','Firebase の設定ファイル(gsm_firebase_settings.json か gsm_gist_settings.json)を選んでください。');return;}
  if(o.fbUrl)fbSet('url',o.fbUrl===FB_DEF.url?'':o.fbUrl);if(o.fbKey)fbSet('key',o.fbKey===FB_DEF.key?'':o.fbKey);
  const okR=fbRoomOK(o.fbRoom);if(okR)fbSet('room',o.fbRoom);
  try{localStorage.setItem('gsmSyncMode','fb');}catch(e){}try{fbReset();}catch(e){}
  alertM('Firebase の設定を読み込みました','データベースの URL・ウェブ API キー'+(okR?'・ルーム鍵':'')+'を入れました。'+(okR?'「保存してつなぐ」でつながります。':'ルーム鍵はファイルに入っていなかったので、「入れる」で入れてください。'));render();};
 window.fbImportFile=function(inp){const f=inp.files&&inp.files[0];if(!f)return;const rd=new FileReader();rd.onload=()=>fbApplyTxt(String(rd.result||''));rd.readAsText(f);inp.value='';};
})();
