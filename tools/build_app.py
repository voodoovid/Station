#!/usr/bin/env python3
"""Builds the one Station app (index.html in the public Station repo) from the Station page (history.html in the
private Logs repo). Usage: build_app.py <history.html> <station_link.js> <out index.html> <app version>
Every change is an exact text replacement that must match once, so a changed source page fails loudly."""
import sys

src, link, out, ver = sys.argv[1:5]
h = open(src, encoding="utf-8").read()
js = open(link, encoding="utf-8").read().replace("__APP_V__", ver)

def rep(old, new, count=1):
    global h
    n = h.count(old)
    if n != count:
        sys.exit("expected %d of %r, found %d" % (count, old[:70], n))
    h = h.replace(old, new)

CSS = """<style>
html{background:#0b1017;color-scheme:dark}
body::before{content:"";position:fixed;top:0;left:0;right:0;height:var(--sat,env(safe-area-inset-top));background:#0b1017;z-index:60;pointer-events:none}
#stnbar{position:fixed;top:0;left:0;right:0;z-index:2147482000;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:4px 10px;
  padding:calc(var(--sat0,env(safe-area-inset-top)) + 22px) 14px 10px;min-height:calc(var(--sat0,env(safe-area-inset-top)) + 22px + 40px);border:0;border-bottom:1px solid rgba(244,185,66,.45);
  background:#21190a;color:#f4b942;font:600 14px/1.25 -apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;cursor:pointer;text-align:center}
#stnbar[hidden]{display:none}
#stnbar b{font-weight:800;letter-spacing:.2px}
#stnbar span{color:#e9d3a2}
#stnbar span::before{content:"\\00b7";margin-right:10px;color:#a8894a}
#stnbar.none{background:#2a1116;color:#ff8a9b;border-bottom-color:rgba(255,107,139,.5)}
#stnbar.none span{color:#f3c4cc}
.srclink{background:none;border:0;padding:0;color:inherit;font:inherit;text-decoration:underline;text-underline-offset:2px;cursor:pointer}
#stnsrc{position:fixed;inset:0;z-index:2147481000;background:rgba(5,8,12,.78);display:none;align-items:center;justify-content:center;
  padding:calc(var(--sat,env(safe-area-inset-top)) + 16px) 16px calc(env(safe-area-inset-bottom) + 16px)}
#stnsrc.open{display:flex}
#stnsrc .sheet{width:100%;max-width:560px;max-height:100%;overflow-y:auto;-webkit-overflow-scrolling:touch;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 18px}
#stnsrc .fhead{display:flex;align-items:center;justify-content:space-between;gap:12px}
#stnsrc h2{margin:0;font-size:22px}
#stnsrc .panel{background:var(--bg);margin:12px 0 0;padding:12px 14px;display:block;overflow:visible}
.stnp h3{margin:0 0 10px}
#stnsrc .stnp h3{display:none}
.stns{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;align-items:center;padding:10px 12px;border-radius:12px;background:var(--card);border:1px solid var(--line)}
.stns .dot{grid-row:span 2;width:12px;height:12px;border-radius:50%;background:#8aa0bf}
.stns .dot.g{background:#47d6a0}.stns .dot.a{background:#f4b942}.stns .dot.r{background:#ff6b8b}
.stns span:last-child{color:var(--mut);font-size:14px}
.stnt{display:flex;align-items:center;gap:14px;margin:12px 0 4px;cursor:pointer}
.stnt>span{flex:1;min-width:0}.stnt small{display:block;color:var(--mut);font-size:13px;margin-top:2px}
.stnsw{flex:none;position:relative;width:52px;height:31px;border-radius:999px;border:1px solid var(--line);background:#2a3546;cursor:pointer;padding:0;transition:background .15s}
.stnsw i{position:absolute;top:2px;left:2px;width:25px;height:25px;border-radius:50%;background:#fff;transition:transform .15s}
.stnsw.on{background:#f4b942;border-color:#f4b942}.stnsw.on i{transform:translateX(21px)}
.stnf{margin-top:12px}.stnf>label{display:block;font-size:13px;color:var(--mut);margin:0 2px 6px}
.stnf .set input{flex:1;min-width:150px;width:auto;font:15px ui-monospace,SFMono-Regular,Menlo,monospace}
.stnf .set button.alt{background:transparent;color:var(--tx);border:1px solid var(--line)}
.stnf .set button.dng{color:#ff8a9b;border-color:rgba(255,107,139,.5)}
.stnm{min-height:20px;margin-top:10px;font-size:14px}
/* every window starts below the status bar and the notice (Settings and the source-reason window had fixed padding) */
html #fset{position:fixed;z-index:25;padding:calc(var(--sat,env(safe-area-inset-top)) + 12px) 16px calc(env(safe-area-inset-bottom) + 16px)}
html #bd{padding:calc(var(--sat,env(safe-area-inset-top)) + 12px) 18px calc(env(safe-area-inset-bottom) + 18px)}
</style>"""

