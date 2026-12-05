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



# ---------------- v1.28: regrouped by question. Five tabs, each answering one thing; nothing is listed twice ----------------
# (v1.27's extra Station menu was removed again: the Station button opens the window itself, on My forecast, from both pages)
CSS128 = """
/* v1.28: tabs regrouped by question. Settings now sits on the System tab */
#sysset .panel{background:var(--bg);margin:12px 0 0;padding:12px 14px;display:block;overflow:visible}
#sysset .panel h3{margin-bottom:10px}
#pop input{-webkit-user-select:text;user-select:text}
#tfxseg{margin:0 0 10px}
@media(max-width:760px){#tfxseg button{flex:1;min-width:0;padding:9px 0}}
#psw button{white-space:nowrap}
"""
rep("</style></head><body>", CSS128 + "</style></head><body>")

# typing and pasting must work in the window's own boxes (Settings is inside it now)
rep("$('pop').addEventListener('contextmenu',e=>e.preventDefault());\n$('pop').addEventListener('selectstart',e=>e.preventDefault());",
    "$('pop').addEventListener('contextmenu',e=>{if(!(e.target.closest&&e.target.closest('input')))e.preventDefault()});\n"
    "$('pop').addEventListener('selectstart',e=>{if(!(e.target.closest&&e.target.closest('input')))e.preventDefault()});")
# Settings can draw into any holder (the System tab)
rep("function renderSettings(){", "function renderSettings(T){T=T||$('fsetbody');T.dataset.f=lastF?'1':'';")
rep("  $('fsetbody').innerHTML=STN.panelHTML()+", "  T.innerHTML=STN.panelHTML()+")
rep("  STN.bindPanel($('fsetbody'));", "  STN.bindPanel(T);")
rep("  if($('fset').classList.contains('open'))renderSettings();", "  {const ss=$('sysset');if(ss&&!ss.dataset.f)renderSettings(ss)}")
# the Station button opens the same thing on both pages
rep("$('cbtn').addEventListener('click',()=>openConn());", "$('cbtn').addEventListener('click',()=>{TAB.sub='vs';openMine()});")
rep("$('fstn').onclick=openTf;", "$('fstn').onclick=()=>{TAB.sub='vs';openMine()};")
rep("  const t=TABS.find(x=>x[0]===(k==='station'?'health':k));if(t)setTimeout(t[3],0);",
    "  setTimeout(()=>{const q=NKEY[k]||k,t=NTABS.find(x=>x[0]===q);if(t)t[3]()},0);")
# System: the connection test becomes its first part
rep("async function openConn(){", "async function openConn0(){")
rep("Fetch both forecasts now and run the checks again", "Fetch every outside forecast now and run the checks again")
rep("Fetches the Tempest and Environment Canada forecasts right now, then runs every check again.", "Fetches every outside forecast right now, then runs every check again.")
rep("""    '<div class="pnote">The rain test and today’s hour-by-hour rain are on the Rain test tab. Tap anywhere outside this window to close it. <span class="y">Amankenzie</span> Local History '+PAGE_V+'</div>',true);""",
    "    '',true);")
rep("fetch('/api/tfcheck',{cache:'no-store'}).catch(()=>{}).then(()=>{if(POP.tok===tok)openConn()})",
    "Promise.all([fetch('/api/tfcheck',{cache:'no-store'}).catch(()=>{}),fetch('/api/hourlycheck',{cache:'no-store'}).then(r=>r.json()).then(j=>{if(j.temp){BS=j;SYS.hourly=j}}).catch(()=>{})]).then(()=>{if(POP.tok===tok)openConn()})")
rep("'Not set up. See “Switch it on” on the Forecasts tab.'", "'Not set up. See “Switch it on” on the Best source tab.'")
rep("'Not set up. See “Switch it on” below.'", "'Not set up. See “Switch it on” on the Best source tab.'")
# the feels-like saving lights are shown once, on the System tab
rep("""  const chk='<div class="chc"><div class="cht"><div><h4>Feels-like saving</h4>""", """  const chk='',chk0='<div class="chc"><div class="cht"><div><h4>Feels-like saving</h4>""")
# Records: the battery moves to System
m = re.search(r"  let o=('<div class=\"ph2\" style=\"margin-top:12px\">Station health<small>battery and signal freshness</small></div>'\+.*?\+batSVG\(B\));\n", h, flags=re.S)
if not m:
    sys.exit("battery block not found")
BAT = m.group(1)
h = h[:m.start()] + "  let o='';\n" + h[m.end():]
# Best source: the lights and their button move to System; Tempest against Environment Canada joins this tab
m = re.search(r"  o\+='<div class=\"ph2\">Forecast saving<small>green = saving</small></div>'\+bsLights\(j\);\n  o\+='<div class=\"ckrow\"><button class=\"gobtn\" id=\"bsrun\".*?</div>';\n", h, flags=re.S)
if not m:
    sys.exit("best-source lights block not found")
h = h[:m.start()] + "  o+=bsSaving(j);\n" + h[m.end():]
rep("  $('pbd').innerHTML=o;\n}\nasync function loadBest(tok){", "  o+=tfxWrap();$('pbd').innerHTML=o;tfxBind();\n}\nasync function loadBest(tok){")
i = h.index("function tfHTML(c){"); j = h.index("\nasync function loadTf(", i)
TF = h[i:j]
TFX = TF[TF.index("  if(!T.configured)o+="):]
if TFX.count("on the Health tab") != 1:
    sys.exit("tfx: Health tab mention")
TFX = TFX.replace("on the Health tab", "on the System tab")

