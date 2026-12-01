# v289:本物の親方 26 人の和服・全身の絵(data/src/oy26/done/NN_名前.jpg)を幅 240 の JPEG にして data/oy289.json に。python3 tools/mkoy289.py
import json,base64,io,glob,os
from PIL import Image
out={}
for p in sorted(glob.glob('data/src/oy26/done/[0-9][0-9]_*.jpg')):
    n=os.path.basename(p)[3:-4]
    if n.endswith('_a'):continue
    im=Image.open(p).convert('RGB');h=round(im.height*240/im.width);im=im.resize((240,h),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'JPEG',quality=80,optimize=True);out[n]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
json.dump(out,open('data/oy289.json','w'),ensure_ascii=False);print(len(out),list(out))
