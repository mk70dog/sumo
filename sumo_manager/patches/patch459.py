# v456 二人相撲の本場所(v455)の赤を藍色に(ダルマさん「赤を藍色に変える」、明日の取組の写真を見て)
# 選んでいるボタンは v418 と同じ「藍の地+金の字」(rgb(18,32,58)・#f6d77a・枠 #3f6fb8)。部屋対決の枠・札・説明の行・得点板の札・結果の箱・場所の締めの欄・数え下げの数字も藍に。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=455;", "const APPV=456;")
rep("const SAVE='sumoManager455',SAVE454", "const SAVE='sumoManager456',SAVE455='sumoManager455',SAVE454")
rep('[SAVE454,SAVE453,SAVE452', '[SAVE455,SAVE454,SAVE453,SAVE452')
rep("<title>It's a Sumo World v455", "<title>It's a Sumo World v456")
rep(".tpq .btn.on,.tpband .btn.on{background:#b3261e!important;color:#fff!important;border-color:#b3261e!important}",
    ".tpq .btn.on,.tpband .btn.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}")
rep(".br.tpvs{border:2px solid #b3261e!important;box-shadow:0 0 0 1px rgba(179,38,30,.35)}", ".br.tpvs{border:2px solid #3f6fb8!important;box-shadow:0 0 0 1px rgba(63,111,184,.35)}")
rep(".tpband .lb{display:inline-block;background:#b3261e;color:#fff;", ".tpband .lb{display:inline-block;background:#1f3a6b;color:#f6d77a;border:1px solid #3f6fb8;")
rep(".tphint{font-size:12px;color:#f0a090;border-left:3px solid #b3261e;", ".tphint{font-size:12px;color:#9cc4ee;border-left:3px solid #3f6fb8;")
rep(".tpc.r{border-color:#e8806a;color:#f0a090}", ".tpc.r{border-color:#3f6fb8;color:#9cc4ee;background:rgba(31,58,107,.35)}")
rep(".tpt{border:2px solid #b3261e;border-radius:8px;padding:6px 10px;background:linear-gradient(90deg,rgba(179,38,30,.25),rgba(31,61,110,.25));",
    ".tpt{border:2px solid #3f6fb8;border-radius:8px;padding:6px 10px;background:linear-gradient(90deg,rgba(31,58,107,.45),rgba(18,32,58,.35));")
rep(".tpt .lb{display:inline-block;background:#b3261e;color:#fff;", ".tpt .lb{display:inline-block;background:#1f3a6b;color:#f6d77a;border:1px solid #3f6fb8;")
rep(".tpe{border:2px solid #b3261e;", ".tpe{border:2px solid #3f6fb8;")
rep(".mpwb b{font:bold 56px serif;color:#b3261e;", ".mpwb b{font:bold 56px serif;color:#9cc4ee;")
rep("'<div class=\"tphint\">赤い枠は<b>部屋対決</b>","'<div class=\"tphint\">藍の枠は<b>部屋対決</b>")
open(dst,'w',encoding='utf-8').write(s)
