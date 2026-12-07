# v447 ① iPad(944x630 など)で上の帯が右にはみ出し「弟子」が切れる ② 「今日の結果」の注目選手の札を自動の★の力士にも ③ 不具合の報告の「保存データ 0 KB」
# ① 横幅 900〜1100px だけ、上の帯の字と間を少し詰め、「アプリを更新(v…)」を「更新」に。1 段のまま。
# ② oshiCards が oshiIds(自分で選んだ人だけ)を見ていた → oshiL(★がなければ部屋でいちばん上の力士)に。
# ③ 版を新しくした直後は、データがまだ前の版の名前(sumoManagerNNN)で残っていて、次に保存するまで今の版の名前が空 → 0 KB と出ていた。
#    データは消えていない。報告と設定の「保存データ」で、今の版が空なら前の版の保存の大きさを出し、そのことを書き添える。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=446;", "const APPV=447;")
rep("const SAVE='sumoManager446',SAVE445", "const SAVE='sumoManager447',SAVE446='sumoManager446',SAVE445")
rep('[SAVE445,SAVE444,SAVE443', '[SAVE446,SAVE445,SAVE444,SAVE443')
rep('<title>Grand Sumo Manager v446', '<title>Grand Sumo Manager v447')
# ②
rep("const ids=(typeof oshiIds==='function'?oshiIds():[]).filter(id=>G.R[id]&&G.R[id].h===ME());",
    "const ids=(typeof oshiL==='function'?oshiL().map(r=>r&&r.id):(typeof oshiIds==='function'?oshiIds():[])).filter(id=>id!=null&&G.R[id]&&G.R[id].h===ME());/* v447 自動の★も */")
# ③
rep("return (localStorage.getItem(SAVE)||'').length;}catch(e){return -1;}", "return svLen();}catch(e){return -1;}")
rep("return (localStorage.getItem(SAVE)||'').length;}catch(e){return 0;}", "return svLen();}catch(e){return 0;}",2)
rep("(sv/1024).toFixed(0)+' KB'", "(sv/1024).toFixed(0)+' KB'+svNote()")
css="""<style id="hd450">@media (min-width:900px) and (max-width:1100px){
body #hdr .stat{gap:7px!important;font-size:11.5px!important}
body #hdr .stat b{font-size:13.5px!important;margin-left:2px!important}
body #hdr .stat .g{width:26px!important}
body #hdr .hbtns{gap:4px!important}
body #hdr .hbtns button{padding-left:6px!important;padding-right:6px!important;font-size:12px!important}
body #hdr .hupd .hu1{display:none!important}body #hdr .hupd .hu2{display:inline!important}
body #hdr .cal{font-size:12.5px!important;padding:2px 7px!important}
body #hdr .row{gap:6px!important}
body #hdr .title{min-width:0;overflow:hidden;flex-shrink:9}}</style>"""
js="""function svKey(){try{if(localStorage.getItem(SAVE))return SAVE;let b=null,bn=-1;for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);const m=/^sumoManager(\\d+)$/.exec(k||'');if(m&&+m[1]>bn&&localStorage.getItem(k)){bn=+m[1];b=k;}}return b;}catch(e){return null;}}
function svLen(){const k=svKey();try{return k?(localStorage.getItem(k)||'').length:0;}catch(e){return 0;}}
function svNote(){const k=svKey();if(!k)return '(まだ保存されていません)';if(k===SAVE)return '';return '(前の版の保存 '+k+'。次に進めるか「保存」を押すと今の版へ移ります)';}"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'\n<script>/* v447 保存データの大きさ */'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
