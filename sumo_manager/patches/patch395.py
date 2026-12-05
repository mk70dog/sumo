# v391 -> v392:親方・スタッフ・関係者 28 人の絵を、浮世絵風に描き直した絵に差し替える(ダルマさん 12-05「スタッフ 関係者の画像が漫画っぽいので浮世絵風に再度作成する」)
# 絵:data/src/staff395/s0K_N.jpg(第K回の N 番。依頼書 docs/gemini_staff395_all.txt、見本の束 samples/gem_style395.jpg)。並べ方は v287 の tools/mkpic287.py と同じ。
import sys, os, json, base64, io
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
def lit(name, end):
    i = s.index('const %s=' % name); j = s.index(end, i); return s[i:j+len(end)]
rep("const APPV=391;\nconst SAVE='sumoManager391',SAVE390", "const APPV=392;\nconst SAVE='sumoManager392',SAVE391='sumoManager391',SAVE390")
rep('[SAVE390,SAVE389', '[SAVE391,SAVE390,SAVE389')
rep('<title>Grand Sumo Manager v391', '<title>Grand Sumo Manager v392')
def P(k, n, w=240):
    im = Image.open(os.path.join(root, 'data/src/staff395/s0%d_%d.jpg' % (k, n))).convert('RGB'); h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS); bio = io.BytesIO(); im.save(bio, 'JPEG', quality=80, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
J = lambda o: json.dumps(o, ensure_ascii=False)
o = lit('FACE', '};'); F = json.loads(o[len('const FACE='):-1]); F['oy'] = [P(1,0), P(1,2), P(1,1), P(1,3)]; rep(o, 'const FACE=' + J(F) + ';')  # 丸眼鏡55・にこやか50・きびしい60・やせ58
o = lit('OKIMG', '];'); rep(o, 'const OKIMG=' + J([P(2,0), P(2,1)]) + ';')
o = lit('STF', '};'); rep(o, 'const STF=' + J({'ura': [P(3,1), P(3,2), P(3,3), P(4,0)], 'mg': [P(2,2), P(2,3), P(3,0)],
    'tm': [P(5,1), P(5,2), P(5,3), P(6,0)], 'kai': [P(6,1), P(6,2), P(6,3), P(7,0)], 'ki': P(7,1), 'sh': P(7,2)}) + ';')
o = lit('TRIMG', '};'); rep(o, 'const TRIMG=' + J({'gym': P(4,1), 'mental': P(4,2), 'diet': P(4,3), 'clinic': P(5,0), 'doc': P(7,3)}) + ';')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