JS128 = r"""
// ---------------- v1.28: regrouped by question ----------------
// Five tabs, each answering one thing: My forecast (how accurate is it?), Best source (which outside forecast is best here?),
// Rain check, Records, and System (is everything working? connections, forecast saving, battery, settings).
// Same-named functions here replace the earlier ones above (a later function declaration wins).
const NTABS=[['mine','My forecast','How accurate is my forecast? Against others, hour by hour, and the learning test',()=>openMine()],
  ['best','Best source','Which outside forecast is best here? The ranking, and Tempest against Environment Canada',()=>openBest()],
  ['rain','Rain check','Is the rain right? The manual gauge test and today’s rain, hour by hour',()=>openRain()],
  ['records','Records','Records, this week against last, and rain by month',()=>openStation()],
  ['system','System','Is everything working? Connections, forecast saving, battery and settings',()=>openConn()]];
const NKEY={forecasts:'mine',health:'system',station:'mine',settings:'system'};
const NSUB={vs:'<span class="y">Amankenzie</span> vs Tempest vs Environment Canada',hours:'Each hour ahead, scored against your station',learn:'Learning forecast against classic',
  best:'Which outside forecast is best here',rain:'Manual gauge vs Station raw and Tempest',records:'Records, week on week and rain by month',system:'Connections, battery and settings'};
const MINE=[['vs','Against others','Your forecast against Tempest and Environment Canada, 1 to 6 hours ahead'],
  ['hours','Hour by hour','How each of the 6 hours ahead did, and the most recent forecasts'],
  ['learn','Learning test','Learning against classic: the backtest']];
const WAIT='<div class="pwait">Loading…</div>';
const FOOT=()=>'<div class="pnote" style="margin-top:14px"><span class="y">Amankenzie</span> Local History '+PAGE_V+'</div>';
TAB.sub='vs';
function openMine(){TAB.sub==='hours'?openCompare():TAB.sub==='learn'?openBacktest():openTf()}
function tabbed(key){
  key=NKEY[key]||key;
  // the return button names the page underneath: Station Forecast when it is open, otherwise Station History
  TAB.from=$('fc').classList.contains('open')?'forecast':'history';
  const nv=$('pnav');nv.innerHTML=NAVH[TAB.from];nv.hidden=false;
  const lbl=TAB.from==='forecast'?'To Station Forecast':'To Station History';nv.setAttribute('aria-label',lbl);nv.dataset.hint='Back to '+lbl.slice(3);
  $('pop').classList.add('bt','wide');
  $('pt').textContent='Station';$('psb').innerHTML=NSUB[key==='mine'?TAB.sub:key];$('psb').style.display='';
  const tb=$('ptab');tb.innerHTML='';
  NTABS.forEach(([k,n,h,fn])=>{const b=document.createElement('button');b.type='button';b.textContent=n;b.dataset.hint=h;b.setAttribute('role','tab');
    b.className=(k===key?'on':'')+(k==='system'&&$('cbtn').classList.contains('alert')?' al':'');b.setAttribute('aria-selected',k===key);b.onclick=()=>{if(k!==key)fn()};tb.appendChild(b)});
  if(key==='mine'){const pb=$('pbd');pb.innerHTML='<div id="pfx"><div class="tf3sw" id="psw"></div><div class="seg" id="psr" hidden></div></div><div id="pfb">'+pb.innerHTML+'</div>';
    const sw=$('psw');MINE.forEach(([k,n,h])=>{const b=document.createElement('button');b.type='button';b.textContent=n;b.dataset.hint=h;b.className=k===TAB.sub?'on':'';
      b.onclick=()=>{if(k===TAB.sub)return;TAB.sub=k;openMine()};sw.appendChild(b)})}
  $('ptabs').hidden=false;
}
// one range selector, used wherever a view is scored over a range
function rangeSeg(sg,cur,pick){
  sg.innerHTML='';sg.hidden=false;
  RANGES.forEach(([n,h])=>{const v=h>=43800?0:h,b=document.createElement('button');b.type='button';b.textContent=n;b.className=v===cur()?'on':'';b.dataset.hint=v?'Score the last '+n:'Score everything saved';
    b.onclick=()=>{if(v===cur())return;[...sg.children].forEach(x=>x.className=x===b?'on':'');pick(v)};sg.appendChild(b)});
}
// ---- My forecast › Against others: temperature and feels-like, the four forecasts on the same hours, 1 to 6 h ahead ----
function vsDraw(tok){
  PB().innerHTML='<div id="tf3box">'+(tf3Last||'<div class="pnote">Loading the temperature comparison…</div>')+'</div>'+
    '<div id="ff3box">'+(ff3Last||'<div class="pnote">Loading the feels-like comparison…</div>')+'</div>'+
    '<div class="pnote" style="margin-top:14px">Tempest against Environment Canada over their longer range is on the Best source tab. The saving lights are on the System tab. <span class="y">Amankenzie</span> Local History '+PAGE_V+'</div>';
  loadTf3(tok);loadFf3(tok);sdPreload();
}
function openTf(){
  TAB.sub='vs';
  const tok=openPop('Station','',true,WAIT,true);
  tabbed('mine');
  rangeSeg($('psr'),()=>tfH,v=>{tfH=v;tf3Last='';ff3Last='';TFX.last='';SD.cache={};vsDraw(tok)});
  SD.cache={};vsDraw(tok);
}
// ---- My forecast › Hour by hour: what used to be the separate History test details window ----
async function loadCompare(tok){
  try{const r=await fetch('/api/compare?hours='+cmpH,{cache:'no-store'});if(!r.ok)throw new Error('HTTP '+r.status);const c=await r.json();
    if(POP.tok===tok)PB().innerHTML=cmpHTML(c)+FOOT()}
  catch(e){if(POP.tok===tok)PB().innerHTML='<div class="pwait">Can’t reach the Mac mini<br>'+e.message+'</div>'}
}
function openCompare(){
  TAB.sub='hours';
  const tok=openPop('Station','',true,WAIT,true);
  tabbed('mine');
  rangeSeg($('psr'),()=>cmpH,v=>{cmpH=v;PB().innerHTML=WAIT;loadCompare(tok)});
  loadCompare(tok);
}
// ---- Best source: the ranking, then Tempest against Environment Canada over their longer range (was section 3 of Sources) ----
const TFX={last:''};
function bsSaving(j){
  const s=['om','ec','tf'].map(k=>j.src[k]),lb=s.some(x=>x.error)?'r':s.some(x=>!x.runs||(j.now-x.last)>=7200)?'a':'g';
  return '<div class="cr" style="margin-top:14px"><span class="dot '+lb+'"></span><span class="k">Forecast saving</span><span class="v">'+(lb==='g'?'All three saving · details on the System tab':'Needs a look · see the System tab')+'</span></div>';
}
function tfxHTML(c){
  const T=c.tf,E=c.ec,A=c.all,Bk=c.buckets,K2=['tf','ec'];
  const since=Math.min(...[T.since,E.since].filter(Boolean));
  let o='';
__TFX__
}
function tfxWrap(){
  return '<div class="ph2" style="margin-top:24px">Tempest vs Environment Canada<small>the two outside forecasts over their longer range: temperature and rain</small></div>'+
    '<div class="seg" id="tfxseg"></div><div id="tfxbox">'+(TFX.last||'<div class="pnote">Loading…</div>')+'</div>';
}
function tfxBind(){const sg=$('tfxseg');if(!sg)return;
  rangeSeg(sg,()=>tfH,v=>{tfH=v;tf3Last='';ff3Last='';TFX.last='';$('tfxbox').innerHTML='<div class="pnote">Loading…</div>';tfxLoad(POP.tok)})}
async function tfxLoad(tok){
  let out;
  try{const r=await fetch('/api/tfcompare?hours='+tfH,{cache:'no-store'});if(!r.ok)throw new Error('HTTP '+r.status);out=tfxHTML(await r.json())}
  catch(e){out='<div class="pnote">This comparison is unavailable: '+e.message+'</div>'}
  TFX.last=out;if(POP.tok===tok&&$('tfxbox'))$('tfxbox').innerHTML=out;
}
function openBest(){
  const tok=openPop('Station','',true,WAIT,true);
  tabbed('best');
  if(BS)renderBest();          // the last ranking shows at once, then refreshes
  loadBest(tok);tfxLoad(tok);
}
// ---- System: connections and data checks, every saving light once, the battery, then Settings ----
const SYS={hourly:null,feels:null,rec:null,err:{},toSet:false};
function batteryHTML(j){
  const B=j.battery,st=BATW[B.status]||BATW.unknown,age=B.t?j.now-B.t:null;
  return __BAT__;
}
function sysPart(k,html){return SYS[k]?html(SYS[k]):'<div class="pnote">'+(SYS.err[k]?'Couldn’t load this part.':'Loading…')+'</div>'}
function sysFs(){
  return '<div class="ph2">Hourly forecast saving<small>used by Best source · green = saving</small></div>'+sysPart('hourly',bsLights)+
    '<div class="ph2">Feels-like saving<small>used by My forecast · saved every hour</small></div>'+sysPart('feels',ff3Checks);
}
function sysBat(){return SYS.rec?batteryHTML(SYS.rec):'<div class="ph2" style="margin-top:12px">Station health<small>battery and signal freshness</small></div>'+sysPart('rec',batteryHTML)}
function sysGo(){if(!SYS.toSet)return;const el=$('sysseth'),pb=$('pbd');if(el)pb.scrollTop+=el.getBoundingClientRect().top-pb.getBoundingClientRect().top-10}
['wheel','touchstart','pointerdown','keydown'].forEach(n=>$('pbd').addEventListener(n,()=>{SYS.toSet=false},{passive:true}));
function openConn(o){
  const p=openConn0(),tok=POP.tok,crw=$('crw');
  if(!crw)return p;
  if(!SYS.hourly&&BS)SYS.hourly=BS;
  crw.insertAdjacentHTML('afterend','<div id="sysfs">'+sysFs()+'</div>');
  $('pbd').insertAdjacentHTML('beforeend','<div id="sysbat">'+sysBat()+'</div>'+
    '<div class="ph2" id="sysseth" style="margin-top:24px">Settings<small>data source and station elevation</small></div><div id="sysset"></div>'+FOOT());
  renderSettings($('sysset'));
  if(!lastF)loadForecast();
  SYS.toSet=!!(o&&o.set);sysGo();[250,900,2500].forEach(ms=>setTimeout(()=>{if(POP.tok===tok)sysGo()},ms));
  const live=()=>POP.tok===tok&&$('sysfs');
  const get=(u,k,draw)=>fetch(u,{cache:'no-store'}).then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{SYS[k]=j;SYS.err[k]=0}).catch(()=>{SYS.err[k]=1}).then(()=>{if(live()){draw();sysGo()}});
  get('/api/hourly','hourly',()=>{$('sysfs').innerHTML=sysFs()});
  get('/api/feels3?hours=24&lead=3','feels',()=>{$('sysfs').innerHTML=sysFs()});
  get('/api/records','rec',()=>{$('sysbat').innerHTML=sysBat()});
  return p;
}
// the gear on both pages opens System at Settings
$('fgear').onclick=$('hgear').onclick=()=>openConn({set:1});
"""
JS128 = JS128.replace("__TFX__", TFX.rstrip().rstrip("}").rstrip()).replace("__BAT__", BAT)
rep("</script></body></html>", JS128 + "</script></body></html>")

# wording everywhere follows the new names
h = h.replace("Station window: forecasts, rain test, records and health", "Station window: my forecast, best source, rain check, records and system")
rep("One button on each page opens one window with five tabs, in this order: Forecasts, Best source, Rain test, Records and Health. Tap a tab to switch without closing. On Station Forecast it opens Forecasts; on Station History it opens Health. The button’s dot shows the last check. A red dot on the left (and on the Records tab) means the battery is low.",
    "The Station button opens the same window on both pages. Its five tabs each answer one question: My forecast (how accurate is it?), Best source (which outside forecast is best here?), Rain check (is the rain right?), Records, and System (is everything working?). Tap a tab to switch without closing. The button’s dot shows the last check. A red dot on the left (and on the System tab) means the battery is low.")
rep("<b>Health tab</b><span>Its small dot shows the last check", "<b>System tab</b><span>The Station button’s small dot shows the last check")
rep("The Tempest and Environment Canada forecast lights live here too, with Check forecasts now.",
    "Every forecast-saving light is here, with one Check forecasts now button, followed by the battery and Settings (data source and station elevation).")
rep("Its lights show whether each source is saving.</span>", "Below the ranking: Tempest against Environment Canada over their longer range. The saving lights are on the System tab.</span>")
rep("<b>Rain test tab</b>", "<b>Rain check tab</b>")
rep("Tap Details on the panel, or press and hold it, for the full breakdown and the comparison with Environment Canada.",
    "Tap Details on the panel, or press and hold it: it opens My forecast, Hour by hour, with the full breakdown and the comparison with Environment Canada.")
rep("<b>Learning test</b><span>Forecasts tab, Learning test switch.", "<b>Learning test</b><span>My forecast tab, Learning test.")
rep("<span>Forecasts tab, Sources. Compares", "<span>My forecast tab, Against others. Compares")
rep("its saving lights are on the Health tab.", "its saving lights are on the System tab.")
rep("On both pages. Choose the data source, and enter your station’s elevation", "On both pages. Opens the System tab at Settings: choose the data source, and enter your station’s elevation")

# ---------------- v1.29: calmer screens. A one-line verdict first, one remembered range per window, small print behind "About this" ----------------
CSS129 = """
/* v1.29: verdict line at the top of a screen; About this folds the small print away */
.vl{display:flex;align-items:flex-start;gap:12px;border-radius:14px;padding:12px 14px;border:1px solid var(--line);background:#101722;margin:2px 0 12px}
.vl>.dot{flex:none;width:12px;height:12px;border-radius:50%;margin-top:6px;background:#6b7a90}
.vl>.dot.g{background:#2fd17c}.vl>.dot.a{background:#f5c542}.vl>.dot.r{background:#ff5a6e}
.vl.g{border-color:#1f6b50;background:#10261f}.vl.a{border-color:#7a6320;background:#262011}.vl.r{border-color:#7a2b3b;background:#2a1419}
.vl>div{flex:1;min-width:0}
.vl b{display:block;font-size:17px;line-height:1.3;font-weight:700;color:var(--tx)}
.vl span.t{display:block;color:var(--mut);font-size:13.5px;line-height:1.4;margin-top:3px}
#dpb .vl{margin:0 0 6px}
#crw .vl{margin-top:12px}
.abt{margin:6px 0 2px}
.abb{display:inline-flex;align-items:center;gap:1px;min-height:34px;padding:0 6px 0 0;border:0;background:none;color:var(--mut);font:650 13px/1 inherit;font-family:inherit;letter-spacing:.1px;cursor:pointer;-webkit-tap-highlight-color:transparent}
.abb svg{width:13px;height:13px;color:#f4b942;transition:transform .15s}
.abb[aria-expanded="true"]{color:var(--tx)}.abb[aria-expanded="true"] svg{transform:rotate(90deg)}
.abb:hover{color:var(--tx)}.abb:focus-visible{outline:2px solid #f4b942;outline-offset:2px;border-radius:6px}
.abx[hidden]{display:none}
.abx{padding:0 0 6px}.abx .pnote{margin-top:0}.abx .pnote+.pnote{margin-top:8px}
"""
rep("</style></head><body>", CSS129 + "</style></head><body>")

# 1. one remembered range per window. Station History (and its chart details) keeps its own; the Station window keeps one for every tab
rep("let hours=24,data=[],cursor=null;",
    "let hours=(()=>{try{const v=+localStorage.getItem('station.range.history');return [24,168,720,8760,43800].includes(v)?v:24}catch(e){return 24}})(),data=[],cursor=null;")
rep("  if(h===hours)return;hours=h;cursor=null;", "  if(h===hours)return;hours=h;cursor=null;try{localStorage.setItem('station.range.history',String(h))}catch(e){}")

