# v419 -> v420:部屋のくだらない騒動(ダルマさん 12-06「馬鹿馬鹿しい 面白い くだらない騒動 たまに起きるようにする」→ 設計案 →「とてもいい バリエーションを増やして実施」)
# 20 種類 × 文 3 通り × 返事 2〜3 つ × 結果 1〜3 通り。中身は patches/baka423_core.js。窓は親方のひとりごとではなく、地の文で出す。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=419;\nconst SAVE='sumoManager419',SAVE418", "const APPV=420;\nconst SAVE='sumoManager420',SAVE419='sumoManager419',SAVE418")
rep('[SAVE418,SAVE417', '[SAVE419,SAVE418,SAVE417')
rep('<title>Grand Sumo Manager v419', '<title>Grand Sumo Manager v420')
core = open(os.path.join(here, 'baka423_core.js'), encoding='utf-8').read()
i = s.find('\n/* ========== 画面 ========== */')
s = s[:i] + '\n' + core + s[i:]
UI = r'''<script>/* v420 騒動の窓:地の文で */
(function(){const e0=evHead;evHead=function(e,E){if(e&&e.k==='baka'){try{return '<div class="ev"><div class="sdh">できごと ・ 部屋の騒動 ・ '+esc(EVT.baka.tt(e))+'</div><div class="sdq" style="font-style:normal">'+esc(EVT.baka.d(e))+'</div>';}catch(z){}}return e0.apply(this,arguments);};})();
</script>'''
rep('</body>\n</html>', UI + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
