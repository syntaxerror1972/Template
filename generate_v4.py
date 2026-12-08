"""Level 4 — 100 CV templates where the whole page *is* the CV.
Every template gets its own colour palette, display font, layout, hero, background, surface style,
heading style and a different presentation for every section (profile, experience, skills,
education, extras, contact).  Run:  python3 generate_v4.py"""
import os
from generate import PERSONAS
from v4_core import e, ic, hx, fix, lum, palette, fonts, SURFACES, surface_for, robot_svg, initials, years
from v4_exp import EXP, EXP_NAMES
from v4_skills import SKILLS, SKILL_NAMES
from v4_misc import PROFILE, PROFILE_NAMES, EDU, EDU_NAMES, EXTRA, CONTACT, CONTACT_NAMES
from v4_hero import HEROES, HERO_NAMES, BGS, BG_NAMES

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v4")

LAYOUT_NAMES = ["Stacked column", "Sidebar", "Guide companion", "Full-screen slides", "Bento grid",
                "Split title", "App window", "Stacking sheets", "Magazine", "Dock + zigzag"]
HEAD_NAMES = ["Numbered", "Code tag", "Outlined", "Marker", "Hash", "Vertical", "Slashes", "Big number"]
REVEAL_NAMES = ["Fade up", "Blur in", "Scale", "Slide", "Wipe", "Flip up"]

TITLES = [
    dict(profile="About", experience="Experience", skills="Skills", education="Education", extras="Beyond work", contact="Contact"),
    dict(profile="Who I am", experience="Where I've worked", skills="What I do best", education="Learning", extras="Side quests", contact="Say hello"),
    dict(profile="~/profile", experience="~/career", skills="~/stack", education="~/education", extras="~/projects", contact="~/contact"),
    dict(profile="The person", experience="The journey", skills="The toolkit", education="The training", extras="The extras", contact="The invitation"),
    dict(profile="Hello", experience="Track record", skills="Superpowers", education="Credentials", extras="Off the clock", contact="Let's talk"),
]
ICONS = dict(top="globe", profile="star", experience="brief", skills="bolt", education="cap", extras="code", contact="mail")
ORDERS = [["profile", "experience", "skills", "education", "extras"], ["profile", "skills", "experience", "extras", "education"],
          ["profile", "experience", "education", "skills", "extras"], ["profile", "extras", "experience", "skills", "education"]]


# =========================================================================== alternate (theme toggle) palette
def alt(pal):
    h = pal["h"]
    if pal["dark"]:
        bg, sf, ink = hx(h, .3, .96), "#ffffff", hx(h, .45, .12)
    else:
        bg, sf, ink = hx(h, .35, .08), hx(h, .3, .13), hx(h, .2, .93)
    a1 = fix(pal["a1"], bg, h, .85, .5 if pal["dark"] else .6, 3.2)
    a2 = fix(pal["a2"], bg, h + 120, .8, .5 if pal["dark"] else .62, 2.6)
    d = lum(bg) < .2
    mu = fix(hx(h, .15, .68 if d else .38), bg, h, .15, .68 if d else .38, 4.5)
    return dict(bg=bg, sf=sf, ink=ink, mu=mu, a1=a1, a2=a2, a3=pal["a3"], ln=hx(h, .2, .25 if d else .85),
                on="#ffffff" if lum(a1) < .4 else hx(h, .6, .08))


def varblock(pal):
    return ";".join(f"--{k}:{pal[k]}" for k in ("bg", "sf", "ink", "mu", "a1", "a2", "a3", "ln", "on"))


# =========================================================================== shared CSS
BASE = """*,*::before,*::after{box-sizing:border-box}html{background:var(--bg);color:var(--ink);scroll-behavior:smooth;font-synthesis:none;-webkit-text-size-adjust:100%}
html,body{overflow-x:clip}body{margin:0;font:400 1rem/1.6 var(--bd);color:var(--ink)}h1,h2,h3,h4{font-family:var(--hd);line-height:1.1}a{color:inherit}
img,svg{max-width:100%}::selection{background:var(--a1);color:var(--on)}button{font:inherit;color:inherit}
html{scrollbar-color:var(--a1) transparent;scrollbar-width:thin}
.ic{width:1.15em;height:1.15em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.2em}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 22px;font:700 .95rem var(--bd);background:var(--sf);color:var(--ink);border:2px solid var(--ln);cursor:pointer;text-decoration:none;transition:transform .2s,box-shadow .2s,background .2s,color .2s}
.btn.pri{background:var(--a1);color:var(--on);border-color:var(--a1)}.btn.sm{padding:7px 14px;font-size:.8rem}.btn:active{transform:scale(.96)}
.ctas{display:flex;flex-wrap:wrap;gap:12px}.cd{transition:transform .3s,box-shadow .3s,background .3s,border-color .3s}
.hchips{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:24px;font-size:.92rem;color:var(--mu)}.hchips>*{display:inline-flex;align-items:center;gap:7px;text-decoration:none;color:inherit}
.hchips a:hover{color:var(--a1)}.hchips .ok i{width:9px;height:9px;border-radius:50%;background:#2ecc71;animation:pulse 1.8s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 #2ecc7199}100%{box-shadow:0 0 0 12px #2ecc7100}}
.jr{font:700 1.22rem/1.25 var(--hd);margin:0}.jc{color:var(--a1);font-weight:700}.jd{color:var(--mu);font:500 .8rem var(--mono);margin:3px 0 8px}
.jl{margin:8px 0 0;padding-left:18px}.jl li{margin:4px 0}.jl li::marker{color:var(--a1)}
.av-eye{transform-box:fill-box;transform-origin:center;animation:blink 5s infinite}@keyframes blink{0%,95%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
.bot-eye{transform-box:fill-box;transform-origin:center;animation:blink 3.6s infinite}.bot-ant{animation:ant 1.4s ease-in-out infinite}@keyframes ant{50%{fill:var(--a1)}}
.hero{position:relative;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:110px 0 70px}
.scr{position:absolute;left:50%;bottom:22px;width:26px;height:42px;margin-left:-13px;border:2px solid var(--mu);border-radius:14px}
.scr::after{content:"";position:absolute;left:50%;top:8px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:var(--a1);animation:scr 1.6s infinite}@keyframes scr{to{transform:translateY(14px);opacity:0}}
.sec{position:relative;padding:clamp(70px,10vw,130px) 0;scroll-margin-top:70px}.sb{position:relative}
.foot{padding:40px 0 120px;text-align:center;color:var(--mu);font-size:.85rem}.foot a{color:var(--a1)}
.prog{position:fixed;left:0;top:0;height:3px;width:100%;background:linear-gradient(90deg,var(--a1),var(--a2));transform-origin:left;transform:scaleX(var(--p,0));z-index:200}
.toast{position:fixed;left:50%;bottom:30px;translate:-50% 0;padding:12px 20px;border-radius:12px;background:var(--ink);color:var(--bg);font-weight:600;z-index:999;animation:tin .3s both}
@keyframes tin{from{opacity:0;transform:translateY(20px)}}
.thumb *{animation:none!important;transition:none!important}.thumb .ldr,.thumb .cur-d,.thumb .cur-r{display:none!important}
@media (prefers-reduced-motion:reduce){*{animation-duration:.01s!important;animation-iteration-count:1!important;transition-duration:.01s!important;scroll-behavior:auto!important}}
@media print{.bg,.nv,.side,.dock,.prog,.ldr,.gbot,.tgl,.kbar,.kbtn,.comp,.splt,.cur-d,.cur-r,.scr,.ctas,.wbar{display:none!important}
.main,.win,.shell{margin:0!important;max-width:none!important;display:block!important;border:0!important}.hero{min-height:0!important;padding:20px 0!important}
.rv{opacity:1!important;transform:none!important;filter:none!important;clip-path:none!important}*{animation:none!important;transition:none!important}.sec{padding:24px 0!important;break-inside:avoid-page}}"""