HEAD = ('<head><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Station">'
        '<link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" type="image/png" href="apple-touch-icon.png">'
        '<link rel="preconnect" href="https://api.github.com" crossorigin>' + CSS + '<script>' + js + '</script>')

rep("<head>", HEAD)
rep("<title>Station History</title>", "<title>Station</title>")
rep('src="/icon.png"', 'src="apple-touch-icon.png"')
# footer: says which source is in use (and opens the Data source window); the connection test link no longer points at "/"
rep('Local History __VERSION__ &middot; home Wi-Fi only &middot; <a href="/" id="ctl">connection test</a>',
    'Local History __VERSION__ &middot; <button type="button" class="srclink" id="srcbtn" data-hint="Data source: live from the Mac mini or the online copy">Checking…</button> &middot; <a href="#health" id="ctl">connection test</a>')
rep("__VERSION__", ver, h.count("__VERSION__"))
# the page's version is now the app's; the server only has to be new enough
rep("const PAGE_V='%s';" % ver, "const PAGE_V='%s';const SRV_NEED=STN.SRV_NEED;const srvOK=v=>STN.vnum(v)>=STN.vnum(SRV_NEED);" % ver)
rep("set(0,j.version===PAGE_V?'g':'a',j.version===PAGE_V?'Reachable · server '+j.version+' · '+ms+' ms':'Reachable · server '+j.version+' · this page is an older copy ('+PAGE_V+') <button type=\"button\" class=\"rlb\" data-hint=\"Reload to get the newest page\" onclick=\"location.reload()\">Reload page</button>');",
    "set(0,srvOK(j.version)?'g':'a',srvOK(j.version)?'Reachable · server '+j.version+' · '+ms+' ms':'Reachable · server '+j.version+' · Station '+PAGE_V+' needs server '+SRV_NEED+' or newer: restart the Mac mini server with the newest file');")
rep("set(4,off<5?'g':off<60?'a':'r',off<5?'Within '+Math.max(1,Math.round(off))+' s':'Off by '+Math.round(off)+' s')}",
    "set(4,off<5?'g':off<60?'a':'r',off<5?'Within '+Math.max(1,Math.round(off))+' s':'Off by '+Math.round(off)+' s');\n"
    "    if(STN.mode==='online'){set(0,'a','Online copy · pushed '+STN.pushedAgo()+' by server '+j.version+' · the Mac mini isn’t being read live');set(4,'a','Not checked on the online copy')}}")
rep("set(2,age<180?'g':age<900?'a':'r',j.last?'Last reading '+dur(age):'No readings yet');",
    "set(2,age<180?'g':age<900?'a':'r',j.last?'Last reading '+dur(age)+(STN.mode==='online'?' before the online copy was made':''):'No readings yet');")
rep("hdotPut(!st.j.last||age>=900?'r':(p.j.version!==PAGE_V||age>=180)?'a':'g')}",
    "hdotPut(!st.j.last||age>=900?'r':(!srvOK(p.j.version)||age>=180)?'a':'g')}")
