# 見本 ab2p:二人相撲の「▶▶ 次の場所まで進める」(ダルマさん 2026-12-10「実施」)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2]
CSS=r""".abgo .p2{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin-top:8px;padding:6px 10px;border:1px solid #3d6b8a;border-radius:8px;background:rgba(61,107,138,.14);font-size:13px}
.abgo .p2 b{color:#9cc9e8}.abgo .p2 .ok{color:#7fc48a;font-weight:bold}.abgo .p2 .wt{color:#e0b44a}
.abgo .mprd{background:#2f5a3a!important;border-color:#7fc48a!important}
.smpl{font:bold 12px var(--kaku);color:#e0b44a;margin:10px 0 0}"""
JS=r"""()=>{localStorage.clear();newGameReal('立浪');UI.view='keiko';render();
 const p=document.querySelector('.abgo');
 const A=p.outerHTML;const wrap=document.createElement('div');p.replaceWith(wrap);
 const mk=(btn,cls,p2,stop)=>{const d=document.createElement('div');d.innerHTML=A;const g=d.firstElementChild;const b=g.querySelector('.big');b.textContent=btn;if(cls)b.classList.add(cls);
   const rt=g.querySelector('.rt');rt.insertAdjacentHTML('afterend',p2+(stop||''));return g;};
 wrap.insertAdjacentHTML('beforeend','<div class="smpl">例 1:親が ▶▶ を押したところ(子はまだ)</div>');
 wrap.appendChild(mk('✓ 準備できた(次の場所まで)・取り消す','mprd','<div class="p2"><span><b>二人相撲</b></span><span>立浪部屋(親・あなた):<span class="ok">● 次の場所まで</span></span><span>高砂部屋(子):<span class="wt">… まだ選んでいません</span></span><span style="flex-basis:100%;opacity:.8;font-size:12px">ふたりとも ▶▶ を選ぶと、親の iPad が次の場所までまとめて進めます。子が「1 週間を過ごす」を選んだら、短いほうに合わせて 1 週だけ進みます。</span></div>'));
 wrap.insertAdjacentHTML('beforeend','<div class="smpl">例 2:子の部屋に決めることが出て、ふたりとも止まったところ</div>');
 wrap.appendChild(mk('▶▶ 続きから進める','','<div class="p2"><span><b>二人相撲</b></span><span>立浪部屋(親・あなた):準備中</span><span>高砂部屋(子):<span class="wt">返事をしています…</span></span></div>','<div class="abstop"><b>稽古 第1週で止まりました:高砂部屋に決めることが出ました(けがの治療方針)。</b>高砂部屋が返事をしたら、もう一度ふたりで ▶▶ を押すと続きから進みます。</div>'));
 wrap.scrollIntoView({block:'start'});const pv=document.querySelector('.pvb');if(pv)pv.scrollTop-=60;else window.scrollBy(0,-60);}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820})
    pg.goto('file://'+f);pg.wait_for_timeout(800);pg.add_style_tag(content=CSS);pg.evaluate(JS);pg.wait_for_timeout(300)
    pg.evaluate("()=>{if(document.querySelector('#mdl.on'))closeM();}");pg.wait_for_timeout(200)
    pg.screenshot(path=out)
