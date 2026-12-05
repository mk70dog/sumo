# v401 -> v402:おまかせを親方の指導力で・立ち合いを 8 種類に(ダルマさん「実施」12-05)
# 仕組みは patches/ta405_core.js、画面は patches/ta405_ui.js。取組の計算(fight)の 3 か所を書きかえる。数字はすべて推定
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=401;\nconst SAVE='sumoManager401',SAVE400", "const APPV=402;\nconst SAVE='sumoManager402',SAVE401='sumoManager401',SAVE400")
rep('[SAVE400,SAVE399', '[SAVE401,SAVE400,SAVE399')
rep('<title>Grand Sumo Manager v401', '<title>Grand Sumo Manager v402')
# 立ち合いの点に立ち合いの種類の強さ(taMod)
rep("const TA=(r,t)=>E(r,'tac')*.45+E(r,'exp')*.35+E(r,'str')*.2+wfOf(r)*.6+(t.ta==='張'?-.6:0);\n const d0=TA(A,tac[0])-TA(B,tac[1]);",
    "const TA=(r,t,o)=>E(r,'tac')*.45+E(r,'exp')*.35+E(r,'str')*.2+wfOf(r)*.6+(typeof taMod==='function'?taMod(r,t,o):(t.ta==='張'?-.6:0));\n const d0=TA(A,tac[0],tac[1])-TA(B,tac[1],tac[0]);")
# 実況
rep("if(nar){[0,1].forEach(i=>{if(tac[i].ta==='張')N(S[i].n+'が張り差しにいく。');});",
    "if(nar){[0,1].forEach(i=>{const T={張:'が張り差しにいく。',真:'が頭から激しくぶちかます。',諸:'がもろ手で突き放しにいく。',喉:'がのど輪で起こしにいく。',上:'がかち上げで当たりを止めにいく。',組:'が立ち合いからまわしを取りにいく。',受:'が受けて立つ。'}[tac[i].ta];if(T&&(tac[i].ta!=='真'||Math.random()<.5))N(S[i].n+T);});")
# ぶちかましははたきに弱い
rep(" V({e:'tachi',p});\n", " V({e:'tachi',p});\n if(typeof taRisk==='function'){const q=taRisk(S,tac,p);if(q){N(S[q.w].n+'が体を開いて、'+S[1-q.w].n+'の頭を落とす。'+q.k+'。');return fin(q.w,q.k);}}\n")
# 受けて立つと変化に強い
rep("+(Y.a.tac>13?.25:0)-1.85-hc*.45);", "+(Y.a.tac>13?.25:0)-1.85-hc*.45-(tac[y].ta==='受'?.9:0));")
# 明日の一番(勝ち目の試算と作戦の説明)にも新しい立ち合い
rep("const TN={任:'おまかせ',真:'真っ向から',張:'張り差しで組みに行く',O:'押しに徹する',Y:'四つに組む',変:'変化'};",
    "const TN={任:'おまかせ',真:'ぶちかまし(頭から当たる)',諸:'もろ手突きで突き放す',喉:'のど輪で起こす',上:'かち上げで止める',張:'張り差しで組みに行く',組:'まわしを取りに行く',受:'受けて立つ',O:'押しに徹する',Y:'四つに組む',変:'変化'};")
rep("const TD={任:'本人のいつもの相撲',真:'正面から当たる',","const TD={任:'本人のいつもの相撲',真:'当たりがいちばん強い。頭を下げるので、はたきに弱い',諸:'相手を起こして突き放す。懐に入られると弱い',喉:'相手の上体を起こす。外れると前に落ちやすい',上:'相手の当たりを止める。外れると脇が空く。横綱・大関は批判されやすい',組:'得意の形になりやすい。当たり負けしやすい',受:'相手を見て対応する。はたき・変化に強いが、先手を取られやすい',")
rep("const TT={任:['任','任'],真:['真','任'],張:['張','Y'],O:['任','O'],Y:['任','Y'],変:['変','任']};","const TT={任:['任','任'],真:['真','任'],諸:['諸','O'],喉:['喉','O'],上:['上','任'],張:['張','Y'],組:['組','Y'],受:['受','任'],O:['任','O'],Y:['任','Y'],変:['変','任']};window.TT=TT;window.TN=TN;")
rep("let best='任';['真','張','O','Y'].forEach(t=>{","let best='任';['真','諸','喉','上','張','組','受','O','Y'].forEach(t=>{")
core = open(os.path.join(here, 'ta405_core.js'), encoding='utf-8').read()
ui = open(os.path.join(here, 'ta405_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + core + '</script><script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
