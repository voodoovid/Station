import asyncio, json, sys, importlib.util, re
sys.argv=['x']
src=open('/home/claude/station/tools/test_app.py').read()
src=src[:src.index('async def run():')]
exec(src)
from playwright.async_api import async_playwright
async def main():
    res=[]
    def ok(n,c,x=''):
        res.append(c);print('PASS' if c else 'FAIL',n,x)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--ignore-certificate-errors'])
        both={"station.macAddr":ADDR,"station.githubToken":"test_token"}
        for (w,h,mob,tag) in ((1180,820,False,'ipad'),(440,956,True,'iphone')):
            ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob,ignore_https_errors=True)
            page=await ctx.new_page();net=Net();net.home=True;net.live_hits=[];net.gh_hits=[];net.posts=[]
            errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
            cerr=[];page.on('console',lambda m:cerr.append(m.text) if m.type=='error' else None)
            await setup(page,net)
            await page.add_init_script("(()=>{const s=%s;for(const k in s)if(!localStorage.getItem(k))localStorage.setItem(k,s[k])})()"%json.dumps(both))
            await page.goto(ORIGIN)
            await page.wait_for_function("document.querySelector('#card-temp')&&STN.mode==='live'",timeout=20000);await page.wait_for_timeout(800)
            ok(tag+' version shown', 'v1.31' in await page.inner_text('body'))
            # Station window
            await page.click('#cbtn');await page.wait_for_timeout(2500)
            v=await page.inner_text('#vsv');ok(tag+' vs verdict',len(v)>20,v.replace('\n',' | '))
            n=await page.locator('#pbd .abb').count();vis=await page.locator('#pbd .pnote.ab:visible').count()
            ok(tag+' vs notes folded',n>=3 and vis==0,f'{n} About this, {vis} visible notes')
            await page.screenshot(path=f'/tmp/{tag}_1vs.png')
            # open an About this
            await page.locator('#pbd .abb').first.click();await page.wait_for_timeout(200)
            ok(tag+' about opens',await page.locator('#pbd .pnote.ab:visible').count()==1)
            await page.locator('#pbd .abb').first.scroll_into_view_if_needed();await page.screenshot(path=f'/tmp/{tag}_1vs_about.png')
            # pick range 7d -> hour by hour follows
            await page.evaluate("$('pbd').scrollTop=0");await page.click('#psr button:nth-child(2)');await page.wait_for_timeout(2000)
            v2=await page.inner_text('#vsv');ok(tag+' vs verdict follows range','last 7d' in v2,v2.replace('\n',' | '))
            ok(tag+' about stays open after redraw',await page.locator('#pbd .pnote.ab:visible').count()==1)
            await page.click('#psw button:nth-child(2)');await page.wait_for_timeout(1500)
            on=await page.inner_text('#psr button.on');v=await page.inner_text('#pfb .vl')
            ok(tag+' hour by hour uses same range',on=='7d' and 'last 7d' in v,on+' | '+v.replace('\n',' | '))
            await page.screenshot(path=f'/tmp/{tag}_2hours.png')
            await page.click('#psw button:nth-child(3)');await page.wait_for_timeout(1500);await page.screenshot(path=f'/tmp/{tag}_3learn.png')
            ok(tag+' learning: banner + folded',await page.locator('#pbd .ban').count()==1 and await page.locator('#pbd .pnote.ab:visible').count()==0)
            # tabs
            for i,(name,sel) in enumerate((('best','#pbd .vl'),('rain','#rnv .vl'),('records','#pbd .vl'),('system','#crw .vl'))):
                await page.click(f'#ptab button:nth-child({i+2})');await page.wait_for_timeout(3000)
                c=await page.locator(sel).count();t=(await page.locator(sel).first.inner_text()) if c else ''
                ok(f'{tag} {name} verdict',c>=1,t.replace('\n',' | '))
                ok(f'{tag} {name} no visible small print marked ab',await page.locator('#pbd .pnote.ab:visible').count()==0, f"{await page.locator('#pbd .abb').count()} About this")
                if name=='best':
                    on=await page.inner_text('#tfxseg button.on');ok(tag+' best: tfx uses same range',on=='7d',on)
                await page.screenshot(path=f'/tmp/{tag}_{i+4}{name}.png')
            # score details range changes window range
            await page.click('#ptab button:nth-child(1)');await page.wait_for_timeout(1500);await page.click('#psw button:nth-child(1)');await page.wait_for_timeout(2500)
            await page.locator('#pbd .scd.tap').first.click();await page.wait_for_timeout(1500)
            ok(tag+' sd opens at window range',await page.inner_text('#sdrg button.on')=='7d')
            ok(tag+' sd note folded',await page.locator('#bdc .abb').count()==1 and await page.locator('#bdc .pnote.ab:visible').count()==0)
            await page.screenshot(path=f'/tmp/{tag}_8sd.png')
            await page.click('#sdrg button:nth-child(1)');await page.wait_for_timeout(2000)
            await page.click('#bdx');await page.wait_for_timeout(300)
            on=await page.inner_text('#psr button.on');v=await page.inner_text('#vsv')
            ok(tag+' sd range carried to window',on=='24h' and 'last 24h' in v,on+' | '+v.replace('\n',' | '))
            await page.keyboard.press('Escape');await page.evaluate("document.getElementById('pop').classList.remove('open');document.body.style.overflow=''")
            # chart details
            for cid in ('temp','wind','rain','rh','pressure','sun','solar'):
                await page.evaluate(f"openDetail('{cid}')");await page.wait_for_timeout(500)
                t=await page.inner_text('#dpb .vl');ok(f'{tag} detail {cid}',len(t)>8,t.replace('\n',' | '))
                if cid=='temp':
                    await page.wait_for_timeout(900);await page.screenshot(path=f'/tmp/{tag}_9temp.png')
                    await page.click('#dseg button:nth-child(3)');await page.wait_for_timeout(2500)
                    t=await page.inner_text('#dpb .vl');ok(f'{tag} detail temp 30d','30 days' in t,t.replace('\n',' | '))
                await page.evaluate("closeDetail()")
            # persistence
            ls=await page.evaluate("[localStorage.getItem('station.range.history'),localStorage.getItem('station.range.window')]")
            ok(tag+' ranges saved',ls==['720','24'],str(ls))
            await page.reload();await page.wait_for_function("document.querySelector('#card-temp')&&STN.mode==='live'",timeout=20000);await page.wait_for_timeout(1500)
            ok(tag+' history range restored',await page.inner_text('#seg button.on')=='30d' and any('history?hours=720' in u for u in net.live_hits[-40:]))
            await page.click('#cbtn');await page.wait_for_timeout(2000)
            ok(tag+' window range restored',await page.inner_text('#psr button.on')=='24h')
            # top of window clear of the status bar / tops
            top=await page.evaluate("document.querySelector('#pop .pw').getBoundingClientRect().top");ok(tag+' window below top',top>=0,str(top))
            ok(tag+' no page errors',not errs,'; '.join(errs[:4])); 
            if cerr: print('  console errors:',cerr[:5])
            await ctx.close()
        await b.close()
    print(sum(res),'passed',len(res)-sum(res),'failed')
asyncio.run(main())
