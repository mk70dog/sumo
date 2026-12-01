# v315 -> v316:新弟子の候補に「会いに行く」が、場所明けの第 1 週に押せないことがあったのを直す(ダルマさん iPad の写真「会いに行けない理由がわからない」→「実施」)。
# 原因:週の番号 G.wn は本場所の 15 日間と場所のあと(post)では進まない。そこで会いに行くと、次の稽古第 1 週も「今週はもう行った」になっていた。
# 直し方:会いに行った週の印を vWk() にする(稽古の週は G.wn、本場所・場所のあとは 'b'+G.wn)。押せないときはボタンの下に理由を出す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=315;\nconst SAVE='sumoManager315',SAVE314", "const APPV=316;\nconst SAVE='sumoManager316',SAVE315='sumoManager315',SAVE314")
rep('[SAVE314,SAVE313', '[SAVE315,SAVE314,SAVE313')
rep('<title>Grand Sumo Manager v315', '<title>Grand Sumo Manager v316')
rep("if(p.lastV===G.wn)return '今週はもう見に行きました。';", "if(p.lastV===vWk())return '今週はもう見に行きました。';")
rep("p.lastV=G.wn;", "p.lastV=vWk();")
rep("if(p.lastV===G.wn||G.money<3)return tp0(cid,who);", "if(p.lastV===vWk()||G.money<3)return tp0(cid,who);")
rep("(p.lastV===G.wn?'disabled':'')+' onclick=\"doTrack(\\''+p.cid+'\\')\">会いに行く(3万円)</button></div>'",
    "(p.lastV===vWk()||G.money<3?'disabled':'')+' onclick=\"doTrack(\\''+p.cid+'\\')\">'+(p.lastV===vWk()?'会いに行く(済)':'会いに行く(3万円)')+'</button></div>'+(p.lastV===vWk()?'<div class=\"vwhy\">'+(G.phase==='train'?'今週はもう会いに行きました(来週また行けます)':'この場所中はもう会いに行きました(場所明けにまた行けます)')+'</div>':G.money<3?'<div class=\"vwhy\">お金が足りません(3 万円かかります)</div>':'')")
rep('</body>\n</html>', "<script>/* v316 会いに行った週の印。本場所・場所のあとは G.wn が進まないので別の印にする */function vWk(){return G&&G.phase==='train'?G.wn:'b'+(G?G.wn:0);}</script><style>.vwhy{font-size:12px;color:#c98a4a;margin:2px 0 0}</style>\n</body>\n</html>")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
