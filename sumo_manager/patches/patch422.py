# v418 -> v419:親方の目利き(ダルマさん 12-06「親方の目利きが低い マネージャーの方が目利きスキルが高い？」→ 案 1・2 の両方)
# 1. 現役の最高位で下限を決める:元横綱 15・元大関 14・そのほか 12(年寄を襲名できるのは三役・幕内 20 場所・関取 30 場所(2013 年から 28)のどれかを満たした元関取だけなので、
#    親方はみな元関取。数字は推定)。今の目利きがこれより高い人(元・肥後ノ海の木瀬親方 13 など)はそのまま。
# 2. 親方が新弟子に会いに行くたびに見る目がつく:1 回 +0.15(7 回ほどで +1)、上限 18(推定)。上がったら部屋の知らせに出す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=418;\nconst SAVE='sumoManager418',SAVE417", "const APPV=419;\nconst SAVE='sumoManager419',SAVE418='sumoManager418',SAVE417")
rep('[SAVE417,SAVE416', '[SAVE418,SAVE417,SAVE416')
rep('<title>Grand Sumo Manager v418', '<title>Grand Sumo Manager v419')
JS = r'''<script>/* v419 親方の目利き:最高位で下限(元横綱 15・元大関 14・元関取 12)+会いに行くたびに見る目がつく(+0.15/回、上限 18)。推定 */
(function(){
 function oyMkFloor(){try{const f=typeof oyFame==='function'?oyFame():[1,''];return f[1]==='元横綱'?15:f[1]==='元大関'?14:12;}catch(e){return 12;}}
 window.oyMkFix=function(){try{if(!G||!me()||!me().oy)return;const o=me().oy;if(o.mkF===APPV||o.mkF>=419)return;o.meki=Math.max(o.meki||0,oyMkFloor());o.mkF=419;}catch(e){}};
 const R0=render;render=function(){oyMkFix();return R0.apply(this,arguments);};
 const T0=trackPros;trackPros=function(cid,who){oyMkFix();const p=G.pros.find(x=>x.cid===cid);const v0=p?(p.vc||0):0;const r=T0.apply(this,arguments);
  try{if((who==null||String(who)==='oy')&&p&&(p.vc||0)>v0){const o=me().oy;if(o.meki<18){o.mkX=(o.mkX||0)+.15;if(o.mkX>=1){o.mkX-=1;o.meki=Math.min(18,o.meki+1);addNews('新弟子を見て回るうちに、'+oyN()+'の見る目が肥えてきました(目利き '+o.meki+')。');}}}}catch(e){}
  return r;};
})();
</script>'''
rep('</body>\n</html>', JS + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
