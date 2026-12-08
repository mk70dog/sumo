# v470 猛稽古・出稽古・連合稽古の釣り合い(効き目テスト fx470 の NG 3 つ。ダルマさん「123 全て実施」)
# 1 疲れの落ち方をなだらかに:これまで 疲れ 75 を超えると伸び ×0.6(急に落ちる)。→ 疲れ 70 までは ×1、70〜90 でだんだん下げて 90 以上は ×0.6。
#   (案では 60〜90 だったが、60〜70 の弟子はふだんの稽古でも多く、全体の伸びが下がりすぎるので 70〜90 にした。推定)
# 2 画面:強さを猛稽古にした弟子がいると稽古タブの上に「2〜3 週まで」の知らせ。疲れ 70 を超えた弟子の稽古の札に印。
# 3 出稽古:相手部屋の関取の数 s で 0.8+0.1×s(0.8〜1.3)→ 1.0+0.08×s(1.0〜1.4)。連合稽古の上乗せ 申し合いの 0.25 → 0.6。数字は推定。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=469;", "const APPV=470;")
rep("const SAVE='sumoManager469',SAVE468", "const SAVE='sumoManager470',SAVE469='sumoManager469',SAVE468")
rep('[SAVE468,SAVE467,SAVE466', '[SAVE469,SAVE468,SAVE467,SAVE466')
rep("<title>It's a Sumo World v469", "<title>It's a Sumo World v470")
rep("(r.fat>75?.6:1)","(r.fat>=90?.6:r.fat>70?1-.4*(r.fat-70)/20:1)")
rep("(.8+.1*Math.min(5,x.s))","(1+.08*Math.min(5,x.s))")
rep("gm*MENU['申'].w[k]*.25*H.cf","gm*MENU['申'].w[k]*.6*H.cf")
rep("</body>","""<style>/* v470 猛稽古の知らせ・疲れの印 */
.mknote{background:#1f1a12;border:1px solid #8a6a2a;border-left:4px solid #c9a24a;border-radius:8px;padding:8px 12px;margin:0 0 10px;font-size:13px;color:#eadcb8}
.mknote b{color:#f0c96a}
.ftw{display:inline-block;margin-top:3px;font-size:12px;color:#ffd9a0;background:#5a2a12;border-radius:6px;padding:1px 8px}
</style>
<script>/* v470 猛稽古の知らせ・疲れの印 */
(function(){
const k0=kcCard;kcCard=function(r){let h=k0.apply(this,arguments);try{if(r&&r.h===ME()&&!r.ret&&r.fat>70)h+='<div class="ftw">疲れ '+Math.round(r.fat)+':伸びが落ちています'+(r.fat>=90?'(6 割)':'')+'</div>';}catch(e){}return h;};
const kh0=keikoHTML;keikoHTML=function(){let h=kh0.apply(this,arguments);try{if(G.phase==='train'){const L=own().filter(r=>r.it===3&&!r.inj);
 if(L.length)h='<div class="mknote"><b>猛稽古</b>('+L.slice(0,4).map(r=>esc(r.n)).join('・')+(L.length>4?' ほか':'')+'):伸びは強めの 2 割増しですが、疲れが 2 倍たまり、けがは強めの 1.6 倍です。<b>2〜3 週まで</b>にして、疲れが 70 を超えたら軽めか休養を。疲れ 70 から伸びがだんだん落ち、90 で 6 割になります。</div>'+h;}}catch(e){}return h;};
})();
</script>
</body>""")
open(dst,'w',encoding='utf-8').write(s)
