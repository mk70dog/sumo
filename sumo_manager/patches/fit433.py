# v430 架空の力士の絵:横に広い絵は左右を切って 160×356、細い絵は切らず・うめず・引きのばさず、元の縦横比のまま幅 160(縦が長くなる)
from PIL import Image
def fit(path, w=160, h=356):
    im = Image.open(path).convert('RGB'); W, H = im.size
    im = im.crop((int(W*.03), int(H*.02), int(W*.97), int(H*.98))); W, H = im.size
    if W / H > w / h:
        nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
        return im.resize((w, h), Image.LANCZOS)
    return im.resize((w, round(w * H / W)), Image.LANCZOS)
