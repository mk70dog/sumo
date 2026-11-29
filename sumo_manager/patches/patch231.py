# v227 -> v228:突っ張り・張り手の動き(見本 hr226。ダルマさん「張り手がボクシングに見えるので改良」→「実施」)と、スタッフ・タニマチ・後援会長・裏方の絵。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
dd = os.path.join(here, '..', 'data')
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=227;\nconst SAVE='sumoManager227',SAVE226", "const APPV=228;\nconst SAVE='sumoManager228',SAVE227='sumoManager227',SAVE226")
rep('[SAVE226,SAVE225', '[SAVE227,SAVE226,SAVE225')
rep('<title>Grand Sumo Manager v227', '<title>Grand Sumo Manager v228')
# 手を開いた手のひら(上から見て平たい形)に
R = "Math.max(5,s*.12)"
rep('<circle class="h1" r="\'+'+R+'.toFixed(1)+\'" fill="#f0c998" stroke="#5a3a1a" stroke-width="1.5"/><circle class="h2" r="\'+'+R+'.toFixed(1)+\'" fill="#f0c998" stroke="#5a3a1a" stroke-width="1.5"/>',
    '<ellipse class="h1" rx="\'+('+R+'*.62).toFixed(1)+\'" ry="\'+('+R+'*1.3).toFixed(1)+\'" fill="#f0c998" stroke="#5a3a1a" stroke-width="1.5"/><ellipse class="h2" rx="\'+('+R+'*.62).toFixed(1)+\'" ry="\'+('+R+'*1.3).toFixed(1)+\'" fill="#f0c998" stroke="#5a3a1a" stroke-width="1.5"/>')
rep("let h1,h2;const dist", "let h1,h2,an=[0,0];const dist")
# 突っ張り(ゆっくり・当たって押し込む)・ハズ押し・張り手(外から弧を描いて顔の横)
rep("else if(stance==='oshi'){const r1=Math.max(0,Math.sin(ph*14)),r2=Math.max(0,Math.sin(ph*14+Math.PI));ext=[r1,r2];const L=Math.max(h+6,dist-h*.9);h1=[h+6+r1*(L-h-6),-h*.45];h2=[h+6+r2*(L-h-6),h*.45];}",
 "else if(stance==='oshi'){const per=.75,x=ph/per,seg=Math.floor(ph/(per*2)),m=(seg*7+Math.round(h*3))%10;const L=Math.max(h+6,dist-h*.95);fx.hr=0;"
 "const pu=v=>{v=v-Math.floor(v);if(v<.2){const u=v/.2;return u*u*(3-2*u);}if(v<.42)return 1;if(v<.75){const u=(v-.42)/.33;return 1-u*u*(3-2*u);}return 0;};"
 "if(m<6){const r1=pu(x),r2=pu(x+.5);h1=[h+6+r1*(L-h-6),-h*.4];h2=[h+6+r2*(L-h-6),h*.4];ext=[r1>.98&&(x-Math.floor(x))<.3?1:0,r2>.98&&((x+.5)-Math.floor(x+.5))<.3?1:0];fx.mv='tsu';}"
 "else if(m<8){const k=.85+.15*Math.sin(ph*6);h1=[L*k,-h*.85];h2=[L*k,h*.85];an=[20,-20];fx.mv='hazu';}"
 "else{const u=(ph%(per*2))/(per*2);let w=u<.5?u/.5:u<.62?1:1-(u-.62)/.38;w=w*w*(3-2*w);const P0=[h*.1,-h*1.5],C=[dist*.75,-h*2.1],P1=[dist-h*.55,-h*.45];const bz=(a,c,d,k)=>(1-k)*(1-k)*a+2*(1-k)*k*c+k*k*d;"
 "h1=[bz(P0[0],C[0],P1[0],w),bz(P0[1],C[1],P1[1],w)];h2=[h*.8,h*.75];an=[Math.atan2(2*(1-w)*(C[1]-P0[1])+2*w*(P1[1]-C[1]),2*(1-w)*(C[0]-P0[0])+2*w*(P1[0]-C[0]))*180/Math.PI,0];ext=[u>.48&&u<.64?1:0,0];fx.mv='hari';fx.hr=ext[0];}}")
