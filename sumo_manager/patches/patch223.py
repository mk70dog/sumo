# v219 -> v220:新弟子の画面のいちばん上の説明を、わかりやすく短くして折りたたみに(ダルマさんの iPad の写真「上段の説明をわかりやすく 折りたたみにする」)。
import sys, os, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=219;\nconst SAVE='sumoManager219',SAVE218", "const APPV=220;\nconst SAVE='sumoManager220',SAVE219='sumoManager219',SAVE218")
rep('[SAVE218,SAVE217', '[SAVE219,SAVE218,SAVE217')
rep('<title>Grand Sumo Manager v219', '<title>Grand Sumo Manager v220')
m = re.findall(r"'<div class=\"hl\">相撲界には専門のスカウトはいません。[^']*'", s)
if len(m) != 1: raise SystemExit('説明の文が見つからない %d' % len(m))
NEW = ("'<div class=\"hl schelp\"><div class=\"scflow\"><span>①候補が見つかる</span><i>→</i><span>②会いに行って見立てを確かめる</span><i>→</i><span>③勧誘する</span></div>"
 "<details'+(UI.scHelp?' open':'')+' ontoggle=\"UI.scHelp=this.open\"><summary>くわしいしくみ(押すと開きます)</summary><ul>"
 "<li><b>候補の見つかり方</b>:後援会・学校の監督・同郷のつながり・一門・海外の関係者から情報が入ります。アマチュア大会の上位の選手も候補になります。春場所の前は多めです(相撲界に専門のスカウトはいません)。</li>"
 "<li><b>会いに行く</b>(3 万円):親方・部屋付き親方・マネージャーが行けます。何度も行くほど素質の見立てが正確になります。親方が行くと口説きやすくなりますが、その週は稽古の指導が手薄になります。</li>"
 "<li><b>勧誘する</b>:支度金が多いほど決まりやすくなります。ほかの部屋も狙っているので、「他部屋の関心」が高い候補は早めに。断られるのは 2 回までです。</li>"
 "<li><b>入門の条件</b>:新弟子検査で身長 167cm・体重 67kg(3 月場所の中学卒業見込みは 165cm・65kg)。届かない人は運動能力検査(背筋力・握力・反復横跳びなど 7 項目)を受けます。原則 23 歳未満(アマチュアの実績があれば 25 歳未満)。外国出身は 1 部屋 1 人まで。</li>"
 "<li><b>入門のあと</b>:入門した場所で前相撲を取り、次の場所から番付に載ります。実績のある大学生などは「付出」で幕下・三段目から始まります。</li>"
 "</ul></details></div>'")
s = s.replace(m[0], NEW)
CSS = ".schelp .scflow{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;font-size:15px}.schelp .scflow span{padding:3px 10px;border:1px solid var(--line);border-radius:14px}.schelp .scflow i{font-style:normal;color:var(--kin)}.schelp details{margin-top:6px}.schelp summary{cursor:pointer;color:var(--kin);font-size:14px}.schelp ul{margin:6px 0 0;padding-left:1.2em;font-size:14px;line-height:1.7}.schelp li{margin:3px 0}"
rep('</body>\n</html>', '<style>' + CSS + '</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
