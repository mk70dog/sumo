# 見本 ama1〜ama3:アマチュア大会の結果で、新弟子の候補にいる人をわかりやすく(ダルマさん 2026-12-09)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];outdir=sys.argv[2]
CSS=r"""
.am{font:13px/1.6 var(--kaku,sans-serif)}
.am .cand{display:inline-block;background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 7px;font-weight:bold;cursor:pointer}
.am .cand:after{content:' ▶';font-size:10px}
.am .gray{opacity:.55}
.am .lg{display:flex;gap:14px;font-size:12px;opacity:.85;margin:2px 0 6px}
.am .tg{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.am .tc{border:1px solid #6b5a33;border-radius:8px;background:rgba(20,16,12,.6);padding:6px 8px}
.am .tc h4{margin:0 0 4px;font:bold 14px var(--min,serif);color:#f3e7c9}.am .tc h4 small{font:12px var(--kaku);opacity:.7;margin-left:6px}
.am .row{display:flex;align-items:center;gap:8px;padding:3px 4px;border-radius:5px}
.am .row .pl{width:44px;flex:none;font-size:12px;color:#bfae86}
.am .row.c{background:rgba(224,180,74,.18);box-shadow:inset 3px 0 0 #e0b44a}
.am .row.c b{color:#f3e7c9}.am .row .sp{flex:1}
.am .go{border:1px solid #e0b44a;border-radius:12px;padding:1px 8px;font-size:12px;color:#e0b44a;white-space:nowrap}
.am .fd{font-size:11px;background:#7a1d10;color:#fff;border-radius:8px;padding:0 6px}
.am .ban{border:1px solid #e0b44a;border-radius:10px;padding:8px 10px;background:rgba(224,180,74,.1);margin-bottom:8px}
.am .ban .hd{font:bold 15px var(--min,serif);color:#f3e7c9;margin-bottom:6px}
.am .chips{display:flex;flex-wrap:wrap;gap:6px}
.am .chip{border:1px solid #c9a24a;border-radius:16px;padding:3px 10px;background:#1a1611;cursor:pointer}
.am .chip b{color:#f3e7c9}.am .chip small{color:#e0b44a;margin-left:4px}
"""
PRE=r"""()=>{
window.__pn=new Set(G.pros.map(p=>p.n));
window.__parse=s=>{const m=s.match(/^(\S+) (.+)\((.+)\)$/);return m?{pl:m[1],n:m[2],s:m[3]}:{pl:'',n:s,s:''};};
window.__fd=n=>{const p=G.pros.find(x=>x.n===n);return p&&p.ama?(p.ama==='MS'?'幕下付出':'三段目付出'):'';};
}"""
A1=r"""()=>{amaPanel=function(){const L=(G.amaRes||[]).slice(0,4);
 return '<h3>アマチュア大会</h3><div class="am"><div class="lg"><span><span class="cand">名前</span> = 新弟子の候補にいる(押すと札へ)</span><span class="gray">うすい名前 = 候補にいない</span></div>'+
 L.map(x=>'<div style="margin:4px 0"><b>'+esc(x.t)+'</b>('+bname(x.b)+'のあと):'+x.top.slice(0,4).map(s=>{const a=__parse(s);return __pn.has(a.n)?a.pl+' <span class="cand">'+esc(a.n)+'</span>('+esc(a.s)+')':'<span class="gray">'+esc(s)+'</span>';}).join('・')+'</div>').join('')+'</div>';};render();}"""
A2=r"""()=>{amaPanel=function(){const L=(G.amaRes||[]).slice(0,4);
 return '<h3>アマチュア大会</h3><div class="am"><div class="tg">'+L.map(x=>{const rows=x.top.slice(0,4).map(s=>{const a=__parse(s);const c=__pn.has(a.n);const fd=c?__fd(a.n):'';
   return '<div class="row'+(c?' c':'')+'"><span class="pl">'+esc(a.pl)+'</span>'+(c?'<b>'+esc(a.n)+'</b>':'<span class="gray">'+esc(a.n)+'</span>')+'<span class="'+(c?'':'gray')+'" style="font-size:12px">'+esc(a.s)+'</span><span class="sp"></span>'+(fd?'<span class="fd">'+fd+'</span>':'')+(c?'<span class="go">候補にいる ▶ 札へ</span>':'')+'</div>';}).join('');
  const n=x.top.slice(0,4).filter(s=>__pn.has(__parse(s).n)).length;
  return '<div class="tc"><h4>'+esc(x.t)+'<small>'+bname(x.b)+'のあと・候補 '+n+' 人</small></h4>'+rows+'</div>';}).join('')+'</div></div>';};render();}"""
A3=r"""()=>{amaPanel=function(){const L=(G.amaRes||[]).slice(0,4);const best={};
 L.slice().reverse().forEach(x=>x.top.slice(0,4).forEach(s=>{const a=__parse(s);if(__pn.has(a.n))best[a.n]=(best[a.n]?best[a.n]+'・':'')+x.t.replace('全国','').replace('相撲','').replace('選手権','').replace('国民スポーツ大会 ','国スポ').replace('(インターハイ)','').replace('高校','インターハイ')+' '+a.pl;}));
 const ks=Object.keys(best);
 return '<h3>アマチュア大会</h3><div class="am"><div class="ban"><div class="hd">大会で上位の人のうち、新弟子の候補にいるのは '+ks.length+' 人</div><div class="chips">'+ks.map(n=>'<span class="chip"><b>'+esc(n)+'</b><small>'+esc(best[n])+'</small>'+(__fd(n)?' <span class="fd">'+__fd(n)+'</span>':'')+' ▶</span>').join('')+'</div></div>'+
 '<details><summary style="cursor:pointer;font-size:12px;opacity:.8">大会の結果をすべて見る(4 大会)</summary>'+L.map(x=>'<div style="margin:4px 0"><b>'+esc(x.t)+'</b>:'+x.top.slice(0,4).map(esc).join('・')+'</div>').join('')+'</details></div>';};render();}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,A in enumerate([A1,A2,A3],1):
        pg=b.new_page(viewport={'width':1180,'height':820})
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("""()=>{localStorage.clear();Math.random=(function(){let s=7;return function(){s=(s*16807)%2147483647;return (s-1)/2147483646;}})();newGameReal('立浪');doWeek();const b0=G.bnum;
          for(const k of [4,5,6]){G.bnum=k+6*Math.ceil(b0/6);amaBasho();}G.bnum=b0;
          /* 見本:上位でも候補にいない人を作る(ほかの部屋が先に取った体) */
          G.pros=G.pros.filter((p,i)=>!(p.src==='大会で注目'&&i%3===0));UI.view='scout';render();}""")
        pg.add_style_tag(content=CSS);pg.evaluate(PRE);pg.evaluate(A);pg.wait_for_timeout(300)
        pg.evaluate("()=>{const h=[...document.querySelectorAll('h3')].find(e=>e.textContent==='アマチュア大会');h.scrollIntoView({block:'start'});const p=document.querySelector('.pvb');if(p)p.scrollTop-=120;else window.scrollBy(0,-120);}")
        pg.wait_for_timeout(300);pg.screenshot(path=f'{outdir}/ama{i}.png');pg.close()
