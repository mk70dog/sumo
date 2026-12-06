/* v442:マネージャー 10 人(男性 7・女性 3)と、絵が 1 枚だけだった人 14 人(ダルマさんが Gemini で作った架空の人物。data/staff442.json、依頼書 docs/gemini_staff442.txt)。
 マネージャー 男性 8→15・女性 3→6。後援会長 元市議会議長・元頭取 1→3。タニマチ IT 1→3・ネット通販 1→3。
 契約の相手(メンタルトレーニング・寝具・睡眠外来・酸素カプセル)は部屋ごとに 2〜4 人から 1 人。 */
const ST7=__ST7__;
(function(){
 const H=n=>{n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h;};
 const by=(L,n)=>L&&L.length?L[H(n)%L.length]:null;
 const hn=()=>{try{return (typeof me==='function'&&me()&&me().n)||'';}catch(e){return '';}};
 // マネージャー
 const MM=STF.mg.concat(ST4.mgM,ST7.mgM),MF=ST4.mgF.concat(ST7.mgF),OLD=new Set(STF.mg.concat(ST4.mgM,ST4.mgF));
 const p0=piOfS;piOfS=function(s){const r=p0(s);if(s&&s.role==='sc'&&(!r||OLD.has(r)))return by(s.fem?MF:MM,s.n);return r;};
 // タニマチ
 const t0=tmPic;tmPic=function(job,n){job=job||'';const nm=String(n||'').split('(')[0].trim();
  if(/IT/.test(job))return by([STF.tm[1]].concat(ST7.it),nm);if(/通販/.test(job))return by(ST5.tm['通販'].concat(ST7.tsuhan),nm);return t0(job,n);};
 // 後援会長
 const k0=kaiPic;kaiPic=function(job,n){job=job||'';let L=null;if(/市議/.test(job))L=ST5.kai['市議'].concat(ST7.shigi);else if(/銀行|頭取/.test(job))L=ST5.kai['銀行'].concat(ST7.ginko);
  if(!L)return k0(job,n);if(n==null){try{const P=typeof spInit==='function'?spInit():G.sp;n=P&&P.kai&&P.kai.n;}catch(e){}}return by(L,n||job);};
 // 契約の相手(相手が 1 つの種類)
 const CP={mental:[ST4.con.mental.std,TRIMG.mental].concat(ST7.mental),bed:[ST4.con.bed.std].concat(ST7.bed),sleep:[ST4.con.sleep.std].concat(ST7.sleep),o2:[ST4.con.o2.std].concat(ST7.o2)};
 const c0=window.conPI;window.conPI=function(k,pk){if(CP[k])return by(CP[k].filter(Boolean),hn()+k);return c0(k,pk);};
})();
