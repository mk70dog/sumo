# v438 新弟子の「本人が大事にしていること」を見やすく(ダルマさん「表示がわかりにくい サンプル3」→ 見本 tw1〜tw3 →「3」)。
# 会った回数を 1→2 の丸で見せ、1 回目は候補 2 つを「A か B」、2 回目は金色の札と、うちの部屋との合い具合の棒(◎=3・○=2・△=1)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=437;\nconst SAVE='sumoManager437',SAVE436", "const APPV=438;\nconst SAVE='sumoManager438',SAVE437='sumoManager437',SAVE436")
rep('[SAVE436,SAVE435', '[SAVE437,SAVE436,SAVE435')
rep('<title>Grand Sumo Manager v437', '<title>Grand Sumo Manager v438')
old_start="h+='<div class=\"trbox\"><h4>本人が大事にしていること</h4>"
i=s.index(old_start); j=s.index("</div></div>';",i)+len("</div></div>';")
old=s[i:j]
assert old.count('2 つにしぼれました(点線)')==1, old[:200]
new=("{const dot=(k,on)=>'<b class=\"'+(on?'on':'')+'\">'+k+'</b>';"
 "h+='<div class=\"trbox\"><h4>本人が大事にしていること</h4><div class=\"trst\">'+dot(1,n>=1)+'<i class=\"'+(n>=1?'on':'')+'\"></i>'+dot(2,n>=2)+'<span>'+(n===0?'会いに行くと、少しずつわかってきます':n===1?'会った回数 1/2・あと 1 回で決まる':'わかりました')+'</span></div>';"
 "if(n===1){const two=WANT.filter(x=>x[0]===w||x[0]===alt);h+='<div class=\"trch\"><span>'+two[0][1]+'</span><em>か</em><span>'+two[1][1]+'</span></div>';}"
 "else if(n>=2){const v=match(p);const L=v>=.66?3:v>=.33?2:1;h+='<div class=\"trgd\">'+wName(w)+'</div><div class=\"trmt\">うちの部屋との合い具合 <span class=\"bar\">'+[1,2,3].map(k=>'<i class=\"'+(k<=L?'f'+L:'')+'\"></i>').join('')+'</span><b class=\"l'+L+'\">'+mk(v)+' '+['','合わない','まあまあ','よく合う'][L]+'</b></div>';}"
 "h+='</div>';}")
s=s[:i]+new+s[j:]
rep("'.trw{display:flex;", "'.trst{display:flex;align-items:center;gap:6px;margin:2px 0 10px;font-size:13px;color:#8a9ab0}.trst b{width:24px;height:24px;border-radius:50%;border:2px solid #4a5a70;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:400;color:#8a9ab0}.trst b.on{background:#3d6ea8;border-color:#3d6ea8;color:#fff}.trst i{width:34px;height:2px;background:#4a5a70}.trst i.on{background:#3d6ea8}.trst span{margin-left:6px}'+"
 "'.trch{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.trch span{font-size:17px;padding:6px 14px;border-radius:22px;border:2px solid #9cc3f0;color:#e8f0fa;background:#13202e}.trch em{font-style:normal;color:#8a9ab0}'+"
 "'.trgd{display:inline-block;font-size:19px;font-weight:800;padding:6px 16px;border-radius:22px;background:#c9a24a;color:#1d1a16}'+"
 "'.trmt{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin-top:10px;font-size:13px;color:#cbd8e8}.trmt .bar{display:inline-flex;gap:4px}.trmt .bar i{width:44px;height:9px;border-radius:5px;background:#2a3648}.trmt .bar i.f3{background:#7fd18b}.trmt .bar i.f2{background:#e8c46a}.trmt .bar i.f1{background:#e07a6a}.trmt b.l3{color:#7fd18b}.trmt b.l2{color:#e8c46a}.trmt b.l1{color:#e07a6a}'+"
 "'.trw{display:flex;")
open(dst,'w',encoding='utf-8').write(s)
