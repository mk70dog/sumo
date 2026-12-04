# v375 -> v376:力士タブの札の小さな顔を、顔が真ん中に来るように切り出す(ダルマさん 12-04「画像 顔を中心にする」)
# これまでは全身の絵を 240% に広げて上のほうを見せていたので、絵によって顔が下にずれたり小さかったりした。
# 絵を一度だけ canvas で読み、髪の上端(黒っぽく、紺の背景ではない画素が 4 行続くところ)を探して、
# そこから顔と肩が入る正方形(幅の 52%、髪の上端の少し上から)を切り出して 96px の絵にする(tools/facecrop.py と同じ考え)。結果は覚えておく。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=375;\nconst SAVE='sumoManager375',SAVE374", "const APPV=376;\nconst SAVE='sumoManager376',SAVE375='sumoManager375',SAVE374")
rep('[SAVE374,SAVE373', '[SAVE375,SAVE374,SAVE373')
rep('<title>Grand Sumo Manager v375', '<title>Grand Sumo Manager v376')
rep("""f.innerHTML='<span class="rkf'+(s[1]?' rkg':'')+'" style="background-image:url('+s[0]+')"></span><span class="nm"><span>'+esc(t)+'</span></span>';""",
    """f.innerHTML='<span class="rkf'+(s[1]?' rkg':'')+'" style="background-image:url('+s[0]+')"></span><span class="nm"><span>'+esc(t)+'</span></span>';if(!s[1]&&window.rkFaceCut){const sp=f.querySelector('.rkf');window.rkFaceCut(s[0],u=>{if(u){sp.style.backgroundImage='url('+u+')';sp.classList.add('rkg');}});}""")
JS = r"""<script>/* v376 札の小さな顔を、顔が真ん中に来るように切り出す */
(function(){const C=new Map();
window.rkFaceCut=function(src,cb){if(!src)return cb(null);const c=C.get(src);if(c!==undefined){if(c&&c.then)c.then(cb);else cb(c);return;}
 const p=new Promise(res=>{const im=new Image();im.onload=()=>{try{const W=im.naturalWidth,H=im.naturalHeight;const k=Math.min(1,240/W);const w=Math.round(W*k),h=Math.round(H*k);
   const cv=document.createElement('canvas');cv.width=w;cv.height=h;const x=cv.getContext('2d');x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data;
   const x0=Math.round(w*.3),x1=Math.round(w*.7),need=Math.max(3,Math.round((x1-x0)*.06));let top=-1,run=0;
   for(let y=Math.round(h*.04);y<Math.round(h*.55);y++){let n=0;for(let i=x0;i<x1;i++){const o=(y*w+i)*4,r=d[o],g=d[o+1],b=d[o+2];if((r+g+b)/3<95&&b-r<18)n++;}
    if(n>=need){run++;if(run>=4){top=y-3;break;}}else run=0;}
   if(top<0)top=Math.round(h*.1);
   const S=Math.round(Math.min(w*.52,h*.5));let y0=Math.max(0,top-Math.round(S*.1));if(y0+S>h)y0=h-S;let cx=Math.round(w/2);
   /* 髪の左右の中心に寄せる */{let sx=0,sn=0;for(let y=top;y<Math.min(h,top+Math.round(S*.25));y++)for(let i=0;i<w;i++){const o=(y*w+i)*4;if((d[o]+d[o+1]+d[o+2])/3<95&&d[o+2]-d[o]<18&&i>w*.15&&i<w*.85){sx+=i;sn++;}}if(sn>20)cx=Math.round(sx/sn);}
   let xs=Math.max(0,Math.min(w-S,cx-Math.round(S/2)));
   const o=document.createElement('canvas');o.width=96;o.height=96;o.getContext('2d').drawImage(cv,xs,y0,S,S,0,0,96,96);res(o.toDataURL('image/jpeg',.8));}catch(e){res(null);}};im.onerror=()=>res(null);im.src=src;});
 C.set(src,p);p.then(u=>{C.set(src,u);cb(u);});};
})();
</script>"""
rep('</body>\n</html>', JS + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