REVEALS = [
    ".js .rv:not(.in){opacity:0;transform:translateY(46px)}",
    ".js .rv:not(.in){opacity:0;filter:blur(14px);transform:scale(.97)}",
    ".js .rv:not(.in){opacity:0;transform:scale(.82)}",
    ".js .rv:not(.in){opacity:0;transform:translateX(-70px)}",
    ".js .rv:not(.in){clip-path:inset(0 100% 0 0)}",
    ".js .rv:not(.in){opacity:0;transform:perspective(800px) rotateX(-40deg) translateY(30px);transform-origin:top}",
]
REVEAL_T = ".rv{transition:opacity .8s,transform .9s cubic-bezier(.2,.8,.2,1),filter .8s,clip-path 1.1s cubic-bezier(.7,0,.2,1);transition-delay:calc(var(--j,0)*.09s)}"

HEADS = [
    """.sh{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 18px;margin-bottom:44px;padding-bottom:16px;position:relative}
.sh::after{content:"";position:absolute;left:0;bottom:0;height:3px;width:100%;background:linear-gradient(90deg,var(--a1),transparent);transform-origin:left;transition:transform 1.2s .2s}.js .sh:not(.in)::after{transform:scaleX(0)}
.sh-n{font:700 1rem var(--mono);color:var(--a1)}.sh-t{font-size:calc(clamp(2rem,5vw,3.6rem)*var(--sc));margin:0}.sh-k{margin-left:auto;color:var(--mu);font-size:.9rem}""",
    """.sh{margin-bottom:44px}.sh-n{display:none}.sh-t{font-size:calc(clamp(1.8rem,4.6vw,3.3rem)*var(--sc));margin:0}.sh-t::before{content:"<";color:var(--a1);font-family:var(--mono);font-weight:400}
.sh-t::after{content:" />";color:var(--a1);font-family:var(--mono);font-weight:400}.sh-k{display:block;font:500 .9rem var(--mono);color:var(--mu);margin-top:6px}.sh-k::before{content:"// "}""",
    """.sh{margin-bottom:44px}.sh-n{font:700 .85rem var(--mono);letter-spacing:.3em;color:var(--mu);display:block}.sh-t{font-size:calc(clamp(2.6rem,8vw,6.4rem)*var(--sc));margin:4px 0;color:transparent;-webkit-text-stroke:1.5px var(--ink);
background:linear-gradient(90deg,var(--a1),var(--a2)) 0 0/0% 100% no-repeat;-webkit-background-clip:text;background-clip:text;transition:background-size 1.4s cubic-bezier(.6,0,.2,1) .3s}
.sh.in .sh-t,.thumb .sh-t{background-size:100% 100%}.sh-k{color:var(--mu)}""",
    """.sh{margin-bottom:44px}.sh-n{font:800 .9rem var(--mono);color:var(--a1);margin-right:10px}.sh-t{display:inline;font-size:calc(clamp(2rem,5vw,3.6rem)*var(--sc));margin:0;padding:0 .12em;
background:linear-gradient(transparent 58%,color-mix(in srgb,var(--a2) 55%,transparent) 58%) 0 0/0% 100% no-repeat;transition:background-size 1s cubic-bezier(.6,0,.2,1) .3s;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.sh.in .sh-t,.thumb .sh-t{background-size:100% 100%}.sh-k{display:block;margin-top:12px;color:var(--mu)}""",
    """.sh{margin-bottom:40px;display:grid;gap:4px}.sh-n{font:600 .8rem var(--mono);color:var(--mu)}.sh-n::before{content:"["}.sh-n::after{content:"]"}
.sh-t{font-size:calc(clamp(2rem,5vw,3.4rem)*var(--sc));margin:0}.sh-t::before{content:"# ";color:var(--a1);font-family:var(--mono)}.sh-k{font:500 .9rem var(--mono);color:var(--mu)}.sh-k::before{content:"> ";color:var(--a2)}""",
    """@media(min-width:900px){.sec{display:grid;grid-template-columns:80px 1fr;gap:30px;align-items:start}.sh{position:sticky;top:90px;writing-mode:vertical-rl;rotate:180deg;display:flex;align-items:center;gap:14px;margin:0}
.sh-t{font-size:calc(clamp(2rem,4vw,3.2rem)*var(--sc));margin:0;white-space:nowrap}.sh-n{font:700 .9rem var(--mono);color:var(--a1)}.sh-k{color:var(--mu);font-size:.8rem;white-space:nowrap}}
@media(max-width:899px){.sh{margin-bottom:36px}.sh-t{font-size:2.2rem;margin:0}.sh-n{color:var(--a1);font-family:var(--mono)}.sh-k{color:var(--mu)}}""",
    """.sh{display:flex;align-items:center;flex-wrap:wrap;gap:8px 20px;margin-bottom:44px}.sh-n{font:700 .95rem var(--mono);color:var(--a1);width:100%}.sh-n::before{content:"// "}
.sh-t{font-size:calc(clamp(2rem,5vw,3.5rem)*var(--sc));margin:0}.sh::after{content:"";flex:1;min-width:60px;height:2px;background:repeating-linear-gradient(90deg,var(--a1) 0 10px,transparent 10px 16px);transform-origin:left;transition:transform 1.2s .3s}
.js .sh:not(.in)::after{transform:scaleX(0)}.sh-k{order:3;color:var(--mu);font-size:.9rem}""",
    """.sh{position:relative;margin-bottom:46px;padding-top:clamp(30px,5vw,60px)}.sh-n{position:absolute;left:-.04em;top:-.12em;font:800 calc(clamp(6rem,16vw,12rem)*var(--sc))/1 var(--hd);color:var(--a1);opacity:.13;pointer-events:none}
.sh-t{position:relative;font-size:calc(clamp(2rem,5vw,3.6rem)*var(--sc));margin:0}.sh-k{position:relative;color:var(--mu)}""",
]

