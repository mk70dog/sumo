# v490 場所中は本場所の土地の近くの子にだけ会いに行ける(行くと徳が少し下がる)。v489 の「場所中は行けない」を置きかえる。patches/krn493_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=489;","const APPV=490;")
rep("const SAVE='sumoManager489',SAVE488","const SAVE='sumoManager490',SAVE489='sumoManager489',SAVE488")
rep("[SAVE488,SAVE487","[SAVE489,SAVE488,SAVE487")
rep("<title>sumo's world v489</title>","<title>sumo's world v490</title>")
rep(open('patches/krn492_ui.js',encoding='utf-8').read(),open('patches/krn493_ui.js',encoding='utf-8').read())
# 会話の不具合(ダルマさん 12-09「その子って誰?」):マネージャーが入門の話を一般的にしただけ(「入門の希望者が少なくて…」)なのに、
# 親方が「その子の稽古を、一度見に行きたいな。」と、決まった子がいるような返事をしていた。返事を「決まった子の話」と「一般の話」に分ける。
# また「○○君は身長 188cm…」「○○君のご両親は…」は新弟子の話と分からず、「あとで帳簿を見せてくれ」などが返っていた → 「君は・君の」も新弟子の話に。
rep("""else if(/新弟子|候補|入門|スカウト|中学|高校|監督さん/.test(ln))add('いい子がいたら、まず会ってみよう。','親御さんの話もよく聞いてきてくれ。','急がんでいい。合う子を探そう。','その子の稽古を、一度見に行きたいな。','縁があればうちに来てくれるだろう。');""",
"""else if(/新弟子|候補|入門|スカウト|中学|高校|監督さん|君(は|の)/.test(ln)){if(/君|の子\\(|候補の子|注目の子/.test(ln))add('親御さんの話もよく聞いてきてくれ。','その子の稽古を、一度見に行きたいな。','縁があればうちに来てくれるだろう。','焦らず、何度か会いに行こう。');else add('いい子がいたら、まず会ってみよう。','急がんでいい。合う子を探そう。','どこも苦しいな。地道に声をかけていこう。','学校や後援会とのつきあいを大事にしよう。');}""")
open(dst,'w',encoding='utf-8').write(s)
