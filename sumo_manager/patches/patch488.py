# v485 素質の段の区切りをそろえる(テスト中に見つけた食いちがい → ダルマさん「わかりやすく説明して」→「実施」)。
# 候補の札など(v89 gradeOf(数字))は S 16〜・A 13.5〜・B 11〜・C 8.5〜。見守りの名簿(v365 gradeOf(候補)・v366 grade)だけ S 16・A 14.5・B 13・C 11.5 で、同じ子が札で B・名簿で C になっていた。名簿も候補の札の区切りにそろえる。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=484;","const APPV=485;")
rep("const SAVE='sumoManager484',SAVE483","const SAVE='sumoManager485',SAVE484='sumoManager484',SAVE483")
rep("[SAVE483,SAVE482","[SAVE484,SAVE483,SAVE482")
rep("<title>sumo's world v484</title>","<title>sumo's world v485</title>")
rep("e>=16?'S':e>=14.5?'A':e>=13?'B':e>=11.5?'C':'D'","e>=16?'S':e>=13.5?'A':e>=11?'B':e>=8.5?'C':'D'",2)
open(dst,'w',encoding='utf-8').write(s)