# 2. verdict lines
rep("""  return '<div class="cv"><span class="dot '+head[0]+'"></span>'+head[1]+'</div>'+""", "  const nt=wait?[]:rs.filter(r=>r.s==='a'||r.s==='r').map(r=>r.k);\n  return VL(head[0],head[1],nt.length?'Worth a look: '+nt.join(' · '):'')+")
rep("""  $('dpb').innerHTML='<div class="dnote">Graphics use the range picked above ('+rl+'). Pick a longer range for a wider picture; the main page follows it.</div>'+""",
    """  $('dpb').innerHTML=detVerdict(D.id,c)+'<div class="pnote ab">Graphics use the range picked above ('+rl+'). Pick a longer range for a wider picture; the main page follows it, and the app remembers it.</div>'+""")
rep("if(POP.tok===tok)PB().innerHTML=cmpHTML(c)+FOOT()}", "if(POP.tok===tok)PB().innerHTML=cmpVerdict(c)+cmpHTML(c)+FOOT()}")
rep("""  PB().innerHTML='<div id="tf3box">'+(tf3Last||""", """  PB().innerHTML='<div id="vsv">'+VSV.last+'</div><div id="tf3box">'+(tf3Last||""")
rep("tf3Last=tf3HTML(c);const b=$('tf3box');if(POP.tok===tok&&b)b.innerHTML=tf3Last}",
    "tf3Last=tf3HTML(c);VSV.last=vsVerdict(c);const b=$('tf3box');if(POP.tok===tok&&b){b.innerHTML=tf3Last;const v=$('vsv');if(v)v.innerHTML=VSV.last}}")
rep("  const j=BS,n=j.temp.n;let o='';", "  const j=BS,n=j.temp.n;let o=bsVerdict(j);")
rep("""    '<div id="rtw"><div class="rtc"><div class="rth"><span><span class="y">Rain</span> test</span></div><p>Loading…</p></div></div>'+""",
    """    '<div id="rnv"></div><div id="rtw"><div class="rtc"><div class="rth"><span><span class="y">Rain</span> test</span></div><p>Loading…</p></div></div>'+""")
rep("if(POP.tok!==tok)return;$('rnw').innerHTML=rainTodayHTML(j);", "if(POP.tok!==tok)return;$('rnw').innerHTML=rainTodayHTML(j);{const rv=$('rnv');if(rv)rv.innerHTML=rainVerdict(j)}")
rep("  // week on week\n  const a=C.this,b=C.prev;", "  o+=recVerdict(j);\n  // week on week\n  const a=C.this,b=C.prev;")

# 3. small print: explanations get the "ab" mark and are folded behind About this; status lines and empty-state notes stay in view
for old, cnt in (('<div class="pnote">Rain since midnight in mm. ', 1),
                 ('<div class="pnote">Rain in mm. Station readings saved since ', 1),
                 ('<div class="pnote">Rain called right: the 50% line, same as the main panel.', 1),
                 ('<div class="pnote">Each row is one saved forecast.', 1),
                 ('<div class="pnote">Bars: average degrees each forecast missed by', 1),
                 ("""<div class="pnote">'+E.matched+' comparisons in total""", 1),
                 ('<div class="pnote">Lower miss is better. Bias: plus means that forecast ran warmer', 1),
                 ('<div class="pnote">Each forecast is scored against the temperature your station measured', 1),
                 ('<div class="pnote">Lower miss is better. Bias: plus means that forecast felt warmer', 1),
                 ('<div class="pnote">Your station’s feels-like is worked out', 1),
                 ('<div class="pnote">Lower miss and higher rain right are better.', 2),
                 ('<div class="pnote" style="margin-top:12px">Each pair is made at the same moment', 2),
                 ('<div class="pnote" style="margin-top:14px">Each row is one forecast: the hour it was for', 1),
                 ('<div class="pnote">Green marks the closest source that day.', 1),
                 ('<div class="pnote">For each lead, a source is scored on the newest forecast', 1),
                 ('<div class="pnote">Pressure is station pressure.', 1)):
    rep(old, old.replace('class="pnote"', 'class="pnote ab"'), cnt)
rep("""over at least about 150 scored hours. <span class="y">Amankenzie</span> Local History '+PAGE_V+'</div>';""", """over at least about 150 scored hours.</div>'+FOOT();""")
rep("""<div class="pnote" style="margin-top:14px">The learning forecast only drives the live forecast when this test is green: temperature""",
    """<div class="pnote ab">The learning forecast only drives the live forecast when this test is green: temperature""")
rep("""    '<div class="pnote" style="margin-top:14px">Tempest against Environment Canada over their longer range is on the Best source tab. The saving lights are on the System tab. <span class="y">Amankenzie</span> Local History '+PAGE_V+'</div>';""",
    """    '<div class="pnote ab">Tempest against Environment Canada over their longer range is on the Best source tab. The saving lights are on the System tab.</div>'+FOOT();""")
rep("""', since '+dDay(j.temp.since)+'. Every hour is checked against each source’s forecast from 1, 2, … up to 24 hours before, against what this station measured, all three on identical hours. Tap a source to see why.</div>';""",
    """', since '+dDay(j.temp.since)+'. Tap a source to see why.</div>';""")
rep('<div class="pnote ab">For each lead, a source is scored on the newest forecast',
    '<div class="pnote ab">Every hour is checked against each source’s forecast from 1, 2, … up to 24 hours before, against what this station measured, all three on identical hours. For each lead, a source is scored on the newest forecast')