rep("restart it with the '+PAGE_V+' file", "restart it with the '+SRV_NEED+' file")
# Settings gets the Data source panel at the top (live/online, force-online switch, address and token)
rep("$('fsetbody').innerHTML='<div class=\"panel\"><h3>Weather station</h3>", "$('fsetbody').innerHTML=STN.panelHTML()+'<div class=\"panel\"><h3>Weather station</h3>")
rep("  $('esave').onclick=async()=>{", "  STN.bindPanel($('fsetbody'));\n  $('esave').onclick=async()=>{")
# the notice at the top pushes every page and window down by its height, so nothing sits under it or the status bar
rep("    root.style.setProperty('--sat',v+'px');",
    "    root.style.setProperty('--sat0',v+'px');root.style.setProperty('--sat',(v+STN.barH())+'px');")
rep("  function top(){", "  window.stnSat=sat;\n  function top(){")
# when the source changes (left home, came home, switch flipped) the open page reloads its data straight away
rep("openFromHash();addEventListener('hashchange',openFromHash);",
    "openFromHash();addEventListener('hashchange',openFromHash);\n"
    "addEventListener('stationmode',()=>{load();loadWind();if($('fc').classList.contains('open'))loadForecast();hdotCheck()});")
rep("fsclose:'Close',", "fsclose:'Close',srcbtn:'Data source: live from the Mac mini or the online copy',")

# ---------------- v1.25: the page behind an open window stops updating; windows open with a fade only ----------------
rep("border-radius:20px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden;animation:pin .18s ease-out}",
    "border-radius:20px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden;animation:pinf .18s ease-out}\n  @keyframes pinf{from{opacity:0}to{opacity:1}}")
rep("setInterval(()=>{if(!document.hidden)loadForecast()},60000)};",
    "setInterval(()=>{if(!document.hidden&&!(typeof bgSkip==='function'&&bgSkip()))loadForecast()},60000)};")
rep("setInterval(()=>{if(!document.hidden)load()},60000);\nsetInterval(rotateQ,15000);",
    "// v1.25: while a window covers the page, the page behind stops updating (iPad Safari left parts of the window unpainted\n"
    "// and let the 3-second wind update show through); it catches up the moment the last window closes\n"
    "const ovOpen=()=>['pop','dp','bd'].some(id=>{const e=$(id);return e&&e.classList.contains('open')})||!!($('gd')&&!$('gd').hidden);\n"
    "let bgStale=false;const bgSkip=()=>{if(ovOpen()){bgStale=true;return true}return false};\n"
    "new MutationObserver(()=>{if(bgStale&&!ovOpen()){bgStale=false;load();loadWind()}}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class','hidden']});\n"
    "setInterval(()=>{if(!document.hidden&&!bgSkip())load()},60000);\n"
    "setInterval(()=>{if(!bgSkip())rotateQ()},15000);")
rep("setInterval(()=>{if(!document.hidden)loadWind()},3000);", "setInterval(()=>{if(!document.hidden&&!bgSkip())loadWind()},3000);")

# ---------------- v1.26: signposts. Nothing moves; everything that opens something now says so ----------------
import re
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
GEAR = re.search(r'id="fgear"[^>]*>(<svg.*?</svg>)', h).group(1)
CSS126 = """
/* v1.26: a visible Details button on every chart and on the History test; named header buttons; Why on the Best source rows */
.dbtn{flex:none;display:inline-flex;align-items:center;gap:1px;height:30px;padding:0 6px 0 11px;border-radius:9px;border:1px solid var(--line);background:#101722;color:var(--tx);font:700 13px/1 inherit;font-family:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:border-color .12s,background .12s}
.dbtn svg{width:14px;height:14px;color:#f4b942}
.dbtn:hover{border-color:#f4b942}.dbtn:active{background:#16202e}
.dbtn:focus-visible{outline:2px solid #f4b942;outline-offset:2px}
.ch{align-items:center}.ch .ro{margin-left:auto}
#fc #fbody #tpanel .ph{align-items:center}#tpanel .ph .ps{margin-left:auto}
.bsr .bsv{margin-left:auto}
.bsr .bsm{flex:1 1 calc(100% - 58px)}
.bsw{order:4;flex:none;display:inline-flex;align-items:center;gap:1px;font-size:12px;font-weight:700;color:var(--mut);letter-spacing:.2px}
.bsw svg{width:13px;height:13px}.bsr:hover .bsw{color:var(--tx)}
.ibtn.lb{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:0}
.ibtn.lb svg{width:19px;height:19px}
.ibtn.q.lb{font-size:19px;line-height:19px}
.ibtn .cap{font-size:9.5px;line-height:1;font-weight:650;letter-spacing:.1px;color:var(--mut);font-family:inherit}
.ibtn.lb .hdot{bottom:auto;top:5px;right:5px;width:8px;height:8px}
.ibtn.lb .rdot{top:16px;right:auto;left:5px;width:8px;height:8px}
.ibtn.lb .gdot{top:5px;right:5px;width:8px;height:8px}
#cbtn.lb .gdot,#fstn.lb .gdot{right:auto;left:5px}
@media(min-width:761px){.hctl .seg button{padding:9px 13px;min-width:50px}}
"""
rep("</style></head><body>", CSS126 + "</style></head><body>")
rep("const KMH=3.6;", "const KMH=3.6;\nconst CHEV='" + CHEV + "';")
# 1. every chart card: Details button (press and hold still works)
rep("""<div class="ro" id="ro-'+c.id+'"></div></div><canvas""",
    """<div class="ro" id="ro-'+c.id+'"></div><button type="button" class="dbtn" data-det="'+c.id+'" data-hint="Open the '+c.title+' details window" aria-label="'+c.title+' details">Details'+CHEV+'</button></div><canvas""")
