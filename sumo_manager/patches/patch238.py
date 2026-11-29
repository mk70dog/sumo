# v234 -> v235:力士の窓で「育て方の設計」(稽古の方針・体重・立ち合い・愛弟子)を変えても、合い具合の数字が窓を開き直すまで変わらなかった不具合を直す(ダルマさん「すぐに反映される?」)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=234;\nconst SAVE='sumoManager234',SAVE233", "const APPV=235;\nconst SAVE='sumoManager235',SAVE234='sumoManager234',SAVE233")
rep('[SAVE233,SAVE232', '[SAVE234,SAVE233,SAVE232')
rep('<title>Grand Sumo Manager v234', '<title>Grand Sumo Manager v235')
JS = r"""<script>/* v235:設計を変えたら、開いている力士の窓をその場で描き直し、合い具合の数字を光らせる */
(function(){
function wrap(n){const f0=window[n];if(typeof f0!=='function')return;window[n]=function(id){const m=document.getElementById('mdl'),b=document.getElementById('mbox');
 const open=m&&m.classList.contains('on')&&b&&b.querySelector('.dsf');const y=m?m.scrollTop:0;const old=open?(b.querySelector('.dsf b')||{}).textContent:null;
 const r=f0.apply(this,arguments);
 try{if(open&&m.classList.contains('on')){showR(id);m.scrollTop=y;const nb=b.querySelector('.dsf b');if(nb&&nb.textContent!==old){nb.classList.remove('dsfl');void nb.offsetWidth;nb.classList.add('dsfl');}}}catch(e){console.error(e);}
 return r;};}
wrap('dsSet');wrap('dsAi');
document.head.insertAdjacentHTML('beforeend','<style>.dsfl{animation:dsfl 1.2s ease}@keyframes dsfl{0%,40%{background:#c9a24a;color:#111;border-radius:4px;box-shadow:0 0 12px rgba(201,162,74,.9)}100%{background:none}}</style>');
})();
</script>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