JS129 = r"""
// ---------------- v1.29: calmer screens ----------------
// Each screen opens with a one-line verdict; each window keeps one range and remembers it; explanations fold behind About this.
function VL(s,b,t){s=s==='r'?'r':s==='w'?'w':'g';return '<div class="vl'+(s!=='w'?' '+s:'')+'">'+'<span class="dot '+s+'"></span>'+'<div><b>'+b+'</b>'+(t?'<span class="t">'+t+'</span>':'')+'</div></div>'}
// ---- the Station window's one range: every tab and the score details follow it, and it is remembered ----
const VSV={last:''};
function winRange(v){tfH=cmpH=v;SD.h=v;tf3Last='';ff3Last='';TFX.last='';VSV.last='';SD.cache={};try{localStorage.setItem('station.range.window',String(v))}catch(e){}}
try{const s=localStorage.getItem('station.range.window'),v=+s;if(s!==null&&s!==''&&[0,24,168,720,8760].includes(v))tfH=cmpH=v}catch(e){}
function rangeSeg(sg,cur,pick){
  sg.innerHTML='';sg.hidden=false;
  RANGES.forEach(([n,h])=>{const v=h>=43800?0:h,b=document.createElement('button');b.type='button';b.textContent=n;b.dataset.r=v;b.className=v===tfH?'on':'';b.dataset.hint=v?'Score the last '+n:'Score everything saved';
    b.onclick=()=>{if(v===tfH)return;winRange(v);[...sg.children].forEach(x=>x.className=x===b?'on':'');pick(v)};sg.appendChild(b)});
}
// a range picked inside the score details is the window's range too: the view underneath follows it
$('bdc').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button[data-sdr]');if(!b||!$('sdb'))return;const v=+b.dataset.sdr;if(v===tfH)return;
  tfH=cmpH=v;tf3Last='';ff3Last='';TFX.last='';VSV.last='';try{localStorage.setItem('station.range.window',String(v))}catch(_){}
  ['psr','tfxseg'].forEach(id=>{const sg=$(id);if(sg)[...sg.children].forEach(x=>x.className=+x.dataset.r===v?'on':'')});
  if($('tf3box'))vsDraw(POP.tok);
  if($('tfxbox')){$('tfxbox').innerHTML='<div class="pnote">Loading…</div>';tfxLoad(POP.tok)}});
const winTxt=()=>tfH?'the last '+(RANGES.find(r=>r[1]===tfH)||[''])[0]:'everything saved';
// ---- verdicts ----
function vsVerdict(c){
  if(!c.matched)return VL('g','No verdict yet','It appears after the first hour that all four forecasts and your station have covered.');
  const A=c.all,nm=k=>'<span style="color:'+SRC[k][1]+'">'+SRC[k][0]+'</span>';
  const rk=K3.map(k=>[k,A[k+'_mae']]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]);if(!rk.length)return '';
  const own=k=>k==='lrn'||k==='loc',top=rk[0],mi=rk.findIndex(x=>own(x[0])),mine=rk[mi];
  const b=own(top[0])?nm(top[0])+' is the closest on temperature, missing by '+dgF(top[1])+' on average':
    nm(top[0])+' is the closest on temperature ('+dgF(top[1])+')'+(mine?'; your best, '+nm(mine[0])+', is '+ordW(mi+1)+' at '+dgF(mine[1]):'');
  return VL(own(top[0])?'g':'a',b,c.matched.toLocaleString()+' hours compared, 1 to 6 hours ahead · '+winTxt()+(c.matched<300?' · early days':''));
}
function cmpVerdict(c){
  const L=(c.leads||[]).filter(x=>x.n&&x.temp_mae!=null);
  if(!L.length)return VL('g','No hours scored yet','A forecast is saved every hour and scored once that hour has passed.');
  const n=L.reduce((a,x)=>a+x.n,0),mae=L.reduce((a,x)=>a+x.temp_mae*x.n,0)/n,rr=L.reduce((a,x)=>a+x.rain_right*x.n,0)/n;
  const E=c.ec&&c.ec.matched?c.ec.leads.filter(x=>x.matched&&x.mine.temp_mae!=null&&x.ec.temp_mae!=null):[],w=E.filter(x=>x.mine.temp_mae<x.ec.temp_mae).length;
  const f=L[0],l=L[L.length-1];
  return VL(E.length?(w*2>=E.length?'g':'a'):'w','Your forecast misses by ±'+mae.toFixed(1)+'° on average and calls rain right '+Math.round(rr*100)+'% of the time',
    (E.length?'Closer than Environment Canada on temperature at '+w+' of the '+E.length+' hours ahead · ':'')+
    (f===l?f.lead+' h ahead ±'+f.temp_mae.toFixed(1)+'°':f.lead+' h ahead ±'+f.temp_mae.toFixed(1)+'°, '+l.lead+' h ahead ±'+l.temp_mae.toFixed(1)+'°')+' · '+winTxt());
}
function bsVerdict(j){
  const n=j.temp.n,t=j.temp.rank[0],f=j.feels&&j.feels.rank[0];if(!n||!t)return '';
  const nm=k=>'<span style="color:'+BSN[k][1]+'">'+BSN[k][0]+'</span>';
  const b=f&&f.k===t.k?nm(t.k)+' is the best outside forecast here, for temperature ('+dgF(t.mae)+') and feels like ('+dgF(f.mae)+')':
    'Best here: '+nm(t.k)+' for temperature ('+dgF(t.mae)+')'+(f?', '+nm(f.k)+' for feels like ('+dgF(f.mae)+')':'');
  return VL(n<14?'a':'g',b,j.temp.hours.toLocaleString()+' hours over '+n+' day'+(n===1?'':'s')+', scored 1 to 24 hours ahead'+(n<14?' · early days, so the order can still change':''));
}
function rainVerdict(j){
  if(!j.setup)return VL('r','Nothing to check the rain against yet','Tempest online isn’t set up.');
  if(j.online_n==null||(j.err&&!j.online_n))return VL('r','Today’s rain can’t be compared right now',j.err||'No online readings yet');
  const a=j.station_mm,b=j.online_mm,gap=Math.abs(a-b),ok=gap<=Math.max(0.3,Math.max(a,b)*0.05),mm=v=>v.toFixed(1)+' mm';
  const T=j.totals,all=T&&T.rows&&T.rows.length?T.rows[T.rows.length-1]:null;
  // v1.36: with corrected rain (server v1.22) Station's rain is Tempest online's, so raw differing from online is expected, not an issue
  if(j.rain_fix&&!j.err)return VL('g','Rain is corrected: Tempest online, minute by minute','Today: Station raw '+mm(a)+', Tempest online '+mm(b)+(all&&all.online>0?' · everything saved: raw reads ×'+(all.station/all.online).toFixed(2)+' online':'')+' · minutes not online yet use raw ÷ '+j.rain_fix.hub_factor.toFixed(2));
  const hd=a<0.05&&b<0.05?'No rain today on Station or Tempest online':ok?'Today’s rain agrees: Station '+mm(a)+', Tempest online '+mm(b):'Today’s rain differs: Station '+mm(a)+', Tempest online '+mm(b);
  return VL(ok?'g':'r',hd,all&&all.online>0?'Everything saved: Station '+mm(all.station)+' against '+mm(all.online)+' online, so Station reads ×'+(all.station/all.online).toFixed(2):'');
}
function recVerdict(j){
  const a=j.compare&&j.compare.this,b=j.compare&&j.compare.prev;
  if(!a||!b)return VL('','Records since '+(j.first?dLong(j.first):'logging began'),'The week-on-week comparison needs about two weeks of readings.');
  const dT=a.tavg-b.tavg,dR=a.rain-b.rain;
  return VL('','This week is '+(Math.abs(dT)<0.05?'as warm as last week':Math.abs(dT).toFixed(1)+'° '+(dT>0?'warmer':'colder')+' than last week')+', with '+
    (Math.abs(dR)<0.05?'the same rain':Math.abs(dR).toFixed(1)+' mm '+(dR>0?'more':'less')+' rain'),
    'The last 7 days averaged '+a.tavg.toFixed(1)+' °C with '+a.rain.toFixed(1)+' mm of rain · records since '+(j.first?dLong(j.first):'logging began'));
}
function detVerdict(id,c){
  if(!c||c.n<2)return '';
  const d=c.d,L=c.L,rg={24:'the last 24 hours',168:'the last 7 days',720:'the last 30 days',8760:'the last year',43800:'all saved history'}[hours]||'this range';
  const hi=f=>d.reduce((m,r)=>{const v=f(r);return v!=null&&v>m?v:m},-Infinity),lo=f=>d.reduce((m,r)=>{const v=f(r);return v!=null&&v<m?v:m},Infinity),f1=v=>(+v).toFixed(1),f0=v=>String(Math.round(v));
  let b='',t='';
  if(id==='temp'){b=f1(L.temp)+' °C now';t='Low '+f1(lo(r=>r.tmin!=null?r.tmin:r.temp))+' °C, high '+f1(hi(r=>r.tmax!=null?r.tmax:r.temp))+' °C over '+rg}
  else if(id==='wind'){b='Wind '+f0(L.avg*KMH)+' km/h now, gusting '+f0(L.gust*KMH)+' km/h';t='Strongest gust '+f0(hi(r=>r.gust)*KMH)+' km/h over '+rg}
  else if(id==='rain'){const tot=d.reduce((a,r)=>a+(r.rain||0),0),wet=c.byHour(r=>r.rain||0).filter(h=>h[1]>=0.1).length;
    b=tot<0.05?'No rain over '+rg:f1(tot)+' mm of rain over '+rg;t=tot<0.05?'':wet+' hour'+(wet===1?'':'s')+' with rain'}
  else if(id==='rh'){b='Humidity '+f0(L.rh)+'% now';t='Between '+f0(lo(r=>r.rh))+'% and '+f0(hi(r=>r.rh))+'% over '+rg}
  else if(id==='pressure'){const p=c.at(10800),df=p?L.pressure-p.pressure:null;
    b=f1(L.pressure)+' hPa now'+(df===null?'':Math.abs(df)<0.5?', steady':df>0?', rising':', falling');
    t=(df===null||Math.abs(df)<0.5?'':(df>0?'Up ':'Down ')+f1(Math.abs(df))+' hPa in 3 hours · ')+'Between '+f1(lo(r=>r.pressure))+' and '+f1(hi(r=>r.pressure))+' hPa over '+rg}
  else if(id==='sun'){b='UV index '+f1(L.uv)+' now';t='Peak '+f1(hi(r=>r.uv))+' over '+rg}
  else if(id==='solar'){b=f0(L.solar)+' W/m² of sunlight now';t='Peak '+f0(hi(r=>r.solar))+' W/m² over '+rg}
  else if(id==='light'){const n=d.reduce((a,r)=>a+(r.lcount||0),0);b=n?n.toLocaleString()+' lightning strike'+(n===1?'':'s')+' over '+rg:'No lightning over '+rg}
  const iss=detIssue(id,c,d,L);
  if(iss)t=(t?t+' · ':'')+iss;
  return b?VL(iss?'r':'g',b,t):'';
}
// v1.30: what turns a chart details summary red (anything else is green)
function detIssue(id,c,d,L){
  const age=Date.now()/1000-L.t;if(age>900+c.dt)return 'Last reading '+Math.round(age/60)+' min ago: the station may not be reporting';
  if(id==='temp'&&L.temp<=0)return 'At or below freezing';
  if(id==='wind'&&L.gust*KMH>=60)return 'Strong gusts';
  if(id==='rain'){const h=c.byHour(r=>r.rain||0),last=h.length?h[h.length-1][1]:0;if(last>=7.6)return 'Heavy rain in the last hour'}
  if(id==='pressure'){const p=c.at(10800);if(p&&p.pressure-L.pressure>=3)return 'Falling fast: unsettled weather likely'}
  if(id==='sun'&&L.uv>=8)return 'Very high UV: protection needed';
  if(id==='light'){const n=d.filter(r=>r.t>=L.t-3600&&r.lcount>0&&r.ldist>0&&r.ldist<=10).length;if(n)return 'Lightning within 10 km in the last hour'}
  return '';
}
// ---- About this: explanations marked "ab" are folded away wherever a window draws them; an opened one stays open while the app is open ----
const ABO=new Set();
function abFold(root){
  root.querySelectorAll('.pnote.ab').forEach(n=>{
    if(n.parentElement.classList.contains('abx'))return;
    let box=n.previousElementSibling;
    if(!(box&&box.classList.contains('abt'))){
      box=document.createElement('div');box.className='abt';box.dataset.k=n.textContent.replace(/[\d.,]+/g,'#').slice(0,60);
      const on=ABO.has(box.dataset.k);
      box.innerHTML='<button type="button" class="abb" aria-expanded="'+on+'" data-hint="Show or hide the explanation of this part">About this'+CHEV+'</button><div class="abx"'+(on?'':' hidden')+'></div>';
      n.parentNode.insertBefore(box,n)}
    box.lastChild.appendChild(n)});
}
['pbd','dpb','bdc'].forEach(id=>{const el=$(id);if(!el)return;new MutationObserver(()=>abFold(el)).observe(el,{childList:true,subtree:true})});
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.abb');if(!b)return;
  const x=b.nextElementSibling,open=x.hidden;x.hidden=!open;b.setAttribute('aria-expanded',String(open));const k=b.parentElement.dataset.k;open?ABO.add(k):ABO.delete(k)});
"""
rep("</script></body></html>", JS129 + "</script></body></html>")

# 4. the guide says the same
rep("<b>Range</b><span>From 24 hours up to all saved history. Charts refresh every minute.</span>",
    "<b>Range</b><span>From 24 hours up to all saved history. Charts refresh every minute. The app remembers the range you pick: one for Station History and its chart details, and one for the whole Station window.</span>")
rep("for its detail window. Pick a range inside it. Tap outside to close.", "for its detail window. It opens with a one-line summary. Pick a range inside it; the main page follows. Tap outside to close.")
rep("Tap a tab to switch without closing. The button’s dot shows the last check.",
    "Tap a tab to switch without closing. Each tab opens with a one-line verdict, and the explanations are folded behind About this: tap it to read them. A range picked on one tab is used on every tab. The button’s dot shows the last check.")


# ---------------- v1.30: chart details easier to read: larger text throughout the details window ----------------
CSS130 = """
/* v1.30: larger text in the chart details window */
#dp .vl{padding:14px 16px}
#dp .vl>.dot{width:14px;height:14px;margin-top:7px}
#dp .vl b{font-size:21px;line-height:1.3}
#dp .vl span.t{font-size:16px;line-height:1.45;margin-top:4px}
#dp .abb{font-size:15px;min-height:38px}#dp .abb svg{width:15px;height:15px}
#dp .pnote{font-size:15.5px;line-height:1.5}
#dp .sp h3{font-size:19px}
#dp .sp .ss{font-size:15.5px;line-height:1.45}
#dp .dc .k{font-size:14px;letter-spacing:.5px}
#dp .dc .b{font-size:30px}
#dp .dc .t{font-size:17px;line-height:1.5}
#dp .dh{font-size:22px}
#dp .fa{font-size:17.5px;line-height:1.5}
#dp .fa .src{font-size:14.5px}
#dp #dps{font-size:15px}
"""
rep("</style></head><body>", CSS130 + "</style></head><body>")

# the small labels inside the details graphics grow too (by 1.5 px, so the layouts still fit)
rep("function sTx(g,s,x,y,sz,wt,al,col,bl){g.font=(wt||600)+' '+sz+'px '+FNT;",
    "function sTx(g,s,x,y,sz,wt,al,col,bl){if(sz<=14)sz+=1.5;g.font=(wt||600)+' '+sz+'px '+FNT;")

