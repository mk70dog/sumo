/* v487 ゲームを始めるときの選ぶ欄を、はじめは何も選ばれていない形に(ダルマさん 12-09「ゲーム開始時の選択項目は全て未選択にする」)。
 ・一人相撲(実在の部屋・独立する)と二人相撲の子の独立:「師匠の取り口」を「選んでください」から。選ぶまで始めるボタンは押せない。
 ・二人相撲の親(勝負の形・期間・目標・期限・点の数え方・場所ごとの目標・始め方)は v421 の作りを patch490.py で直す(✓ は自分で選んだものだけ)。 */
(function(){
 const PH='?';
 function btns(sh){return [...sh.querySelectorAll('button.btn.main,#dkgo')];}
 function fix(){const sh=document.getElementById('hsheet');if(!sh)return;const sel=sh.querySelector('select#r_t');if(!sel)return;
  if(!sel.dataset.u487){sel.dataset.u487=1;
   const o=document.createElement('option');o.value=PH;o.textContent='選んでください';o.disabled=true;sel.insertBefore(o,sel.firstChild);sel.value=PH;sel.classList.add('u487');
   const n=document.createElement('div');n.className='u487n';n.textContent='師匠の取り口を選ぶと始められます';sel.insertAdjacentElement('afterend',n);
   sel.addEventListener('change',()=>{sel.classList.toggle('u487',sel.value===PH);const nn=sh.querySelector('.u487n');if(nn)nn.style.display=sel.value===PH?'':'none';setTimeout(lock,0);});
   sh.addEventListener('change',()=>setTimeout(lock,0));sh.addEventListener('click',()=>setTimeout(lock,0));}
  lock();}
 function lock(){const sh=document.getElementById('hsheet');const sel=sh&&sh.querySelector('select#r_t');if(!sel)return;
  btns(sh).forEach(b=>{if(sel.value===PH){b.disabled=true;b.dataset.u487=1;}else if(b.dataset.u487){delete b.dataset.u487;
   if(b.id==='dkgo'){b.disabled=!sh.querySelector('.dkw input:checked');}else b.disabled=false;}});}
 /* #hsheet は作り直されることがあるので、body を見張る(重くならないよう、まとめて 1 回だけ調べる) */
 let q=0;function obs(){if(!document.body||!window.MutationObserver){setTimeout(obs,300);return;}new MutationObserver(()=>{if(q)return;q=1;Promise.resolve().then(()=>{q=0;try{fix();}catch(e){}});}).observe(document.body,{childList:true,subtree:true});}
 obs();
 /* 念のため:選ばないまま始める関数が呼ばれたら止める */
 ['doStartReal','doStartDok'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;window[fn]=function(){const s=document.querySelector('#hsheet select#r_t');if(s&&s.value===PH){try{s.focus();}catch(e){}return;}return f0.apply(this,arguments);};});
 document.head.insertAdjacentHTML('beforeend','<style id="uns487">#hsheet select#r_t.u487{color:#f6d77a;border-color:#e7c165}.u487n{font-size:12px;color:#f6d77a;margin:2px 0 6px}#hsheet button.btn.main:disabled,#hsheet #dkgo:disabled{opacity:.45;cursor:default}</style>');
})();
