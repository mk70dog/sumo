# v441 管理栄養士・後援会長の絵 8 人(data/staff441.json + patches/st444_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=440;\nconst SAVE='sumoManager440',SAVE439", "const APPV=441;\nconst SAVE='sumoManager441',SAVE440='sumoManager440',SAVE439")
rep('[SAVE439,SAVE438', '[SAVE440,SAVE439,SAVE438')
rep('<title>Grand Sumo Manager v440', '<title>Grand Sumo Manager v441')
js=open('patches/st444_ui.js',encoding='utf-8').read().replace('__ST6__',open('data/staff441.json',encoding='utf-8').read())
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
