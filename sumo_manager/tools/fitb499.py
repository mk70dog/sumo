# v496 案 B:今回の絵(p219〜p238、横に広いカード)は左右を真ん中 85% だけ残して切る(腕が切れないように)。縦横比はそのまま幅 160。
from PIL import Image
def fitb(path, w=160, keep=.85):
    im = Image.open(path).convert('RGB'); W, H = im.size
    im = im.crop((int(W*.03), int(H*.02), int(W*.97), int(H*.98))); W, H = im.size
    nw = int(W * keep); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    return im.resize((w, round(w * H / nw)), Image.LANCZOS)
