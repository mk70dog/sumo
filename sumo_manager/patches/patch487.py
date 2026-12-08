# v484 素質の見立てを幅のある段で(ダルマさん「目利きの報告はA〜Cとかもある?」→ 札は段 1 つ・窓は「A〜C」で食いちがう → 「直す」)。
# 見立ての幅(数字の上と下)が 2 つ以上の段にまたがるときは「B〜D」のように出す(会うたびに幅が狭まり、1 つの段におさまれば「B」)。
# 候補の札・会いに行った知らせの窓(2 回目から)・見立ての記録の表・見守りの名簿の札。矢印(上がった/下がった)は今までどおり真ん中の値で比べる。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=483;","const APPV=484;")
rep("const SAVE='sumoManager483',SAVE482","const SAVE='sumoManager484',SAVE483='sumoManager483',SAVE482")
rep("[SAVE482,SAVE481","[SAVE483,SAVE482,SAVE481")
rep("<title>sumo's world v483</title>","<title>sumo's world v484</title>")
# 候補の札
rep("""'<b class="kin" style="font-size:17px">'+gradeOf(p.ep)+'</b> <span class="mute">('+f1(Math.max(1,plo))""",
    """'<b class="kin" style="font-size:17px">'+(()=>{const a=gradeOf(Math.min(20,phi)),b=gradeOf(Math.max(1,plo));return a===b?a:a+'〜'+b;})()+'</b> <span class="mute">('+f1(Math.max(1,plo))""")
# 会いに行った知らせの窓(2 回目から)
i=s.index("function vrGrade(cur,prev,first,d){");j=s.index("function vrBar(",i)
f=s[i:j]
f2=f.replace("cur.rg=first?rg:cur.g;","cur.rg=rg;")
f2=f2.replace("{big:cur.g+' <span class=\"vrup\">","{big:rg+' <span class=\"vrup\">").replace("{big:cur.g+' <span class=\"vrdn\">","{big:rg+' <span class=\"vrdn\">")
f2=f2.replace("' → <em>'+cur.g+'</em>","' → <em>'+rg+'</em>").replace("{big:cur.g,t:(prg!==cur.g?","{big:rg,t:(prg!==rg?").replace("'<em>'+cur.g+'</em> のまま'","'<em>'+rg+'</em> のまま'")
assert f2.count('cur.g')==0, f2
s=s[:i]+f2+s[j:]
# 見立ての記録の表
rep("""'<b class="kin">'+v.g+'</b>'+(d>0?""","""'<b class="kin">'+(gradeOf(v.phi)===gradeOf(v.plo)?v.g:gradeOf(v.phi)+'〜'+gradeOf(v.plo))+'</b>'+(d>0?""")
# 見守りの名簿の札
rep("g=m.nosee?'不明':grade(p)","g=m.nosee?'不明':(p.ep==null?'':(()=>{const e=p.err||0,a=grade({ep:Math.min(20,p.ep+e)}),b=grade({ep:Math.max(1,p.ep-e)});return a===b?a:a+'〜'+b;})())")
rep("sp.className='gk g'+g;","sp.className='gk g'+g.charAt(0)+(g.length>1?' gw':'');")
open(dst,'w',encoding='utf-8').write(s)
