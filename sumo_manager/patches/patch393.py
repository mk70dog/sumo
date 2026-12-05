# v389 -> v390:新弟子に会いに行く費用を行き先で変える(ダルマさん 12-05「会いにいく 金額は同じ？」→ 案 →「実施」)
# いままではどこでも 3 万円。往復の運賃(2026 年 秋〜冬の相場。羽田〜新千歳 1〜3 万円台、羽田〜那覇 2〜5 万円台、東京〜ウランバートル 6〜8 万円、
# 東京〜サンパウロ 21〜42 万円)に、宿・手みやげ・現地の移動を足した額(推定)。
#   国内(北海道・沖縄のほか)3 万円 / 北海道・沖縄 8 万円 / モンゴル・中国・韓国・台湾・フィリピン 12 万円 / ハワイ・グアム 15 万円 /
#   そのほかの外国 25 万円 / ブラジルなど南米 45 万円
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=389;\nconst SAVE='sumoManager389',SAVE388", "const APPV=390;\nconst SAVE='sumoManager390',SAVE389='sumoManager389',SAVE388")
rep('[SAVE388,SAVE387', '[SAVE389,SAVE388,SAVE387')
rep('<title>Grand Sumo Manager v389', '<title>Grand Sumo Manager v390')
rep("function prVc(p){", "/* v390 会いに行く費用(万円。運賃+宿・手みやげの推定) */\nfunction vCost(p){const r=p&&p.r;if(!r)return 3;const h=String(r.home||'');if(r.fr){if(/ブラジル|アルゼンチン|ペルー|チリ|パラグアイ|ボリビア/.test(h))return 45;if(/モンゴル|中国|韓国|台湾|フィリピン|香港/.test(h))return 12;if(/ハワイ|グアム/.test(h))return 15;return 25;}return /北海道|沖縄/.test(h)?8:3;}\nfunction prVc(p){")
rep("if(G.money<3)return '資金が足りません。';G.money-=3;p.vc=", "if(G.money<vCost(p))return '資金が足りません。';G.money-=vCost(p);p.vc=")
rep("if(p.lastV===vWk()||G.money<3)return tp0(cid,who);", "if(p.lastV===vWk()||G.money<vCost(p))return tp0(cid,who);")
rep("(p.lastV===vWk()||G.money<3?'disabled':'')", "(p.lastV===vWk()||G.money<vCost(p)?'disabled':'')")
rep("'会いに行く(3万円)'", "'会いに行く('+vCost(p)+'万円)'")
rep("G.money<3?'<div class=\"vwhy\">お金が足りません(3 万円かかります)</div>'", "G.money<vCost(p)?'<div class=\"vwhy\">お金が足りません('+vCost(p)+' 万円かかります)</div>'")
rep("<li><b>会いに行く</b>(3 万円):", "<li><b>会いに行く</b>(国内 3 万円・北海道と沖縄 8 万円・外国 12〜45 万円。運賃と宿の推定):")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
