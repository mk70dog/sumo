# v488 ①力士の窓「能力」に「この 1 年の伸び(場所ごと)」(見本 C、ダルマさん 12-09「実施」)。patches/kby490_ui.js
# ②横綱になる年齢を実際に近づける(ダルマさん 12-09「実施」)。ゲームの横綱は平均 28.9 歳・後の横綱の新入幕 23.0 歳・入門 19.1 歳で、40 人中 13 人が大卒だった。
#   実際:横綱 35 人の平均 26.4 歳、後の横綱の新入幕 20.8 歳、1958 年以降の横綱 28 人は中卒 19・高卒 8・大卒 1、新弟子の半分ほどは中卒(出典は引き継ぎ資料)。
#   ・よその部屋の新弟子の学歴:中学 17→30、高校 38→36、大学 28→18(社会人・海外・未経験はそのまま)。
#   ・伸びしろ(上限までの幅):中学 5〜12→6〜14、高校 4〜10→5〜11、大学 3〜8→3〜7。まれな大物(+3〜6)の確率 一律 2.5% → 中学 6%・高校 4.5%・海外 3%・未経験 2%・大学 0.8%・社会人 0.5%。
#   ・年齢の伸び:16 歳未満 0.6→0.8、16〜20 歳 1→1.35(若いうちに体ができてぐんと伸びる)。数字はすべて推定。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=487;","const APPV=488;")
rep("const SAVE='sumoManager487',SAVE486","const SAVE='sumoManager488',SAVE487='sumoManager487',SAVE486")
rep("[SAVE486,SAVE485","[SAVE487,SAVE486,SAVE485")
rep("<title>sumo's world v487</title>","<title>sumo's world v488</title>")
rep("const KIND={中学:{age:[15,15],T:[2.5,4.5],rm:[5,12],c:1},高校:{age:[18,18],T:[3.5,6],rm:[4,10],c:1.1},大学:{age:[22,22],T:[7,10.8],rm:[3,8],c:1.5},",
    "const KIND={中学:{age:[15,15],T:[2.5,4.5],rm:[6,14],c:1},高校:{age:[18,18],T:[3.5,6],rm:[5,11],c:1.1},大学:{age:[22,22],T:[7,10.8],rm:[3,7],c:1.5},")
rep("function roomOf(K){return R(K.rm[0],K.rm[1])+(Math.random()<.25?R(1,4):0)+(Math.random()<.025?R(3,6):0);}",
    "/* v488 まれな大物の確率を学歴ごとに(若く入るほど大物が多い。推定) */const KGP={中学:.06,高校:.045,大学:.008,社会人:.005,海外:.03,未経験:.02};function roomOf(K){let gp=.025;for(const k in KGP)if(KIND[k]===K)gp=KGP[k];return R(K.rm[0],K.rm[1])+(Math.random()<.25?R(1,4):0)+(Math.random()<gp?R(3,6):0);}")
rep("let kd=wpick([['中学',17],['高校',38],['大学',28],['社会人',3],['海外',FRW],['未経験',6]]);",
    "let kd=wpick([['中学',30],['高校',36],['大学',18],['社会人',3],['海外',FRW],['未経験',6]]);")
rep("function ageF(r){const g=GT[r.gt],a=r.age;if(a<g.s)return .6;if(a<g.e)return 1;",
    "function ageF(r){const g=GT[r.gt],a=r.age;if(a<g.s)return .8;if(a<21&&a<g.e)return 1.35;if(a<g.e)return 1;")
js=open('patches/kby490_ui.js',encoding='utf-8').read().replace('v487 案:','v488:').replace('(見本 C。ダルマさん「3」)','(見本 C。ダルマさん 12-09「実施」)')
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