# ---------------- v1.31: the guide opens at the part for the screen you are on; the Learning test banner matches the other verdict lines ----------------
CSS131 = """
/* v1.31: the Learning test banner uses the same size, dot and alignment as every other verdict line */
.ban{align-items:flex-start;gap:12px;border-radius:14px;padding:12px 14px;margin:2px 0 12px}
.ban .dot{flex:none;width:12px;height:12px;margin-top:6px}
.ban b{font-size:17px;line-height:1.3}
.ban span.t{font-size:13.5px;line-height:1.4;margin-top:3px}
/* v1.31: Guide buttons inside the Station window and the chart details windows; the guide opens above them */
#gd{z-index:2147481500}
#pguide{display:none}
#pop.bt .pwh{position:relative}
#pop.bt #pguide{display:flex;position:absolute;top:50%;right:18px;transform:translateY(-50%)}
@media(max-width:760px){#pop.bt #pguide{top:14px;right:14px;transform:none}#pop.bt .pwh>div:first-child{padding-right:54px}}
.gi.ghl{background:rgba(244,185,66,.09);box-shadow:0 0 0 8px rgba(244,185,66,.09),0 0 0 9px rgba(244,185,66,.45);border-radius:6px;border-top-color:transparent}
.gi.ghl+.gi{border-top-color:transparent}
"""
rep("</style></head><body>", CSS131 + "</style></head><body>")
rep('<div class="dctl"><div class="seg" id="pseg" hidden></div>',
    '<button class="ibtn q lb" id="pguide" type="button" aria-label="User’s guide" data-hint="Open the guide at the part for this tab">?<span class="cap">Guide</span></button><div class="dctl"><div class="seg" id="pseg" hidden></div>')
rep('<div class="seg" id="dseg"></div><button class="xbtn" id="dpclose"',
    '<div class="seg" id="dseg"></div><button class="ibtn q lb" id="dguide" type="button" aria-label="User’s guide" data-hint="Open the guide at Chart details">?<span class="cap">Guide</span></button><button class="xbtn" id="dpclose"')
JS131 = r"""
// ---------------- v1.31: the guide opens at the part for the screen you are on ----------------
function guideAt(find){
  openGuide();const gb=$('gd').querySelector('.gb');gb.querySelectorAll('.ghl').forEach(x=>x.classList.remove('ghl'));
  let el=[...gb.querySelectorAll('.gs')].find(x=>x.textContent.trim()===find);
  if(!el){const b=[...gb.querySelectorAll('.gx>b')].find(x=>x.textContent.trim().indexOf(find)===0);if(b){el=b.closest('.gi');el.classList.add('ghl')}}
  if(el)gb.scrollTop+=el.getBoundingClientRect().top-gb.getBoundingClientRect().top-(el.classList.contains('ghl')?14:4);
}
function guideKey(){const on=$('ptab').querySelector('.on'),t=on?on.textContent.trim():'';
  return t==='My forecast'?({hours:'History test',learn:'Learning test'}[TAB.sub]||'Amankenzie vs'):({'Best source':'Best source tab','Rain check':'Rain check tab','Records':'Records tab','System':'System tab'}[t]||'Station window')}
$('gbtn').onclick=()=>guideAt('Station History');$('fguide').onclick=()=>guideAt('Station Forecast');
$('pguide').onclick=()=>guideAt(guideKey());$('dguide').onclick=()=>guideAt('Chart details');
// Escape closes the guide first and leaves the window under it open
addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('gd').hidden){e.stopImmediatePropagation();closeGuide()}},true);
"""
rep("</script></body></html>", JS131 + "</script></body></html>")
rep("<b>Guide</b><span>Reopens this guide.</span>",
    "<b>Guide</b><span>Opens this guide at the part for the screen you are on, with that part highlighted. The Station window and every chart details window have their own Guide button.</span>")
rep("A yellow dot on the Station button means a test is scheduled or running.</span></div></div>",
    "A yellow dot on the Station button means a test is scheduled or running.</span></div></div>\n"
    '    <div class="gi"><div class="gv"><span class="ibtn"></span></div><div class="gx"><b>Records tab</b><span>Opens with this week against last week in one line. Below it: the week-on-week table, every record since logging began with its date, and rain by month.</span></div></div>')

# ---------------- v1.32: pick which hours ahead decide the winner (Temperature and Feels-like, My forecast › Against others) ----------------
# The server already sends every source's score for each hour ahead (c.leads, the same hours for all four), so the app re-scores any
# range of 1 to 6 hours itself: weighted by hours compared, exactly as the server would. Nothing changes on the Mac mini.
CSS132 = """
/* v1.32: Hours ahead slider above the score cards */
.hrs{margin:8px 0 12px;padding:12px 14px 8px;border:1px solid var(--line);border-radius:14px;background:#101722}
.hrsh{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:6px}
.hrsh>div:first-child{display:flex;align-items:baseline;gap:10px}
.hrsh b{font-size:15px;color:var(--tx)}
.hrsv{color:var(--acc);font-weight:800;font-size:16px;font-variant-numeric:tabular-nums}
.hrsp{display:flex;gap:6px}
.hrsp button{font:600 13px/1 inherit;padding:7px 11px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--mut);cursor:pointer}
.hrsp button.on{background:var(--acc);border-color:var(--acc);color:#1a1405}
.hrtr{position:relative;height:40px;margin:0 14px;touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none}
.hrtr::before{content:"";position:absolute;left:0;right:0;top:18px;height:4px;border-radius:2px;background:#2a3546}
.hrfill{position:absolute;top:18px;height:4px;border-radius:2px;background:var(--acc)}
.hrtk{position:absolute;top:16px;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#3a4a60}
.hrtk.in{background:#1a1405;box-shadow:0 0 0 2px var(--acc)}
.hrth{position:absolute;top:6px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:#fff;border:3px solid var(--acc);padding:0;
  box-shadow:0 1px 5px rgba(0,0,0,.55);cursor:grab;touch-action:none}
.hrth:focus-visible{outline:2px solid #fff;outline-offset:3px}
.hrtr.drag .hrth{cursor:grabbing}
.hrlb{position:relative;height:18px;margin:0 14px}
.hrlb span{position:absolute;transform:translateX(-50%);font-size:12.5px;color:var(--mut);font-variant-numeric:tabular-nums;white-space:nowrap}
.hrlb span.in{color:var(--tx);font-weight:700}
"""
rep("</style></head><body>", CSS132 + "</style></head><body>")

# the bars chart dims the hours ahead that are not counted
rep("  G.forEach((g,i)=>{const cx=L+gw*i+gw/2,",
    "  G.forEach((g,i)=>{const dim=o.sel&&(g.lead<o.sel[0]||g.lead>o.sel[1]);s+='<g'+(dim?' opacity=\".28\"':'')+'>';const cx=L+gw*i+gw/2,")
rep("    if(g.n!=null)s+=sTxt(cx,Y(0)+35,g.n?g.n:'–',{a:'middle',fs:11})});",
    "    if(g.n!=null)s+=sTxt(cx,Y(0)+35,g.n?g.n:'–',{a:'middle',fs:11});s+='</g>'});")

# Temperature: slider, then the part it redraws live (count, cards, note, bars)
rep("""  o+='<div class="pmeta">'+c.matched+' hours compared · '+rangeTxt()+'</div>'+lrnNote(c)+
    scoreCards(A,K3,[['average temperature miss','_mae',dgF,false],['Bias','_bias',sgF,null],['Rain called right','_rain_right',pcF,true]],'t')+
    '<div class="pnote ab">Lower miss is better. Bias: plus means that forecast ran warmer than your station measured. Rain right uses the 50% line'+(A.rain_hours!=null?'; it rained in '+A.rain_hours+' of '+A.rain_n+' hours':'')+'.</div>';
  o+=chartCard('Miss by hours ahead','Average degrees missed, lower is better · small number: hours compared',K3,barsChart(c.leads,K3,g=>g.lead+' h','Temperature miss by hours ahead'));""",
    """  o+=lrnNote(c)+hrsSlider('t')+'<div class="hrsb" id="hrsb_t">'+tf3Live(c)+'</div>';""")
rep("""  if(c.series.length>1)o+=chartCard('Day by day','Average degrees missed each day, 1–6 h ahead',""",
    """  if(c.series.length>1)o+=chartCard('Day by day','Average degrees missed each day, all of 1–6 h ahead',""")
# Feels-like: the same
rep("""  o+='<div class="pmeta">'+c.matched+' hours compared · '+rangeTxt()+'</div>'+lrnNote(c)+
    scoreCards(A,K3,[['average feels-like miss','_mae',dgF,false],['Bias','_bias',sgF,null]],'f')+
    '<div class="pnote ab">Lower miss is better. Bias: plus means that forecast felt warmer than your station worked out.</div>';
  o+=chartCard('Miss by hours ahead','Average feels-like degrees missed · small number: hours compared',K3,barsChart(c.leads,K3,g=>g.lead+' h','Feels-like miss by hours ahead'));""",
    """  o+=lrnNote(c)+hrsSlider('f')+'<div class="hrsb" id="hrsb_f">'+ff3Live(c)+'</div>';""")
rep("""  if(c.series.length>1)o+=chartCard('Day by day','Average feels-like degrees missed each day, 1–6 h ahead',""",
    """  if(c.series.length>1)o+=chartCard('Day by day','Average feels-like degrees missed each day, all of 1–6 h ahead',""")
# keep the last replies so the slider can redraw without asking the Mac mini again
rep("tf3Last=tf3HTML(c);VSV.last=vsVerdict(c);", "TF3C=c;tf3Last=tf3HTML(c);VSV.last=vsVerdict(c);")
rep("ff3Last=ff3HTML(c);const b=$('ff3box');", "FF3C=c;ff3Last=ff3HTML(c);const b=$('ff3box');")

# the verdict line follows the temperature hours
rep("""  if(!c.matched)return VL('g','No verdict yet','It appears after the first hour that all four forecasts and your station have covered.');
  const A=c.all,nm=k=>""",
    """  if(!c.matched)return VL('g','No verdict yet','It appears after the first hour that all four forecasts and your station have covered.');
  const A=hrsAgg(c,'t'),nm=k=>""")
rep("""c.matched.toLocaleString()+' hours compared, 1 to 6 hours ahead · '+winTxt()+(c.matched<300?' · early days':''));""",
    """(A.n||0).toLocaleString()+' hours compared, '+hrsTxt('t',1)+' · '+winTxt()+(c.matched<300?' · early days':''));""")

# View data details: "All" means the chosen hours; the by-hours table marks them
rep("const ALL=j.rows,R=SD.lead?ALL.filter(r=>r[1]===SD.lead):ALL;",
    "const ALL=j.rows,R=SD.lead?ALL.filter(r=>r[1]===SD.lead):ALL.filter(r=>r[1]>=SD.r[0]&&r[1]<=SD.r[1]);")
rep("LS.map(([L,x])=>'<tr'+(L===SD.lead?' class=\"on\"':'')+'>",
    "LS.map(([L,x])=>'<tr'+((SD.lead?L===SD.lead:hrsPart(SD.r)&&L>=SD.r[0]&&L<=SD.r[1])?' class=\"on\"':'')+'>")
