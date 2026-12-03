# v347 -> v348:①二人相撲で「場所を終えて」の部屋の成績・収支を、その画面の部屋の分だけにする(子に親の成績が出ていた)。
# ②記録の「勝負」の欄が白くて読めない(ダルマさん「白くて見えない」)のを、暗い地に明るい字にする。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=347;\nconst SAVE='sumoManager347',SAVE346", "const APPV=348;\nconst SAVE='sumoManager348',SAVE347='sumoManager347',SAVE346")
rep('[SAVE346,SAVE345', '[SAVE347,SAVE346,SAVE345')
rep('<title>Grand Sumo Manager v347', '<title>Grand Sumo Manager v348')
# ① 場所の終わりのまとめ(G.last)は 1 つで、own に両方の部屋の力士、fin は親の部屋の分だけが入っていた
rep("if(!G.P||G.PA===0)sum.fin=F;", "if(!G.P||G.PA===0)sum.fin=F;sum.finP=sum.finP||{};sum.finP[ME()]=F;")
rep("}else if(G.phase==='post'){\n  const L=G.last;let R=", "}else if(G.phase==='post'){\n  const L=lastMine();let R=")
rep("function bashoEndModal(){\n const L=G.last;if(!L)return;", "function bashoEndModal(){\n const L=lastMine();if(!L)return;")
rep("+' 人。今場所の収支 <b>'+(L.fin.net>=0?'+':'')+man(L.fin.net)+'</b>。</p>", "+' 人。'+(L.fin?'今場所の収支 <b>'+(L.fin.net>=0?'+':'')+man(L.fin.net)+'</b>。':'')+'</p>")
rep("function finance(B,sum){", """/* v348 二人相撲:場所のまとめから、いま見ている部屋の分だけを取り出す(一人のときはそのまま) */
function lastMine(){const L=G.last;if(!L||!G.P||G.P.length<2)return L;const m=ME();
 return Object.assign({},L,{own:(L.own||[]).filter(o=>o.h==null?m===G.P[0].h:o.h===m),fin:(L.finP&&L.finP[m])||(m===G.P[0].h?L.fin:null)});}
function finance(B,sum){""")
# ② 勝負の欄
rep(".sbc{border:2px solid var(--ai);border-radius:10px;padding:12px;margin:10px 0;background:#fffc}",
    ".sbc{border:2px solid var(--ai);border-radius:10px;padding:12px;margin:10px 0;background:#15110d;color:#efe4cc}.sbc h3,.sbc h4{color:#f3e7c9}.sbc .mute{color:#b8ab92!important}")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
