# v289 -> v290:親方 23 人の和服・全身の絵を足す(ダルマさんが Gemini で作って送った絵。年寄名と元の四股名は協会の名簿どおり)。
# 武蔵川(元武蔵丸)・山響(元巌雄。ダルマさんが「二子山」から直した)・二子山(元雅山)・大鳴戸(元出島。ダルマさんが差し替えた 2 枚目。1 枚目は extra/出島_a.jpg)・山分(元武雄山)・秀ノ山(元琴奨菊)・放駒(元玉乃島)・松ヶ根(元玉力道)・中村(元嘉風)・鳴戸(元琴欧洲)・西岩(元若の里)・千田川(元徳勝龍)・若松(元朝乃若)・錦戸(元水戸泉)・二所ノ関(元稀勢の里)・大山(元北勝富士)・君ヶ濱(元隠岐の海)・東関(元高見盛)・八角(元北勝海)・小野川(元北太樹)・常盤山(元隆三杉)・湊(元湊富士)・湊川(元貴景勝)。元の四股名で PIMGO に入れる。絵は data/oy290.json、元は data/src/oy26/extra/。
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
N = json.load(open(os.path.join(here, '..', 'data', 'oy290.json'), encoding='utf-8'))
rep("const APPV=289;\nconst SAVE='sumoManager289',SAVE288", "const APPV=290;\nconst SAVE='sumoManager290',SAVE289='sumoManager289',SAVE288")
rep('[SAVE288,SAVE287', '[SAVE289,SAVE288,SAVE287')
rep('<title>Grand Sumo Manager v289', '<title>Grand Sumo Manager v290')
rep('</body>\n</html>', '<script>/* v290 親方 23 人の絵(武蔵川=元武蔵丸・山響=元巌雄・二子山=元雅山・大鳴戸=元出島・山分=元武雄山・秀ノ山=元琴奨菊・放駒=元玉乃島・松ヶ根=元玉力道・中村=元嘉風・鳴戸=元琴欧洲・西岩=元若の里・千田川=元徳勝龍・若松=元朝乃若・錦戸=元水戸泉・二所ノ関=元稀勢の里・大山=元北勝富士・君ヶ濱=元隠岐の海・東関=元高見盛・八角=元北勝海・小野川=元北太樹・常盤山=元隆三杉・湊=元湊富士・湊川=元貴景勝) */Object.assign(PIMGO,' + json.dumps(N, ensure_ascii=False) + ');</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
