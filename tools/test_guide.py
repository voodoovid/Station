import asyncio, json
src=open('/home/claude/station/tools/test_app.py').read();exec(src[:src.index('async def run():')])
from playwright.async_api import async_playwright
async def main():
    res=[]
    def ok(n,c,x=''):res.append(c);print('PASS' if c else 'FAIL',n,x)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--ignore-certificate-errors'])
        for (w,h,mob,tag) in ((1180,820,False,'ipad'),(440,956,True,'iphone')):
            ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob,ignore_https_errors=True)
            page=await ctx.new_page();net=Net();net.home=True;net.live_hits=[];net.gh_hits=[];net.posts=[];errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)));await setup(page,net)
            await page.add_init_script("(()=>{const s=%s;for(const k in s)localStorage.setItem(k,s[k])})()"%json.dumps({"station.macAddr":ADDR,"station.githubToken":"test_token"}))
            await page.goto(ORIGIN);await page.wait_for_function("document.querySelector('#card-temp')&&STN.mode==='live'",timeout=20000);await page.wait_for_timeout(1000)
            async def chk(name,want,hl=True):
                await page.wait_for_timeout(350)
                r=await page.evaluate("""(want)=>{const gb=document.querySelector('#gd .gb'),g=gb.getBoundingClientRect(),hl=gb.querySelector('.ghl');
                  const el=hl||[...gb.querySelectorAll('.gs')].find(x=>x.textContent.trim()===want);if(!el)return null;const r=el.getBoundingClientRect();
                  return {open:!document.getElementById('gd').hidden,t:(hl?hl.querySelector('.gx>b').textContent:el.textContent).trim(),off:Math.round(r.top-g.top),vis:r.top>=g.top-1&&r.top<g.bottom-40,
                    ontop:document.elementFromPoint(innerWidth/2,g.top+30).closest('#gd')!==null}}""",want)
                ok(f'{tag} guide at {name}',bool(r) and r['open'] and r['t'].startswith(want) and r['vis'] and r['ontop'],str(r))
            await page.click('#gbtn');await chk('Station History','Station History');await page.click('#gdx')
            await page.click('#fbtn');await page.wait_for_timeout(1200);await page.click('#fguide');await chk('Station Forecast','Station Forecast');await page.click('#gdx');await page.click('#fclose');await page.wait_for_timeout(400)
            await page.click('#cbtn');await page.wait_for_timeout(2000)
            geo=await page.evaluate("(()=>{const g=document.getElementById('pguide').getBoundingClientRect(),h=document.querySelector('#pop .pwh').getBoundingClientRect(),n=document.getElementById('pnav').getBoundingClientRect(),s=document.getElementById('psb'),r=document.createRange();r.selectNodeContents(s);const sr=s.getBoundingClientRect();return {g:[g.left,g.top,g.right,g.bottom].map(Math.round),inside:g.top>=h.top&&g.bottom<=h.bottom&&g.right<=h.right,navClear:n.right<g.left||n.top>g.bottom,subClear:sr.right<=g.left||sr.top>=g.bottom}})()")
            ok(tag+' guide button fits header',geo['inside'] and geo['navClear'] and geo['subClear'],str(geo))
            await page.screenshot(path=f'/tmp/{tag}_g_header.png')
            await page.click('#pguide');await chk('Against others','Amankenzie vs')
            await page.screenshot(path=f'/tmp/{tag}_g_vs.png')
            await page.keyboard.press('Escape');await page.wait_for_timeout(200)
            ok(tag+' Escape closes guide only',await page.evaluate("document.getElementById('gd').hidden&&document.getElementById('pop').classList.contains('open')"))
            await page.click('#psw button:nth-child(2)');await page.wait_for_timeout(1200);await page.click('#pguide');await chk('Hour by hour','History test');await page.click('#gdx')
            await page.click('#psw button:nth-child(3)');await page.wait_for_timeout(1500)
            d=await page.evaluate("(()=>{const d=document.querySelector('#pbd .ban .dot').getBoundingClientRect(),b=document.querySelector('#pbd .ban b').getBoundingClientRect();return [d.width,d.height,Math.round(d.top-b.top),Math.round(d.left-document.querySelector('#pbd .ban').getBoundingClientRect().left)]})()")
            await page.screenshot(path=f'/tmp/{tag}_g_learn.png')
            await page.click('#pguide');await chk('Learning test','Learning test');await page.click('#gdx')
            for i,nm in ((2,'Best source tab'),(3,'Rain check tab'),(4,'Records tab'),(5,'System tab')):
                await page.click(f'#ptab button:nth-child({i})');await page.wait_for_timeout(1500)
                if i==2:
                    v=await page.evaluate("(()=>{const d=document.querySelector('#pbd .vl .dot').getBoundingClientRect(),b=document.querySelector('#pbd .vl b').getBoundingClientRect();return [d.width,d.height,Math.round(d.top-b.top),Math.round(d.left-document.querySelector('#pbd .vl').getBoundingClientRect().left)]})()")
                    ok(tag+' learning dot matches verdict dot',d==v,f'{d} vs {v}')
                await page.click('#pguide');await chk(nm,nm)
                if i==4:await page.screenshot(path=f'/tmp/{tag}_g_records.png')
                await page.click('#gdx')
            await page.evaluate("document.getElementById('pnav').click()");await page.wait_for_timeout(400)
            await page.evaluate("openDetail('temp')");await page.wait_for_timeout(900)
            fit=await page.evaluate("(()=>{const c=document.querySelector('#dp .dctl').getBoundingClientRect(),k=[...document.querySelectorAll('#dp .dctl>*')].map(e=>e.getBoundingClientRect());return k.every(r=>r.left>=c.left-1&&r.right<=innerWidth-8)&&k[0].top===k[0].top&&Math.abs(k[1].top+k[1].height/2-(k[2].top+k[2].height/2))<3})()")
            ok(tag+' details header fits',fit);await page.screenshot(path=f'/tmp/{tag}_g_det.png')
            await page.click('#dguide');await chk('Chart details','Chart details');await page.click('#gdx');await page.wait_for_timeout(200)
            ok(tag+' details still open after guide',await page.evaluate("document.getElementById('dp').classList.contains('open')"))
            ok(tag+' no page errors',not errs,str(errs[:3]));await ctx.close()
        await b.close()
    print(sum(res),'passed',len(res)-sum(res),'failed')
asyncio.run(main())
