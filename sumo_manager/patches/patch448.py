# v445 注目の選手の帯に「▶ 今日の取組を土俵で見る」と「明日の作戦を決める」のボタン(ダルマさん iPad の写真「結果を土俵でみるボタンを追加 作戦ボタン追加」)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=444;\nconst SAVE='sumoManager444',SAVE443", "const APPV=445;\nconst SAVE='sumoManager445',SAVE444='sumoManager444',SAVE443")
rep('[SAVE443,SAVE442', '[SAVE444,SAVE443,SAVE442')
rep('<title>Grand Sumo Manager v444', '<title>Grand Sumo Manager v445')
rep("   return '<div class=\"osbc\">", "   let bt='';/* v445 */if(day>=1){const y=c.res&&c.res[day-1];if(y&&y.r!=='や'&&y.r!=='□'&&y.r!=='■'){const ix=(UI.dhO||[]).findIndex(x=>x&&(x.w===id||x.l===id));if(ix>=0)bt+='<button class=\"osbb\" onclick=\"dhOpen(\\'o\\','+ix+')\">▶ 今日の取組を土俵で見る</button>';}}\n   if(!endB&&!c.ky&&cur.some(x=>x[0]===id||x[1]===id))bt+='<button class=\"osbb tac\" onclick=\"osTac(\\''+id+'\\')\">明日の作戦を決める ›</button>';\n   return '<div class=\"osbc\">")
rep("osbs\">'+t+n+'</div></div>';}).join('');", "osbs\">'+t+n+'</div>'+(bt?'<div class=\"osbbw\">'+bt+'</div>':'')+'</div>';}).join('');")
js=r"""window.osTac=function(id){const r=G.R[id];if(!r)return;if(typeof bsGo==='function')bsGo('nx');setTimeout(()=>{const x=[...document.querySelectorAll('.nx')].find(e=>{const m=e.querySelector('.nxm .nm');return m&&m.textContent===r.n;});if(!x)return;x.classList.remove('cl');x.scrollIntoView({block:'center',behavior:'smooth'});x.classList.add('osfl');setTimeout(()=>x.classList.remove('osfl'),1800);},80);};"""
css='<style>.osbbw{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.osbb{font-size:13px;padding:6px 12px;border-radius:8px;border:1px solid #c9a24a;background:#2a2010;color:#f3d27a;cursor:pointer;font-family:inherit}.osbb.tac{border-color:#5d8ed0;background:#16243a;color:#cfe3ff}.nx.osfl{box-shadow:0 0 0 3px #5d8ed0;transition:box-shadow .3s}</style>'
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,css+'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
