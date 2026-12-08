# v461 力士タブの帯を細く+ざんばら髪の新しい絵(ジェミニ。依頼書 docs/gemini_rkban460.txt。ダルマさん「さっきの方で実施」)
#      v460 の四股名の目印 class を sk → skn に(もとからある .sk(関取の札・.pn3.sk)とぶつかっていた)
import sys,base64
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=460;", "const APPV=461;")
rep("const SAVE='sumoManager460',SAVE459", "const SAVE='sumoManager461',SAVE460='sumoManager460',SAVE459")
rep('[SAVE459,SAVE458,SAVE457', '[SAVE460,SAVE459,SAVE458,SAVE457')
rep("<title>It's a Sumo World v460", "<title>It's a Sumo World v461")
rep("const SKIP='.sk,.bz3,","const SKIP='.skn,.bz3,")
rep("sp.className='sk'","sp.className='skn'")
rep("n.classList.contains('sk')","n.classList.contains('skn')")
rep("<style>.sk{font-family:PottaBZ","<style>.skn{font-family:PottaBZ")
rep(".rkban{display:block;width:100%;height:clamp(110px,17vw,190px);object-fit:cover;object-position:center 58%;",".rkban{display:block;width:100%;height:clamp(80px,11vw,125px);object-fit:cover;object-position:center 62%;")
i=s.find("window.RKBAN='data:image/jpeg;base64,");j=s.find("'",i+len("window.RKBAN='"))
NEW=base64.b64encode(open('/tmp/t459/rkban461.jpg','rb').read()).decode()
s=s[:i]+"window.RKBAN='data:image/jpeg;base64,"+NEW+s[j:]
open(dst,'w',encoding='utf-8').write(s)
