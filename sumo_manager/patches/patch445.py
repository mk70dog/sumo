# v442 マネージャー 10 人・1 枚だけだった人 14 人の絵(data/staff442.json + patches/st445_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=441;\nconst SAVE='sumoManager441',SAVE440", "const APPV=442;\nconst SAVE='sumoManager442',SAVE441='sumoManager441',SAVE440")
rep('[SAVE440,SAVE439', '[SAVE441,SAVE440,SAVE439')
rep('<title>Grand Sumo Manager v441', '<title>Grand Sumo Manager v442')
js=open('patches/st445_ui.js',encoding='utf-8').read().replace('__ST7__',open('data/staff442.json',encoding='utf-8').read())
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
