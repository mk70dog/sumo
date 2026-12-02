# GitHub Pages に出すファイルをしぼる _config.yml を作る(リポジトリ直下)。版ができたら毎回まわす。python3 sumo_manager/tools/pagescfg.py
# 理由:Pages の公開サイトは 1GB まで・出すのに 10 分まで(docs.github.com/pages/getting-started-with-github-pages/github-pages-limits)。
# 全部の版(約 25MB × 300 以上)と見本を出すと 4GB をこえ、v339 で出すのが時間切れになった。
# 出すもの:最新の 5 版・入口・latest.json・アイコンなど。出さないもの:古い版(リポジトリには残る)・samples・data・docs・tools・tests・patches。
import os, re
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sm = os.path.join(root, 'sumo_manager')
vs = sorted(int(m.group(1)) for f in os.listdir(sm) for m in [re.match(r'sumo_manager_v(\d+)\.html$', f)] if m)
keep = set(vs[-5:])
ex = ['sumo_manager/samples', 'sumo_manager/data', 'sumo_manager/docs', 'sumo_manager/tools', 'sumo_manager/tests', 'sumo_manager/patches']
ex += ['sumo_manager/sumo_manager_v%d.html' % v for v in vs if v not in keep]
with open(os.path.join(root, '_config.yml'), 'w', encoding='utf-8') as f:
    f.write('# GitHub Pages に出さないもの(sumo_manager/tools/pagescfg.py が作る。手で直さない)\n# 最新の 5 版だけ出す:%s\nexclude:\n' % ', '.join('v%d' % v for v in sorted(keep)))
    for e in ex: f.write('  - "%s"\n' % e)
print('keep', sorted(keep), 'exclude', len(ex))