rep("+(SD.lead?SD.lead+' h ahead':'all hours ahead')+",
    "+(SD.lead?SD.lead+' h ahead':hrsPart(SD.r)?hrsRT(SD.r,1):'all hours ahead')+")
rep("""[0,1,2,3,4,5,6].map(L=>'<button type="button" data-sdl="'+L+'" class="'+(L===SD.lead?'on':'')+'" data-hint="'+(L?'Only forecasts made '+L+' h ahead':'Forecasts made 1 to 6 h ahead')+'">'+(L?L+' h':'All')+'</button>')""",
    """[0,1,2,3,4,5,6].map(L=>'<button type="button" data-sdl="'+L+'" class="'+(L===SD.lead?'on':'')+'" data-hint="'+(L?'Only forecasts made '+L+' h ahead':'Forecasts made '+hrsRT(SD.r,1)+(hrsPart(SD.r)?' (the hours picked on the slider)':''))+'">'+(L?L+' h':hrsPart(SD.r)?hrsRT(SD.r):'All')+'</button>')""")
rep("SD.w=w;SD.k=k;SD.h=tfH;SD.lead=0;SD.show=120;", "SD.w=w;SD.k=k;SD.h=tfH;SD.lead=0;SD.show=120;SD.r=HRS[w].slice();")

JS132 = r"""
// ---------------- v1.32: Hours ahead slider. Pick which of the 1 to 6 hours ahead decide the winner ----------------
const HRS={t:[1,6],f:[1,6]};let TF3C=null,FF3C=null;
try{['t','f'].forEach(w=>{const v=JSON.parse(localStorage.getItem('station.hours.'+w)||'null');if(Array.isArray(v)&&v[0]>=1&&v[1]<=6&&v[0]<=v[1])HRS[w]=v})}catch(e){}
const hrsPart=r=>!(r[0]===1&&r[1]===6);
const hrsRT=(r,long)=>(r[0]===r[1]?r[0]+' h':r[0]+'–'+r[1]+' h')+(long?' ahead':'');
const hrsTxt=(w,long)=>long?(HRS[w][0]===HRS[w][1]?HRS[w][0]+' hour':HRS[w][0]+' to '+HRS[w][1]+' hours')+' ahead':hrsRT(HRS[w]);
// the scores over the chosen hours, from the per-hour scores (all four sources face the same hours at each distance)
function hrsAgg(c,w){
  const r=HRS[w];if(!hrsPart(r)||!c.leads)return Object.assign({n:c.matched},c.all);
  const G=c.leads.filter(g=>g.lead>=r[0]&&g.lead<=r[1]&&g.n),n=G.reduce((a,g)=>a+g.n,0),o={n};if(!n)return o;
  const wa=(suf,wt)=>{let s=0,d=0;G.forEach(g=>{const v=g[suf],m=g[wt];if(v!=null&&m){s+=v*m;d+=m}});return d?s/d:null};
  K3.forEach(k=>{o[k+'_mae']=wa(k+'_mae','n');o[k+'_bias']=wa(k+'_bias','n');const rr=wa(k+'_rain_right','rain_n');if(rr!=null)o[k+'_rain_right']=rr});
  const rn=G.reduce((a,g)=>a+(g.rain_n||0),0);if(rn){o.rain_n=rn;o.rain_hours=G.reduce((a,g)=>a+(g.rain_hours||0),0)}
  return o;
}
function hrsSlider(w){
  const r=HRS[w],what=w==='f'?'feels-like':'temperature',P=v=>((v-1)/5*100).toFixed(2)+'%';
  const pre=[[1,3,'1–3'],[4,6,'4–6'],[1,6,'All']].map(([a,b,t])=>'<button type="button" data-hp="'+a+','+b+'" class="'+(r[0]===a&&r[1]===b?'on':'')+'" data-hint="'+(a===1&&b===6?'Score every hour, 1 to 6 h ahead':'Score only forecasts made '+a+' to '+b+' h ahead')+'">'+t+'</button>').join('');
  return '<div class="hrs" data-w="'+w+'"><div class="hrsh"><div><b>Hours ahead</b><span class="hrsv">'+hrsRT(r)+'</span></div><div class="hrsp">'+pre+'</div></div>'+
    '<div class="hrtr" data-w="'+w+'" aria-label="Hours ahead that decide the '+what+' winner"><div class="hrfill" style="left:'+P(r[0])+';width:calc('+P(r[1])+' - '+P(r[0])+')"></div>'+
    [1,2,3,4,5,6].map(v=>'<i class="hrtk'+(v>=r[0]&&v<=r[1]?' in':'')+'" style="left:'+P(v)+'"></i>').join('')+
    '<button type="button" class="hrth" data-e="0" role="slider" aria-valuemin="1" aria-valuemax="6" aria-valuenow="'+r[0]+'" aria-label="From" style="left:'+P(r[0])+'" data-hint="From: drag to choose the nearest hour ahead that counts"></button>'+
    '<button type="button" class="hrth" data-e="1" role="slider" aria-valuemin="1" aria-valuemax="6" aria-valuenow="'+r[1]+'" aria-label="To" style="left:'+P(r[1])+'" data-hint="To: drag to choose the furthest hour ahead that counts"></button></div>'+
    '<div class="hrlb">'+[1,2,3,4,5,6].map(v=>'<span class="'+(v>=r[0]&&v<=r[1]?'in':'')+'" style="left:'+P(v)+'">'+v+' h</span>').join('')+'</div></div>';
}
function tf3Live(c){
  const A=hrsAgg(c,'t'),r=HRS.t;
  if(!A.n)return '<div class="pmeta">No hours compared '+hrsTxt('t',1)+' · '+rangeTxt()+'</div>'+emptyBox('Nothing scored at these hours yet: try a wider range');
  return '<div class="pmeta">'+A.n+' hours compared, '+hrsTxt('t',1)+' · '+rangeTxt()+'</div>'+
    scoreCards(A,K3,[['average temperature miss','_mae',dgF,false],['Bias','_bias',sgF,null],['Rain called right','_rain_right',pcF,true]],'t')+
    '<div class="pnote ab">Only forecasts made '+hrsTxt('t',1)+' are counted (pick them with the Hours ahead slider). Lower miss is better. Bias: plus means that forecast ran warmer than your station measured. Rain right uses the 50% line'+(A.rain_hours!=null?'; it rained in '+A.rain_hours+' of '+A.rain_n+' hours':'')+'.</div>'+
    chartCard('Miss by hours ahead','Average degrees missed, lower is better · small number: hours compared'+(hrsPart(r)?' · faded: not counted':''),K3,barsChart(c.leads,K3,g=>g.lead+' h','Temperature miss by hours ahead',{sel:r}));
}
function ff3Live(c){
  const A=hrsAgg(c,'f'),r=HRS.f;
  if(!A.n)return '<div class="pmeta">No hours compared '+hrsTxt('f',1)+' · '+rangeTxt()+'</div>'+emptyBox('Nothing scored at these hours yet: try a wider range');
  return '<div class="pmeta">'+A.n+' hours compared, '+hrsTxt('f',1)+' · '+rangeTxt()+'</div>'+
    scoreCards(A,K3,[['average feels-like miss','_mae',dgF,false],['Bias','_bias',sgF,null]],'f')+
    '<div class="pnote ab">Only forecasts made '+hrsTxt('f',1)+' are counted (pick them with the Hours ahead slider). Lower miss is better. Bias: plus means that forecast felt warmer than your station worked out.</div>'+
    chartCard('Miss by hours ahead','Average feels-like degrees missed · small number: hours compared'+(hrsPart(r)?' · faded: not counted':''),K3,barsChart(c.leads,K3,g=>g.lead+' h','Feels-like miss by hours ahead',{sel:r}));
}
// redraw the slider marks, the cards, the bars and (for temperature) the verdict; the slider itself stays put so a drag carries on
function hrsSet(w,a,b,save){
  const r=HRS[w];if(r[0]===a&&r[1]===b&&!save)return;HRS[w]=[a,b];
  document.querySelectorAll('.hrs[data-w="'+w+'"]').forEach(box=>{const P=v=>((v-1)/5*100).toFixed(2)+'%';
    box.querySelector('.hrsv').textContent=hrsRT(HRS[w]);
    const f=box.querySelector('.hrfill');f.style.left=P(a);f.style.width='calc('+P(b)+' - '+P(a)+')';
    const th=box.querySelectorAll('.hrth');th[0].style.left=P(a);th[1].style.left=P(b);th[0].setAttribute('aria-valuenow',a);th[1].setAttribute('aria-valuenow',b);
    box.querySelectorAll('.hrtk').forEach((x,i)=>x.classList.toggle('in',i+1>=a&&i+1<=b));
    box.querySelectorAll('.hrlb span').forEach((x,i)=>x.classList.toggle('in',i+1>=a&&i+1<=b));
    box.querySelectorAll('.hrsp button').forEach(x=>x.classList.toggle('on',x.dataset.hp===a+','+b))});
  const c=w==='f'?FF3C:TF3C,sb=$('hrsb_'+w);
  if(c&&sb){const y=$('pbd').scrollTop;sb.innerHTML=w==='f'?ff3Live(c):tf3Live(c);$('pbd').scrollTop=y}
  if(w==='t'&&TF3C){VSV.last=vsVerdict(TF3C);const v=$('vsv');if(v)v.innerHTML=VSV.last}
  if(save){try{localStorage.setItem('station.hours.'+w,JSON.stringify(HRS[w]))}catch(e){}
    if(TF3C)tf3Last=tf3HTML(TF3C);if(FF3C)ff3Last=ff3HTML(FF3C)}
}
(()=>{
  const at=(tr,x)=>{const b=tr.getBoundingClientRect();return Math.max(1,Math.min(6,Math.round((x-b.left)/Math.max(1,b.width)*5)+1))};
  $('pbd').addEventListener('pointerdown',e=>{const tr=e.target.closest&&e.target.closest('.hrtr');if(!tr)return;e.preventDefault();
    const w=tr.dataset.w,v=at(tr,e.clientX),[a,b]=HRS[w];
    // which handle: the one grabbed, else the nearer one; with both on one stop the first move decides
    let edge=e.target.dataset&&e.target.dataset.e!=null&&a!==b?+e.target.dataset.e:a===b&&v===a?-1:v<=a?0:v>=b?1:(v-a<=b-v?0:1);
    const move=x=>{let [p,q]=HRS[w],u=at(tr,x);
      if(edge<0){if(u<p)edge=0;else if(u>q)edge=1;else return}
      if(edge===0)p=Math.min(u,q);else q=Math.max(u,p);hrsSet(w,p,q)};
    move(e.clientX);tr.classList.add('drag');try{tr.setPointerCapture(e.pointerId)}catch(_){}
    const mv=ev=>move(ev.clientX),up=()=>{tr.classList.remove('drag');tr.removeEventListener('pointermove',mv);tr.removeEventListener('pointerup',up);tr.removeEventListener('pointercancel',up);hrsSet(w,HRS[w][0],HRS[w][1],true)};
    tr.addEventListener('pointermove',mv);tr.addEventListener('pointerup',up);tr.addEventListener('pointercancel',up)});
  $('pbd').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.hrsp button');if(!b)return;
    const w=b.closest('.hrs').dataset.w,[p,q]=b.dataset.hp.split(',').map(Number);hrsSet(w,p,q,true)});
  $('pbd').addEventListener('keydown',e=>{const t=e.target.closest&&e.target.closest('.hrth');if(!t)return;
    const d={ArrowLeft:-1,ArrowDown:-1,ArrowRight:1,ArrowUp:1}[e.key];if(!d)return;e.preventDefault();
    const w=t.closest('.hrtr').dataset.w;let [p,q]=HRS[w];if(t.dataset.e==='0')p=Math.max(1,Math.min(q,p+d));else q=Math.min(6,Math.max(p,q+d));hrsSet(w,p,q,true)});
})();
"""
rep("</script></body></html>", JS132 + "</script></body></html>")

