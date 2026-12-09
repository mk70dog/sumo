# v500 Firebase だけの設定ファイル(patches/fb503_ui.js)。⚙ 設定「二人相撲の同期」に「Firebase の設定だけ書き出す・読み込む」の段を足す。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=499;","const APPV=500;")
rep("const SAVE='sumoManager499',SAVE498","const SAVE='sumoManager500',SAVE499='sumoManager499',SAVE498")
rep("[SAVE498,SAVE497","[SAVE499,SAVE498,SAVE497")
rep("<title>sumo's world v499</title>","<title>sumo's world v500</title>")
rep("""<div class="btns fbio"><button class="btn" onclick="gistExport()">設定ファイルに書き出す</button><label class="btn" style="cursor:pointer">設定ファイルから読み込む<input type="file" accept=".json,application/json" style="display:none" onchange="gistImportFile(this)"></label><span class="kaku" style="font-size:12px;opacity:.75">URL・キー・ルーム鍵・同期のしかたが入ったファイル(gsm_gist_settings.json)。鍵が入るので人に渡さないでください。</span></div>""",
    """<div class="btns fbio fbio1"><button class="btn" onclick="fbExport()">Firebase の設定だけ書き出す</button><label class="btn" style="cursor:pointer">Firebase の設定だけ読み込む<input type="file" accept=".json,application/json" style="display:none" onchange="fbImportFile(this)"></label><span class="kaku" style="font-size:12px;opacity:.75">データベースの URL・ウェブ API キー・ルーム鍵だけのファイル(gsm_firebase_settings.json)。</span></div>'+
 '<div class="btns fbio fbio2"><button class="btn" onclick="gistExport()">全部の設定を書き出す</button><label class="btn" style="cursor:pointer">全部の設定を読み込む<input type="file" accept=".json,application/json" style="display:none" onchange="gistImportFile(this)"></label><span class="kaku" style="font-size:12px;opacity:.75">Firebase の設定に、同期のしかた・GitHub の鍵も入ったファイル(gsm_gist_settings.json)。どちらも鍵が入るので人に渡さないでください。</span></div>""")
js=open('patches/fb503_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
