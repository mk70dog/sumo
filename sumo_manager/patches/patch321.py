# v317 -> v318:新弟子の候補にチェックを入れたら、上に移った札まで画面がついていく(ダルマさん「チェックを入れると消えて最上部に移動するが一緒にスクロールして欲しい」→「実施」)。
# ckTog のあと、その候補の札を探して真ん中までスクロールし、1 秒ほど金色に光らせる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=317;\nconst SAVE='sumoManager317',SAVE316", "const APPV=318;\nconst SAVE='sumoManager318',SAVE317='sumoManager317',SAVE316")
rep('[SAVE316,SAVE315', '[SAVE317,SAVE316,SAVE315')
rep('<title>Grand Sumo Manager v317', '<title>Grand Sumo Manager v318')
JS = r"""<script>/* v318 チェックした札まで画面がついていく */
(function(){const t0=window.ckTog;if(!t0)return;window.ckTog=function(cid){t0(cid);setTimeout(function(){try{
 const b=[...document.querySelectorAll('.ckb')].find(x=>(x.getAttribute('onclick')||'').indexOf("'"+cid+"'")>=0);if(!b)return;
 let el=b.closest('.card')||b;if(!el.offsetParent){const bx=el.parentElement;const row=bx&&bx.previousElementSibling;if(row&&row.offsetParent)el=row;}
 el.style.scrollMarginTop='160px';el.scrollIntoView({block:(el.offsetHeight>innerHeight*.6?'start':'center'),behavior:'smooth'});el.classList.remove('ckfl');void el.offsetWidth;el.classList.add('ckfl');setTimeout(()=>el.classList.remove('ckfl'),1300);}catch(e){}},60);};})();
</script><style>@keyframes ckfl{0%{box-shadow:0 0 0 0 rgba(230,200,110,0)}25%{box-shadow:0 0 0 4px rgba(230,200,110,.95),0 0 18px rgba(230,200,110,.8)}100%{box-shadow:0 0 0 0 rgba(230,200,110,0)}}.ckfl{animation:ckfl 1.2s ease-out}</style>
"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