rep("$('dpclose').onclick=closeDetail;",
    "$('dpclose').onclick=closeDetail;\n$('charts').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.dbtn');if(b)openDetail(b.dataset.det)});")
rep("<br>Press and hold a chart for details</div>", "<br>Tap Details on any chart for more, or press and hold it</div>")
# 2. History test panel on Station Forecast: Details button (press and hold still works)
rep('<span class="ps">scored every hour · hold for details</span>',
    """<span class="ps">scored every hour</span><button type="button" class="dbtn" id="tdet" data-hint="Open the full History test breakdown" aria-label="History test details">Details'+CHEV+'</button>""")
rep("['pointerup','pointercancel'].forEach(n=>fc.addEventListener(n,stop));",
    "['pointerup','pointercancel'].forEach(n=>fc.addEventListener(n,stop));\n  fc.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#tdet'))openCompare()});")
# 3. Best source rows say they open something
rep("""<span class="bsv">'+dgF(r.mae)+'</span></button>""", """<span class="bsv">'+dgF(r.mae)+'</span><span class="bsw">Why'+CHEV+'</span></button>""")
# 4. header buttons carry their names; Settings is on Station History too
rep('class="ibtn" id="cbtn"', 'class="ibtn lb" id="cbtn"')
rep('</svg><i class="rdot"></i><i class="hdot" id="hdot">', '</svg><span class="cap">Station</span><i class="rdot"></i><i class="hdot" id="hdot">')
rep('class="ibtn" id="fstn"', 'class="ibtn lb" id="fstn"')
rep('</svg><i class="rdot"></i><i class="hdot" id="fhdot">', '</svg><span class="cap">Station</span><i class="rdot"></i><i class="hdot" id="fhdot">')
rep("""<button class="ibtn q" id="gbtn" type="button" aria-label="User's guide">?</button>""",
    """<button class="ibtn q lb" id="gbtn" type="button" aria-label="User's guide">?<span class="cap">Guide</span></button>"""
    '<button class="ibtn lb" id="hgear" type="button" aria-label="Settings" data-hint="Settings: data source and station elevation">' + GEAR + '<span class="cap">Settings</span><i class="gdot"></i></button>')
rep("""<button class="ibtn q" id="fguide" type="button" aria-label="User's guide">?</button>""",
    """<button class="ibtn q lb" id="fguide" type="button" aria-label="User's guide">?<span class="cap">Guide</span></button>""")
