# v448 タイトルを「It's a Sumo World」に(見本 A:金の太字 3 段)、下の字を「力士育成 × 部屋経営」に(ダルマさん 2026-12-07「1」)
# ブラウザのタブの名前も変える。不具合の報告・二人相撲の Gist の名前(Grand Sumo Manager …)は、データを探す目印なので変えない。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=447;", "const APPV=448;")
rep("const SAVE='sumoManager447',SAVE446", "const SAVE='sumoManager448',SAVE447='sumoManager447',SAVE446")
rep('[SAVE446,SAVE445,SAVE444', '[SAVE447,SAVE446,SAVE445,SAVE444')
rep('<title>Grand Sumo Manager v447', "<title>It's a Sumo World v448")
rep('<div class="logo"><b>sumo</b><i>相撲部屋経営 × 力士育成</i></div>',
    '<div class="logo lgA"><b class="tA1">It&#39;s a</b><b class="tA2">SUMO</b><b class="tA3">WORLD</b><i>力士育成 × 部屋経営</i></div>',2)
css="""<style id="tt451">.logo.lgA b.tA1{font-size:22px!important;letter-spacing:.08em;line-height:1.1!important}
.logo.lgA b.tA2{font-size:68px!important;line-height:.95!important}
.logo.lgA b.tA3{font-size:33px!important;letter-spacing:.2em;line-height:1.05!important;margin-top:2px}
@media(min-width:701px) and (max-width:1000px){.logo.lgA b.tA1{font-size:18px!important}.logo.lgA b.tA2{font-size:52px!important}.logo.lgA b.tA3{font-size:25px!important}}
@media(max-width:700px){.logo.lgA b.tA1{font-size:18px!important}.logo.lgA b.tA2{font-size:54px!important}.logo.lgA b.tA3{font-size:26px!important}}</style>"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
