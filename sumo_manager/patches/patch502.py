# v499 二人相撲の同期の欄に、設定ファイルの書き出し・読み込みのボタン(ダルマさん「二人相撲の同期の設定 ファイルにてインポート エクスポートを追加」)。
# 中身はいまの設定ファイル(gsm_gist_settings、v352〜。Firebase の URL・キー・ルーム鍵・同期のしかた・GitHub の鍵)と同じ。前は下の「GitHub の鍵」の欄にしかボタンがなかった。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=498;","const APPV=499;")
rep("const SAVE='sumoManager498',SAVE497","const SAVE='sumoManager499',SAVE498='sumoManager498',SAVE497")
rep("[SAVE497,SAVE496","[SAVE498,SAVE497,SAVE496")
rep("<title>sumo's world v498</title>","<title>sumo's world v499</title>")
rep("""テスト(書いて読む)</button><span class="fbst">'+st+'</span></div></div>'""",
    """テスト(書いて読む)</button><span class="fbst">'+st+'</span></div>'+
 '<div class="btns fbio"><button class="btn" onclick="gistExport()">設定ファイルに書き出す</button><label class="btn" style="cursor:pointer">設定ファイルから読み込む<input type="file" accept=".json,application/json" style="display:none" onchange="gistImportFile(this)"></label><span class="kaku" style="font-size:12px;opacity:.75">URL・キー・ルーム鍵・同期のしかたが入ったファイル(gsm_gist_settings.json)。鍵が入るので人に渡さないでください。</span></div></div>'""")
open(dst,'w',encoding='utf-8').write(s)
