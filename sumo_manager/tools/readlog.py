# ダルマさんが「ログを見て」と言ったとき:GitHub の reports 枝から、いちばん新しい不具合の報告を読む(v354〜)。
# usage: python3 sumo_manager/tools/readlog.py [件数=1]     (リポジトリ直下で)
#   報告を表示し、保存データ(_save.txt)があれば /tmp/sumo_report_save.json に戻して書き出す(ゲームで読み込める saveStr の中身)。
# Gist に送られたとき(鍵に sumo への書き込みの許可がないとき)は、ダルマさんから番号をもらって:
#   python3 sumo_manager/tools/readlog.py gist 番号
import subprocess, sys, base64, gzip, json, os
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True).stdout
def dec(t):
    t=t.strip()
    if t.startswith('gz:'): return gzip.decompress(base64.b64decode(t[3:])).decode('utf-8')
    if t.startswith('js:'): return t[3:]
    return t
if len(sys.argv)>2 and sys.argv[1]=='gist':
    j=json.loads(sh('gh api gists/'+sys.argv[2]))
    names=sorted(j['files'].keys())
    files={k:(j['files'][k]['content'] if not j['files'][k].get('truncated') else sh('curl -sL '+j['files'][k]['raw_url'])) for k in names}
else:
    sh('git fetch -q origin reports:refs/remotes/origin/reports 2>/dev/null || git fetch -q origin reports')
    names=sorted([n for n in sh('git ls-tree --name-only origin/reports reports/').split() if n.endswith('.txt')])
    files={}
    for n in names: files[n]=None
    get=lambda n: sh('git show origin/reports:'+n)
n=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 1
reps=[k for k in names if not k.endswith('_save.txt')][-n:]
for k in reps:
    t=files[k] if files.get(k) is not None else get(k)
    print('=====',k);print(t)
    sk=k[:-4]+'_save.txt'
    if sk in names:
        s=files[sk] if files.get(sk) is not None else get(sk)
        body=dec(s); out='/tmp/sumo_report_save.json'
        try:
            o=json.loads(body); body=o.get('s',body) if isinstance(o,dict) and 's' in o else body
        except Exception: pass
        open(out,'w').write(body);print('保存データ →',out,len(body),'文字')