# --------------------------------------------------------------------------- layouts: (css, nav builder)
LAYOUT_CSS = [
    # 0 stacked column, floating pill nav
    """.main{max-width:1120px;margin:auto;padding:0 clamp(18px,4vw,40px)}
.nv{position:fixed;top:16px;left:50%;translate:-50% 0;z-index:100;display:flex;gap:2px;padding:6px;border-radius:999px;background:color-mix(in srgb,var(--sf) 80%,transparent);backdrop-filter:blur(12px);border:1px solid var(--ln);box-shadow:0 10px 30px -14px #0007;max-width:calc(100vw - 20px);overflow-x:auto;scrollbar-width:none}
.nv a{padding:8px 14px;border-radius:999px;text-decoration:none;font-weight:600;font-size:.88rem;white-space:nowrap;transition:.25s}.nv a.on{background:var(--a1);color:var(--on)}""",
    # 1 fixed sidebar
    """.side{position:fixed;left:0;top:0;bottom:0;width:270px;padding:34px 26px;display:flex;flex-direction:column;gap:18px;background:var(--sf);border-right:1px solid var(--ln);z-index:100;overflow-y:auto}
.side .mono{width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:var(--a1);color:var(--on);font:800 1.5rem var(--hd)}
.side b{font:800 1.3rem/1.15 var(--hd)}.side small{color:var(--mu);display:block}.side nav{display:grid;gap:2px;margin-top:10px}
.side nav a{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:10px;text-decoration:none;font-weight:600;color:var(--mu);transition:.25s;position:relative}
.side nav a.on{color:var(--ink);background:color-mix(in srgb,var(--a1) 14%,transparent)}.side nav a.on::before{content:"";position:absolute;left:-26px;top:8px;bottom:8px;width:4px;border-radius:0 4px 4px 0;background:var(--a1)}
.side .soc{margin-top:auto;display:flex;gap:10px}.side .soc a{width:38px;height:38px;display:grid;place-items:center;border-radius:10px;border:1px solid var(--ln)}.side .soc a:hover{background:var(--a1);color:var(--on)}
.main{margin-left:270px;padding:0 clamp(20px,5vw,70px);max-width:1300px}
@media(max-width:900px){.side{position:sticky;top:0;bottom:auto;width:auto;height:auto;flex-direction:row;align-items:center;padding:10px 14px;overflow-x:auto;border:0;border-bottom:1px solid var(--ln)}
.side>div:not(.mono),.side .soc{display:none}.side .mono{width:40px;height:40px;font-size:1rem;flex:none}.side nav{display:flex;margin:0}.side nav a{white-space:nowrap}.side nav a.on::before{display:none}.main{margin:0}}""",
    # 2 guide companion
    """.nv{position:sticky;top:0;z-index:100;display:flex;align-items:center;gap:6px;padding:14px clamp(18px,4vw,40px);background:color-mix(in srgb,var(--bg) 85%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--ln);overflow-x:auto}
.nv .brand{font:800 1.1rem var(--hd);margin-right:auto;white-space:nowrap}.nv a{padding:6px 12px;text-decoration:none;font-weight:600;font-size:.9rem;border-radius:8px;white-space:nowrap}.nv a.on{color:var(--a1);background:color-mix(in srgb,var(--a1) 12%,transparent)}
.shell{display:grid;grid-template-columns:minmax(0,1fr) 290px;gap:40px;max-width:1440px;margin:auto;padding:0 clamp(18px,4vw,40px)}
.comp{position:sticky;top:90px;align-self:start;margin-top:120px;padding:22px!important;text-align:center}.comp .bot{width:110px;height:120px;animation:cb 3s ease-in-out infinite}@keyframes cb{50%{transform:translateY(-8px)}}
.comp small{display:block;font:700 .7rem var(--mono);letter-spacing:.2em;color:var(--a1);margin:8px 0}.comp p{margin:0;min-height:5.2em;font-size:.95rem}.comp .bar{height:6px;border-radius:6px;background:var(--ln);margin-top:16px;overflow:hidden}.comp .bar i{display:block;height:100%;background:var(--a1);width:calc(var(--p,0)*100%)}
@media(max-width:1000px){.shell{display:block}.comp{display:none}}""",
    # 3 full-screen slides with dot nav
    """html{scroll-snap-type:y proximity}.main{max-width:1180px;margin:auto;padding:0 clamp(18px,5vw,60px)}.hero,.sec{min-height:100vh;scroll-snap-align:start;display:flex;flex-direction:column;justify-content:center}
.sec>.sb{width:100%}.nv{position:fixed;right:22px;top:50%;translate:0 -50%;z-index:100;display:grid;gap:14px}
.nv a{position:relative;display:block;width:14px;height:14px;border-radius:50%;border:2px solid var(--ink);transition:.3s}.nv a.on{background:var(--a1);border-color:var(--a1);transform:scale(1.4)}
.nv a span{position:absolute;right:26px;top:50%;translate:0 -50%;white-space:nowrap;padding:4px 10px;border-radius:6px;background:var(--ink);color:var(--bg);font-size:.75rem;font-weight:700;opacity:0;transition:.2s;pointer-events:none}.nv a:hover span{opacity:1}
.slno{position:fixed;left:22px;bottom:20px;font:700 .85rem var(--mono);color:var(--mu);z-index:100}@media(max-width:700px){.nv{right:8px}}""",
    # 4 bento grid
    """.main{max-width:1320px;margin:auto;padding:0 clamp(14px,3vw,30px)}.grid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px;padding-bottom:40px}
.grid>.sec{grid-column:span 12;padding:clamp(24px,4vw,44px);border-radius:30px;background:color-mix(in srgb,var(--sf) 82%,transparent);border:1px solid var(--ln);overflow:hidden}
.grid>#profile{grid-column:span 7}.grid>#education{grid-column:span 5}.grid>#extras{grid-column:span 12}@media(max-width:1000px){.grid>.sec{grid-column:span 12!important}}
.nv{position:fixed;bottom:18px;left:50%;translate:-50% 0;z-index:100;display:flex;gap:6px;padding:8px;border-radius:22px;background:color-mix(in srgb,var(--ink) 88%,transparent);backdrop-filter:blur(10px)}
.nv a{width:44px;height:44px;display:grid;place-items:center;border-radius:14px;color:var(--bg);transition:.25s}.nv a.on,.nv a:hover{background:var(--a1);color:var(--on)}.nv a .ic{width:20px;height:20px}""",
    # 5 split: fixed big section title on the left
    """.splt{position:fixed;left:0;top:0;bottom:0;width:36vw;padding:40px clamp(20px,3vw,46px);display:flex;flex-direction:column;justify-content:space-between;background:var(--a1);color:var(--on);z-index:50;overflow:hidden}
.splt .who b{display:block;font:800 1.2rem var(--hd)}.splt .who small{opacity:.8}.splt .big{font:800 calc(clamp(2.6rem,6vw,6.5rem)*var(--sc))/1 var(--hd);transition:opacity .3s,transform .4s;overflow-wrap:anywhere}
.splt .big.sw{opacity:0;transform:translateY(30px)}.splt .no{font:700 1rem var(--mono);opacity:.75}.splt nav{display:flex;flex-wrap:wrap;gap:6px}
.splt nav a{padding:6px 12px;border-radius:99px;border:1px solid color-mix(in srgb,var(--on) 40%,transparent);text-decoration:none;font-size:.82rem;font-weight:600}.splt nav a.on{background:var(--on);color:var(--a1)}
.main{margin-left:36vw;padding:0 clamp(20px,5vw,70px)}.sec .sh{display:none}
@media(max-width:860px){.splt{position:sticky;width:auto;bottom:auto;padding:12px 16px;flex-direction:row;align-items:center;gap:14px}.splt .who,.splt .no{display:none}.splt .big{font-size:1.4rem}.splt nav{display:none}.main{margin:0}}""",
    # 6 app window with tabs
    """.win{max-width:1260px;margin:24px auto;border-radius:18px;border:1px solid var(--ln);background:color-mix(in srgb,var(--sf) 50%,var(--bg));box-shadow:0 40px 100px -40px #000a;overflow:clip}
.wbar{position:sticky;top:0;z-index:100;display:flex;align-items:center;gap:14px;padding:10px 14px;background:color-mix(in srgb,var(--sf) 92%,var(--ink));border-bottom:1px solid var(--ln)}
.wbar .dots{display:flex;gap:7px}.wbar .dots i{width:12px;height:12px;border-radius:50%;background:#ff5f57}.wbar .dots i:nth-child(2){background:#febc2e}.wbar .dots i:nth-child(3){background:#28c840}
.wbar .tabs{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}.wbar .tabs a{display:flex;align-items:center;gap:6px;padding:7px 14px;border-radius:10px 10px 0 0;text-decoration:none;font-size:.84rem;font-weight:600;color:var(--mu);white-space:nowrap}
.wbar .tabs a.on{background:var(--bg);color:var(--ink);box-shadow:inset 0 2px 0 var(--a1)}.wbar .tabs .ic{width:14px;height:14px}.wbar .url{margin-left:auto;font:500 .78rem var(--mono);color:var(--mu);white-space:nowrap}
.main{padding:0 clamp(18px,4vw,50px)}@media(max-width:700px){.win{margin:0;border-radius:0}.wbar .url{display:none}}""",
    # 7 stacking sheets + overlay menu
    """.sec{margin-top:-46px;border-radius:46px 46px 0 0;background:var(--bg);box-shadow:0 -24px 40px -26px #0007;padding-left:clamp(18px,5vw,60px);padding-right:clamp(18px,5vw,60px)}
.sec:nth-of-type(odd){background:color-mix(in srgb,var(--sf) 70%,var(--bg))}.sec>*{max-width:1120px;margin-left:auto;margin-right:auto}.hero{padding-left:20px;padding-right:20px}
.mbtn{position:fixed;top:18px;right:18px;z-index:120;width:54px;height:54px;border-radius:50%;border:0;background:var(--a1);color:var(--on);cursor:pointer;display:grid;place-items:center}
.mbtn i,.mbtn i::before,.mbtn i::after{display:block;width:22px;height:2px;background:currentColor;position:relative;transition:.3s}.mbtn i::before,.mbtn i::after{content:"";position:absolute}.mbtn i::before{top:-7px}.mbtn i::after{top:7px}
.mo .mbtn i{background:transparent}.mo .mbtn i::before{top:0;rotate:45deg}.mo .mbtn i::after{top:0;rotate:-45deg}
.nv{position:fixed;inset:0;z-index:110;background:var(--ink);display:flex;flex-direction:column;justify-content:center;padding:0 10vw;gap:4px;clip-path:circle(0 at calc(100% - 45px) 45px);transition:clip-path .7s cubic-bezier(.7,0,.2,1)}
.mo .nv{clip-path:circle(150% at calc(100% - 45px) 45px)}.nv a{font:800 calc(clamp(2rem,6vw,4.4rem)*var(--sc))/1.15 var(--hd);color:var(--bg);text-decoration:none;transition:color .2s,padding .3s}
.nv a:hover,.nv a.on{color:var(--a1);padding-left:20px}.nv a small{font:600 .9rem var(--mono);margin-right:16px;opacity:.6}""",
    # 8 magazine with margin numbers
    """.mast{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;max-width:1200px;margin:auto;padding:16px clamp(18px,4vw,40px);border-bottom:3px double var(--ink);position:sticky;top:0;z-index:100;background:var(--bg)}
.mast b{font:800 1.4rem var(--hd);letter-spacing:.02em}.mast small{font:600 .72rem var(--mono);letter-spacing:.2em;color:var(--mu)}.mast nav{display:flex;gap:14px;flex-wrap:wrap}
.mast nav a{text-decoration:none;font-size:.85rem;font-weight:600;text-transform:uppercase;letter-spacing:.1em;border-bottom:2px solid transparent}.mast nav a.on{border-color:var(--a1);color:var(--a1)}
.main{max-width:1200px;margin:auto;padding:0 clamp(18px,4vw,40px)}.sec{border-top:1px solid var(--ink)}
@media(min-width:900px){.sec{display:grid;grid-template-columns:170px minmax(0,1fr);gap:40px}.sec>.sh{position:sticky;top:90px;align-self:start;margin:0!important;display:block;writing-mode:horizontal-tb;rotate:none;padding-top:0}
.sec>.sh .sh-t{font-size:1.6rem!important}.sec>.sh .sh-n{position:static;display:block;font:800 4.4rem/1 var(--hd)!important;color:var(--a1);opacity:1;width:auto}.sec>.sh::after{display:none}}""",
    # 9 dock + zigzag
    """.main{max-width:1200px;margin:auto;padding:0 clamp(18px,4vw,40px)}
@media(min-width:900px){.sec:nth-of-type(even)>.sb{margin-left:10%}.sec:nth-of-type(odd)>.sb{margin-right:10%}.sec:nth-of-type(even)>.sh{text-align:right;justify-content:flex-end}}
.sec::before{content:"";position:absolute;left:50%;top:0;height:clamp(40px,7vw,80px);border-left:2px dashed var(--a1);opacity:.5}
.dock{position:fixed;bottom:14px;left:50%;translate:-50% 0;z-index:100;display:flex;align-items:flex-end;gap:8px;padding:9px 12px;border-radius:24px;background:color-mix(in srgb,var(--sf) 70%,transparent);backdrop-filter:blur(16px);border:1px solid var(--ln);box-shadow:0 20px 40px -20px #0009}
.dock a{position:relative;width:48px;height:48px;display:grid;place-items:center;border-radius:14px;background:var(--a1);color:var(--on);transition:width .2s,height .2s,margin .2s;text-decoration:none}
.dock a:nth-child(even){background:var(--a2)}.dock a .ic{width:22px;height:22px}.dock a:hover{width:66px;height:66px}.dock a:hover+a,.dock a:has(+a:hover){width:56px;height:56px}
.dock a::after{content:"";position:absolute;bottom:-7px;width:5px;height:5px;border-radius:50%;background:var(--ink);opacity:0}.dock a.on::after{opacity:1}
.dock a span{position:absolute;bottom:calc(100% + 12px);padding:4px 10px;border-radius:6px;background:var(--ink);color:var(--bg);font-size:.72rem;font-weight:700;white-space:nowrap;opacity:0;transition:.2s;pointer-events:none}.dock a:hover span{opacity:1}""",
]


