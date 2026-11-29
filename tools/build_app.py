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
  best:'Which outside forecast is best here',rain:'Manual gauge vs Station and Tempest',records:'Records, week on week and rain by month',system:'Connections, battery and settings'};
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

open(out, "w", encoding="utf-8").write(h)
print("built", out, ver, len(h), "bytes")
