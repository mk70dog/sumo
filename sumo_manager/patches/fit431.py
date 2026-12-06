from PIL import Image, ImageFilter
import numpy as np
def fit(path,w=160,h=356):
    im=Image.open(path).convert('RGB');W,H=im.size
    im=im.crop((int(W*.03),int(H*.02),int(W*.97),int(H*.98)));W,H=im.size
    if W/H>w/h:
        nw=int(H*w/h);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    elif W/H<w/h*0.99:
        im=im.crop((int(W*.02),0,W-int(W*.02),H));W,H=im.size
        nw=int(round(H*w/h));l=(nw-W)//2
        # 左右のすき間:各行の紙・土俵の色(行の中のいちばん明るい側の色)で埋めて、ぼかす
        a=np.asarray(im).astype(float)
        edge=np.concatenate([a[:,:max(3,W//12)],a[:,-max(3,W//12):]],axis=1)
        lum=edge.mean(axis=2);
        col=np.zeros((H,1,3))
        for y in range(H):
            k=lum[y]>=np.percentile(lum[y],60);col[y,0]=edge[y][k].mean(axis=0)
        bg=np.repeat(col,nw,axis=1)
        bgi=Image.fromarray(bg.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))
        m=Image.new('L',(W,H),255);ma=np.asarray(m).astype(float)
        f=max(2,W//25);ramp=np.linspace(0,255,f)
        ma[:,:f]=ramp;ma[:,-f:]=ramp[::-1];m=Image.fromarray(ma.astype('uint8'))
        bgi.paste(im,(l,0),m);im=bgi
    return im.resize((w,h),Image.LANCZOS)