# =========================================================================== shared JS core
CORE_JS = r"""var D=document,$=function(s,r){return(r||D).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))};
var THUMB=/thumb/.test(location.search),CALM=THUMB||matchMedia('(prefers-reduced-motion: reduce)').matches;
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
var VW=[];function onView(el,fn){if(!el)return;if(THUMB){fn();return}VW.push([el,fn]);setTimeout(chk,30)}
function chk(){for(var i=VW.length-1;i>=0;i--){var r=VW[i][0].getBoundingClientRect();if(r.top<innerHeight*.9&&r.bottom>0&&(r.width||r.height)){var f=VW[i][1];VW.splice(i,1);f()}}}
addEventListener('scroll',chk,{passive:true});addEventListener('resize',chk);addEventListener('load',chk);
function loop(f){if(CALM){f(0);return}(function r(t){if(!D.hidden)f(t);requestAnimationFrame(r)})(0)}
function count(el){var n=+el.dataset.n,s=el.dataset.s||'';if(CALM){el.textContent=n+s;return}var t0=null;(function st(t){t0=t0||t;var k=Math.min(1,(t-t0)/1400);el.textContent=Math.round(n*(1-Math.pow(1-k,3)))+s;if(k<1)requestAnimationFrame(st)})(performance.now())}
function typeText(el,s,sp,cb){el.classList.add('cur');var i=0;(function n(){el.textContent=s.slice(0,i);if(i++<s.length)setTimeout(n,sp);else{el.classList.remove('cur');cb&&cb()}})()}
function typeSeq(els,sp,cb){var i=0;(function n(){if(i>=els.length){cb&&cb();return}var el=els[i++];typeText(el,el.dataset.t||'',sp,n)})()}
function toast(t){var o=$('.toast');o&&o.remove();o=D.createElement('div');o.className='toast';o.textContent=t;D.body.appendChild(o);setTimeout(function(){o.remove()},2200)}
function copy(t){function ok(){toast('Copied: '+t)}if(navigator.clipboard&&isSecureContext)navigator.clipboard.writeText(t).then(ok,fb);else fb();
function fb(){var a=D.createElement('textarea');a.value=t;D.body.appendChild(a);a.select();try{D.execCommand('copy')}catch(e){}a.remove();ok()}}
function confetti(x,y){if(CALM||!D.body.animate)return;var cs=getComputedStyle(D.documentElement),C=['--a1','--a2','--a3'].map(function(k){return cs.getPropertyValue(k)});
for(var i=0;i<46;i++){var p=D.createElement('i');p.style.cssText='position:fixed;z-index:999;left:'+x+'px;top:'+y+'px;width:9px;height:14px;pointer-events:none;background:'+C[i%3];D.body.appendChild(p);
var a=Math.random()*Math.PI*2,v=120+Math.random()*260;p.animate([{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+Math.cos(a)*v+'px,'+(Math.sin(a)*v+260)+'px) rotate('+(Math.random()*720)+'deg)',opacity:0}],{duration:1100+Math.random()*600,easing:'cubic-bezier(.2,.8,.4,1)'}).onfinish=function(){this.effect.target.remove()}}}
D.addEventListener('click',function(ev){var b=ev.target.closest('[data-copy]');if(b){ev.preventDefault();copy(b.dataset.copy);var r=b.getBoundingClientRect();confetti(r.left+r.width/2,r.top)}});
$$('.rv').forEach(function(el){onView(el,function(){el.classList.add('in')})});
$$('.sh').forEach(function(el){onView(el,function(){el.classList.add('in')})});
var SECS=$$('.hero,.sec');function active(){var y=innerHeight*.4,cur=SECS[0];SECS.forEach(function(s){if(s.getBoundingClientRect().top<=y)cur=s});
if(cur&&cur.id!==active.id){active.id=cur.id;$$('[data-nav]').forEach(function(a){a.classList.toggle('on',a.dataset.nav===cur.id)});D.dispatchEvent(new CustomEvent('sec',{detail:{id:cur.id,t:cur.dataset.t||'Intro',n:SECS.indexOf(cur)}}))}
var h=D.documentElement,p=h.scrollHeight-innerHeight;D.documentElement.style.setProperty('--sp',p>0?(scrollY/p).toFixed(4):0)}
addEventListener('scroll',active,{passive:true});setTimeout(active,0);
"""

