# v392 -> v393:設定の「アプリ(アプリを更新)」をいちばん上に出す(ダルマさん 12-05「アプリ更新を1番上に表示する」)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=392;\nconst SAVE='sumoManager392',SAVE391", "const APPV=393;\nconst SAVE='sumoManager393',SAVE392='sumoManager392',SAVE391")
rep('[SAVE391,SAVE390', '[SAVE392,SAVE391,SAVE390')
rep('<title>Grand Sumo Manager v392', '<title>Grand Sumo Manager v393')
rep("function setBody(){return skinPanel()+fontPanel()+gistKeyHTML()+(G?sysSaveHTML():'')+sysLogHTML()+sysAppHTML();}",
    "function setBody(){return sysAppHTML()+skinPanel()+fontPanel()+gistKeyHTML()+(G?sysSaveHTML():'')+sysLogHTML();}")
JS = r'''<script>/* v393 設定の「アプリ」をいちばん上に(見出しのすぐ下へ動かす。あとから足される欄より上) */
(function(){function up(){try{const a=[...document.querySelectorAll('.pn')].find(x=>{const h=x.querySelector('h2');return h&&h.textContent.trim()==='アプリ';});if(!a)return;
 const h=document.querySelector('.pn.sysh');if(h&&h.nextElementSibling!==a){h.after(a);return;}if(!h){const par=a.parentElement;if(par&&par.firstElementChild!==a){const f=[...par.children].find(c=>c.classList&&c.classList.contains('pn'));if(f&&f!==a)par.insertBefore(a,f);}}}catch(e){}}
const R0=render0;render0=function(){const x=R0.apply(this,arguments);up();setTimeout(up,0);setTimeout(up,300);return x;};})();
</script>'''
rep('</body>\n</html>', JS + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
