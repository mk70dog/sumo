# v429 二人相撲:相手の部屋がまだ会いに行っていない新弟子に「取り合い:○○部屋も通っています」と出るのを直す
# 原因:rivals() は相手の候補の一覧に同じ子がいるだけで「取り合い」にしていた(候補は両方の部屋に同じ子が出る)。
# 直し:画面に出すのは、相手が 1 回以上会いに行った(nVis>0)か、勧誘中(trOff)のときだけ。勧誘の決着(trResolve)は今までどおり。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=428;\nconst SAVE='sumoManager428',SAVE427", "const APPV=429;\nconst SAVE='sumoManager429',SAVE428='sumoManager428',SAVE427")
rep('[SAVE427,SAVE426', '[SAVE428,SAVE427,SAVE426')
rep('<title>Grand Sumo Manager v428', '<title>Grand Sumo Manager v429')
rep("const LVN=['まだ','顔見知り','通って少し','打ち解けた'];\nfunction cards(){",
    "const LVN=['まだ','顔見知り','通って少し','打ち解けた'];\nconst rivSeen=p=>rivals(p).filter(x=>nVis(x.q)>0||x.q.trOff);/* v429 相手が会いに行った子だけ */\nfunction cards(){")
rep("const p=pOfCard(c);if(!p)return;const R=rivals(p);", "const p=pOfCard(c);if(!p)return;const R=rivSeen(p);")
rep("function boxHTML(p){const R=rivals(p);", "function boxHTML(p){const R=rivSeen(p);")
open(dst,'w',encoding='utf-8').write(s)
