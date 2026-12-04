# v369 -> v370:見本 scr9b(力士タブの札の四股名を大きく)と scr10a(新弟子の札を iPad 横で 1 列 3 人)を入れる(ダルマさん 20:04「b」→ 20:06「10a」)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=369;\nconst SAVE='sumoManager369',SAVE368", "const APPV=370;\nconst SAVE='sumoManager370',SAVE369='sumoManager369',SAVE368")
rep('[SAVE368,SAVE367', '[SAVE369,SAVE368,SAVE367')
rep('<title>Grand Sumo Manager v369', '<title>Grand Sumo Manager v370')
CSS = ('/* v370 見本 scr9b:力士タブの札の四股名 36px・名札 72px・顔 52px(スマホは 26px) */'
 '.card .fuda.rk8{width:72px;min-width:72px}.card .fuda.rk8 .rkf{width:52px;height:52px}.card .fuda.rk8 .nm span{font-size:36px;letter-spacing:.04em}'
 '@media (max-width:600px){.card .fuda.rk8 .nm span{font-size:26px}.card .fuda.rk8 .rkf{width:44px;height:44px}}'
 '/* v370 見本 scr10a:新弟子の札を iPad 横(幅 900px 以上。iPad mini の横 1133px も)で 1 列 3 人。札の中身は今のまま、顔と字を少し小さく */'
 '@media (min-width:900px){.nl.ncg{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px}.nc{padding:10px;gap:10px}.nc .pzf{width:52px;height:52px;margin-right:2px}'
 '.nc .t b{font-size:17px}.nc .meta{font-size:11.5px}.nc .row{grid-template-columns:6em 1fr 4.6em;font-size:11.5px}.nopen{grid-column:1/-1}}')
rep('</body>\n</html>', '<style>' + CSS + '</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
