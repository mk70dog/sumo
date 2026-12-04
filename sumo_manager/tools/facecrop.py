# 入門のころの絵(pNNN_1.jpg)から顔の四角を切り出す。髪の上端を探して、そこから正方形に切る。
from PIL import Image
def facecrop(path, size=96):
    im = Image.open(path).convert('RGB'); w, h = im.size; g = im.convert('L')
    x0, x1 = int(w*.25), int(w*.75); top = int(h*.08)
    for y in range(int(h*.07), int(h*.5)):
        if sum(1 for x in range(x0, x1) if g.getpixel((x, y)) < 90) >= 4: top = y; break
    s = int(w*.58); y0 = max(0, top-int(s*.08)); cx = w//2
    return im.crop((cx-s//2, y0, cx+s//2, y0+s)).resize((size, size), Image.LANCZOS)
