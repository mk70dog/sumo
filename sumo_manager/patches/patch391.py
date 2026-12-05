# v387 -> v388:新弟子の札の「見に行った回数」が、まだ会いに行っていないのに 1 になる不具合(ダルマさん 12-05「まだ見に行っていないが 回数1になっている」)
# p.v は「見立ての細かさ」で、候補を知ったとき(紹介・うわさ・大会)にも 1 つ増える。会いに行った回数は別に p.vc で数える。
# 前の保存データ:会いに行ったことがなければ 0、あれば 見立ての記録の数 −1(少なくとも 1)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=387;\nconst SAVE='sumoManager387',SAVE386", "const APPV=388;\nconst SAVE='sumoManager388',SAVE387='sumoManager387',SAVE386")
rep('[SAVE386,SAVE385', '[SAVE387,SAVE386,SAVE385')
rep('<title>Grand Sumo Manager v387', '<title>Grand Sumo Manager v388')
rep("function prSeen(p){", "function prVc(p){if(!p)return 0;if(p.vc!=null)return p.vc;if(p.lastV==null&&!p.seenV)return 0;return Math.max(1,(p.vlog?p.vlog.length:p.v)-1);}\nfunction prSeen(p){")
rep("G.money-=3;p.lastV=vWk();viewPros(p,V.mk);", "G.money-=3;p.vc=prVc(p)+1;p.lastV=vWk();viewPros(p,V.mk);")
rep("見に行った回数 '+p.v+'</div>", "見に行った回数 '+prVc(p)+'</div>")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
