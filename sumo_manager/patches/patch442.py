# v439 スタッフの絵を増やす(80 人。data/staff438.json + patches/st442_ui.js)
import sys,json
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=438;\nconst SAVE='sumoManager438',SAVE437", "const APPV=439;\nconst SAVE='sumoManager439',SAVE438='sumoManager438',SAVE437")
rep('[SAVE437,SAVE436', '[SAVE438,SAVE437,SAVE436')
rep('<title>Grand Sumo Manager v438', '<title>Grand Sumo Manager v439')
rep("const img=(typeof TRIMG!=='undefined'&&TRIMG[k])?'<img src=\"'+TRIMG[k]+'\" alt=\"\">':", "const _ti=(typeof conPI==='function'&&conPI(k,cur&&cur.k))||(typeof TRIMG!=='undefined'&&TRIMG[k]);const img=_ti?'<img src=\"'+_ti+'\" alt=\"\">':")
rep("<span class=\"ck\"></span><span>'+esc(x.n)", "<span class=\"ck\"></span>'+(typeof cpImg==='function'?cpImg(k,x.k):'')+'<span>'+esc(x.n)")
rep("'<img class=\"kmi\" src=\"'+TRIMG[p.trk]+'\" alt=\"\">'", "'<img class=\"kmi\" src=\"'+((typeof conPI==='function'&&conPI(p.trk))||TRIMG[p.trk])+'\" alt=\"\">'")
rep("f=()=>TRIMG.doc", "f=()=>((typeof conPI==='function'&&conPI('doc'))||TRIMG.doc)")
rep("src=\"'+TRIMG.doc+'\" alt=\"\">'", "src=\"'+((typeof conPI==='function'&&conPI('doc'))||TRIMG.doc)+'\" alt=\"\">'")
rep("'部屋付きの床山':()=>STF.ura[2],'一門の呼出':()=>STF.ura[1]", "'部屋付きの床山':()=>(window.st4Pic?st4Pic('toko'):STF.ura[2]),'一門の呼出':()=>(window.st4Pic?st4Pic('yobi'):STF.ura[1])")
js=open('patches/st442_ui.js',encoding='utf-8').read().replace('__ST4__',open('data/staff438.json',encoding='utf-8').read())
css='<style>#conpn .cnp button .cpi{width:30px;height:46px;object-fit:cover;object-position:center top;border-radius:4px;flex:none;border:1px solid #4a3c26}.st4i{width:22px;height:34px;object-fit:cover;object-position:center top;border-radius:3px;vertical-align:middle;margin-right:6px}</style>'
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