PROG_JS = """(function(){var b=$('.prog');if(!b)return;addEventListener('scroll',function(){var p=D.documentElement.scrollHeight-innerHeight;b.style.setProperty('--p',p>0?scrollY/p:0)},{passive:true})})();"""
MAG_JS = """(function(){if(CALM||!matchMedia('(pointer:fine)').matches)return;$$('.mag').forEach(function(b){b.addEventListener('pointermove',function(ev){var r=b.getBoundingClientRect();b.style.transform='translate('+(ev.clientX-r.left-r.width/2)*.3+'px,'+(ev.clientY-r.top-r.height/2)*.4+'px)'});
b.addEventListener('pointerleave',function(){b.style.transform=''})})})();"""
SCRAMBLE_JS = """(function(){if(CALM)return;var A='!<>-_\\\\/[]{}=+*^?#ABCXYZ';$$('.sh').forEach(function(s){var t=$('.sh-t',s);if(!t)return;var f=t.textContent;onView(s,function(){var i=0;var iv=setInterval(function(){t.textContent=f.split('').map(function(c,k){return k<i/2||c==' '?c:A[Math.random()*A.length|0]}).join('');if(++i>f.length*2){clearInterval(iv);t.textContent=f}},28)})})})();"""
CURSOR_JS = """(function(){if(CALM||!matchMedia('(pointer:fine)').matches)return;D.documentElement.classList.add('cc');var d=$('.cur-d'),r=$('.cur-r'),x=innerWidth/2,y=innerHeight/2,rx=x,ry=y;
addEventListener('pointermove',function(ev){x=ev.clientX;y=ev.clientY;d.style.transform='translate('+x+'px,'+y+'px)';var t=ev.target.closest&&ev.target.closest('a,button,input,textarea,[data-copy],.cd.hov');r.classList.toggle('big',!!t)});
loop(function(){rx+=(x-rx)*.16;ry+=(y-ry)*.16;r.style.transform='translate('+rx+'px,'+ry+'px)'})})();"""
CURSOR_CSS = """.cur-d,.cur-r{position:fixed;left:0;top:0;pointer-events:none;z-index:1000;border-radius:50%;display:none}.cc .cur-d,.cc .cur-r{display:block}
.cur-d{width:8px;height:8px;margin:-4px;background:var(--a1)}.cur-r{width:38px;height:38px;margin:-19px;border:2px solid var(--a1);transition:width .25s,height .25s,margin .25s,background .25s}
.cur-r.big{width:70px;height:70px;margin:-35px;background:color-mix(in srgb,var(--a1) 18%,transparent)}"""
THEME_JS = """(function(){var b=$('.tgl'),h=D.documentElement,k='cv4t'+h.dataset.n;if(!b)return;try{if(localStorage.getItem(k)==='1'&&!THUMB)h.classList.add('alt')}catch(e){}
b.onclick=function(){h.classList.toggle('alt');try{localStorage.setItem(k,h.classList.contains('alt')?'1':'0')}catch(e){}D.dispatchEvent(new Event('theme'))}})();"""
THEME_CSS = """.tgl{position:fixed;right:18px;bottom:18px;z-index:130;width:50px;height:50px;border-radius:50%;border:2px solid var(--ln);background:var(--sf);color:var(--ink);cursor:pointer;font-size:1.3rem;display:grid;place-items:center;box-shadow:0 10px 24px -10px #0008;transition:rotate .5s}
.tgl:hover{rotate:180deg}html{transition:background .4s}"""
LOADER_CSS = """.ldr{position:fixed;inset:0;z-index:1500;background:var(--a1);color:var(--on);display:grid;place-items:center;animation:ldr .8s 1.5s cubic-bezier(.7,0,.2,1) forwards;pointer-events:none}
.ldr b{font:800 calc(clamp(4rem,16vw,12rem)*var(--sc))/1 var(--hd);animation:ldb 1.5s both}.ldr span{position:absolute;bottom:30px;right:36px;font:700 1.4rem var(--mono)}
@keyframes ldr{to{transform:translateY(-100%)}}@keyframes ldb{from{opacity:0;letter-spacing:.5em}}"""
LOADER_JS = """(function(){var s=$('.ldr span');if(!s||CALM)return;var i=0,iv=setInterval(function(){i=Math.min(100,i+Math.ceil(Math.random()*9));s.textContent=i+'%';if(i>=100)clearInterval(iv)},55)})();"""
KBAR_CSS = """.kbtn{position:fixed;left:18px;bottom:18px;z-index:130;padding:9px 14px;border-radius:10px;border:1px solid var(--ln);background:var(--sf);color:var(--mu);font:600 .8rem var(--mono);cursor:pointer}
.kbar{position:fixed;inset:0;z-index:1200;background:#0008;backdrop-filter:blur(4px);display:none;align-items:flex-start;justify-content:center;padding-top:16vh}.kbar.open{display:flex}
.kbar .box{width:min(560px,92vw);border-radius:16px;background:var(--sf);border:1px solid var(--ln);box-shadow:0 30px 80px -20px #000c;overflow:hidden;animation:tin .2s both}
.kbar input{width:100%;padding:18px 20px;border:0;border-bottom:1px solid var(--ln);background:transparent;color:var(--ink);font:600 1.05rem var(--bd);outline:none}
.kbar ul{list-style:none;margin:0;padding:8px;max-height:50vh;overflow:auto}.kbar li{display:flex;gap:12px;align-items:center;padding:11px 14px;border-radius:10px;cursor:pointer}
.kbar li.on{background:var(--a1);color:var(--on)}.kbar li small{margin-left:auto;opacity:.6;font-family:var(--mono)}"""
KBAR_JS = """(function(){var k=$('.kbar');if(!k)return;var inp=$('input',k),ul=$('ul',k),items=JSON.parse(k.dataset.items),sel=0,vis=[];
function draw(){var q=inp.value.toLowerCase();vis=items.filter(function(i){return i[0].toLowerCase().indexOf(q)>-1});sel=Math.min(sel,Math.max(0,vis.length-1));
ul.innerHTML=vis.map(function(i,j){return '<li class="'+(j==sel?'on':'')+'" data-j="'+j+'">'+i[0]+'<small>'+i[1]+'</small></li>'}).join('')}
function run(i){close();var a=i[2];if(a[0]=='#')D.querySelector(a).scrollIntoView({behavior:'smooth'});else if(a=='copy')copy(i[3]);else if(a=='theme'){var t=$('.tgl');t&&t.click()}else if(a=='print')print();else location.href=a}
function open(){k.classList.add('open');inp.value='';sel=0;draw();inp.focus()}function close(){k.classList.remove('open')}
addEventListener('keydown',function(ev){if((ev.metaKey||ev.ctrlKey)&&ev.key.toLowerCase()=='k'){ev.preventDefault();k.classList.contains('open')?close():open()}else if(k.classList.contains('open')){
if(ev.key=='Escape')close();else if(ev.key=='ArrowDown'){sel=Math.min(vis.length-1,sel+1);draw()}else if(ev.key=='ArrowUp'){sel=Math.max(0,sel-1);draw()}else if(ev.key=='Enter'&&vis[sel])run(vis[sel])}});
inp.addEventListener('input',function(){sel=0;draw()});ul.addEventListener('click',function(ev){var l=ev.target.closest('li');l&&run(vis[+l.dataset.j])});k.addEventListener('click',function(ev){if(ev.target===k)close()});
var b=$('.kbtn');b&&(b.onclick=open)})();"""
GBOT_CSS = """.gbot{position:fixed;left:16px;bottom:16px;z-index:130;display:flex;align-items:flex-end;gap:8px;cursor:pointer}.gbot .bot{width:62px;height:68px;animation:cb 3s ease-in-out infinite}@keyframes cb{50%{transform:translateY(-6px)}}
.gbot p{margin:0 0 40px;max-width:230px;padding:10px 14px;border-radius:14px 14px 14px 4px;background:var(--ink);color:var(--bg);font-size:.85rem;line-height:1.4;transition:opacity .3s,transform .3s;transform-origin:bottom left}
.gbot p.hide{opacity:0;transform:scale(.6)}@media(max-width:600px){.gbot p{max-width:170px}}"""
GUIDE_JS = """(function(){var M=JSON.parse(D.body.dataset.msg),g=$('.gbot p'),c=$('.comp p'),bar=$('.comp .bar'),tm;
D.addEventListener('sec',function(ev){var m=M[ev.detail.id]||'';if(g){g.textContent=m;g.classList.remove('hide');clearTimeout(tm);tm=setTimeout(function(){g.classList.add('hide')},5000)}
if(c){c.textContent='';if(CALM)c.textContent=m;else typeText(c,m,14)}if(bar)bar.style.setProperty('--p',(ev.detail.n/(SECS.length-1)).toFixed(3))});
var gb=$('.gbot');gb&&gb.addEventListener('click',function(){g.classList.toggle('hide')})})();"""
SPLIT_JS = """(function(){var b=$('.splt .big'),n=$('.splt .no');if(!b)return;D.addEventListener('sec',function(ev){b.classList.add('sw');setTimeout(function(){b.textContent=ev.detail.t;n.textContent=String(ev.detail.n).padStart(2,'0')+' / '+String(SECS.length-1).padStart(2,'0');b.classList.remove('sw')},CALM?0:250)})})();"""
MENU_JS = """(function(){var b=$('.mbtn');if(!b)return;b.onclick=function(){D.body.classList.toggle('mo')};$$('.nv a').forEach(function(a){a.addEventListener('click',function(){D.body.classList.remove('mo')})})})();"""
SLIDE_JS = """(function(){var s=$('.slno');if(!s)return;D.addEventListener('sec',function(ev){s.textContent=String(ev.detail.n+1).padStart(2,'0')+' / '+String(SECS.length).padStart(2,'0')})})();"""


