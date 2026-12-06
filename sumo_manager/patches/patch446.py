# v443 本場所タブのいちばん上に「注目の選手」の帯(今日の結果・明日の取組・取組なし)。patches/os446_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=442;\nconst SAVE='sumoManager442',SAVE441", "const APPV=443;\nconst SAVE='sumoManager443',SAVE442='sumoManager442',SAVE441")
rep('[SAVE441,SAVE440', '[SAVE442,SAVE441,SAVE440')
rep('<title>Grand Sumo Manager v442', '<title>Grand Sumo Manager v443')
css=('<style>.osband{padding:10px 12px!important}.osbt{color:#e7b94a;font-weight:800;font-size:15px;margin-bottom:8px}.osbt .mute{font-weight:400;font-size:12px;margin-left:10px}'
 '.osbg{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:8px}.osbc{border:1px solid #4a3c26;border-radius:10px;background:#211b13;padding:8px 10px}'
 '.osbh{display:flex;gap:10px;align-items:center}.osbh img{width:36px;height:54px;object-fit:cover;object-position:center top;border-radius:4px;border:1px solid #8a7040}.osbh b{font-size:17px}'
 '.osbs{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}.osb{display:inline-block;font-size:13px;font-weight:700;padding:3px 10px;border-radius:12px;line-height:1.5}'
 '.osb.today{background:#c9a24a;color:#1d1a16;cursor:pointer}.osb.today.hidr{background:#5a4820;color:#f2d27a}.osb.tom{background:#1d3a66;color:#cfe3ff;border:1px solid #5d8ed0;cursor:pointer}.osb.tom small{font-weight:400;margin-left:2px}'
 '.osb.off{background:transparent;color:#8a7d66;border:1px dashed #5a4c36;font-weight:400}.osbn{font-style:normal;font-size:11px;background:#c9a24a;color:#1d1a16;border-radius:9px;padding:0 6px;margin-left:5px;font-weight:700}</style>')
js=open('patches/os446_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