rep('class="ibtn" id="fgear"', 'class="ibtn lb" id="fgear"')
rep('</svg><i class="gdot"></i></button></div></div>', '</svg><span class="cap">Settings</span><i class="gdot"></i></button></div></div>')
rep("fgear:'Settings',", "fgear:'Settings: data source and station elevation',")
# 5. the Settings window no longer lives inside the Forecast page, so it opens over either page
rep('  <div id="fset"><div class="sheet"><div class="fhead"><h2>Settings</h2><button class="xbtn" id="fsclose" type="button">Done</button></div><div id="fsetbody"></div></div></div>\n</div></div>',
    '</div></div>\n<div id="fset" role="dialog" aria-modal="true" aria-label="Settings"><div class="sheet"><div class="fhead"><h2>Settings</h2><button class="xbtn" id="fsclose" type="button" data-hint="Close Settings">Done</button></div><div id="fsetbody"></div></div></div>')
rep("$('fgear').onclick=()=>{renderSettings();$('fset').classList.add('open')};",
    "// v1.26: Settings opens over either page; over Station History it also holds the page still behind it\n"
    "const setOpen=()=>{renderSettings();$('fset').classList.add('open');if(!lastF)loadForecast();\n"
    "  if(!$('fc').classList.contains('open')&&!document.body.dataset.sov){document.body.dataset.sov=document.body.style.overflow||'-';document.body.style.overflow='hidden'}};\n"
    "const setClose=()=>{$('fset').classList.remove('open');const v=document.body.dataset.sov;\n"
    "  if(v){delete document.body.dataset.sov;if(!$('fc').classList.contains('open'))document.body.style.overflow=v==='-'?'':v}};\n"
    "$('fgear').onclick=setOpen;$('hgear').onclick=setOpen;")
rep("$('fsclose').onclick=()=>$('fset').classList.remove('open');", "$('fsclose').onclick=setClose;")
rep("$('fset').addEventListener('click',e=>{if(e.target===$('fset'))$('fset').classList.remove('open')});",
    "$('fset').addEventListener('click',e=>{if(e.target===$('fset'))setClose()});\naddEventListener('keydown',e=>{if(e.key==='Escape'&&$('fset').classList.contains('open'))setClose()});")
rep("$('fgear').classList.toggle('alert',f.elevation_m==null);", "['fgear','hgear'].forEach(i=>$(i).classList.toggle('alert',f.elevation_m==null));")
# the forecast is fetched once at start, so Settings and Station Forecast open with their data already there
rep("build();load();loadWind();", "build();load();loadWind();loadForecast();")
# 6. the guide says the same
rep("Press and hold a chart for its detail window. Pick a range inside it. Tap outside to close.",
    "Tap Details on a chart, or press and hold it, for its detail window. Pick a range inside it. Tap outside to close.")
rep("<small>Press and hold</small>", "<small>Tap Details</small>")
rep("Press and hold the panel for the full breakdown and the comparison with Environment Canada.",
    "Tap Details on the panel, or press and hold it, for the full breakdown and the comparison with Environment Canada.")
rep("Enter your station’s elevation so pressure can be judged against sea level. A red dot means it isn’t set yet.",
    "On both pages. Choose the data source, and enter your station’s elevation so pressure can be judged against sea level. A red dot means the elevation isn’t set yet.")
rep("Tap a source for why it ranks there (including how it does near term versus a day out).", "Tap a source (Why) for why it ranks there (including how it does near term versus a day out).")
# guide samples of the named buttons match the real ones
rep('<span class="ibtn q">?</span>', '<span class="ibtn q lb">?<span class="cap">Guide</span></span>')
h, n = re.subn(r'(<span class="ibtn (?:alert|rt))(">)(<svg.*?</svg>)(<i class="(?:gdot|rdot)"></i>\s*</span></div><div class="gx"><b>(Station window|Rain test tab|Settings)</b>)',
               lambda m: m.group(1) + ' lb' + m.group(2) + m.group(3) + '<span class="cap">' + ('Settings' if m.group(5) == 'Settings' else 'Station') + '</span>' + m.group(4), h, flags=re.S)
if n != 3:
    sys.exit("expected 3 guide button samples, found %d" % n)