# =========================================================================== page assembly
def sec_kicker(p, k):
    return {"profile": f"{years(p)}+ years · {p['location']}", "experience": f"{len(p['experience'])} roles · {p['experience'][0][2]}",
            "skills": f"{len(p['skills'])} core skills", "education": f"{len(p['education'])} degrees · {len(p['certs'])} certifications",
            "extras": "projects · languages · interests", "contact": "I reply within 24 hours"}[k]


def guide_msgs(p):
    f = p["name"].split()[0]
    j = p["experience"][0]
    top = max(p["skills"], key=lambda s: s[1])[0]
    return {"top": f"Hi! I'm {f}'s guide bot. Scroll and I'll explain each part.",
            "profile": f"{f} has {years(p)}+ years of experience and works from {p['location']}.",
            "experience": f"{len(p['experience'])} roles so far. Right now: {j[0]} at {j[1]}.",
            "skills": f"Strongest skill: {top}. Try interacting with the chart!",
            "education": f"{p['education'][0][0]} from {p['education'][0][1]}, plus {len(p['certs'])} certifications.",
            "extras": f"Side projects like {p['projects'][0][0]}. Also into {p['interests'][0].lower()}.",
            "contact": f"Like what you see? Email {p['email']} — click any link to copy it."}


def plan(i):
    """Deterministic mix of building blocks for template i (coprime strides keep neighbours different)."""
    pl = dict(
        layout=i % 10,
        hero=(i * 7 + i // 15) % 15,
        bg=(i * 5 + i // 16 + 3) % 16,
        exp=(i * 3 + i // 20) % 20,
        skills=(i * 7 + 5 + i // 20) % 20,
        profile=(i * 3 + i // 10 + 1) % 10,
        edu=(i * 5 + i // 8 + 2) % 8,
        extra=(i * 5 + i // 6) % 6,
        contact=(i * 4 + i // 15 + 2) % 15,
        head=(i * 3 + i // 8) % 8,
        reveal=(i * 5 + i // 6 + 1) % 6,
        titles=(i * 2 + i // 5) % 5,
        order=(i + i // 4) % 4,
    )
    if pl["hero"] == 1 and pl["profile"] in (0, 5):
        pl["profile"] = 9
    if pl["hero"] == 14 and pl["contact"] == 14:
        pl["contact"] = 5
    if pl["hero"] in (4, 5) and pl["profile"] == 6:
        pl["profile"] = 3
    if pl["layout"] == 5 and pl["head"] == 5:
        pl["head"] = 7
    if pl["hero"] == 7 and pl["layout"] == 3:
        pl["hero"] = 12
    # optional extras
    pl["cursor"] = i % 3 == 0
    pl["kbar"] = i % 4 == 1
    pl["theme"] = i % 2 == 0
    pl["gbot"] = i % 5 in (1, 3) and pl["layout"] != 2
    pl["prog"] = i % 3 != 2
    pl["mag"] = i % 2 == 1 or pl["cursor"]
    pl["scramble"] = i % 3 == 2
    pl["loader"] = i % 4 == 0
    return pl


def build(i):
    n = i + 1
    p, pi = PERSONAS[i % 4], i % 4
    pal = palette(i)
    disp, body, furl, sc = fonts(i)
    surf = surface_for(i, pal)
    pl = plan(i)
    c = dict(pi=pi, i=i, pal=pal)
    T = TITLES[pl["titles"]]
    order = ORDERS[pl["order"]] + ["contact"]

    css, js = [], []
    # hero + background
    hh, hc, hj = HEROES[pl["hero"]](p, c)
    bh, bc, bj = BGS[pl["bg"]](c)
    css += [bc, hc]
    js += [bj, hj]
    renders = {"profile": PROFILE[pl["profile"]], "experience": EXP[pl["exp"]], "skills": SKILLS[pl["skills"]],
               "education": EDU[pl["edu"]], "extras": EXTRA[pl["extra"]], "contact": CONTACT[pl["contact"]]}
    secs = []
    for k, sid in enumerate(order):
        sh, sc_, sj = renders[sid](p, c)
        css.append(sc_)
        js.append(sj)
        secs.append(f'<section class="sec" id="{sid}" data-t="{e(T[sid])}"><header class="sh"><span class="sh-n">{k + 1:02d}</span>'
                    f'<h2 class="sh-t">{e(T[sid])}</h2><span class="sh-k">{e(sec_kicker(p, sid))}</span></header><div class="sb">{sh}</div></section>')
    scroll_hint = '' if pl["hero"] in (7, 10) else '<a class="scr" href="#profile" aria-label="Scroll down"></a>'
    hero = f'<section class="hero" id="top" data-t="Intro">{hh}{scroll_hint}</section>'
    foot = f'<footer class="foot">© 2026 {e(p["name"])} · Built by hand in HTML, CSS &amp; JS · <a href="#top">Back to top ↑</a></footer>'
    body_secs = "".join(secs)

    navitems = [("top", "Intro")] + [(s, T[s]) for s in order]
    L = pl["layout"]
    pre, post = "", ""
    if L == 0:
        pre = '<nav class="nv">' + "".join(f'<a href="#{s}" data-nav="{s}">{e(t)}</a>' for s, t in navitems) + '</nav>'
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'
    elif L == 1:
        soc = "".join(f'<a href="{h}" aria-label="{a}" target="_blank" rel="noopener">{ic(icn)}</a>' for icn, a, h in
                      [("mail", "Email", "mailto:" + p["email"]), ("in", "LinkedIn", "https://" + p["linkedin"]), ("web", "Website", "https://" + p["web"])])
        pre = (f'<aside class="side"><div class="mono">{initials(p["name"])}</div><div><b>{e(p["name"])}</b><small>{e(p["title"])}</small></div>'
               '<nav>' + "".join(f'<a href="#{s}" data-nav="{s}">{ic(ICONS[s])}{e(t)}</a>' for s, t in navitems) + f'</nav><div class="soc">{soc}</div></aside>')
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'
    elif L == 2:
        pre = (f'<nav class="nv"><span class="brand">{e(p["name"])}</span>' + "".join(f'<a href="#{s}" data-nav="{s}">{e(t)}</a>' for s, t in navitems[1:]) + '</nav>')
        main = (f'<div class="shell"><main class="main">{hero}{body_secs}{foot}</main><aside class="comp cd">{robot_svg()}<small>YOUR TOUR GUIDE</small>'
                f'<p>{e(guide_msgs(p)["top"])}</p><div class="bar"><i></i></div></aside></div>')
    elif L == 3:
        pre = '<nav class="nv">' + "".join(f'<a href="#{s}" data-nav="{s}" aria-label="{e(t)}"><span>{e(t)}</span></a>' for s, t in navitems) + '</nav><div class="slno">01 / 07</div>'
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'
    elif L == 4:
        pre = '<nav class="nv">' + "".join(f'<a href="#{s}" data-nav="{s}" title="{e(t)}" aria-label="{e(t)}">{ic(ICONS[s])}</a>' for s, t in navitems) + '</nav>'
        main = f'<main class="main">{hero}<div class="grid">{body_secs}</div>{foot}</main>'
    elif L == 5:
        pre = (f'<aside class="splt"><div class="who"><b>{e(p["name"])}</b><small>{e(p["title"])}</small></div><div><div class="no">00 / 06</div><div class="big">Intro</div></div>'
               '<nav>' + "".join(f'<a href="#{s}" data-nav="{s}">{e(t)}</a>' for s, t in navitems) + '</nav></aside>')
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'
    elif L == 6:
        tabs = "".join(f'<a href="#{s}" data-nav="{s}">{ic(ICONS[s])}{e(t)}</a>' for s, t in navitems)
        main = (f'<div class="win"><div class="wbar"><div class="dots"><i></i><i></i><i></i></div><div class="tabs">{tabs}</div>'
                f'<span class="url">~/cv/{e(p["name"].lower().replace(" ", "-"))}</span></div><main class="main">{hero}{body_secs}{foot}</main></div>')
    elif L == 7:
        pre = ('<button class="mbtn" aria-label="Menu"><i></i></button><nav class="nv">' +
               "".join(f'<a href="#{s}" data-nav="{s}"><small>{k:02d}</small>{e(t)}</a>' for k, (s, t) in enumerate(navitems)) + '</nav>')
        main = f'<main>{hero}{body_secs}<div style="background:var(--bg);position:relative">{foot}</div></main>'
    elif L == 8:
        pre = (f'<header class="mast"><div><b>{e(p["name"])}</b><br><small>THE CV · VOL. {n:03d} · DECEMBER 2026</small></div><nav>' +
               "".join(f'<a href="#{s}" data-nav="{s}">{e(t)}</a>' for s, t in navitems[1:]) + '</nav></header>')
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'
    else:
        post = '<nav class="dock">' + "".join(f'<a href="#{s}" data-nav="{s}" aria-label="{e(t)}">{ic(ICONS[s])}<span>{e(t)}</span></a>' for s, t in navitems) + '</nav>'
        main = f'<main class="main">{hero}{body_secs}{foot}</main>'

    # extras
    ext_html, ext_css, ext_js = [], [], []
    if pl["prog"]:
        ext_html.append('<div class="prog"></div>')
        ext_js.append(PROG_JS)
    if pl["cursor"]:
        ext_html.append('<div class="cur-d"></div><div class="cur-r"></div>')
        ext_css.append(CURSOR_CSS)
        ext_js.append(CURSOR_JS)
    if pl["theme"]:
        ext_html.append(f'<button class="tgl" aria-label="Switch colour theme">{"☀" if pal["dark"] else "☾"}</button>')
        ext_css.append(THEME_CSS)
        ext_js.append(THEME_JS)
    if pl["loader"]:
        ext_html.append(f'<div class="ldr" aria-hidden="true"><b>{initials(p["name"])}</b><span>0%</span></div>')
        ext_css.append(LOADER_CSS)
        ext_js.append(LOADER_JS)
    if pl["kbar"]:
        import json
        items = [[T[s] if s != "top" else "Intro", "jump", "#" + s] for s in ["top"] + order]
        items += [["Copy email address", "copy", "copy", p["email"]], ["Email " + p["name"].split()[0], "mail", "mailto:" + p["email"]], ["Save as PDF", "print", "print"]]
        if pl["theme"]:
            items.append(["Toggle colour theme", "theme", "theme"])
        ext_html.append(f'<button class="kbtn">⌘K / Ctrl K</button><div class="kbar" data-items="{e(json.dumps(items))}"><div class="box"><input placeholder="Type a command or section…" aria-label="Command"><ul></ul></div></div>')
        ext_css.append(KBAR_CSS)
        ext_js.append(KBAR_JS)
        if pl["theme"]:
            ext_css.append(".kbtn{left:auto;right:80px}")
    if pl["gbot"]:
        ext_html.append(f'<div class="gbot" title="Guide bot">{robot_svg()}<p>{e(guide_msgs(p)["top"])}</p></div>')
        ext_css.append(GBOT_CSS)
        if pl["kbar"]:
            ext_css.append(".kbtn{bottom:96px}")
    if pl["gbot"] or L == 2:
        ext_js.append(GUIDE_JS)
    if pl["mag"]:
        ext_js.append(MAG_JS)
    if pl["scramble"]:
        ext_js.append(SCRAMBLE_JS)
    if L == 5:
        ext_js.append(SPLIT_JS)
    if L == 7:
        ext_js.append(MENU_JS)
    if L == 3:
        ext_js.append(SLIDE_JS)
    if L in (4, 9) and pl["theme"]:
        ext_css.append(".tgl{bottom:90px}")
    if L in (4, 9) and pl["kbar"]:
        ext_css.append(".kbtn{bottom:90px}")
    if L in (4, 9) and pl["gbot"]:
        ext_css.append(".gbot{bottom:84px}")

    import json
    ap = alt(pal)
    root = f":root{{{varblock(pal)};--hd:'{disp}',system-ui,sans-serif;--bd:'{body}',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;--sc:{sc}}}"
    alt_css = f"html.alt{{{varblock(ap)}}}"
    all_css = "\n".join([root, alt_css, BASE, SURFACES[surf], REVEAL_T, REVEALS[pl["reveal"]], HEADS[pl["head"]], LAYOUT_CSS[L]] + css + ext_css)
    all_js = CORE_JS + "\n".join("try{" + j + "}catch(err){console.error(err)}" for j in js + ext_js if j)
    label = f"{disp} · {pal['mode']} palette"
    detail = f"{LAYOUT_NAMES[L]} · {HERO_NAMES[pl['hero']]} hero · {EXP_NAMES[pl['exp']]} · {SKILL_NAMES[pl['skills']]}"
    doc = f"""<!DOCTYPE html>
<html lang="en" data-n="{n}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["name"])} — {e(p["title"])} | CV template {n}</title>
<meta name="description" content="{e(p["summary"])}">
<meta name="theme-color" content="{pal['bg']}">
<script>document.documentElement.classList.add('js');if(/thumb/.test(location.search))document.documentElement.classList.add('thumb')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{furl}" rel="stylesheet">
<!-- Template {n}: {e(label)} | {e(detail)} | surface: {surf} | background: {BG_NAMES[pl['bg']]} | profile: {PROFILE_NAMES[pl['profile']]} | education: {EDU_NAMES[pl['edu']]} | contact: {CONTACT_NAMES[pl['contact']]} -->
<style>
{all_css}
</style></head>
<body class="L{L}" data-msg="{e(json.dumps(guide_msgs(p)))}">
{bh}{pre}{main}{post}{"".join(ext_html)}
<script>
{all_js}
</script>
</body></html>"""
    return doc, label, detail, pal, LAYOUT_NAMES[L]


def main():
    os.makedirs(OUT, exist_ok=True)
    cards = []
    for i in range(100):
        doc, label, detail, pal, lay = build(i)
        fn = f"template{i + 1}.html"
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(doc)
        sw = "".join(f'<i style="background:{pal[k]}"></i>' for k in ("bg", "a1", "a2", "a3", "ink"))
        cards.append(f'<a class="c" data-l="{e(lay)}" data-m="{pal["mode"]}" href="{fn}" target="_blank" style="--a:{pal["a1"]}">'
                     f'<div class="fr"><iframe src="{fn}?thumb" loading="lazy" tabindex="-1" scrolling="no"></iframe></div>'
                     f'<div class="cap"><b>Template {i + 1}</b><span>{e(label)}</span><div class="sw">{sw}</div><small>{e(detail)}</small></div></a>')
    chips = '<button class="chip on" data-f="all">All</button>' + "".join(f'<button class="chip" data-f="{e(l)}">{e(l)}</button>' for l in LAYOUT_NAMES)
    index = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>100 Living CV Templates (v4)</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{font-family:Inter,system-ui,sans-serif;background:#07080d;color:#e6e8f5;margin:0;padding:34px;min-height:100vh}}
body::before{{content:"";position:fixed;inset:0;z-index:-1;background:conic-gradient(from 0deg at 30% 20%,#ff2a6d22,#00e5ff22,#ffb00022,#7c4dff22,#ff2a6d22);filter:blur(80px)}}
h1{{font:800 40px Syne,sans-serif;margin:0 0 6px}}p.sub{{margin:0 0 20px;color:#8f94b8;max-width:820px;line-height:1.6}}a.back{{color:#8f94b8}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}}
.chip{{font:600 12px Inter,sans-serif;padding:8px 14px;border-radius:999px;border:1px solid #333a5c;background:#0f1225;color:#cfd3ee;cursor:pointer;transition:.2s}}
.chip:hover,.chip.on{{border-color:#fff;color:#fff;background:#1c2142}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:24px}}
.c{{background:#0d1022;border:1px solid #23284a;border-radius:14px;overflow:hidden;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s,border-color .2s}}
.c:hover{{transform:translateY(-6px);border-color:var(--a);box-shadow:0 12px 34px -8px var(--a)}}.c.hide{{display:none}}
.fr{{height:320px;overflow:hidden;position:relative;background:#000}}
.fr iframe{{width:1280px;height:1700px;border:0;transform:scale(.1875);transform-origin:0 0;pointer-events:none;position:absolute;left:0;top:0}}
.cap{{padding:12px 14px;display:flex;flex-direction:column;gap:4px;border-top:3px solid var(--a)}}
.cap span{{font-size:12.5px;color:#fff;font-weight:600}}.cap small{{font-size:11px;color:#7d83a8;line-height:1.4}}
.sw{{display:flex;gap:4px}}.sw i{{width:18px;height:18px;border-radius:5px;border:1px solid #fff2}}
</style></head>
<body><p class="sub"><a class="back" href="../index.html">← All levels</a></p><h1>100 Living CV Templates · v4</h1>
<p class="sub">Every template is the CV itself. Each one has its own colour palette, display font, layout, hero intro, animated background and a different way of showing the profile, experience, skills, education, projects and contact. Click any card to open it live.</p>
<div class="chips">{chips}</div>
<div class="g">{''.join(cards)}</div>
<script>document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===b));
document.querySelectorAll('.c').forEach(c=>c.classList.toggle('hide',b.dataset.f!=='all'&&c.dataset.l!==b.dataset.f))}})</script>
</body></html>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index)
    print("Generated 100 templates + index.html in", OUT)


if __name__ == "__main__":
    main()
