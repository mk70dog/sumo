# v336 -> v337:いちばん上の帯(部屋の名前・場所・設定・資金など)の右はしの字が切れる(ダルマさん iPad の写真「最上部の文字が切れている」)。
# 原因:帯は 1 行に固定(flex-wrap:nowrap)で、iPad の字の大きさだと弟子の数が画面の外へ出ていた。
# 直し:描くたびに帯の幅を測り、はみ出すときは 1 段目=親方の名前を小さく・すき間をつめる、2 段目=親方の名前を消す、3 段目=資金などを 2 行目へ回す(折り返す)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=336;\nconst SAVE='sumoManager336',SAVE335", "const APPV=337;\nconst SAVE='sumoManager337',SAVE336='sumoManager336',SAVE335")
rep('[SAVE335,SAVE334', '[SAVE336,SAVE335,SAVE334')
rep('<title>Grand Sumo Manager v336', '<title>Grand Sumo Manager v337')
js = """<style>/* v337 上の帯がはみ出すときの段階 */
body #hdr.hf1 .row{gap:6px!important}body #hdr.hf1 .title{letter-spacing:.02em!important}body #hdr.hf1 .title small{font-size:10px!important;margin-left:4px!important}body #hdr.hf1 .stat{gap:7px!important}body #hdr.hf1 .cal{letter-spacing:0!important}
body #hdr.hf2 .title small{display:none!important}
body #hdr.hf3 .row{flex-wrap:wrap!important;row-gap:4px!important}body #hdr.hf3 .stat{margin-left:auto!important}
</style><script>/* v337 上の帯の字が切れないように、はみ出したら段階的につめる(ダルマさん「最上部の文字が切れている」) */
(function(){
function fit(){const h=document.getElementById('hdr');if(!h)return;const r=h.querySelector('.row');if(!r)return;h.classList.remove('hf1','hf2','hf3');
 const over=()=>{const st=r.querySelector('.stat');const R=r.getBoundingClientRect();const L=st?st.getBoundingClientRect().right:0;return r.scrollWidth>r.clientWidth+1||L>R.right+1;};
 for(const c of ['hf1','hf2','hf3']){if(!over())break;h.classList.add(c);}}
window.hdrFit=fit;
const rn=render;render=function(){const x=rn.apply(this,arguments);try{fit();}catch(e){}return x;};
addEventListener('resize',()=>{try{fit();}catch(e){}});
try{if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{try{fit();}catch(e){}});}catch(e){}
try{fit();}catch(e){}})();
</script>
"""
rep('</body>\n</html>', js + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