# ---------------- v1.27: one Station menu. The Station button opens the same menu on both pages ----------------
GRID = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></svg>'
CSS127 = """
/* v1.27: the Station menu (five destinations, each with what it answers and its status) and the Menu button that returns to it */
#pop.mn .pwb{padding-top:14px}
.mnl{display:flex;flex-direction:column;gap:10px}
.mnr{display:flex;align-items:center;gap:14px;width:100%;text-align:left;font:inherit;font-family:inherit;color:var(--tx);background:#0b1017;border:1px solid var(--line);border-radius:14px;padding:15px 12px 15px 16px;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .12s,border-color .12s}
.mnr:hover{background:#131c29;border-color:#2c3b50}.mnr:active{background:#16202e}
.mnr:focus-visible{outline:2px solid #f4b942;outline-offset:2px}
.mnt{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.mnt b{font-size:18px;font-weight:800;letter-spacing:-.2px}
.mnt>span{color:var(--mut);font-size:14px;line-height:1.35}
.mns{flex:none;display:inline-flex;align-items:center;justify-content:flex-end;gap:8px;max-width:40%;font-size:14px;font-weight:650;color:var(--tx);text-align:right}
.mns:empty{display:none}
.mns .dot{width:11px;height:11px}
.mns .dot.y{background:#f4b942}
.mnr>svg{flex:none;width:18px;height:18px;color:#f4b942}
@media(max-width:640px){.mnr{flex-wrap:wrap;gap:8px 10px;padding:13px 10px 13px 14px}.mnt{flex:1 1 calc(100% - 30px)}.mnt b{font-size:17px}.mnr>svg{order:2}.mns{order:3;flex:1 1 100%;max-width:none;justify-content:flex-start;text-align:left;font-size:13.5px}}
#pmenu{justify-self:end;display:inline-flex;align-items:center;gap:7px;height:40px;padding:0 14px 0 12px;font-size:15px}
#pmenu[hidden]{display:none}
#pmenu svg{width:16px;height:16px;color:#f4b942}
@media(max-width:760px){#pop.bt .pwh{grid-template-columns:minmax(0,1fr) auto}#pop.bt .pwh>div:first-child{grid-column:1/-1}}
"""
rep("</style></head><body>", CSS127 + "</style></head><body>")
rep('</span></button><div class="dctl"><div class="seg" id="pseg" hidden></div>',
    '</span></button><button class="xbtn" id="pmenu" type="button" hidden aria-label="Station menu" data-hint="Back to the Station menu">' + GRID + 'Menu</button><div class="dctl"><div class="seg" id="pseg" hidden></div>')
# every window starts without the menu's extras; the menu and the tabs switch them on themselves
rep("  $('pseg').hidden=true;$('ptabs').hidden=true;$('pnav').hidden=!nav;",
    "  $('pseg').hidden=true;$('ptabs').hidden=true;$('pmenu').hidden=true;el.classList.remove('mn');$('pnav').hidden=!nav;")
