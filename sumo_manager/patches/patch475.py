# v472 タイトルを「sumo's world」に(ダルマさん「タイトル sumo's world に変更 サンプル」→ 見本 sw1〜sw3 →「2」=小文字)
# スタート画面の題字・タブの名前・ホーム画面の名前・「ご案内」の画面。二人相撲や保存の Gist の説明(It's a Sumo World ...)は前の版と探し合うので変えない。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=471;","const APPV=472;")
rep("const SAVE='sumoManager471',SAVE470","const SAVE='sumoManager472',SAVE471='sumoManager471',SAVE470")
rep("[SAVE470,SAVE469","[SAVE471,SAVE470,SAVE469")
rep("<title>It's a Sumo World v471</title>","<title>sumo's world v472</title>")
rep('<meta name="apple-mobile-web-app-title" content="It&#39;s a Sumo World">','<meta name="apple-mobile-web-app-title" content="sumo&#39;s world">')
rep('<div class="st-h">It&#39;s a Sumo World</div>','<div class="st-h">sumo&#39;s world</div>')
rep('<div class="logo lgA"><b class="tA1">It&#39;s a</b><b class="tA2">SUMO</b><b class="tA3">WORLD</b>','<div class="logo lgA lgS"><b class="tA2">sumo&#39;s</b><b class="tA3">world</b>',2)
css='<style>/* v472 題字 sumo\'s world */.lgA.lgS .tA2{font-size:52px!important;letter-spacing:0!important;text-transform:none!important}.lgA.lgS .tA3{font-size:44px!important;letter-spacing:.02em!important;text-transform:none!important;margin-top:0!important}</style>'
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
