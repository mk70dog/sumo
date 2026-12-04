# v373 -> v374:スタッフタブの「外部との契約」が、小さいタブ 5 つ(人の図・親方・おかみさん・部屋付き親方・マネージャー・世話人・雇う)のどれにも出ていたのを直す
# (ダルマさん「外部との契約が3タブで表示する」12-04)。小さいタブに 6 つ目「外部との契約」を足し、そのタブのときだけ出す。
# 稽古タブのボタンも、このタブを開くようにする。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=373;\nconst SAVE='sumoManager373',SAVE372", "const APPV=374;\nconst SAVE='sumoManager374',SAVE373='sumoManager373',SAVE372")
rep('[SAVE372,SAVE371', '[SAVE373,SAVE372,SAVE371')
rep('<title>Grand Sumo Manager v373', '<title>Grand Sumo Manager v374')
rep("""function put(){if(!UI||UI.view!=='staff')return;const old=document.getElementById('conpn');if(old)return;
 const h2=[...document.querySelectorAll('.pn>h2')].find(e=>e.textContent.trim().startsWith('部屋のスタッフ'));let at=h2?h2.parentElement:null;if(at&&at.closest('.kacc'))at=at.closest('.kacc');
 const app=document.getElementById('app');if(!app)return;const w=document.createElement('div');w.innerHTML=panel();const el=w.firstChild;
 if(at)at.after(el);else app.appendChild(el);}""",
"""function put(){if(!UI||UI.view!=='staff')return;const app=document.getElementById('app');if(!app)return;const bar=app.querySelector('.krt');
 /* v374 小さいタブに「外部との契約」を足し、そのタブのときだけ出す */
 if(bar&&!bar.querySelector('[data-con]')){const n=CONK.filter(k=>G.con&&G.con[k]).length;bar.insertAdjacentHTML('beforeend','<button data-con="1" class="'+(UI.stT==='con'?'on':'')+'" onclick="stTab(\\'con\\')">外部との契約'+(n?'('+n+')':'')+'</button>');}
 if(UI.stT!=='con'||document.getElementById('conpn'))return;
 if(bar){bar.querySelectorAll('button').forEach(b=>b.classList.toggle('on',!!b.dataset.con));let e=bar.nextElementSibling;while(e){const nx=e.nextElementSibling;if(!e.classList.contains('stsum'))e.style.display='none';e=nx;}}
 const w=document.createElement('div');w.innerHTML=panel();app.appendChild(w.firstChild);}""")
rep("onclick=\"go(\\'staff\\');setTimeout(()=>{const e=document.getElementById(\\'conpn\\');if(e)e.scrollIntoView({behavior:\\'smooth\\'});},80)\"",
    "onclick=\"UI.stT=\\'con\\';go(\\'staff\\');\"")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