rep("  $('pop').classList.add('bt','wide');", "  $('pop').classList.add('bt','wide');$('pmenu').hidden=false;")
rep("const TAB={from:'history',sub:'sources'};",
    "const TAB={from:'history',sub:'sources'};\n"
    "// v1.27: the Station menu. What each destination answers, in plain words, with its status beside it\n"
    "const MDESC={forecasts:'How accurate is my forecast? Mine against Tempest and Environment Canada, plus the learning test.',\n"
    "  best:'Which outside forecast is best here? Ranked hour by hour, 1 to 24 hours ahead.',\n"
    "  rain:'Is the rain right? Your manual gauge against Station and Tempest online, and today’s rain hour by hour.',\n"
    "  records:'Record highs and lows, this week against last, rain by month and the battery.',\n"
    "  health:'Is everything working? Connections to the Mac mini and the data checks.'};\n"
    "const MENU={best:null,at:0,tok:0};\n"
    "function menuStat(k){\n"
    "  if(k==='forecasts')return typeof lastF==='object'&&lastF&&lastF.method?(lastF.method==='learning'?['y','Learning forecast is on']:['','Classic forecast is on']):['',''];\n"
    "  if(k==='best'){const r=MENU.best&&MENU.best.temp&&MENU.best.temp.rank;return r&&r.length?['','Leading: '+BSN[r[0].k][0]]:[' ',MENU.best?'Not enough scored yet':'']}\n"
    "  if(k==='rain')return $('cbtn').classList.contains('rt')?['y','Test scheduled or running']:['','No test running'];\n"
    "  if(k==='records')return data.length?($('cbtn').classList.contains('alert')?['r','Battery low']:['g','Battery OK']):['',''];\n"
    "  const c=($('hdot').className.match(/\\b[gar]\\b/)||[''])[0];return c==='g'?['g','All working']:c==='a'?['a','Worth a look']:c==='r'?['r','Problem found']:['w','Checking…'];\n"
    "}\n"
    "function menuHTML(){\n"
    "  return '<div class=\"mnl\">'+TABS.map(([k,n])=>{const s=menuStat(k),d=s[0].trim();\n"
    "    return '<button type=\"button\" class=\"mnr\" data-mn=\"'+k+'\" data-hint=\"Open '+n+'\"><span class=\"mnt\"><b>'+n+'</b><span>'+MDESC[k]+'</span></span>'+\n"
    "      '<span class=\"mns\">'+(s[1]?(d?'<i class=\"dot '+d+'\"></i>':'')+s[1]:'')+'</span>'+CHEV+'</button>'}).join('')+'</div>'+\n"
    "    '<div class=\"pnote\" style=\"margin-top:14px\">Inside any of these, the tabs along the top switch between them and Menu comes back here. <span class=\"y\">Amankenzie</span> Local History '+PAGE_V+'</div>';\n"
    "}\n"
    "function openMenu(){\n"
    "  const tok=openPop('Station','Choose where to go',true,menuHTML(),true);MENU.tok=tok;\n"
    "  TAB.from=$('fc').classList.contains('open')?'forecast':'history';\n"
    "  const nv=$('pnav');nv.innerHTML=NAVH[TAB.from];nv.hidden=false;\n"
    "  const lbl=TAB.from==='forecast'?'To Station Forecast':'To Station History';nv.setAttribute('aria-label',lbl);nv.dataset.hint='Back to '+lbl.slice(3);\n"
    "  $('pop').classList.add('bt','wide','mn');\n"
    "  menuLoad();\n"
    "}\n"
    "const menuDraw=()=>{if(POP.tok===MENU.tok&&$('pop').classList.contains('mn')&&$('pop').classList.contains('open'))$('pbd').innerHTML=menuHTML()};\n"
    "// the Best source leader is fetched ahead of time (at start and whenever the menu opens), so the menu never waits for it\n"
    "async function menuLoad(){\n"
    "  if(Date.now()-MENU.at<120000)return;MENU.at=Date.now();\n"
    "  try{const r=await fetch('/api/hourly',{cache:'no-store'});if(!r.ok)throw 0;const j=await r.json();if(j&&j.temp){MENU.best=j;menuDraw()}}catch(_){MENU.at=0}\n"
    "}\n"
    "$('pbd').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.mnr');if(!b)return;const t=TABS.find(x=>x[0]===b.dataset.mn);if(t)t[3]()});\n"
    "$('pmenu').onclick=()=>openMenu();\n"
    "setTimeout(()=>menuLoad(),2500);")
rep("$('cbtn').addEventListener('click',()=>openConn());", "$('cbtn').addEventListener('click',()=>openMenu());")
rep("$('fstn').onclick=openTf;", "$('fstn').onclick=()=>openMenu();")
rep("  const t=TABS.find(x=>x[0]===(k==='station'?'health':k));if(t)setTimeout(t[3],0);",
    "  if(k==='station'){setTimeout(openMenu,0);return}\n  const t=TABS.find(x=>x[0]===k);if(t)setTimeout(t[3],0);")
h = h.replace("Station window: forecasts, rain test, records and health", "Station menu: forecasts, best source, rain test, records and health")
rep("One button on each page opens one window with five tabs, in this order: Forecasts, Best source, Rain test, Records and Health. Tap a tab to switch without closing. On Station Forecast it opens Forecasts; on Station History it opens Health.",
    "The Station button opens the same menu on both pages: Forecasts, Best source, Rain test, Records and Health, each with what it answers and its status. Tap one to open it. Inside, the tabs along the top switch between them without closing, and Menu goes back to the menu.")
rep("<b>Station window</b>", "<b>Station menu</b>")

open(out, "w", encoding="utf-8").write(h)
print("built", out, ver, len(h), "bytes")
