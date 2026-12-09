# v501 不具合の報告を Gist に送ったとき、番号を出さない。どの iPad からも同じ Gist(説明で探す)に足す。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=500;","const APPV=501;")
rep("const SAVE='sumoManager500',SAVE499","const SAVE='sumoManager501',SAVE500='sumoManager500',SAVE499")
rep("[SAVE499,SAVE498","[SAVE500,SAVE499,SAVE498")
rep("<title>sumo's world v500</title>","<title>sumo's world v501</title>")
# 1) 覚えていなければ、鍵のアカウントの Gist 一覧から説明で探して使う
rep("""async function lgGist(files){let id='';try{id=localStorage.getItem('gsmRepGist')||'';}catch(e){}const w={};""",
"""async function lgFindGist(){const D=['It\\'s a Sumo World 不具合の報告','Grand Sumo Manager 不具合の報告'];let best=null;
 for(let p=1;p<=3;p++){let r;try{r=await fetch('https://api.github.com/gists?per_page=100&page='+p+'&t='+Date.now(),{headers:lgH(),cache:'no-store'});}catch(e){break;}if(!r.ok)break;
  const a=await r.json();if(!Array.isArray(a)||!a.length)break;
  for(const g of a){if(g&&D.includes(g.description)&&(!best||String(g.updated_at)>String(best.updated_at)))best=g;}if(a.length<100)break;}
 return best?best.id:'';}
async function lgGist(files){let id='';try{id=localStorage.getItem('gsmRepGist')||'';}catch(e){}if(!id){try{id=await lgFindGist();if(id)localStorage.setItem('gsmRepGist',id);}catch(e){}}const w={};""")
# 2) 送ったあとの窓に番号を出さない
rep("""else openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>GitHub に送りました(Gist)</h2><p class="kaku">今の GitHub の鍵では sumo の置き場所に書けなかったので、非公開の Gist に送りました。Claude のチャットで「ログを見て」と、この番号を伝えてください。</p><div class="code" style="word-break:break-all;background:#f3e7c9;color:#1a140c;padding:6px 8px;border-radius:6px;font-family:monospace">'+esc(id)+'</div><div class="btns" style="margin-top:8px"><button class="btn main" onclick="try{navigator.clipboard.writeText(\\''+esc(id)+'\\');toast(\\'コピーしました\\')}catch(e){}">番号をコピー</button></div>');""",
"""else alertM('GitHub に送りました','「'+name+'」を非公開の Gist(いつも同じ置き場所)に送りました。Claude のチャットで「ログを見て」と伝えてください。');""")
# 3) 「前に送った」の欄からも番号を外す
rep("""+' 件'+(last.k==='gist'?'・Gist '+esc(last.id.slice(0,8))+'…':'')+')</span>'""","""+' 件)</span>'""")
open(dst,'w',encoding='utf-8').write(s)
