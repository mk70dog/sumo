# v439 スタッフの絵:数・ばらつき・同じ人は同じ絵・スタッフタブの写真(3 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();
              const names=Array.from({length:400},(_,i)=>'名'+i);
              const oy=new Set(names.map(n=>oyGen(n))).size, same=oyGen('元・テスト山')===oyGen('元・テスト山');
              const ok=new Set(names.map((n,i)=>okPic({n,age:32+i%40}))).size;
              const mg=new Set(names.map(n=>piOfS({role:'sc',n}))).size, mgf=new Set(names.map(n=>piOfS({role:'sc',n,fem:1}))).size;
              let fem=0;for(let i=0;i<400;i++){if(mkStaff('sc',10).fem)fem++;}
              G.wkg={n:'山田 剛',mo:'幕下',age:50,kaku:1};G.sewa=[{n:'佐藤 誠',b:G.bnum,age:45,rk:'十両'},{n:'鈴木 力',b:G.bnum,age:52,rk:'幕下'}];
              if(!G.okami)G.okami={n:'恵子',age:47,sk:{chk:9,koen:9,keiri:9,hito:9}};
              G.con=G.con||{};G.con.gym=1;G.conP=G.conP||{};G.conP.gym='top';G.con.bed=1;
              return {oy,same,ok,mg,mgf,fem,FACEoy:FACE.oy.length};}""")
            await pg.evaluate("()=>{go('staff')}");await pg.wait_for_timeout(500)
            r2={}
            for t in ['人の図','親方・おかみさん','マネージャー・世話人','外部との契約']:
                el=pg.locator('button,div').filter(has_text=t).last
                l=pg.get_by_text(t,exact=False)
                ok=False
                for i in range(await l.count()):
                    try:
                        await l.nth(i).click(timeout=1500);ok=True;break
                    except Exception: pass
                await pg.wait_for_timeout(400)
                r2[t]=await pg.evaluate("""()=>({cpi:document.querySelectorAll('#conpn .cpi').length,cnimg:document.querySelectorAll('#conpn .cnh img').length,
                  urp:document.querySelectorAll('.urp img').length,st4i:document.querySelectorAll('.st4i').length,pio:document.querySelectorAll('.pio').length,ov:document.documentElement.scrollWidth<=innerWidth+1})""")
                await pg.screenshot(path='%s/st_%s_%s.png'%(out,nm,t[:3]),full_page=True)
            print(nm,r,r2,errs[:3])
        await b.close()
asyncio.run(main())
