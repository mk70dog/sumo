# v482 新弟子の候補の札で、はじめて会いに行ったのに「↑ Dから上がった」と出る不具合を直す(ダルマさん「素質C Dから上がったとあるが見に行ったのは1回。元々?だった」)。
# 原因:札の矢印は見立ての記録の最後の 2 つを比べていた。1 つ目は「はじめの情報」(会う前のうわさ。札では素質「?」と隠していた)なのに、その中の D と比べていた。
# ダルマさん「素質?から不明に変更」:会う前の素質の「?」を「不明」に(候補の札・見立ての記録・見守りの名簿・まとめの行)。
# 直し:1 つ前が「はじめの情報」なら矢印を出さず「はじめて見た」。見立ての記録の表でも、はじめの情報の素質は「?」(うわさだけ)にして矢印を付けない。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=481;","const APPV=482;")
rep("const SAVE='sumoManager481',SAVE480","const SAVE='sumoManager482',SAVE481='sumoManager481',SAVE480")
rep("[SAVE480,SAVE479","[SAVE481,SAVE480,SAVE479")
rep("<title>sumo's world v481</title>","<title>sumo's world v482</title>")
rep("const tag=dd>0?'<span class=\"vtg vup\">↑ '+a.g+'から上がった</span>'",
    "const tag=a.first?'<span class=\"vtg vnw\">はじめて見た</span>':dd>0?'<span class=\"vtg vup\">↑ '+a.g+'から上がった</span>'")
rep("const rows=V.map((v,i)=>{const pv=i?V[i-1]:null;const d=pv?gi(pv.g)-gi(v.g):0;",
    "const rows=V.map((v,i)=>{const pv=i?V[i-1]:null;const d=pv&&!pv.first?gi(pv.g)-gi(v.g):0;")
rep("'</td><td><b class=\"kin\">'+v.g+'</b>'+(d>0?' <span class=\"vup\">↑</span>':d<0?' <span class=\"vdn\">↓</span>':'')+'<br><span class=\"mute\">'+v.plo+'〜'+v.phi+'</span></td>",
    "'</td><td>'+(v.first?'<b class=\"kin\">不明</b><br><span class=\"mute\">うわさだけ</span>':'<b class=\"kin\">'+v.g+'</b>'+(d>0?' <span class=\"vup\">↑</span>':d<0?' <span class=\"vdn\">↓</span>':'')+'<br><span class=\"mute\">'+v.plo+'〜'+v.phi+'</span>')+'</td>")
rep('<b class="kin" style="font-size:17px">?</b>','<b class="kin" style="font-size:17px">不明</b>')
rep("b.textContent=soB?soB.textContent:'?'","b.textContent=soB?soB.textContent:'不明'")
rep("const so=(msT('素質の見立て').match(/師匠\\s*([A-DS〜]+)/)||[])[1]||'?'","const so=(msT('素質の見立て').match(/師匠\\s*([A-DS〜]+)/)||[])[1]||'不明'")
rep("g=m.nosee?'?':grade(p)","g=m.nosee?'不明':grade(p)")
open(dst,'w',encoding='utf-8').write(s)
