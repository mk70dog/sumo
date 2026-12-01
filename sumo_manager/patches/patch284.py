# v280 -> v281:二人相撲の勝負の形を増やす(目標 16・期限と年数・スカウトした力士だけ・場所ごとの目標を点に・ふたりの今場所の目標。見本 sg3)。
# 今場所の目標のごほうびのお金を「後援会・タニマチのご祝儀」と書く。JS は patches/sg284_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=280;\nconst SAVE='sumoManager280',SAVE279", "const APPV=281;\nconst SAVE='sumoManager281',SAVE280='sumoManager280',SAVE279")
rep('[SAVE279,SAVE278', '[SAVE280,SAVE279,SAVE278')
rep('<title>Grand Sumo Manager v280', '<title>Grand Sumo Manager v281')
rep("(W.m?'・ご祝儀 '+W.m+' 万円':'')", "(W.m?'・後援会とタニマチからご祝儀 '+W.m+' 万円':'')")
rep("目標を 1 つ選ぶ。果たせば評判と後援会が増える(むずかしいほど大きい)。", "目標を 1 つ選ぶ。果たせば評判が上がり、後援会の会員が増え、後援会やタニマチからご祝儀も出る(むずかしいほど大きい)。")
rep('</body>\n</html>', open(os.path.join(here, 'sg284_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