# the guide says the same
rep("They are saved every hour from the day it is switched on, so it fills in over weeks.",
    "Above each section’s cards, the Hours ahead slider picks which forecasts count: drag either end, or tap 1–3, 4–6 or All. The Best badges, the verdict line, View data and the Miss by hours ahead chart (the other hours fade) all follow it, and each section remembers its own choice. They are saved every hour from the day it is switched on, so it fills in over weeks.")

# ---------------- v1.33: a verdict line for feels-like too, under the temperature one; it follows the Feels-like slider ----------------
rep("""PB().innerHTML='<div id="vsv">'+VSV.last+'</div>""", """PB().innerHTML='<div id="vsv">'+VSV.last+'</div><div id="vsf">'+(VSV.f||'')+'</div>""")
rep("FF3C=c;ff3Last=ff3HTML(c);const b=$('ff3box');",
    "FF3C=c;ff3Last=ff3HTML(c);VSV.f=ffVerdict(c);{const v=$('vsf');if(POP.tok===tok&&v)v.innerHTML=VSV.f}const b=$('ff3box');")
rep("VSV.last='';", "VSV.last='';VSV.f='';", 2)
rep("  if(w==='t'&&TF3C){VSV.last=vsVerdict(TF3C);const v=$('vsv');if(v)v.innerHTML=VSV.last}",
    "  if(w==='t'&&TF3C){VSV.last=vsVerdict(TF3C);const v=$('vsv');if(v)v.innerHTML=VSV.last}\n  if(w==='f'&&FF3C){VSV.f=ffVerdict(FF3C);const v=$('vsf');if(v)v.innerHTML=VSV.f}")
JS133 = r"""
// ---------------- v1.33: feels-like verdict line (same wording as temperature, scored over the Feels-like slider's hours) ----------------
function ffVerdict(c){
  if(!c.matched)return '';
  const A=hrsAgg(c,'f'),nm=k=>'<span style="color:'+SRC[k][1]+'">'+SRC[k][0]+'</span>';
  const rk=K3.map(k=>[k,A[k+'_mae']]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]);if(!rk.length)return '';
  const own=k=>k==='lrn'||k==='loc',top=rk[0],mi=rk.findIndex(x=>own(x[0])),mine=rk[mi];
  const b=own(top[0])?nm(top[0])+' is the closest on feels-like, missing by '+dgF(top[1])+' on average':
    nm(top[0])+' is the closest on feels-like ('+dgF(top[1])+')'+(mine?'; your best, '+nm(mine[0])+', is '+ordW(mi+1)+' at '+dgF(mine[1]):'');
  return VL(own(top[0])?'g':'a',b,(A.n||0).toLocaleString()+' hours compared, '+hrsTxt('f',1)+' · '+winTxt()+(c.matched<300?' · early days':''));
}
"""
rep("</script></body></html>", JS133 + "</script></body></html>")
rep("The Best badges, the verdict line, View data", "The Best badges, the verdict lines (temperature, then feels-like), View data")

# ---------------- v1.34: the feels-like verdict line sits just above the Feels-like section, not at the top ----------------
rep("""<div id="vsf">'+(VSV.f||'')+'</div><div id="tf3box">'+(tf3Last||'<div class="pnote">Loading the temperature comparison…</div>')+'</div>'+
    '<div id="ff3box">""", """<div id="tf3box">'+(tf3Last||'<div class="pnote">Loading the temperature comparison…</div>')+'</div>'+
    '<div id="vsf">'+(VSV.f||'')+'</div><div id="ff3box">""")
rep("the verdict lines (temperature, then feels-like)", "the verdict lines (temperature at the top, feels-like just above the Feels-like section)")


# ---------------- v1.35: Hours ahead slider on Best source (1-24 h ahead; needs Mac mini server v1.21 for the per-hour totals) ----------------

rep("const HRS={t:[1,6],f:[1,6]};", "const HMAX={t:6,f:6,b:24};const HRS={t:[1,6],f:[1,6],b:[1,24]};")
rep("try{['t','f'].forEach(w=>{const v=JSON.parse(localStorage.getItem('station.hours.'+w)||'null');if(Array.isArray(v)&&v[0]>=1&&v[1]<=6&&v[0]<=v[1])HRS[w]=v})}catch(e){}",
  "try{['t','f','b'].forEach(w=>{const v=JSON.parse(localStorage.getItem('station.hours.'+w)||'null');if(Array.isArray(v)&&v[0]>=1&&v[1]<=HMAX[w]&&v[0]<=v[1])HRS[w]=v})}catch(e){}")
rep("const hrsPart=r=>!(r[0]===1&&r[1]===6);", "const hrsPart=(r,w)=>!(r[0]===1&&r[1]===HMAX[w||'t']);")
# slider markup, generalised to 1..HMAX[w]
rep("""  const r=HRS[w],what=w==='f'?'feels-like':'temperature',P=v=>((v-1)/5*100).toFixed(2)+'%';
  const pre=[[1,3,'1–3'],[4,6,'4–6'],[1,6,'All']].map(([a,b,t])=>'<button type="button" data-hp="'+a+','+b+'" class="'+(r[0]===a&&r[1]===b?'on':'')+'" data-hint="'+(a===1&&b===6?'Score every hour, 1 to 6 h ahead':'Score only forecasts made '+a+' to '+b+' h ahead')+'">'+t+'</button>').join('');""",
  """  const M=HMAX[w],r=HRS[w],what=w==='b'?'best source':w==='f'?'feels-like winner':'temperature winner',P=v=>((v-1)/(M-1)*100).toFixed(2)+'%',TK=[...Array(M)].map((_,i)=>i+1),LB=M===24?[1,6,12,18,24]:TK;
  const pre=(M===24?[[1,3,'1–3'],[4,6,'4–6'],[1,6,'1–6'],[1,24,'All']]:[[1,3,'1–3'],[4,6,'4–6'],[1,6,'All']]).map(([a,b,t])=>'<button type="button" data-hp="'+a+','+b+'" class="'+(r[0]===a&&r[1]===b?'on':'')+'" data-hint="'+(a===1&&b===M?'Score every hour, 1 to '+M+' h ahead':'Score only forecasts made '+a+' to '+b+' h ahead')+'">'+t+'</button>').join('');""")
rep("""'<div class="hrtr" data-w="'+w+'" aria-label="Hours ahead that decide the '+what+' winner">""", """'<div class="hrtr" data-w="'+w+'" aria-label="Hours ahead that decide the '+what+'">""")
rep("""    [1,2,3,4,5,6].map(v=>'<i class="hrtk'+(v>=r[0]&&v<=r[1]?' in':'')+'" style="left:'+P(v)+'"></i>').join('')+""",
  """    TK.map(v=>'<i class="hrtk'+(v>=r[0]&&v<=r[1]?' in':'')+'" data-v="'+v+'" style="left:'+P(v)+'"></i>').join('')+""")
rep("""aria-valuemin="1" aria-valuemax="6" aria-valuenow="'+r[0]+'\"""", """aria-valuemin="1" aria-valuemax="'+M+'" aria-valuenow="'+r[0]+'\"""")
rep("""aria-valuemin="1" aria-valuemax="6" aria-valuenow="'+r[1]+'\"""", """aria-valuemin="1" aria-valuemax="'+M+'" aria-valuenow="'+r[1]+'\"""")
rep("""    '<div class="hrlb">'+[1,2,3,4,5,6].map(v=>'<span class="'+(v>=r[0]&&v<=r[1]?'in':'')+'" style="left:'+P(v)+'">'+v+' h</span>').join('')+'</div></div>';""",
  """    '<div class="hrlb">'+LB.map(v=>'<span class="'+(v>=r[0]&&v<=r[1]?'in':'')+'" data-v="'+v+'" style="left:'+P(v)+'">'+v+' h</span>').join('')+'</div></div>';""")
# slider updates
rep("""  document.querySelectorAll('.hrs[data-w="'+w+'"]').forEach(box=>{const P=v=>((v-1)/5*100).toFixed(2)+'%';""",
  """  document.querySelectorAll('.hrs[data-w="'+w+'"]').forEach(box=>{const P=v=>((v-1)/(HMAX[w]-1)*100).toFixed(2)+'%';""")
rep("""    box.querySelectorAll('.hrtk').forEach((x,i)=>x.classList.toggle('in',i+1>=a&&i+1<=b));
    box.querySelectorAll('.hrlb span').forEach((x,i)=>x.classList.toggle('in',i+1>=a&&i+1<=b));""",
  """    box.querySelectorAll('.hrtk,.hrlb span').forEach(x=>{const v=+x.dataset.v;x.classList.toggle('in',v>=a&&v<=b)});""")
rep("""  if(w==='f'&&FF3C){VSV.f=ffVerdict(FF3C);const v=$('vsf');if(v)v.innerHTML=VSV.f}
  if(save){""", """  if(w==='f'&&FF3C){VSV.f=ffVerdict(FF3C);const v=$('vsf');if(v)v.innerHTML=VSV.f}
  if(w==='b'&&BS)bsLive();
  if(save){""")
rep("""  const at=(tr,x)=>{const b=tr.getBoundingClientRect();return Math.max(1,Math.min(6,Math.round((x-b.left)/Math.max(1,b.width)*5)+1))};""",
  """  const at=(tr,x)=>{const b=tr.getBoundingClientRect(),M=HMAX[tr.dataset.w];return Math.max(1,Math.min(M,Math.round((x-b.left)/Math.max(1,b.width)*(M-1))+1))};""")
rep("""else q=Math.min(6,Math.max(p,q+d));hrsSet(w,p,q,true)});""", """else q=Math.min(HMAX[w],Math.max(p,q+d));hrsSet(w,p,q,true)});""")

