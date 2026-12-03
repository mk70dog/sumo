# v351 -> v352:新弟子の候補。大会の選手は二人相撲でも 1 人(同じ体・素質)、入門が決まったらほかの一覧から消す、候補の絵はいつも入門したて。中身は patches/am355_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=351;\nconst SAVE='sumoManager351',SAVE350", "const APPV=352;\nconst SAVE='sumoManager352',SAVE351='sumoManager351',SAVE350")
rep('[SAVE350,SAVE349', '[SAVE351,SAVE350,SAVE349')
rep('<title>Grand Sumo Manager v351', '<title>Grand Sumo Manager v352')
rep("forP(()=>{if(last&&!G.pros.some(p=>p.amaId===a.id)&&G.pros.length<18){const p=prosFromAma(a,'大会で注目');p.amaId=a.id;viewPros(p,6);G.pros.push(p);}});",
    "{let p0=null;forP(()=>{if(last&&!G.pros.some(p=>p.amaId===a.id)&&G.pros.length<18){if(!p0){p0=prosFromAma(a,'大会で注目');p0.amaId=a.id;p0.r.amaId=a.id;}const p=(typeof prosCopy==='function'?prosCopy(p0):p0);viewPros(p,6);G.pros.push(p);}});}")
# 卒業後に入門する選手も、大会の選手として印を付ける
rep("if(Math.random()<pro){const p=prosFromAma(a,'卒業後に入門');p.amaId=a.id;", "if(Math.random()<pro){const p=prosFromAma(a,'卒業後に入門');p.amaId=a.id;p.r.amaId=a.id;")
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'am355_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
