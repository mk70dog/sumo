# ゲームの本体に入っている挿絵を一覧にする(ダルマさん「使用している挿絵の表示」12-05)。
# usage: python3 tools/mkgallery.py sumo_manager_v383.html → samples/gallery_v383.html(小さくした絵の一覧。どの入れ物〈変数〉の何番目か付き)
import re, sys, base64, io, bisect, collections, html
from PIL import Image
src = sys.argv[1]; s = open(src, encoding='utf-8').read()
decl = [(m.start(), m.group(2)) for m in re.finditer(r'\b(const|let|var)\s+([A-Za-z_$][\w$]*)\s*=', s)]
pos = [d[0] for d in decl]
NAME0 = {'FACE':'力士の顔(架空・浮世絵風)','FACE2':'新弟子の顔(ジェミニ)','VARI':'成長の 6 枚','STF':'裏方・人物','SCENE':'場面','SKIMG':'背景(スキン)','TRIMG':'稽古','GENR':'場面(ジャンル)','PIMG':'本物の力士','PIMGO':'本物の親方','OKIMG':'おかみさん','HB_IMG':'部屋の絵','X':'力士の札の絵(X)'}
NAME = {'FACE':'架空の力士(古い絵・時期ごと)','FACE2':'架空の力士(新しい絵・時期ごと)','X':'架空の力士(追加分)','VARI':'成長の 6 枚(12 人)','STF':'裏方・人物','SCENE':'場面','SKIMG':'背景','TRIMG':'稽古','GENR':'場面(ジャンル)','PIMGO':'本物の親方','OKIMG':'おかみさん','HB_IMG':'部屋の絵','REAL':'本物の力士・親方(四股名つき)','UI':'画面の背景・アイコン'}
STG = {'zb':'ざんばら','cm':'ちょんまげ','oi':'大銀杏','ks':'化粧まわし','kesho':'化粧まわし','zbx':'ざんばら'}
G = collections.OrderedDict(); n = 0
for m in re.finditer(r'data:image/(jpeg|png|webp|gif);base64,([A-Za-z0-9+/=]+)', s):
    i = m.start(); j = bisect.bisect_right(pos, i) - 1; var = decl[j][1] if j >= 0 else '?'
    ctx = s[max(0, i-80):i]; k = re.findall(r'["\']?([^"\'\s,{:\[]{1,30})["\']?\s*:\s*["\']?$', ctx); key = k[-1] if k else ''
    if var in ('FACE', 'FACE2', 'X'):
        q = s.rfind('": [', 0, i); kk = re.findall(r'"([a-z]+)": \[$', s[max(0, q-12):q+4]); key = STG.get(kk[-1], kk[-1]) if kk else ''
    elif var not in NAME and re.match(r'^[\u3040-\u9fff々ノヶ]+$', key or ''): var = 'REAL'
    elif var not in NAME: var = 'UI'; key = ''
    try:
        im = Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGB'); w, h = im.size
        im.thumbnail((160, 200)); b = io.BytesIO(); im.save(b, 'JPEG', quality=70)
        G.setdefault(var, []).append((key, '%d×%d' % (w, h), base64.b64encode(b.getvalue()).decode())); n += 1
    except Exception: pass
out = ['<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>使用している挿絵 %s</title><style>body{background:#16130f;color:#e8dcc0;font-family:sans-serif;margin:16px}h1{font-size:20px}h2{font-size:16px;color:#e8c46a;border-bottom:1px solid #c9a24a55;padding-bottom:4px;margin-top:26px}.g{display:flex;flex-wrap:wrap;gap:8px}figure{margin:0;width:120px;text-align:center;font-size:11px}figure img{max-width:120px;max-height:170px;border-radius:6px;border:1px solid #ffffff22;background:#2a241c}figcaption{opacity:.8;word-break:break-all}nav a{color:#e8c46a;margin-right:10px;font-size:13px}</style></head><body>' % html.escape(src)]
out.append('<h1>使用している挿絵(%s・%d 枚)</h1><nav>' % (html.escape(src), n) + ''.join('<a href="#%s">%s(%d)</a>' % (v, html.escape(NAME.get(v, v)), len(L)) for v, L in sorted(G.items(), key=lambda x: -len(x[1]))) + '</nav>')
for v, L in sorted(G.items(), key=lambda x: -len(x[1])):
    out.append('<h2 id="%s">%s <small>(%s・%d 枚)</small></h2><div class="g">' % (v, html.escape(NAME.get(v, v)), v, len(L)))
    out += ['<figure><img loading="lazy" src="data:image/jpeg;base64,%s"><figcaption>%s<br>%s</figcaption></figure>' % (b, html.escape(k), d) for k, d, b in L]
    out.append('</div>')
out.append('</body></html>')
dst = 'samples/gallery_%s' % src.replace('sumo_manager_', '')
open(dst, 'w', encoding='utf-8').write(''.join(out)); print(dst, n, sum(len(x) for x in out)//1024, 'KB')