rep("const c1=g.querySelector('.h1'),c2=g.querySelector('.h2');c1.setAttribute('cx',h1[0]);c1.setAttribute('cy',h1[1]);c2.setAttribute('cx',h2[0]);c2.setAttribute('cy',h2[1]);",
    "const c1=g.querySelector('.h1'),c2=g.querySelector('.h2');c1.setAttribute('cx',h1[0]);c1.setAttribute('cy',h1[1]);c2.setAttribute('cx',h2[0]);c2.setAttribute('cy',h2[1]);c1.setAttribute('transform','rotate('+an[0].toFixed(0)+' '+(+h1[0]).toFixed(1)+' '+(+h1[1]).toFixed(1)+')');c2.setAttribute('transform','rotate('+an[1].toFixed(0)+' '+(+h2[0]).toFixed(1)+' '+(+h2[1]).toFixed(1)+')');")
# 当たりは黄色い星をやめ、短い白い線(張り手はパチンという弧)
rep("c.setAttribute('fill',hit?'#ffe14a':gc?'#e0a82e':'#f0c998');c.setAttribute('stroke',hit?'#ff7a00':gc?'#8a5a00':'#5a3a1a');",
    "c.setAttribute('fill',hit?'#ffe9c4':gc?'#e0a82e':'#f0c998');c.setAttribute('stroke',hit?'#8a5a3a':gc?'#8a5a00':'#5a3a1a');")
rep("""bs.innerHTML='<path d="M0,-11 L3,-3 L11,-3 L5,2 L8,10 L0,5 L-8,10 L-5,2 L-11,-3 L-3,-3Z" fill="#ffe14a" stroke="#ff7a00" stroke-width="1.5" transform="translate('+(hp[0]+9)+','+hp[1]+')"/>';""",
    """bs.innerHTML=(stance==='oshi'&&fx.mv==='hari')?'<path d="M'+(hp[0]+4)+','+(hp[1]-10)+' q8,10 0,20" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/><path d="M'+(hp[0]+9)+','+(hp[1]-7)+' q6,7 0,14" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>':'<path d="M'+(hp[0]+6)+','+(hp[1]-6)+' l5,-3 M'+(hp[0]+7)+','+hp[1]+' l6,0 M'+(hp[0]+6)+','+(hp[1]+6)+' l5,3" stroke="#fff" stroke-width="2" stroke-linecap="round"/>';""")
rep("const tg=g.querySelector('.tg');tg.textContent=fx.tag||'';", "const tg=g.querySelector('.tg');tg.textContent=fx.tag||(fx.hr&&stance==='oshi'?'張り手!':'');")
rep('<span><i style="background:#ffe14a"></i>突っ張りが炸裂</span>', '<span><i style="background:#fff;border:1px solid #8a5a3a"></i>突っ張り・張り手が当たった</span>')
rep("fxE.tag='突っ張り炸裂!'", "fxE.tag='突っ張り!'")
rep("fxW.tag='突っ張り炸裂!'", "fxW.tag='突っ張り!'")
ui = open(os.path.join(here, 'st231_ui.js'), encoding='utf-8').read()
ui = ui.replace('__STAFF__', open(os.path.join(dd, 'staff228.json'), encoding='utf-8').read(), 1)
css = '<style>.spcp{overflow:hidden}.spi{float:right;width:58px;border-radius:5px;border:2px solid #c9a24a;margin:0 0 4px 8px}.evpi{float:right;width:64px;border-radius:5px;border:2px solid #c9a24a;margin:0 0 4px 8px}.urp{display:flex;gap:3px;margin-bottom:3px}.urp img{width:34px;border-radius:3px}</style>'
rep('</body>\n</html>', css + '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
