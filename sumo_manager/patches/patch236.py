# v232 -> v233:部屋の上の赤い札「親方の悩みごと ○件」を押すと、答える場所(悩みごとの欄)まで動いて光る(ダルマさん「実施」)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=232;\nconst SAVE='sumoManager232',SAVE231", "const APPV=233;\nconst SAVE='sumoManager233',SAVE232='sumoManager232',SAVE231")
rep('[SAVE231,SAVE230', '[SAVE232,SAVE231,SAVE230')
rep('<title>Grand Sumo Manager v232', '<title>Grand Sumo Manager v233')
rep("""const ev=G.ev.length?'<span class="hbev">親方の悩みごと '+G.ev.length+' 件<small>下で答えられます</small></span>':'';""",
    """const ev=G.ev.length?'<span class="hbev hbevb" onclick="evJump()" role="button">親方の悩みごと '+G.ev.length+' 件<small>▼ 押すと答える場所へ</small></span>':'';""")
JS = r"""<script>/* v233:悩みごとの欄へ動く */
window.evJump=function(){try{const L=[...document.querySelectorAll('#app .pn')].filter(p=>{const h=p.querySelector('h2');return h&&/親方の悩みごと/.test(h.textContent);});const p=L[0];if(!p)return;
 p.scrollIntoView({behavior:'smooth',block:'start'});p.classList.remove('evfl');void p.offsetWidth;p.classList.add('evfl');}catch(e){console.error(e);}};
</script><style>.hbevb{cursor:pointer;box-shadow:0 0 0 2px rgba(255,255,255,.15)}.hbevb:active{transform:translateY(1px)}.hbevb small{margin-left:6px;opacity:.9}.evfl{animation:evf 1.6s ease}@keyframes evf{0%,50%{box-shadow:0 0 0 4px #c9a24a,0 0 18px rgba(201,162,74,.8)}100%{box-shadow:none}}</style>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
