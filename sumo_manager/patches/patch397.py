# v393 -> v394:新弟子に会いに行ったときの知らせを作り直す(見本 vr397、ダルマさん「実施」12-05)
# ・はじめて会ったときは「素質:C(変わらず)」と出さず、等級の幅(例 B〜C)を「はじめて見た見立て」で。うわさと並べる。
# ・2 回目からは「見立てが絞れてきた/前より良く見えた/物足りなく見えた/印象は変わらず」と幅の棒(前の幅は点線)。
# ・ひとことは「目についたところ+気になるところ+先の見通し」を何通りもの文から選ぶ(体の大きさ・海外・のびしろ・ほかの部屋の関心・等級で変わる。同じ候補に同じ文は続けない)。
# ・見た人の口ぶり:親方=言い切る/部屋付き親方=親方に話す/マネージャー=ていねい、目利き 10 未満は自信なさげ。
# 文の中身は patches/vr397_core.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=393;\nconst SAVE='sumoManager393',SAVE392", "const APPV=394;\nconst SAVE='sumoManager394',SAVE393='sumoManager393',SAVE392")
rep('[SAVE392,SAVE391', '[SAVE393,SAVE392,SAVE391')
rep('<title>Grand Sumo Manager v393', '<title>Grand Sumo Manager v394')
core = open(os.path.join(here, 'vr397_core.js'), encoding='utf-8').read()
# 前回との違いの知らせ → 新しい窓の中身
a = s.index('/* 前回との違いの知らせ */'); b = s.index('p.vNew=G.wn;UI.vRes={n:p.n,L:L};') + len('p.vNew=G.wn;UI.vRes={n:p.n,L:L};')
assert s.count('/* 前回との違いの知らせ */') == 1 and b > a and b - a < 1500
new = r"""/* v394 会いに行った知らせ(見本 vr397) */
 const first=!!prev.first;cur.note=vrSay(p,V,cur,prev,first,d);const GRD=vrGrade(cur,prev,first,d);
 const nth=p.vlog.filter(v=>!v.first).length;const rl=V.k==='oy'?'親方':((G.staff||[]).find(s=>String(s.sid)===String(V.k))||{}).role==='co'?'部屋付き親方':'マネージャー';
 const wn=V.k==='oy'?'親方':rl==='部屋付き親方'?String(V.n).replace(/^元・/,'')+'親方':V.n;
 const ii=p.int>=40?'強い':p.int>=20?'ある':'弱い';
 let H='<div class="vrgr"><b>'+GRD.big+'</b><div class="t">'+GRD.t+(first&&p.src?'<br><span class="mute">うわさ('+esc(String(p.src).split(/[:：]/)[0])+')'+(typeof prRumor==='function'?':'+esc(prRumor(p).split('」')[0]+'」'):'')+'</span>':'')+vrBar(cur,prev,first)+'</div></div>';
 H+='<div class="vrsay"><div class="who"><span>'+esc(wn.charAt(0))+'</span>'+esc(wn)+'</div><div class="q">'+esc(cur.note)+'</div></div>';
 if(!st0&&cur.st)H+='<div class="vrnew">新しくわかった:取り口は <b>'+esc(cur.st)+'</b></div>';
 if(!per0&&cur.per)H+='<div class="vrnew">新しくわかった:性格は <b>'+esc(cur.per)+'</b></div>';
 if(first)H+='<div class="vrhint">もう一度見れば、見立ての幅がせまくなります。</div>';
 else if((V.mk||8)<10)H+='<div class="vrhint">目利きの高い人に見てもらうと、見立てが確かになります。</div>';
 H+='<div class="vrsm">今の力 '+cur.lo+'〜'+cur.hi+(first?'':'(前は '+prev.lo+'〜'+prev.hi+')')+'/ほかの部屋の関心:'+ii+'<br>見た人:'+esc(wn)+(rl!=='親方'?'('+rl+')':'')+'・目利き '+Math.round(V.mk)+'・見方は'+biasW(b)+(oyTxt?'<br>'+esc(oyTxt):'')+(V.k==='oy'?'<br>今週は親方が部屋を空けるので、全員の稽古の伸びが少し下がり、自分で見る注目選手は 1 人になります。':'')+'</div>';
 const sub=first?esc([p.kind,p.age?p.age+'歳':'',p.r&&p.r.home].filter(Boolean).join('・'))+'・はじめて':nth+' 回目';
 p.vNew=G.wn;UI.vRes={n:p.n,sub:sub,H:H};"""
s = s[:a] + new + s[b:]
rep("""const dt0=doTrack;doTrack=function(cid){UI.vRes=null;dt0(cid);if(UI.vRes){const x=UI.vRes;UI.vRes=null;
 openM('<h2>'+esc(x.n)+'に会いに行きました</h2><div class="kaku vdf">'+x.L.map(t=>'<div>'+esc(t)+'</div>').join('')+'</div>""",
 """const dt0=doTrack;doTrack=function(cid){UI.vRes=null;dt0(cid);if(UI.vRes){const x=UI.vRes;UI.vRes=null;
 openM('<h2>'+esc(x.n)+'に会いに行きました <small class="mute" style="font-size:12px;font-weight:400">'+x.sub+'</small></h2><div class="vrw">'+x.H+'</div>""")
# 文の関数は会いに行く処理の前に置く
rep('/* 見に行った人のひとこと(目についたところ) */', core + '\n/* 見に行った人のひとこと(目についたところ) */')
css = '<style>.vrgr{display:flex;align-items:center;gap:12px;background:#0e0b07;border:1px solid #3a2f20;border-radius:10px;padding:8px 12px;margin-bottom:8px}.vrgr>b{font:900 30px/1 "Hiragino Mincho ProN",serif;color:#f3c64a;min-width:74px;text-align:center;white-space:nowrap}.vrgr .t{font-size:13px;line-height:1.5;flex:1}.vrgr .t em{font-style:normal;color:#f3c64a;font-weight:700}.vrup{color:#7fd08a}.vrdn{color:#ff9a80}.vrbar{position:relative;height:8px;background:#2a2218;border-radius:4px;margin-top:5px;max-width:240px}.vrbar i{position:absolute;top:0;bottom:0;background:#c9a24a;border-radius:4px}.vrbar u{position:absolute;top:-2px;bottom:-2px;border:1px dashed #8a7a5a;border-radius:4px}.vrsay{display:flex;gap:10px;margin:8px 0}.vrsay .who{flex:none;width:56px;text-align:center;font-size:11px;color:#8a7a5a;line-height:1.3}.vrsay .who span{display:block;width:44px;height:44px;margin:0 auto 2px;border-radius:50%;background:#3a2f20;border:2px solid #c9a24a;font:700 18px/40px serif;color:#f3c64a}.vrsay .q{background:#f3ead8;color:#1d1a16;border-radius:10px;padding:8px 12px;font:15px/1.6 "Hiragino Mincho ProN",serif;position:relative}.vrsay .q:before{content:"";position:absolute;left:-7px;top:16px;border:7px solid transparent;border-right-color:#f3ead8;border-left:0}.vrnew{font-size:13px;margin:4px 0}.vrnew b{color:#f3c64a}.vrhint{margin-top:8px;padding:6px 10px;border-left:3px solid #c9a24a;background:#1f1810;font-size:13px}.vrsm{font-size:12px;color:#a8987a;margin-top:6px;line-height:1.6}</style>'
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
