# v261 -> v262:力士の札(showR)に、実在の力士の四股名の下の名前・読み・生年月日・新十両・新入幕・しこ名履歴を出す(見本 nm1)。
#   データは data/rprof2026.txt(本名は入れない)。まず幕内 42 人と對馬洋・天空海・大花竜。ほかの力士は次の版から足していく。
#   ふだんの画面の名前は四股名だけのまま。データのない力士の札は今までどおり。
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=261;\nconst SAVE='sumoManager261',SAVE260", "const APPV=262;\nconst SAVE='sumoManager262',SAVE261='sumoManager261',SAVE260")
rep('[SAVE260,SAVE259', '[SAVE261,SAVE260,SAVE259')
rep('<title>Grand Sumo Manager v261', '<title>Grand Sumo Manager v262')
D = {}
for l in open(os.path.join(here, '..', 'data', 'rprof2026.txt'), encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = (l.rstrip('\n').split('|') + [''] * 7)[:7]
    D[p[0]] = p[1:]
js = '''<script>/* v262 力士の下の名前・読み・生年月日など(見本 nm1) */
const RPROF=''' + json.dumps(D, ensure_ascii=False) + ''';
(function(){const ym=s=>s?s.replace('-',' 年 ')+' 月':'';
const s0=showR;showR=function(id){const x=s0.apply(this,arguments);try{const r=G.R[id];const P=r&&RPROF[r.n];if(!P)return x;
 const M=[...document.querySelectorAll('.kv')].reverse().find(e=>/初土俵|年齢/.test(e.textContent)&&e.closest('.modal,#modal,.mbox,body'));if(!M)return x;
 const rk=M.parentElement.querySelector('.rk');const [gn,yomi,bd,ju,nyu,his]=P;
 if(rk&&(gn||yomi))rk.insertAdjacentHTML('afterend','<div class="nmx">'+esc(r.n)+(gn?' '+esc(gn):'')+(yomi?'<small>('+esc(yomi.trim())+')</small>':'')+'</div>');
 const dts=[...M.querySelectorAll('dt')];const after=(lab,html)=>{const dt=dts.find(e=>e.textContent===lab);if(dt)dt.nextElementSibling.insertAdjacentHTML('afterend',html);return !!dt;};
 const row=(t,d)=>'<dt>'+t+'</dt><dd>'+esc(d)+'</dd>';
 if(his)after('部屋',row('しこ名',his));
 let add='';if(ju)add+=row('新十両',ym(ju));if(nyu)add+=row('新入幕',ym(nyu));if(add&&!after('初土俵',add))after('部屋',add);
 if(bd){const a=dts.find(e=>e.textContent==='年齢');if(a){const p=bd.split('-');a.nextElementSibling.textContent+='('+p[0]+' 年 '+(+p[1])+' 月 '+(+p[2])+' 日生まれ)';}}
}catch(e){console.error(e);}return x;};window.showR=showR;})();
</script>
<style>/* v262 */.nmx{font-size:18px;font-weight:700;margin-top:2px;letter-spacing:2px}.nmx small{font-size:13px;font-weight:400;opacity:.75;margin-left:6px;letter-spacing:0}</style>
'''
rep('</body>\n</html>', js + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D))
