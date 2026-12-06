# v424 -> v425:二人相撲 子もランダムで選べる(ダルマさん 12-06「子はランダムにならない」)
# 子が部屋を選ぶ画面に「ランダムで選ぶ」(選べる部屋から 1 つ → mpPick)。親が独立のとき(子も独立)は「親方をランダムで選ぶ」(選べる親方から 1 人 → 内弟子を選ぶ窓 dokSheet)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=424;\nconst SAVE='sumoManager424',SAVE423", "const APPV=425;\nconst SAVE='sumoManager425',SAVE424='sumoManager424',SAVE423")
rep('[SAVE423,SAVE422', '[SAVE424,SAVE423,SAVE422')
rep('<title>Grand Sumo Manager v424', '<title>Grand Sumo Manager v425')
JS = r'''<script>/* v425 子もランダムで選ぶ */
(function(){
 window.mpGRand=function(){try{
  if(UI.mpDk){const L=dokList().filter(x=>dokWs(x).length);if(!L.length){alertM('独立できる親方がいません','一覧から選んでください。');return;}const x=L[Math.floor(Math.random()*L.length)];dokSheet(x.n);return;}
  const bs=[...document.querySelectorAll('.mphg [onclick^="mpHSheet("],.mpsel [onclick^="mpPick("]')];if(!bs.length)return;const b=bs[Math.floor(Math.random()*bs.length)];const oc=b.getAttribute('onclick')||'';const m=oc.match(/(mpHSheet|mpPick)\((\d+)\)/);if(m){if(m[1]==='mpHSheet')mpHSheet(+m[2]);else mpPick(+m[2]);}
 }catch(e){alertM('選べませんでした',String(e.message||e));}};
 const GH=mpGuestHTML;mpGuestHTML=function(){let h=GH.apply(this,arguments);try{
  const btn='<button class="btn main mpgr" onclick="mpGRand()">🎲 ランダムで選ぶ</button>';
  if(UI.mpDk&&MPG.gh<0&&h.indexOf('<div class="hsnote">')>=0)h=h.replace('<div class="hsnote">','<div class="mpgrw">'+btn.replace('ランダムで選ぶ','親方をランダムで選ぶ')+'<small>内弟子は次の窓で選びます</small></div><div class="hsnote">');
  else if(MPG.gh<0&&h.indexOf('<div class="hgrid mphg">')>=0)h=h.replace('<div class="hgrid mphg">','<div class="mpgrw">'+btn+'<small>選んだ部屋の説明が開きます</small></div><div class="hgrid mphg">');
  else if(MPG.gh<0&&h.indexOf('<div class="mpsel">')>=0)h=h.replace('<div class="mpsel">','<div class="mpgrw">'+btn+'</div><div class="mpsel">');
 }catch(e){}return h;};
 document.head.insertAdjacentHTML('beforeend','<style>.mpgrw{margin:8px 0 10px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}.mpgrw small{font-size:12px;opacity:.8}.btn.mpgr{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}</style>');
})();
</script>'''
rep('</body>\n</html>', JS + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
