# v345 -> v346:二人相撲の子が部屋を選ぶとき、札の一覧と詳しい説明(見本 samples/mpheya349_*)。勝負の形の欄の字を濃く。中身は patches/hp349_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=345;\nconst SAVE='sumoManager345',SAVE344", "const APPV=346;\nconst SAVE='sumoManager346',SAVE345='sumoManager345',SAVE344")
rep('[SAVE344,SAVE343', '[SAVE345,SAVE344,SAVE343')
rep('<title>Grand Sumo Manager v345', '<title>Grand Sumo Manager v346')
# 合言葉の廃止(ダルマさん「2人相撲で合言葉は廃止する」)。参加は「参加する」の一覧(同じ GitHub の鍵)だけ
import re as _re
_a=s.find("(code&&code!=='作成中'?'<span class=\"mpcode\">合言葉");_b=s.find("</button></span>':'')+",_a)
if _a<0 or _b<0: raise SystemExit('mpcode なし')
s=s[:_a]+s[_b+len("</button></span>':'')+"):]
rep("""相手の iPad で「二人相撲」→「合言葉で参加する」を押し、この合言葉を入れてもらいます(LINE などで送ってください)。</p><div class="code" style="word-break:break-all">'+esc(m.id)+'</div><button class="btn sm" onclick="mpCopy()">合言葉をコピー</button>""",
    """相手の iPad で「二人相撲」→「参加する」を押すと、一覧にこのゲームが出ます(2 台に同じ GitHub の鍵が入っていることが必要です)。</p>""")
rep("""+(UI.mpJoin?'<div class="mpkey"><label>合言葉</label><input id="mp_code" placeholder="親の画面に出ている合言葉"><button class="btn main" onclick="mpJoin()">参加する</button></div>':'')""", "")
rep('見つからないときは、親の画面の合言葉を入れてください', '見つからないときは、2 台に同じ GitHub の鍵が入っているか、親の iPad でゲームが開いているかを確かめてください', 2)
rep('合言葉が見つかりません', 'ゲームが見つかりません', 6)
rep('受け渡しの場所(Gist)が消されたか、合言葉がちがうようです。親の iPad の合言葉を確かめてください。', '受け渡しの場所(Gist)が消されたようです。子は「終了(トップへ)」から、ほかのゲームを選び直してください。')
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hp349_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