# Best source: verdict, ranking and day by day follow the slider
rep("""function bsVerdict(j){
  const n=j.temp.n,t=j.temp.rank[0],f=j.feels&&j.feels.rank[0];if(!n||!t)return '';""",
  """function bsVerdict(j){
  const T=bsCol('temp'),F=j.feels?bsCol('feels'):null,n=T.n,t=T.rank[0],f=F&&F.rank[0];if(!n||!t)return '';""")
rep("""  return VL(n<14?'a':'g',b,j.temp.hours.toLocaleString()+' hours over '+n+' day'+(n===1?'':'s')+', scored 1 to 24 hours ahead'+(n<14?' · early days, so the order can still change':''));""",
  """  return VL(n<14?'a':'g',b,T.hours.toLocaleString()+(T.part?' forecasts':' hours')+' over '+n+' day'+(n===1?'':'s')+', scored '+(T.part?hrsTxt('b',1):'1 to 24 hours ahead')+(n<14?' · early days, so the order can still change':''));""")
rep("""function bsDays(j){
  const col=j[BSD];if(!col.series.length)return '';""", """function bsDays(j){
  const col=bsCol(BSD);if(!col.series.length)return '';""")
rep("""  return '<div class="ph2">Day by day<small>average miss, all hours 1–24 h ahead</small></div>'+""",
  """  return '<div class="ph2">Day by day<small>average miss, '+(col.part?'forecasts made '+hrsTxt('b',1):'all hours 1–24 h ahead')+'</small></div>'+""")
rep("""    '<div class="pnote ab">Green marks the closest source that day. Each day averages every finished hour, scored at every lead from 1 to 24 hours ahead.</div>';""",
  """    '<div class="pnote ab">Green marks the closest source that day. Each day averages every finished hour, scored at every lead from '+hrsTxt('b',1).replace(' ahead','')+' ahead (pick them with the Hours ahead slider).'+(col.part?' Only the last 60 days are listed, so with part of the range picked the day count and Closest of the three cover those days.':'')+'</div>';""")
rep("""function renderBest(){
  const j=BS,n=j.temp.n;let o=bsVerdict(j);
  if(!n)o+=""", """function bsBody(j){
  const T=bsCol('temp'),n=T.n;let o='';
  if(!j.temp.n)o+=""")
rep("""    o+='<div class="pmeta">'+j.temp.hours+' finished hour'+(j.temp.hours===1?'':'s')+' scored over '+n+' day'+(n===1?'':'s')+', since '+dDay(j.temp.since)+'. Tap a source to see why.</div>';
    o+='<div class="bsg">'+['temp','feels'].map(c=>{const col=j[c];
      return '<div class="bsc"><h4>'+BSC[c]+'</h4><div class="bss">average miss, every hour, 1–24 h ahead</div>'+""",
  """    if(!T.rank.length)return o+'<div class="ebox">Nothing scored '+hrsTxt('b',1)+' yet: try a wider range</div>';
    o+='<div class="pmeta">'+(T.part?T.hours.toLocaleString()+' forecasts made '+hrsTxt('b',1)+' scored over '+n+' day'+(n===1?'':'s'):j.temp.hours+' finished hour'+(j.temp.hours===1?'':'s')+' scored over '+n+' day'+(n===1?'':'s'))+', since '+dDay(T.since)+'. Tap a source to see why.</div>';
    o+='<div class="bsg">'+['temp','feels'].map(c=>{const col=bsCol(c);
      return '<div class="bsc"><h4>'+BSC[c]+'</h4><div class="bss">average miss, '+(col.part?'forecasts made '+hrsTxt('b',1):'every hour, 1–24 h ahead')+'</div>'+""")
rep("""    o+=bsDays(j);
  }
  o+=bsSaving(j);""", """    o+=bsDays(j);
  }
  return o;
}
// v1.35: the Hours ahead slider (1-24 h) re-scores Best source from the per-hour totals the Mac mini sends from server v1.21
const bsHasBy=()=>!!(BS&&BS.temp.rank.length&&BS.temp.rank[0].by);
function bsCol(c){
  const col=BS[c],r=HRS.b;if(!col||!hrsPart(r,'b')||!bsHasBy())return col;
  const a=r[0]-1,e=r[1],sum=(A,f)=>A.reduce((s,x)=>s+f(x),0),K=['om','ec','tf'];
  const series=col.series.map(d=>{if(!d.ln)return null;const n=sum(d.ln.slice(a,e),x=>x);if(!n)return null;const o={date:d.date};
    K.forEach(k=>o[k]=+(sum(d.la[k].slice(a,e),x=>x)/n).toFixed(2));o.best=new Set(K.map(k=>o[k])).size>1?K.reduce((m,k)=>o[k]<o[m]?k:m):null;return o}).filter(Boolean);
  const rank=col.rank.map(x=>{const B=x.by.slice(a,e),n=sum(B,y=>y[0]);if(!n)return null;let bl=[];
    if(r[1]-r[0]<6)bl=B.map((y,i)=>[(r[0]+i)+' h',y[0]?y[1]/y[0]:null]);
    else for(let s0=1;s0<=24;s0+=6){const lo=Math.max(s0,r[0]),hi=Math.min(s0+5,r[1]);if(lo>hi)continue;const Y=x.by.slice(lo-1,hi),m=sum(Y,y=>y[0]);bl.push([lo===hi?lo+' h':lo+'–'+hi+' h',m?sum(Y,y=>y[1])/m:null])}
    return {k:x.k,mae:+(sum(B,y=>y[1])/n).toFixed(2),bias:+(sum(B,y=>y[2])/n).toFixed(2),within1:sum(B,y=>y[3])/n,worst:Math.max(...B.map(y=>y[4])),
      wins:series.filter(d=>d.best===x.k).length,bl,pairs:n}}).filter(Boolean).sort((p,q)=>p.mae-q.mae||p.worst-q.worst);
  return {part:true,n:series.length,hours:rank.length?rank[0].pairs:0,since:series.length?series[0].date:col.since,today:col.today,rank,series};
}
function bsLive(){const y=$('pbd').scrollTop,v=$('bsvl'),b=$('bsbody');if(v)v.innerHTML=bsVerdict(BS);if(b)b.innerHTML=bsBody(BS);$('pbd').scrollTop=y}
function renderBest(){
  const j=BS;let o='<div id="bsvl">'+bsVerdict(j)+'</div>';
  if(bsHasBy())o+=hrsSlider('b');
  else if(j.temp.n)o+='<div class="pnote">The Hours ahead slider needs the Mac mini server v1.21 or newer: copy the new tempest_server.py over and restart it.</div>';
  o+='<div id="bsbody">'+bsBody(j)+'</div>';
  o+=bsSaving(j);""")
# Why details
rep("""  const col=BS[c],i=col.rank.findIndex(x=>x.k===k);if(i<0)return;""", """  const col=bsCol(c),i=col.rank.findIndex(x=>x.k===k);if(i<0)return;""")
rep("""  const BL=['1–6 h','7–12 h','13–18 h','19–24 h'],bv=r.bands.map((v,x)=>[v,x]).filter(x=>x[0]!=null);
  if(bv.length>1){const b=bv.reduce((a,x)=>x[0]<a[0]?x:a),wo=bv.reduce((a,x)=>x[0]>a[0]?x:a);
    w+=' '+(wo[0]-b[0]<.15?'It is about as good near term as a day out.':'It is best '+BL[b[1]]+' ahead ('+dgF(b[0])+') and weakest '+BL[wo[1]]+' ahead ('+dgF(wo[0])+').')}""",
  """  const BL0=['1–6 h','7–12 h','13–18 h','19–24 h'],BLL=r.bl||r.bands.map((v,x)=>[BL0[x],v]),bv=BLL.map((v,x)=>[v[1],x]).filter(x=>x[0]!=null);
  if(bv.length>1){const b=bv.reduce((a,x)=>x[0]<a[0]?x:a),wo=bv.reduce((a,x)=>x[0]>a[0]?x:a);
    w+=' '+(wo[0]-b[0]<.15?(col.part?'It is about as good across the hours picked.':'It is about as good near term as a day out.'):'It is best '+BLL[b[1]][0]+' ahead ('+dgF(b[0])+') and weakest '+BLL[wo[1]][0]+' ahead ('+dgF(wo[0])+').')}""")
rep("""  const rows=[...r.bands.map((v,x)=>[BL[x]+' ahead',v==null?'–':dgF(v)]),""", """  const rows=[...BLL.map(v=>[v[0]+' ahead',v[1]==null?'–':dgF(v[1])]),""")
rep("""'</h3><div class="chs">'+BSC[c]+' · '+ordW(i+1)+' of '+col.rank.length+' · '+col.hours+' hours over '+col.n+' day'+(col.n===1?'':'s')+' since '+dDay(col.since)+'</div></div>'+""",
  """'</h3><div class="chs">'+BSC[c]+' · '+ordW(i+1)+' of '+col.rank.length+' · '+(col.part?col.hours.toLocaleString()+' forecasts made '+hrsTxt('b',1):col.hours+' hours')+' over '+col.n+' day'+(col.n===1?'':'s')+' since '+dDay(col.since)+'</div></div>'+""")
# guide
rep("""Temperature and Feels Like sit in two columns, best first, all time, with a day-by-day table below.""",
  """Temperature and Feels Like sit in two columns, best first, all time, with a day-by-day table below. The Hours ahead slider above them picks which forecasts count (drag either end, or tap 1–3, 4–6, 1–6 or All, which is 1–24 h); the verdict, ranking, Why and day-by-day table all follow it, and it remembers your choice (needs Mac mini server v1.21).""")


# v1.37 (audit): hover hints on every tap target, not only <button>: links and role="button" cards too
rep("""document.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const b=e.target.closest&&e.target.closest('button');if(!b||b===cur)return;""",
    """document.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const b=e.target.closest&&e.target.closest(HSEL);if(!b||b===cur)return;""")
rep("""document.addEventListener('pointerout',e=>{const b=e.target.closest&&e.target.closest('button');if(b&&b===cur&&!b.contains(e.relatedTarget))hide()},true);""",
    """document.addEventListener('pointerout',e=>{const b=e.target.closest&&e.target.closest(HSEL);if(b&&b===cur&&!b.contains(e.relatedTarget))hide()},true);""")
rep("""  let cur=null,tm=0;
  const hide=()=>{clearTimeout(tm);tm=0;cur=null;tip.classList.remove('on')};""",
    """  HINTS.ctl='Open the connection test';
  const HSEL='button,a[href],[role="button"],[data-hint]';
  let cur=null,tm=0;
  const hide=()=>{clearTimeout(tm);tm=0;cur=null;tip.classList.remove('on')};""")


open(out, "w", encoding="utf-8").write(h)
print("built", out, ver, len(h), "bytes")
