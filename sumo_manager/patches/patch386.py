# v382 -> v383:稽古タブと予定タブを 1 つに(見本 scr14b)+スタッフの予定はスタッフタブの「予定」へ+番付表の上位ほど大きい字
# (ダルマさん「scr14b スタッフの予定はスタッフタブに?」→ 案 →「実施」、「番付表 横綱 大関 関脇 小結 上の方ほどフォントを大きくする」12-05)
# 画面は patches/kc383_ui.js(MODE='strip')・patches/sy387_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=382;\nconst SAVE='sumoManager382',SAVE381", "const APPV=383;\nconst SAVE='sumoManager383',SAVE382='sumoManager382',SAVE381")
rep('[SAVE381,SAVE380', '[SAVE382,SAVE381,SAVE380')
rep('<title>Grand Sumo Manager v382', '<title>Grand Sumo Manager v383')
# 番付表:幕内の三役以上は列を広く・字を大きく(本物の番付も上位ほど太く大きい)。倍率は見た目の推定
rep("function col(r,prev,fs){const c=G.B?G.B.rec[r.id]:null;const t=RK(r);const same=prev&&RK(prev)===t;const st=(r.h===ME()?' bzme':'')+(r.inj?' bzinj':'');\n return '<div class=\"bzc'+st+'\" onclick=\"showR('+r.id+')\">",
    "const MUL=r=>r&&r.d===0?({横綱:1.6,大関:1.45,関脇:1.3,小結:1.18}[RK(r)]||1):1;/* v383 上位ほど大きく */\nfunction col(r,prev,fs){const c=G.B?G.B.rec[r.id]:null;const t=RK(r);const same=prev&&RK(prev)===t;const st=(r.h===ME()?' bzme':'')+(r.inj?' bzinj':'');const m=MUL(r);fs=Math.round(fs*m);\n return '<div class=\"bzc'+st+'\" style=\"flex:'+m+' 1 0\" onclick=\"showR('+r.id+')\">")
rep("return Math.max(L.filter(r=>sideOf(r)==='e').length,L.filter(r=>sideOf(r)==='w').length);})();",
    "const sm=A=>A.reduce((t,r)=>t+MUL(r),0);return Math.max(sm(L.filter(r=>sideOf(r)==='e')),sm(L.filter(r=>sideOf(r)==='w')));})();")
# スタッフ名札:研修中も裏返す
rep("L.push({n:(me().o||'親方').replace(/[((].*$/,''),r:'師匠',out:oyAway,why:oyAway?((tw.oy||[]).length?'新弟子に会いに':'外出'):(G.awayN?'来週 不在':''),soon:!oyAway&&G.awayN});",
    "const oyK=typeof kenAway==='function'&&kenAway('oy');L.push({n:(me().o||'親方').replace(/[((].*$/,''),r:'師匠',out:oyAway||oyK,why:oyK?'研修':oyAway?((tw.oy||[]).length?'新弟子に会いに':'外出'):(G.awayN?'来週 不在':''),soon:!oyAway&&!oyK&&G.awayN});")
rep("const a=(tw[String(s.sid)]||[]).length;L.push({n:s.n.replace(/^元・/,''),r:'部屋付き',out:a>0,why:a?'新弟子に会いに':''});",
    "const a=(tw[String(s.sid)]||[]).length;const k=typeof kenAway==='function'&&kenAway('s'+s.sid);L.push({n:s.n.replace(/^元・/,''),r:'部屋付き',out:a>0||k,why:k?'研修':a?'新弟子に会いに':''});")
rep("const a=(tw[String(s.sid)]||[]).length;L.push({n:s.n.split(/\\s/)[0],r:'マネージャー',out:a>0,why:a?'新弟子に会いに':''});",
    "const a=(tw[String(s.sid)]||[]).length;const k=typeof kenAway==='function'&&kenAway('s'+s.sid);L.push({n:s.n.split(/\\s/)[0],r:'マネージャー',out:a>0||k,why:k?'研修':a?'新弟子に会いに':''});")
kc = open(os.path.join(here, 'kc383_ui.js'), encoding='utf-8').read().replace('__MODE__', 'strip')
sy = open(os.path.join(here, 'sy387_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + kc + '</script><script>' + sy + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
