# v449 アプリの名前を全部「It's a Sumo World」に(ダルマさん「どちらも変える」)
# ・不具合の報告・設定の見出し・読み込みの知らせの字
# ・GitHub の Gist の説明:新しく作るものは「It's a Sumo World 二人相撲」「…二人相撲(データ)」「…保存データ」「…不具合の報告」
#   探すときは前の名前(Grand Sumo Manager …)のものも見つける(前の版で作った二人相撲・預けた保存データを使い続けられる)
# ・ホーム画面のアイコンの名前(apple-mobile-web-app-title)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=448;", "const APPV=449;")
rep("const SAVE='sumoManager448',SAVE447", "const SAVE='sumoManager449',SAVE448='sumoManager448',SAVE447")
rep('[SAVE447,SAVE446,SAVE445', '[SAVE448,SAVE447,SAVE446,SAVE445')
rep("<title>It's a Sumo World v448", "<title>It's a Sumo World v449")
rep('<meta name="apple-mobile-web-app-title" content="sumo manager">', '<meta name="apple-mobile-web-app-title" content="It&#39;s a Sumo World">')
rep("const L=['# Grand Sumo Manager 不具合の報告'", "const L=['# It\\'s a Sumo World 不具合の報告'")
rep('<div class="st-h">Grand Sumo Manager</div>', '<div class="st-h">It&#39;s a Sumo World</div>')
rep("このファイルは Grand Sumo Manager の保存データではないようです", "このファイルは It\\'s a Sumo World の保存データではないようです")
# 二人相撲:作る
rep("body:JSON.stringify({description:'Grand Sumo Manager 二人相撲',public:false", "body:JSON.stringify({description:'It\\'s a Sumo World 二人相撲',public:false")
rep("ghNew('Grand Sumo Manager 二人相撲(データ)'", "ghNew('It\\'s a Sumo World 二人相撲(データ)'", 2)
rep("ghNew('Grand Sumo Manager 二人相撲',rest)", "ghNew('It\\'s a Sumo World 二人相撲',rest)")
# 二人相撲:探す(前の名前も)
rep("g.description==='Grand Sumo Manager 二人相撲'&&", "(g.description==='It\\'s a Sumo World 二人相撲'||g.description==='Grand Sumo Manager 二人相撲')&&", 2)
# 保存データの預け場所
rep("const DESC='Grand Sumo Manager 保存データ',MAX=10;", "const DESC='It\\'s a Sumo World 保存データ',DESC0='Grand Sumo Manager 保存データ',MAX=10;")
rep("const g=L.find(x=>x.description===DESC);", "const g=L.find(x=>x.description===DESC)||L.find(x=>x.description===DESC0);")
# 不具合の報告の Gist(番号で覚えているので、新しく作るときだけ)
rep("body:JSON.stringify({description:'Grand Sumo Manager 不具合の報告',public:false", "body:JSON.stringify({description:'It\\'s a Sumo World 不具合の報告',public:false")
open(dst,'w',encoding='utf-8').write(s)
