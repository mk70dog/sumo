# v440 タニマチ・後援会長・記者・商店街の人の絵 20 人(data/staff440.json + patches/st443_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=439;\nconst SAVE='sumoManager439',SAVE438", "const APPV=440;\nconst SAVE='sumoManager440',SAVE439='sumoManager439',SAVE438")
rep('[SAVE438,SAVE437', '[SAVE439,SAVE438,SAVE437')
rep('<title>Grand Sumo Manager v439', '<title>Grand Sumo Manager v440')
js=open('patches/st443_ui.js',encoding='utf-8').read().replace('__ST5__',open('data/staff440.json',encoding='utf-8').read())
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
