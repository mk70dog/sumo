# 見本 wa419:経営タブ「前の場所のお金の出入り」の帯の色を和風に(ダルマさん 12-06「色を和風にする」)。4 通り。
import json
P={
'1':('伝統色(落ち着き)','山吹・藍・若竹・薄紅・柿・利休鼠',['#c89932','#3e62a0','#5f8f4e','#c0697e','#c8763c','#7d7a68']),
'2':('錦絵(あざやか)','金茶・紺青・萌黄・紅・橙・鼠',['#d4a43a','#2f4f9a','#7da64a','#c8384a','#e08a2e','#857f72']),
'3':('渋め(わび)','黄土・納戸・松葉・蘇芳・弁柄・灰汁',['#b8913f','#3b6378','#4f6b3a','#8e3b4a','#9a4a2e','#6e6a5c']),
'4':('藍のこい・うすい+金','金・藍・縹・浅葱・白茶・灰',['#c9a24a','#1f3d6e','#3f6fb8','#6fa3b8','#bfa77a','#6f6a60']),
}
IN=[['相撲部屋維持費・稽古場維持費',176],['協会からの力士養成費',154],['後援会の年会費・個人',116],['協会の役員報酬',60],['協会の助成金',60],['そのほか',64]]
OUT=[['ちゃんこの食費',125],['施設の維持費',48],['建物の修繕・税金',44],['水道光熱費',36],['九州場所の移動・荷物',32],['そのほか',72]]
def bars(L,pal):
    t=sum(x[1] for x in L)
    return '<div class="ksbar">'+''.join('<span style="width:%s%%;background:%s"></span>'%(x[1]/t*100,pal[i]) for i,x in enumerate(L))+'</div><div class="kslg">'+''.join('<span><i style="background:%s"></i>%s %d万円</span>'%(pal[i],x[0],x[1]) for i,x in enumerate(L))+'</div>'
h='''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>見本 wa419</title><style>
body{background:#0e0d0b;color:#e8dcc0;font-family:"Hiragino Maru Gothic ProN","Zen Maru Gothic",sans-serif;margin:16px}
.pn{border:1px solid #3a3226;border-radius:8px;background:#171512;padding:14px 18px;margin-bottom:14px}
h2{font-size:20px;margin:0 0 8px;border-left:5px solid #c9a24a;padding-left:10px}h2 small{font-size:13px;color:#a8987a;margin-left:10px}
.lab{font-size:13px;color:#a8987a;margin-top:8px}
.ksbar{display:flex;height:22px;border-radius:4px;overflow:hidden;margin:4px 0 2px}.ksbar span{display:block;height:100%}
.kslg{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:13px}.kslg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}
</style></head><body>'''
for k,(n,c,pal) in P.items():
    h+='<div class="pn"><h2>%s. %s<small>%s</small></h2><div class="lab">収入 630万円</div>%s<div class="lab">支出 357万円</div>%s</div>'%(k,n,c,bars(IN,pal),bars(OUT,pal))
open('samples/wa419.html','w',encoding='utf-8').write(h+'</body></html>')
