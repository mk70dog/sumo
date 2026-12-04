# v380 -> v381:新弟子に会いに行くことのリアルさ(ダルマさん「実施」12-04)
# ① 会いに行かないと素質がわからない:一度も会っていない候補は 素質「?」と、情報をくれた人の「うわさ」。会うと幅つきの素質が出る(あとは今までどおり)。
# ② 1 週に会いに行ける数:親方 2・部屋付き親方 2・マネージャー 3(遠方は 2 回分)。選ぶ欄に「あと ○ 回」。
# ③ 部屋付き親方が会いに行った週は稽古の伸び −2%/人(最大 3 人)。マネージャーが会いに行った分だけ、その場所の事務・営業の効き目が下がる(1 回 3 割・遠方 6 割 を 6 週でならす)。数字は推定。
# ④ 部屋タブに「名札掛け」(不在は黒に裏返し)、稽古タブに「稽古が手薄」の帯。画面は patches/vq386_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=380;\nconst SAVE='sumoManager380',SAVE379", "const APPV=381;\nconst SAVE='sumoManager381',SAVE380='sumoManager380',SAVE379")
rep('[SAVE379,SAVE378', '[SAVE380,SAVE379,SAVE378')
rep('<title>Grand Sumo Manager v380', '<title>Grand Sumo Manager v381')
# ① 素質を隠す
rep("""<div>素質:<b class="kin" style="font-size:17px">'+gradeOf(p.ep)+'</b> <span class="mute">('+f1(Math.max(1,plo))+'〜'+f1(Math.min(20,phi))+')</span></div>'""",
    """<div>素質:'+(prSeen(p)?'<b class="kin" style="font-size:17px">'+gradeOf(p.ep)+'</b> <span class="mute">('+f1(Math.max(1,plo))+'〜'+f1(Math.min(20,phi))+')</span>':'<b class="kin" style="font-size:17px">?</b> <span class="mute">(会いに行くとわかります)</span><div class="uwasa">うわさ('+esc(String(p.src||'知り合い').split(/[:：]/)[0])+'):'+prRumor(p)+'</div>')+'</div>'""")
rep("function viewPros(p,meki){", """/* v381 会ったことがあるか(会いに行った・見守りの名簿から来た) */
function prSeen(p){return !!(p&&(p.seenV||(p.vlog&&p.vlog.length>=2)||p.mmFrom||p.lastV!=null));}
/* うわさ:情報をくれた人によって当たり具合がちがう(監督・大会・親方のつながりは確か、後援会や知り合いは大げさになりがち)。候補ごとに決まった言い方 */
function prRumor(p){let h=7;for(const c of String(p.cid||p.n))h=(h*31+c.charCodeAt(0))>>>0;const u=((h%1000)/1000-.5)*2;const sure=/監督|大会|親方|卒業/.test(p.src||'');
 const v=potOf(p.r)+u*(sure?1.5:3.2)+(sure?0:.8);const r=p.r;const big=r.ht>=185||r.w>=130;
 const t=v>=16?'「とんでもない子がいる。横綱になれる器だと言う人もいる」':v>=13.5?'「なかなかの素質らしい。ほかの部屋も気にしている」':v>=11?'「真面目でよく稽古する子だそうだ」':'「元気な子だが、相撲はまだこれからと聞く」';
 return t+(big?'「体が大きい」':'');}
function viewPros(p,meki){""")
# ③ 部屋付き親方の不在と週の終わりのリセット
rep("(1-.04*Math.min(3,G.tmp.away||0))", "(1-.04*Math.min(3,G.tmp.away||0))*(1-.02*Math.min(3,G.tmp.coAway||0))")
rep("scoutWeek(H0);G.tmp.away=0;", "scoutWeek(H0);G.tmp.away=0;G.tmp.coAway=0;G.tmp.awW={};")
rep("function mgEff(){const M=(G.staff||[]).filter(s=>s.role==='sc');M.forEach(s=>mgSpec(s,0));return {jim:M.reduce((t,s)=>t+Math.max(0,s.sk.jim-6),0),eig:M.reduce((t,s)=>t+(s.sk.eig-8),0),M:M};}",
    "function mgEff(){const M=(G.staff||[]).filter(s=>s.role==='sc');M.forEach(s=>mgSpec(s,0));const f=s=>1-Math.min(.9,(s.awBn===G.bnum?(s.awB||0):0)/6);/* v381 新弟子に会いに出た分だけ事務・営業が手薄 */return {jim:M.reduce((t,s)=>t+Math.max(0,s.sk.jim-6)*f(s),0),eig:M.reduce((t,s)=>t+(s.sk.eig-8)*f(s),0),M:M};}")
rep("const k=kotoba(p.r,cert,p.ep);", "if(!prSeen(p))return;/* v381 会うまで見立ての言葉も出さない */const k=kotoba(p.r,cert,p.ep);")
js = open(os.path.join(here, 'vq386_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<style>.uwasa{font-size:12px;color:#c9b28a;margin-top:2px}</style><script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
