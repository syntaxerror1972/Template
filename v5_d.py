"""v5 batch D (31-40): everyday interfaces."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 31 ─────────────────────────────────────────── Split-flap departures board
def c31(p):
    X = ex(p)
    def flap(t, n):
        t = (t.upper() + " " * n)[:n]
        return "".join(f'<span class="fl" data-c="{e(c)}"><i>{e(c) if c != " " else "&nbsp;"}</i></span>' for c in t)
    rows = "".join(f'<div class="rw"><div class="c tm">{flap(str(x["y0"]), 4)}</div><div class="c ds">{flap(x["co"], 20)}</div><div class="c fl2">{flap(x["role"][:18], 18)}</div><div class="c gt">{flap(f"G{k+1}", 3)}</div><div class="st {"on" if k==0 else ""}">{"BOARDING" if k==0 else "DEPARTED"}</div></div>' for k, x in enumerate(X))
    srows = "".join(f'<div class="rw sk"><div class="c ds">{flap(n, 20)}</div><div class="c gt">{flap(str(v), 3)}</div><div class="bar"><i style="--v:{v}%"></i></div></div>' for n, v in p["skills"])
    body = f"""<div class="hall"><header class="top"><div class="lg">✈</div><div><h1>{flap(p['name'], len(p['name']))}</h1><p class="sub">{e(p['title'])} · Terminal {e(p['location'])}</p></div><div class="clk" id="clk">00:00</div></header>
<section class="board"><div class="hd"><span>TIME</span><span>DESTINATION</span><span>FLIGHT</span><span>GATE</span><span>STATUS</span></div>{rows}</section>
<div class="info" data-r><b>ANNOUNCEMENT</b><p id="ann"></p></div>
<section class="board"><div class="hd hs"><span>ARRIVALS · SKILLS</span><span>LEVEL</span></div>{srows}</section>
<section class="grid2"><div class="tix" data-r><h2>Transit lounge</h2>{''.join(f'<div class="tk"><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])}</span></div>' for x in ed(p))}{''.join(f'<div class="tk"><b>✓ {e(a)}</b><span>{b}</span></div>' for a,b in p['certs'])}</div>
<div class="tix" data-r><h2>Information desk</h2>{''.join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}<p class="lng">Languages spoken: {', '.join(e(n) for n,_ in p['languages'])}</p></div></section></div>"""
    ann = [p["summary"], f"Now boarding: {p['name']} for your next big project. Please proceed to {p['email']}.", "Hobbies on board: " + ", ".join(p["interests"])]
    css = r"""
body{background:#101214;color:#f5c400;font:15px/1.5 'Martian Mono',monospace;overflow-x:clip}
.hall{max-width:1200px;margin:auto;padding:40px 20px 80px}
.top{display:grid;grid-template-columns:80px 1fr auto;gap:20px;align-items:center;margin-bottom:30px}
.lg{width:80px;height:80px;background:#f5c400;color:#101214;display:grid;place-items:center;font-size:2.6rem;border-radius:8px}
h1{margin:0;display:flex;flex-wrap:wrap;gap:3px}h1 .fl{width:clamp(22px,3.6vw,46px);height:clamp(34px,5.4vw,66px);font-size:clamp(1rem,3.2vw,2.4rem)}
.sub{color:#ddd;margin:8px 0 0}.clk{font:700 2.6rem 'Martian Mono';color:#fff;background:#000;padding:6px 16px;border-radius:8px;letter-spacing:.1em}
.board{background:#000;border-radius:10px;padding:16px;box-shadow:inset 0 0 0 3px #222;overflow-x:auto;margin-bottom:24px}
.hd{display:grid;grid-template-columns:110px 1fr 1fr 90px 140px;gap:16px;padding:0 6px 10px;color:#fff;font-size:12px;letter-spacing:.2em;border-bottom:1px solid #333;min-width:1100px}.hd.hs{grid-template-columns:1fr 100px;min-width:0}
.rw{display:grid;grid-template-columns:110px 1fr 1fr 90px 140px;gap:16px;padding:10px 6px;border-bottom:1px solid #1a1a1a;align-items:center;min-width:1100px}
.rw.sk{grid-template-columns:auto 90px 1fr;min-width:0}
.c{display:flex;gap:2px}
.fl{position:relative;width:24px;height:36px;background:#1c1c1c;border-radius:3px;display:grid;place-items:center;font:700 1.1rem 'Martian Mono';color:#f5f5f5;overflow:hidden;perspective:200px;box-shadow:inset 0 -1px 0 #000}
.fl::after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:#000}
.fl i{font-style:normal;display:block}.fl.go i{animation:fp .08s linear infinite}@keyframes fp{50%{transform:rotateX(90deg)}}
.st{font-weight:700;color:#8aff8a;font-size:13px}.st.on{color:#101214;background:#f5c400;padding:4px 8px;animation:bk 1s steps(1) infinite;text-align:center}@keyframes bk{50%{opacity:.3}}
.bar{height:10px;background:#1c1c1c;border-radius:5px;overflow:hidden}.bar i{display:block;height:100%;width:var(--v);background:repeating-linear-gradient(90deg,#f5c400 0 10px,#d9ad00 10px 12px)}
.info{background:#f5c400;color:#101214;padding:14px 20px;border-radius:8px;margin:0 0 24px;display:flex;gap:16px;align-items:center;overflow:hidden}.info b{flex:none;background:#101214;color:#f5c400;padding:4px 10px}.info p{margin:0;white-space:nowrap;animation:mq 26s linear infinite}@keyframes mq{from{transform:translateX(60%)}to{transform:translateX(-100%)}}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:24px}.tix{background:#1a1c1f;border-radius:10px;padding:22px;color:#eee}.tix h2{color:#f5c400;margin:0 0 12px;font-size:1.1rem;letter-spacing:.15em;text-transform:uppercase}
.tk{display:flex;flex-direction:column;padding:10px 0;border-bottom:1px dashed #333}.tk span{color:#999;font-size:13px}
.tix a{display:flex;gap:12px;align-items:center;padding:10px 0;border-bottom:1px dashed #333;text-decoration:none;overflow-wrap:anywhere}.tix a:hover{color:#f5c400}.lng{color:#999;font-size:13px}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:760px){.top{grid-template-columns:1fr}.lg,.clk{display:none}.grid2{grid-template-columns:1fr}.fl{width:16px;height:26px;font-size:.75rem}.rw.sk .fl{width:12px}.rw.sk{grid-template-columns:1fr 50px}.rw.sk .bar{grid-column:1/-1}}
"""
    js = r"""
var CH='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ';
function flipAll(root){$$('.fl',root).forEach(function(f,i){var t=f.dataset.c,el=f.querySelector('i');if(CALM){el.textContent=t===' '?' ':t;return}f.classList.add('go');var n=0,max=6+Math.floor(Math.random()*14)+(i%20);
var iv=setInterval(function(){el.textContent=CH[Math.floor(Math.random()*CH.length)];if(++n>max){clearInterval(iv);el.textContent=t===' '?' ':t;f.classList.remove('go')}},55)})}
flipAll($('h1'));$$('.board').forEach(function(b){onView(b,flipAll,.1)});
function ck(){var d=new Date();$('#clk').textContent=String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')}ck();setInterval(ck,10000);
var A=ANN,ai=0;function an(){$('#ann').textContent=A[ai++%A.length]}an();setInterval(an,26000);
""".replace("ANN", json.dumps(ann))
    return dict(title="Departures Board", fonts=["Martian Mono:wght@400;700"], vars={}, css=css, body=body, js=js)


# 32 ─────────────────────────────────────────── Metro map
def c32(p):
    X = ex(p)[::-1]
    lines = [("#e4002b", "Career Line", [(x["co"], x["role"] + " · " + x["dates"], x["pts"]) for x in X]),
             ("#0072ce", "Learning Line", [(x["sch"], x["deg"] + " · " + x["dates"], [x["note"]]) for x in ed(p)] + [(a, "Certified " + b, []) for a, b in p["certs"]]),
             ("#00a651", "Skills Loop", [(n, f"Proficiency {v}%", []) for n, v in p["skills"]]),
             ("#f7a800", "Contact Express", [(l, ["Email", "Phone", "Location", "Website", "LinkedIn"][k], []) for k, (i, l, h) in enumerate(contacts(p))])]
    sts = ""
    for li, (col, nm, stops) in enumerate(lines):
        sts += f'<section class="ln" style="--c:{col}" data-r><div class="lh"><span class="bul">{li+1}</span><h2>{nm}</h2><em>{len(stops)} stops</em></div><ol>'
        for k, (a, b, pts) in enumerate(stops):
            ich = '<span class="xc"></span>' if (li == 0 and k == len(stops) - 1) or (li == 1 and k == 0) else ""
            sts += f'<li class="stp"><span class="dot">{ich}</span><div><b>{e(a)}</b><small>{e(b)}</small>{"<ul>" + "".join(f"<li>{e(q)}</li>" for q in pts) + "</ul>" if pts else ""}</div></li>'
        sts += "</ol></section>"
    body = f"""<header class="hd"><div class="rd">◉</div><div><h1>{e(p['name'])}</h1><p>{e(p['title'])} · Network map of {e(p['location'])} · {yrs(p)} years in service</p></div></header>
<div class="mapw"><svg class="map" viewBox="0 0 1000 420" id="map"><g fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round">
<path id="L1" d="M60 340 H300 L380 260 H620 L700 180 H940" stroke="#e4002b"/><path d="M200 60 V180 L280 260 H380" stroke="#0072ce"/><path d="M500 60 C 700 60, 760 140, 700 180 C 640 220, 520 200, 520 140 C 520 90, 560 60, 620 60" stroke="#00a651"/><path d="M620 260 L700 340 H940" stroke="#f7a800"/></g>
<g class="sts">{''.join(f'<circle cx="{x}" cy="{y}" r="11"/>' for x,y in [(60,340),(300,340),(380,260),(620,260),(700,180),(940,180),(200,60),(200,180),(500,60),(700,340),(940,340)])}</g>
<g class="lbl">{''.join(f'<text x="{x}" y="{y}">{e(t)}</text>' for x,y,t in [(40,375,X[0]['co'] if X else ''),(560,240,'Interchange'),(900,160,'Now'),(160,45,'Campus'),(460,45,'Skills Loop'),(880,375,'Contact')])}</g>
<circle r="16" class="train" id="train"/></svg><div class="leg">{''.join(f'<span style="--c:{c}">{n}</span>' for c,n,_ in lines)}</div></div>
<p class="intro" data-r>{e(p['summary'])}</p><main class="lines">{sts}</main>
<footer class="ft">Mind the gap · {' · '.join(e(n) for n,_ in p['languages'])} spoken on all services · {' · '.join(e(x) for x in p['interests'])}</footer>"""
    css = r"""
body{background:#fafaf7;color:#1c1c1c;font:16px/1.5 'Red Hat Display',sans-serif;overflow-x:clip}
.hd{display:flex;gap:20px;align-items:center;padding:40px 5vw 10px}.rd{width:76px;height:76px;border-radius:50%;border:12px solid #e4002b;display:grid;place-items:center;font-size:0;position:relative;flex:none}
.rd::after{content:"";position:absolute;left:-22px;right:-22px;height:16px;background:#0072ce}
h1{font:900 clamp(2.2rem,6vw,4.6rem)/1 'Red Hat Display';margin:0;letter-spacing:-.02em}.hd p{margin:4px 0 0;color:#555}
.mapw{padding:10px 5vw}.map{width:100%;max-height:60vh;background:#fff;border-radius:20px;box-shadow:0 20px 40px -20px #0003}
.map path{stroke-dasharray:2000;stroke-dashoffset:2000}.js .map.on path{animation:dr 2.6s ease forwards}.map.on path:nth-child(2){animation-delay:.4s}.map.on path:nth-child(3){animation-delay:.8s}.map.on path:nth-child(4){animation-delay:1.2s}@keyframes dr{to{stroke-dashoffset:0}}
html:not(.js) .map path,html.thumb .map path{stroke-dashoffset:0}
.sts circle{fill:#fff;stroke:#1c1c1c;stroke-width:5}.lbl text{font:700 15px 'Red Hat Display';fill:#1c1c1c}
.train{fill:#1c1c1c;stroke:#fff;stroke-width:4}
.leg{display:flex;gap:18px;flex-wrap:wrap;margin-top:12px}.leg span{display:flex;align-items:center;gap:8px;font-weight:700}.leg span::before{content:"";width:30px;height:8px;border-radius:4px;background:var(--c)}
.intro{max-width:800px;margin:40px auto;padding:0 24px;font-size:1.3rem;font-weight:500;text-align:center}
.lines{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:30px;padding:0 5vw 60px}
.ln{background:#fff;border-radius:18px;padding:24px;box-shadow:0 10px 30px -15px #0003;border-top:10px solid var(--c)}
.lh{display:flex;align-items:center;gap:12px;margin-bottom:12px}.bul{width:40px;height:40px;border-radius:50%;background:var(--c);color:#fff;display:grid;place-items:center;font:900 1.2rem 'Red Hat Display'}.lh h2{margin:0;font:900 1.4rem 'Red Hat Display';flex:1}.lh em{color:#888;font-style:normal;font-size:13px}
ol{list-style:none;margin:0;padding:0 0 0 18px;position:relative}ol::before{content:"";position:absolute;left:18px;top:10px;bottom:10px;width:10px;margin-left:-5px;background:var(--c);border-radius:5px;transform-origin:top;transition:transform 1.4s}
.js .ln:not(.in) ol::before{transform:scaleY(0)}
.stp{position:relative;padding:8px 0 8px 32px}.dot{position:absolute;left:-11px;top:10px;width:22px;height:22px;border-radius:50%;background:#fff;border:5px solid #1c1c1c;z-index:1;transition:transform .3s}
.stp:hover .dot{transform:scale(1.3);background:var(--c)}.xc{position:absolute;inset:-12px;border-radius:50%;border:4px solid #1c1c1c;background:#fff;z-index:-1}
.stp b{display:block;font-weight:900}.stp small{color:#666}.stp ul{margin:6px 0 0;padding-left:16px;font-size:14px;color:#444}
.ft{text-align:center;padding:30px;background:#1c1c1c;color:#fff;font-weight:500}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
"""
    js = r"""
var m=$('#map');onView(m,function(){m.classList.add('on')},.3);
var path=$('#L1'),L=path.getTotalLength(),tr=$('#train');
function up(){var k=CALM?1:(scrollY/(document.documentElement.scrollHeight-innerHeight)||0);if(!CALM)k=(Math.sin(performance.now()/2000)*.5+.5)*.3+k*.7;var pt=path.getPointAtLength(L*clamp(k,0,1));tr.setAttribute('cx',pt.x);tr.setAttribute('cy',pt.y)}
loop(up);
"""
    return dict(title="Metro Map", fonts=["Red Hat Display:wght@400;500;700;900"], vars={}, css=css, body=body, js=js)


# 33 ─────────────────────────────────────────── Weather app forecast
def c33(p):
    X = ex(p)
    icons = ["☀️", "⛅", "🌤️", "🌈", "⚡", "🌙", "❄️", "🌦️"]
    hourly = "".join(f'<div class="hr"><span>{e(n.split()[0][:9])}</span><b>{icons[k%8]}</b><em>{v}°</em><i style="--v:{v}"></i></div>' for k, (n, v) in enumerate(p["skills"]))
    days = "".join(f"""<details class="dy" {"open" if k==0 else ""} data-r><summary><span class="d">{x["y0"]}–{str(x["y1"])[2:] if x["y1"]<2026 else "now"}</span><b>{icons[(k*3)%8]}</b><span class="nm">{e(x["co"])}</span><span class="rg"><i style="--a:{20+k*10}%;--b:{90-k*8}%"></i></span></summary>
<div class="dd"><p class="rl">{e(x['role'])} · {e(x['loc'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div></details>""" for k, x in enumerate(X))
    body = f"""<div class="sky" id="sky"><div class="sun"></div><div class="cl c1"></div><div class="cl c2"></div><div class="cl c3"></div></div>
<main class="app"><header class="now"><p class="loc">📍 {e(p['location'])}</p><h1>{e(p['name'])}</h1><div class="temp"><span id="tmp">0</span><sup>°</sup></div><p class="cond">{e(p['title'])} · Clear skills ahead</p><p class="hl">H: {max(v for _,v in p['skills'])}°  L: {min(v for _,v in p['skills'])}°  ·  {yrs(p)} years of sunshine</p></header>
<section class="card" data-r><h2>🕐 SKILLS FORECAST</h2><div class="hrs">{hourly}</div></section>
<section class="card" data-r><h2>📅 {len(X)}-ROLE FORECAST</h2>{days}</section>
<div class="tiles"><section class="card sm" data-r><h2>🌡 SUMMARY</h2><p>{e(p['summary'])}</p></section>
<section class="card sm" data-r><h2>🎓 UV INDEX · EDUCATION</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}</section>
<section class="card sm" data-r><h2>💨 WIND · LANGUAGES</h2><div class="cmp"><div class="ndl"></div></div>{''.join(f'<p>{e(n)} <span class="bar"><i style="width:{v*20}%"></i></span></p>' for n,v in p['languages'])}</section>
<section class="card sm" data-r><h2>🏅 ALERTS · CERTIFIED</h2>{''.join(f'<p>⚠️ {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}<p>✨ {' · '.join(e(x) for x in p['interests'])}</p></section></div>
<section class="card" data-r><h2>📡 STAY CONNECTED</h2><div class="cts">{''.join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{color:#fff;font:16px/1.5 'Manrope',sans-serif;overflow-x:clip;background:#2a6fdb}
.sky{position:fixed;inset:0;z-index:-1;background:linear-gradient(var(--a,#4a90e2),var(--b,#8ec5fc));transition:background 1s}
.sun{position:absolute;top:8%;right:12%;width:140px;height:140px;border-radius:50%;background:radial-gradient(#fff6c2,#ffd54a 60%);box-shadow:0 0 80px 20px #ffd54a88}
.sun::before{content:"";position:absolute;inset:-40px;border-radius:50%;background:repeating-conic-gradient(#ffd54a44 0 6deg,transparent 6deg 20deg);animation:sp 30s linear infinite}@keyframes sp{to{transform:rotate(1turn)}}
.cl{position:absolute;height:60px;border-radius:60px;background:#ffffffcc;filter:blur(2px);animation:dr linear infinite}.cl::before,.cl::after{content:"";position:absolute;background:inherit;border-radius:50%}
.cl::before{width:70px;height:70px;top:-34px;left:30px}.cl::after{width:50px;height:50px;top:-22px;left:90px}
.c1{width:180px;top:18%;animation-duration:60s}.c2{width:240px;top:40%;animation-duration:90s;animation-delay:-30s;opacity:.7}.c3{width:140px;top:65%;animation-duration:70s;animation-delay:-50s;opacity:.5}
@keyframes dr{from{transform:translateX(-300px)}to{transform:translateX(110vw)}}
.app{max-width:560px;margin:auto;padding:50px 16px 80px}
.now{text-align:center;padding:30px 0 40px;text-shadow:0 2px 10px #0003}.loc{margin:0;font-weight:600}h1{font:300 2rem 'Manrope';margin:0}
.temp{font:200 clamp(6rem,24vw,9rem)/1 'Manrope';margin:0}.temp sup{font-size:.4em;vertical-align:top}
.cond{font-size:1.2rem;font-weight:600;margin:0}.hl{margin:4px 0;opacity:.85}
.card{background:#ffffff22;backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);border:1px solid #ffffff33;border-radius:22px;padding:16px 18px;margin-bottom:14px}
.card h2{font:700 12px 'Manrope';letter-spacing:.1em;opacity:.75;margin:0 0 10px;border-bottom:1px solid #ffffff33;padding-bottom:8px}
.hrs{display:flex;gap:16px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
.hr{flex:none;display:flex;flex-direction:column;align-items:center;gap:6px;min-width:64px;font-size:13px}.hr b{font-size:1.6rem}.hr em{font-style:normal;font-weight:700;font-size:1.1rem}
.hr i{width:6px;height:60px;border-radius:3px;background:#ffffff33;position:relative;overflow:hidden}.hr i::after{content:"";position:absolute;left:0;right:0;bottom:0;height:calc(var(--v)*1%);background:linear-gradient(#ffd54a,#ff8a65);transition:height 1.2s}
.js .card:not(.in) .hr i::after{height:0}
.dy{border-bottom:1px solid #ffffff22}.dy summary{display:grid;grid-template-columns:70px 36px 1fr 100px;gap:10px;align-items:center;padding:12px 0;cursor:pointer;list-style:none}
.dy .d{font-weight:700;font-size:13px}.dy b{font-size:1.4rem}.nm{font-weight:600}.rg{height:6px;border-radius:3px;background:#0002;position:relative}.rg i{position:absolute;left:var(--a);right:calc(100% - var(--b));top:0;bottom:0;border-radius:3px;background:linear-gradient(90deg,#7fd3ff,#ffd54a,#ff8a65)}
.dd{padding:0 0 12px 116px;font-size:14px}.rl{margin:0;font-weight:700}.dd ul{margin:6px 0 0;padding-left:18px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:14px}.card.sm{margin:0}.card.sm p{margin:6px 0;font-size:14px}
.cmp{width:90px;height:90px;border-radius:50%;border:2px solid #fff6;margin:0 auto 8px;position:relative;background:radial-gradient(#ffffff22,transparent)}.ndl{position:absolute;left:50%;top:10px;bottom:50%;width:4px;margin-left:-2px;background:linear-gradient(#ff8a65,#fff);transform-origin:bottom;animation:wb 3s ease-in-out infinite alternate}@keyframes wb{from{transform:rotate(-40deg)}to{transform:rotate(60deg)}}
.bar{display:inline-block;width:80px;height:6px;background:#0002;border-radius:3px;vertical-align:middle;margin-left:6px}.bar i{display:block;height:100%;background:#fff;border-radius:3px}
.cts{display:grid;gap:8px}.cts a{display:flex;gap:12px;align-items:center;padding:12px;border-radius:14px;background:#ffffff1a;text-decoration:none;overflow-wrap:anywhere}.cts a:hover{background:#ffffff40}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px) scale(.97)}
@media(max-width:480px){.tiles{grid-template-columns:1fr}.dy summary{grid-template-columns:60px 30px 1fr}.rg{display:none}.dd{padding-left:0}}
"""
    js = r"""
count($('#tmp'),Math.round(CV.skills.reduce(function(a,b){return a+b[1]},0)/CV.skills.length),1800);
var S=[['#4a90e2','#8ec5fc'],['#f6a35b','#f9d29d'],['#6a4c93','#f28482'],['#1d2b53','#7e2553']];
addEventListener('scroll',function(){var k=Math.min(3,Math.floor(scrollP()*4));var s=$('#sky');s.style.setProperty('--a',S[k][0]);s.style.setProperty('--b',S[k][1])});
""".replace("YRS", str(yrs(p)))
    return dict(title="Weather Forecast", fonts=["Manrope:wght@200;300;600;700"], vars={}, css=css, body=body, js=js)


# 34 ─────────────────────────────────────────── Recruiter chat
def c34(p):
    X = ex(p)
    msgs = [("r", f"Hi {first(p)}! 👋 I came across your profile. Tell me about yourself?"),
            ("m", f"Hey! I'm {p['name']}, a {p['title']} based in {p['location']}."), ("m", p["summary"]),
            ("r", "Love that. Where are you working now?")]
    for k, x in enumerate(X):
        msgs.append(("m", f"<b>{e(x['role'])}</b> at <b>{e(x['co'])}</b> ({e(x['dates'])})<ul>" + "".join(f"<li>{e(b)}</li>" for b in x["pts"]) + "</ul>"))
        if k == 0:
            msgs.append(("r", "Impressive 🔥 and before that?"))
    msgs += [("r", "What's in your toolkit?"), ("m", "<div class='chips'>" + "".join(f"<span style='--v:{v}'>{e(n)} <i>{v}%</i></span>" for n, v in p["skills"]) + "</div>"),
             ("r", "Education?"), ("m", "".join(f"🎓 <b>{e(x['deg'])}</b> — {e(x['sch'])}, {e(x['dates'])}<br>" for x in ed(p)) + "".join(f"🏅 {e(a)} ({b})<br>" for a, b in p["certs"])),
             ("r", "And outside work?"), ("m", f"I speak {', '.join(e(n) for n,_ in p['languages'])} and love {', '.join(e(x) for x in p['interests'])} 😊"),
             ("r", "Perfect. How can we reach you?"), ("m", "<div class='cc'>" + "".join(f"<a href='{h}'>{ic(i,16)} {e(l)}</a>" for i, l, h in contacts(p)) + "</div>"),
             ("r", "Booking a call now 📅")]
    bub = "".join(f'<div class="msg {w}" data-m><div class="b">{t if w=="m" and t.startswith("<") or "<" in t else e(t)}</div></div>' for w, t in msgs)
    body = f"""<div class="bg"></div><div class="phone"><div class="notch"></div><header class="ch"><div class="av">{ini(p)}<i></i></div><div><b>{e(p['name'])}</b><span id="st">online</span></div><div class="ac">📞 🎥</div></header>
<div class="thread" id="th"><p class="day">Today</p>{bub}<div class="msg r typing" id="ty"><div class="b"><i></i><i></i><i></i></div></div></div>
<footer class="cmp"><input id="q" placeholder="Message {e(first(p))}…" aria-label="Message"><button id="send">➤</button></footer></div>
<aside class="side"><h1>{e(p['name'])}</h1><p>{e(p['title'])}</p><p class="tip">This CV is a conversation. Scroll the chat →</p></aside>"""
    css = r"""
body{font:15px/1.45 'Plus Jakarta Sans',sans-serif;color:#1b1b2f;min-height:100vh;display:flex;align-items:center;justify-content:center;gap:60px;padding:30px 16px;flex-wrap:wrap-reverse;overflow-x:clip}
.bg{position:fixed;inset:0;z-index:-1;background:radial-gradient(circle at 20% 20%,#ffd6e8,transparent 40%),radial-gradient(circle at 80% 30%,#c9e4ff,transparent 40%),radial-gradient(circle at 50% 90%,#d8ffd6,transparent 50%),#f7f4ff;animation:hu 20s linear infinite}@keyframes hu{50%{filter:hue-rotate(40deg)}}
.phone{width:min(400px,100%);height:min(820px,92vh);background:#fff;border-radius:46px;border:12px solid #15151f;box-shadow:0 40px 80px -20px #0006;display:flex;flex-direction:column;overflow:hidden;position:relative}
.notch{position:absolute;top:0;left:50%;transform:translateX(-50%);width:120px;height:26px;background:#15151f;border-radius:0 0 16px 16px;z-index:3}
.ch{display:flex;gap:10px;align-items:center;padding:36px 16px 12px;border-bottom:1px solid #eee;background:#fffffff0}
.av{width:44px;height:44px;border-radius:50%;background:linear-gradient(135deg,#7f5af0,#ff6ac1);color:#fff;display:grid;place-items:center;font-weight:800;position:relative}.av i{position:absolute;right:0;bottom:0;width:12px;height:12px;border-radius:50%;background:#2cb67d;border:2px solid #fff}
.ch b{display:block}.ch span{font-size:12px;color:#2cb67d}.ac{margin-left:auto;letter-spacing:6px}
.thread{flex:1;overflow-y:auto;padding:16px 14px;background:#f4f2fb;scroll-behavior:smooth}
.day{text-align:center;font-size:12px;color:#999;margin:0 0 10px}
.msg{display:flex;margin:6px 0}.msg.m{justify-content:flex-end}.b{max-width:82%;padding:10px 14px;border-radius:20px;background:#fff;box-shadow:0 2px 6px #0001}
.msg.m .b{background:linear-gradient(135deg,#7f5af0,#9d7bff);color:#fff;border-bottom-right-radius:6px}.msg.r .b{border-bottom-left-radius:6px}
.b ul{margin:6px 0 0;padding-left:18px}.b a{color:inherit}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips span{background:#ffffff33;border-radius:20px;padding:3px 10px;font-size:13px}.chips i{font-style:normal;opacity:.75;font-size:11px}
.cc a{display:flex;gap:8px;align-items:center;padding:4px 0;text-decoration:none;overflow-wrap:anywhere}
.js .thread .msg[data-m]:not(.shown){display:none}
.msg.shown{animation:pop .35s cubic-bezier(.3,1.5,.5,1)}@keyframes pop{from{transform:scale(.6) translateY(20px);opacity:0}}
.typing{display:none}.typing.on{display:flex}.typing .b{display:flex;gap:4px}.typing i{width:8px;height:8px;border-radius:50%;background:#aaa;animation:jm 1s infinite}.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}@keyframes jm{30%{transform:translateY(-6px)}}
.cmp{display:flex;gap:8px;padding:10px 12px 20px;border-top:1px solid #eee}.cmp input{flex:1;border:1px solid #ddd;border-radius:22px;padding:10px 14px;font:inherit;min-width:0}.cmp button{width:42px;height:42px;border-radius:50%;border:0;background:#7f5af0;color:#fff;font-size:1rem;cursor:pointer}
.side{max-width:360px}.side h1{font:800 clamp(2.4rem,5vw,4rem)/1 'Plus Jakarta Sans';margin:0;background:linear-gradient(90deg,#7f5af0,#ff6ac1);-webkit-background-clip:text;color:transparent}.side p{font-size:1.2rem;margin:.4em 0}.tip{color:#777;font-size:1rem!important}
html.thumb .thread .msg{display:flex!important}
"""
    js = r"""
var M=$$('.thread .msg[data-m]'),th=$('#th'),ty=$('#ty'),i=0;
function next(){if(i>=M.length){ty.classList.remove('on');$('#st').textContent='online';return}var m=M[i];
if(m.classList.contains('m')){ty.classList.add('on');$('#st').textContent='typing…';th.appendChild(ty);th.scrollTop=th.scrollHeight;setTimeout(function(){ty.classList.remove('on');m.classList.add('shown');th.insertBefore(m,ty);th.scrollTop=th.scrollHeight;i++;setTimeout(next,700)},900)}
else{m.classList.add('shown');th.scrollTop=th.scrollHeight;i++;setTimeout(next,800)}}
if(CALM)M.forEach(function(m){m.classList.add('shown')});else setTimeout(next,500);
function send(){var v=$('#q').value.trim();if(!v)return;var d=document.createElement('div');d.className='msg r shown';d.innerHTML='<div class="b"></div>';d.firstChild.textContent=v;th.insertBefore(d,ty);$('#q').value='';th.scrollTop=th.scrollHeight;
setTimeout(function(){var r=document.createElement('div');r.className='msg m shown';r.innerHTML='<div class="b">Thanks! Let\'s continue by email → <a href="mailto:'+CV.email+'">'+CV.email+'</a></div>';th.insertBefore(r,ty);th.scrollTop=th.scrollHeight},1000)}
$('#send').onclick=send;$('#q').onkeydown=function(ev){if(ev.key==='Enter')send()};
"""
    return dict(title="Recruiter Chat", fonts=["Plus Jakarta Sans:wght@400;600;800"], vars={}, css=css, body=body, js=js)


# 35 ─────────────────────────────────────────── Music streaming player
def c35(p):
    X = ex(p)
    tracks = "".join(f'<li class="tr" data-k="{k}"><span class="n">{k+1}</span><span class="eq"><i></i><i></i><i></i></span><div><b>{e(x["role"])}</b><small>{e(x["co"])} · {e(x["loc"])}</small></div><span class="al">{e(x["dates"])}</span><span class="du">{x["n"]}:{(k*23+11)%60:02d}</span></li>' for k, x in enumerate(X))
    arts = "".join(f'<div class="ar" data-r="{k*60}"><div class="ph" style="--h:{(k*45+260)%360}"><span>{e(n[:2].upper())}</span></div><b>{e(n)}</b><small>{v}% monthly listeners</small></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="app"><nav class="sb"><div class="lg">♫ Tuneful</div><a>🏠 Home</a><a>🔍 Search</a><a>📚 Library</a><h4>PLAYLISTS</h4>{''.join(f'<a>♪ {e(x)}</a>' for x in p['interests'])}</nav>
<main class="mn"><header class="hdr" id="hdr"><div class="cov"><span>{ini(p)}</span></div><div><small>PROFILE · VERIFIED ARTIST ✔</small><h1>{e(p['name'])}</h1><p>{e(p['title'])} · {e(p['location'])} · {yrs(p)} years on tour</p>
<div class="acts"><button class="pl" id="pl">▶</button><button class="fo" id="fo">Follow</button><span class="dots">•••</span></div></div></header>
<section class="sec"><h2>Popular <small>· experience</small></h2><ol class="tl">{tracks}</ol><div class="lyr" id="lyr"></div></section>
<section class="sec"><h2>Artists in the mix <small>· skills</small></h2><div class="ars">{arts}</div></section>
<section class="sec two"><div class="ab" data-r><h2>About</h2><p>{e(p['summary'])}</p><p class="ln">Sings in {', '.join(e(n) for n,_ in p['languages'])}</p></div>
<div class="ab" data-r><h2>Discography</h2>{''.join(f'<p>💿 <b>{e(x["deg"])}</b><br><small>{e(x["sch"])} · {e(x["dates"])}</small></p>' for x in ed(p))}{''.join(f'<p>🏆 {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}</div></section>
<section class="sec"><h2>Merch & Booking</h2><div class="mr">{''.join(f'<a href="{h}" data-r>{ic(i,22)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>
<footer class="bar"><div class="np"><div class="mc">{ini(p)}</div><div><b id="nt">{e(X[0]['role'])}</b><small id="na">{e(X[0]['co'])}</small></div></div><div class="ctl"><div class="bt"><span>⤮</span><span id="pv">⏮</span><button id="pp">▶</button><span id="nx">⏭</span><span>↻</span></div>
<div class="pg"><span id="t0">0:00</span><div class="pb" id="pb"><i id="pi"></i></div><span>3:30</span></div></div><div class="vol">🔊 <div class="pb"><i style="width:70%"></i></div></div></footer></div>"""
    lyr = [" · ".join(x["pts"]) for x in X]
    css = r"""
body{background:#000;color:#fff;font:14px/1.5 'DM Sans',sans-serif;overflow-x:clip}
.app{display:grid;grid-template-columns:230px 1fr;min-height:100vh;padding-bottom:90px}
.sb{background:#000;padding:24px;display:flex;flex-direction:column;gap:12px;position:sticky;top:0;height:100vh;color:#b3b3b3}.sb a{cursor:pointer}.sb a:hover{color:#fff}.lg{font:700 1.5rem 'DM Sans';color:#fff;margin-bottom:10px}.sb h4{font-size:11px;letter-spacing:.15em;margin:20px 0 0}
.mn{background:linear-gradient(var(--hc,#6d28d9) 0,#121212 420px);border-radius:10px;margin:8px 8px 0 0;overflow:hidden;transition:background 1s}
.hdr{display:flex;gap:28px;align-items:flex-end;padding:80px 32px 28px}
.cov{width:230px;height:230px;flex:none;border-radius:50%;background:conic-gradient(from 0deg,#ff6ac1,#7f5af0,#2cb67d,#ffd166,#ff6ac1);display:grid;place-items:center;box-shadow:0 20px 60px #0008;animation:sp 12s linear infinite;animation-play-state:paused}.playing .cov{animation-play-state:running}@keyframes sp{to{transform:rotate(1turn)}}
.cov span{width:46%;height:46%;border-radius:50%;background:#121212;display:grid;place-items:center;font:700 2.6rem 'DM Sans'}
.hdr small{font-weight:700;font-size:12px}.hdr h1{font:900 clamp(2.6rem,7vw,6rem)/1 'DM Sans';margin:.05em 0;letter-spacing:-.04em}.hdr p{color:#ddd;margin:0}
.acts{display:flex;gap:16px;align-items:center;margin-top:20px}.pl{width:56px;height:56px;border-radius:50%;border:0;background:#ff6ac1;color:#000;font-size:1.3rem;cursor:pointer;transition:.2s}.pl:hover{transform:scale(1.08)}
.fo{background:none;border:1px solid #fff8;color:#fff;border-radius:30px;padding:8px 18px;font-weight:700;cursor:pointer}.fo.on{border-color:#ff6ac1;color:#ff6ac1}.dots{color:#b3b3b3;font-size:1.2rem}
.sec{padding:20px 32px}.sec h2{font:700 1.5rem 'DM Sans';margin:0 0 14px}.sec h2 small{color:#b3b3b3;font-weight:400;font-size:1rem}
.tl{list-style:none;padding:0;margin:0}.tr{display:grid;grid-template-columns:30px 1fr 140px 60px;gap:16px;align-items:center;padding:10px 12px;border-radius:6px;cursor:pointer}
.tr:hover,.tr.on{background:#ffffff1a}.tr b{display:block;font-size:15px}.tr small{color:#b3b3b3}.al,.du{color:#b3b3b3}
.tr .eq{display:none;gap:2px;align-items:flex-end;height:14px}.tr.on .n{display:none}.tr.on .eq{display:flex}.tr.on b{color:#ff6ac1}
.eq i{width:3px;background:#ff6ac1;animation:eq .8s ease-in-out infinite alternate}.eq i:nth-child(2){animation-delay:.2s}.eq i:nth-child(3){animation-delay:.4s}@keyframes eq{from{height:3px}to{height:14px}}
.lyr{margin-top:14px;padding:20px;border-radius:12px;background:#ffffff0d;font:700 1.3rem/1.4 'DM Sans';color:#ffffffaa;min-height:4em}
.ars{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:18px}.ar{background:#181818;padding:14px;border-radius:10px;transition:.3s}.ar:hover{background:#282828}
.ph{aspect-ratio:1;border-radius:50%;background:linear-gradient(135deg,hsl(var(--h),80%,60%),hsl(calc(var(--h) + 60),70%,40%));display:grid;place-items:center;font:900 2rem 'DM Sans';margin-bottom:10px;box-shadow:0 8px 24px #0008}.ar b{display:block}.ar small{color:#b3b3b3}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}.ab{background:#181818;border-radius:10px;padding:20px}.ab small{color:#b3b3b3}.ln{color:#b3b3b3}
.mr{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.mr a{display:flex;gap:10px;align-items:center;background:#181818;padding:16px;border-radius:10px;text-decoration:none;overflow-wrap:anywhere}.mr a:hover{background:#ff6ac1;color:#000}
.bar{position:fixed;left:0;right:0;bottom:0;height:84px;background:#000;border-top:1px solid #222;display:grid;grid-template-columns:1fr 1.6fr 1fr;align-items:center;padding:0 16px;gap:16px;z-index:9}
.np{display:flex;gap:12px;align-items:center;min-width:0}.mc{width:54px;height:54px;flex:none;border-radius:6px;background:linear-gradient(135deg,#ff6ac1,#7f5af0);display:grid;place-items:center;font-weight:900}.np small{display:block;color:#b3b3b3}.np b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ctl{display:flex;flex-direction:column;align-items:center;gap:6px}.bt{display:flex;gap:20px;align-items:center;color:#b3b3b3;cursor:pointer}.bt button{width:34px;height:34px;border-radius:50%;border:0;background:#fff;color:#000;cursor:pointer}
.pg{display:flex;gap:8px;align-items:center;width:100%;font-size:11px;color:#b3b3b3}.pb{flex:1;height:4px;background:#4d4d4d;border-radius:2px;cursor:pointer}.pb i{display:block;height:100%;background:#fff;border-radius:2px;width:0}
.vol{display:flex;gap:8px;align-items:center;justify-content:flex-end}.vol .pb{max-width:100px}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:800px){.app{grid-template-columns:1fr}.sb{display:none}.mn{margin:0}.hdr{flex-direction:column;align-items:flex-start;padding:40px 18px 20px}.cov{width:150px;height:150px}.sec{padding:16px 18px}.tr{grid-template-columns:24px 1fr}.al,.du{display:none}.two{grid-template-columns:1fr}.bar{grid-template-columns:1fr auto}.vol,.pg{display:none}}
"""
    js = r"""
var T=$$('.tr'),cur=0,pl=false,prog=0,LY=LYR,HC=['#6d28d9','#be185d','#0f766e','#b45309'];
function sel(k){cur=(k+T.length)%T.length;T.forEach(function(t,i){t.classList.toggle('on',i===cur&&pl)});var x=CV.exp[cur];$('#nt').textContent=x.role;$('#na').textContent=x.co;$('#hdr').parentNode.style.setProperty('--hc',HC[cur%4]);typeIt($('#lyr'),'♪ '+LY[cur],18);prog=0}
function toggle(){pl=!pl;document.body.classList.toggle('playing',pl);$('#pp').textContent=pl?'❚❚':'▶';$('#pl').textContent=pl?'❚❚':'▶';sel(cur)}
$('#pp').onclick=toggle;$('#pl').onclick=toggle;$('#nx').onclick=function(){sel(cur+1)};$('#pv').onclick=function(){sel(cur-1)};
T.forEach(function(t,i){t.onclick=function(){if(!pl)toggle();sel(i)}});$('#fo').onclick=function(){this.classList.toggle('on');this.textContent=this.classList.contains('on')?'Following':'Follow'};
loop(function(t,dt){if(!pl)return;prog+=dt/210;if(prog>=1)sel(cur+1);$('#pi').style.width=prog*100+'%';var s=Math.floor(prog*210);$('#t0').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')});
if(!CALM)setTimeout(toggle,900);else{$('#lyr').textContent='♪ '+LY[0]}
""".replace("LYR", json.dumps(lyr))
    return dict(title="Music Player", fonts=["DM Sans:wght@400;700;900"], vars={}, css=css, body=body, js=js)


# 36 ─────────────────────────────────────────── Social profile grid
def c36(p):
    X = ex(p)
    posts = [(f"{x['role']}", f"{x['co']} · {x['dates']}", " ".join(x["pts"]), (k * 70 + 10) % 360, "💼") for k, x in enumerate(X)]
    posts += [(a, "Project", b, (k * 50 + 200) % 360, "🚀") for k, (a, b) in enumerate(p["projects"])]
    posts += [(x["deg"], x["sch"], x["dates"] + " · " + x["note"], (k * 90 + 120) % 360, "🎓") for k, x in enumerate(ed(p))]
    posts += [(a, "Certification", b, (k * 40 + 300) % 360, "🏅") for k, (a, b) in enumerate(p["certs"])]
    grid = "".join(f'<button class="post" data-k="{k}" style="--h:{h}" data-r="{k*50}"><span class="em">{em}</span><b>{e(t)}</b><span class="ov">♥ {(k*37)%90+12} · 💬 {(k*7)%20+2}</span></button>' for k, (t, s, d, h, em) in enumerate(posts))
    hl = "".join(f'<button class="hl" data-s="{k}"><span style="--v:{v}"><i>{e(n[:2])}</i></span><em>{e(n.split()[0][:10])}</em></button>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="top"><b class="lg">snapfolio</b><span>⊕ ♡ ✈</span></div><main class="pr"><header class="ph"><div class="ring"><div class="av">{ini(p)}</div></div>
<div class="inf"><div class="un"><h1>{e(p['name'].lower().replace(' ','.'))}</h1><button class="fw" id="fw">Follow</button><a class="ms" href="mailto:{e(p['email'])}">Message</a></div>
<ul class="st"><li><b>{len(posts)}</b> posts</li><li><b data-c="{yrs(p)*1200}">0</b> followers</li><li><b>{len(p['skills'])*12}</b> following</li></ul>
<p class="bio"><b>{e(p['name'])}</b><br><span>{e(p['title'])}</span><br>{e(p['summary'])}<br>📍 {e(p['location'])} · <a href="https://{e(p['web'])}">{e(p['web'])}</a></p></div></header>
<div class="hls">{hl}</div><nav class="tabs"><span class="on">▦ POSTS</span><span>▶ REELS</span><span>☺ TAGGED</span></nav><div class="grid">{grid}</div>
<footer class="ft">{' · '.join(f'{e(n)}' for n,_ in p['languages'])} · {' · '.join('#'+e(x.replace(' ','')) for x in p['interests'])}<div class="cl">{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></footer></main>
<div class="modal" id="md"><div class="mc"><div class="mi" id="mi"></div><div class="mt"><div class="mh"><div class="av s">{ini(p)}</div><b>{e(p['name'].lower().replace(' ','.'))}</b></div><h3 id="mt"></h3><small id="ms"></small><p id="mdd"></p><div class="lk"><button id="like">♡</button> 💬 ✈</div></div><button class="x" id="mx">✕</button></div></div>
<div class="story" id="sto"><div class="sbar"><i id="sbi"></i></div><div class="sc"><b id="sn"></b><div class="big" id="sv"></div><p>proficiency</p></div><button class="x" id="sx">✕</button></div>"""
    css = r"""
body{background:#fafafa;color:#111;font:15px/1.5 'Outfit',sans-serif;overflow-x:clip}
.top{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:12px 20px;background:#fffffff0;border-bottom:1px solid #ddd;backdrop-filter:blur(8px)}.lg{font:700 1.6rem 'Pacifico',cursive;font-weight:400}.top span{letter-spacing:12px;font-size:1.2rem}
.pr{max-width:940px;margin:auto;padding:30px 16px}
.ph{display:grid;grid-template-columns:200px 1fr;gap:40px;align-items:center}
.ring{width:170px;height:170px;border-radius:50%;padding:5px;background:conic-gradient(#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5,#feda75);animation:sp 6s linear infinite;margin:auto}@keyframes sp{to{filter:hue-rotate(360deg)}}
.av{width:100%;height:100%;border-radius:50%;background:linear-gradient(135deg,#ffecd2,#fcb69f);border:5px solid #fafafa;display:grid;place-items:center;font:700 3rem 'Outfit'}.av.s{width:32px;height:32px;font-size:.8rem;border-width:0}
.un{display:flex;gap:12px;align-items:center;flex-wrap:wrap}h1{font:400 1.6rem 'Outfit';margin:0}.fw{background:#0095f6;color:#fff;border:0;border-radius:8px;padding:7px 18px;font-weight:600;cursor:pointer}.fw.on{background:#efefef;color:#111}.ms{background:#efefef;border-radius:8px;padding:7px 16px;font-weight:600;text-decoration:none}
.st{display:flex;gap:36px;list-style:none;padding:0;margin:18px 0}.bio{margin:0}.bio span{color:#737373}.bio a{color:#00376b;font-weight:600;text-decoration:none}
.hls{display:flex;gap:26px;overflow-x:auto;padding:30px 4px 20px;scrollbar-width:none}
.hl{background:none;border:0;display:flex;flex-direction:column;align-items:center;gap:6px;cursor:pointer;font:12px 'Outfit';flex:none}
.hl span{width:76px;height:76px;border-radius:50%;padding:3px;background:conic-gradient(#d62976 calc(var(--v)*1%),#dbdbdb 0);display:block;transition:transform .3s}.hl:hover span{transform:scale(1.08)}
.hl i{width:100%;height:100%;border-radius:50%;background:#fff;border:3px solid #fafafa;display:grid;place-items:center;font:700 1.2rem 'Outfit';font-style:normal}
.tabs{display:flex;justify-content:center;gap:50px;border-top:1px solid #dbdbdb;font-size:12px;letter-spacing:.1em;color:#737373}.tabs span{padding:14px 0;border-top:1px solid transparent;margin-top:-1px}.tabs .on{color:#111;border-color:#111}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}
.post{aspect-ratio:1;border:0;position:relative;cursor:pointer;background:linear-gradient(135deg,hsl(var(--h),85%,72%),hsl(calc(var(--h) + 50),80%,55%));color:#fff;padding:16px;display:flex;flex-direction:column;justify-content:flex-end;text-align:left;font:700 clamp(.8rem,1.8vw,1.15rem)/1.2 'Outfit';overflow:hidden}
.post .em{position:absolute;top:12px;right:14px;font-size:1.6rem}.post b{text-shadow:0 2px 8px #0004}
.ov{position:absolute;inset:0;background:#0006;display:grid;place-items:center;opacity:0;transition:.2s;font-size:1rem}.post:hover .ov{opacity:1}
.ft{text-align:center;color:#737373;padding:40px 0;font-size:13px}.cl{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;margin-top:12px}.cl a{display:flex;gap:6px;align-items:center;color:#111;text-decoration:none;font-weight:600}
.modal,.story{position:fixed;inset:0;z-index:20;background:#000a;display:none;align-items:center;justify-content:center;padding:20px}.modal.on,.story.on{display:flex}
.mc{display:grid;grid-template-columns:1.2fr 1fr;width:min(900px,100%);background:#fff;border-radius:6px;overflow:hidden;animation:zi .3s}@keyframes zi{from{transform:scale(.9);opacity:0}}
.mi{min-height:360px;display:grid;place-items:center;font-size:5rem}.mt{padding:20px}.mh{display:flex;gap:10px;align-items:center;border-bottom:1px solid #eee;padding-bottom:10px}.mt h3{margin:14px 0 0}.mt small{color:#737373}.lk{font-size:1.4rem;margin-top:20px}.lk button{background:none;border:0;font-size:1.6rem;cursor:pointer}.lk button.on{color:#ed4956;animation:hb .4s}@keyframes hb{50%{transform:scale(1.4)}}
.x{position:absolute;top:16px;right:20px;background:none;border:0;color:#fff;font-size:1.6rem;cursor:pointer}
.story{background:#111}.sbar{position:absolute;top:16px;left:20px;right:60px;height:3px;background:#fff4}.sbar i{display:block;height:100%;background:#fff;width:0}
.sc{width:min(380px,100%);aspect-ratio:9/16;border-radius:16px;background:linear-gradient(160deg,#d62976,#4f5bd5);color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}.sc b{font-size:1.6rem}.big{font:700 6rem 'Outfit'}
.js [data-r]{transition:opacity .5s,transform .5s}.js [data-r]:not(.in){opacity:0;transform:scale(.9)}
@media(max-width:700px){.ph{grid-template-columns:1fr;text-align:center}.un,.st{justify-content:center}.st{gap:20px}.mc{grid-template-columns:1fr}.mi{min-height:180px}}
"""
    js = r"""
var P=POSTS,md=$('#md');$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1600)})});
$$('.post').forEach(function(b){b.onclick=function(){var q=P[+b.dataset.k];$('#mi').style.background=getComputedStyle(b).backgroundImage;$('#mi').textContent=q[4];$('#mt').textContent=q[0];$('#ms').textContent=q[1];$('#mdd').textContent=q[2];$('#like').classList.remove('on');$('#like').textContent='♡';md.classList.add('on')}});
$('#mx').onclick=function(){md.classList.remove('on')};md.onclick=function(ev){if(ev.target===md)md.classList.remove('on')};$('#like').onclick=function(){this.classList.toggle('on');this.textContent=this.classList.contains('on')?'♥':'♡'};
$('#fw').onclick=function(){this.classList.toggle('on');this.textContent=this.classList.contains('on')?'Following':'Follow'};
var so=$('#sto'),si=0,stt;function story(k){si=k;if(k>=CV.skills.length){so.classList.remove('on');return}var s=CV.skills[k];$('#sn').textContent=s[0];count($('#sv'),s[1],900,'%');so.classList.add('on');var b=$('#sbi');b.style.transition='none';b.style.width=0;void b.offsetWidth;b.style.transition='width 3s linear';b.style.width='100%';clearTimeout(stt);stt=setTimeout(function(){story(k+1)},3000)}
$$('.hl').forEach(function(h){h.onclick=function(){story(+h.dataset.s)}});$('#sx').onclick=function(){clearTimeout(stt);so.classList.remove('on')};so.onclick=function(ev){if(ev.target===so||ev.target.closest('.sc'))story(si+1)};
""".replace("POSTS", json.dumps(posts))
    return dict(title="Social Profile", fonts=["Outfit:wght@400;600;700", "Pacifico"], vars={}, css=css, body=body, js=js)


# 37 ─────────────────────────────────────────── E-commerce product page
def c37(p):
    X = ex(p)
    rev = "".join(f'<div class="rv" data-r><div class="stars">★★★★★</div><b>“{e(x["pts"][0])}”</b><small>Verified purchase · {e(x["co"])} · {e(x["dates"])}</small></div>' for x in X)
    spec = "".join(f'<tr><th>{e(n)}</th><td><div class="sb"><i style="--v:{v}%"></i></div></td><td>{v}%</td></tr>' for n, v in p["skills"])
    body = f"""<header class="nav"><b class="lg">HIRE<span>.</span>shop</b><input placeholder="Search talent…" aria-label="search"><span class="cart" id="cart">🛒 <i id="cc">0</i></span></header>
<p class="crumb">Home › Talent › {e(p['title'])} › <b>{e(p['name'])}</b></p>
<section class="prod"><div class="gal"><div class="main" id="gm"><div class="ob o1"></div><div class="ob o2"></div><span>{ini(p)}</span><em class="badge">BESTSELLER</em></div>
<div class="th">{''.join(f'<button data-h="{h}" style="--h:{h}"></button>' for h in [250,330,170,40])}</div></div>
<div class="buy"><small class="br">by {e(p['location'])} Talent Co.</small><h1>{e(p['name'])} — {e(p['title'])}</h1><div class="rt">★★★★★ <a>{len(X)*412} ratings</a> · <span>#1 in {e(p['title'].split()[-1])}</span></div>
<div class="price"><span class="cur">Let's talk</span><s>Priceless</s><em>-100% stress</em></div><p class="fr">✓ FREE delivery of results · In stock · Ships from {e(p['location'])}</p>
<div class="opts"><b>Edition:</b>{''.join(f'<button class="{"on" if k==0 else ""}">{t}</button>' for k,t in enumerate(['Full-time','Contract','Remote']))}</div>
<ul class="bul">{''.join(f'<li>{e(b)}</li>' for b in X[0]['pts'])}<li>{yrs(p)}+ years of field-tested reliability</li></ul>
<button class="add" id="add">Add to team</button><a class="now" href="mailto:{e(p['email'])}">Hire now</a><p class="sec">🔒 Secure transaction · 30-day onboarding guarantee</p></div></section>
<section class="row"><h2>Product description</h2><p class="desc" data-r>{e(p['summary'])}</p></section>
<section class="row two"><div data-r><h2>Technical specifications</h2><table>{spec}</table></div><div data-r><h2>What's in the box</h2><ul class="box">{''.join(f'<li>📦 {e(x["deg"])} — {e(x["sch"])} ({e(x["dates"])})</li>' for x in ed(p))}{''.join(f'<li>🏅 {e(a)} ({b})</li>' for a,b in p['certs'])}{''.join(f'<li>🎁 {e(a)}: {e(b)}</li>' for a,b in p['projects'])}<li>🗣 Language packs: {', '.join(e(n) for n,_ in p['languages'])}</li></ul></div></section>
<section class="row"><h2>Previous owners' reviews <small>· experience</small></h2><div class="rvs">{rev}</div>
{''.join(f'<details class="ver" data-r><summary><b>{e(x["role"])}</b> · {e(x["co"])} <span>{e(x["dates"])}</span></summary><ul>{"".join(f"<li>{e(b)}</li>" for b in x["pts"])}</ul></details>' for x in X)}</section>
<section class="row"><h2>Customer support</h2><div class="sup">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><p class="also">Customers also liked: {' · '.join(e(x) for x in p['interests'])}</p></section>
<div class="fly" id="fly">{ini(p)}</div>"""
    css = r"""
body{background:#fff;color:#0f1111;font:15px/1.5 'Sora',sans-serif;overflow-x:clip}
.nav{position:sticky;top:0;z-index:9;display:flex;gap:20px;align-items:center;padding:12px 4vw;background:#131921;color:#fff}.lg{font:800 1.4rem 'Sora'}.lg span{color:#ff9900}
.nav input{flex:1;padding:10px 14px;border-radius:8px;border:0;font:inherit;min-width:0}.cart{font-size:1.4rem;position:relative}.cart i{position:absolute;top:-8px;right:-10px;background:#ff9900;color:#000;border-radius:50%;width:22px;height:22px;display:grid;place-items:center;font:700 12px 'Sora';font-style:normal}
.cart.bump{animation:bm .4s}@keyframes bm{50%{transform:scale(1.4)}}
.crumb{padding:10px 4vw;color:#565959;font-size:13px}
.prod{display:grid;grid-template-columns:1.1fr 1fr;gap:50px;padding:10px 4vw 40px;max-width:1300px;margin:auto}
.gal{position:sticky;top:80px;align-self:start}.main{aspect-ratio:1;border-radius:20px;background:hsl(var(--gh,250),70%,94%);display:grid;place-items:center;position:relative;overflow:hidden;transition:background .5s}
.main span{font:800 clamp(5rem,14vw,11rem) 'Sora';color:hsl(var(--gh,250),60%,40%);z-index:2;animation:fl 4s ease-in-out infinite;transition:color .5s}@keyframes fl{50%{transform:translateY(-14px) rotate(-3deg)}}
.ob{position:absolute;border-radius:50%;filter:blur(30px);background:hsl(var(--gh,250),80%,70%);transition:background .5s}.o1{width:50%;height:50%;top:10%;left:10%;animation:fl 6s infinite}.o2{width:40%;height:40%;bottom:10%;right:10%;background:#ff990088;animation:fl 7s -2s infinite}
.badge{position:absolute;top:18px;left:18px;background:#ff9900;color:#000;font:700 12px 'Sora';padding:4px 10px;border-radius:4px;font-style:normal;z-index:2}
.th{display:flex;gap:10px;margin-top:12px}.th button{width:70px;height:70px;border-radius:12px;border:2px solid #ddd;background:hsl(var(--h),70%,90%);cursor:pointer}.th button:hover{border-color:#ff9900}
.br{color:#007185}h1{font:700 clamp(1.4rem,2.6vw,2rem)/1.25 'Sora';margin:.2em 0}.rt{color:#ff9900}.rt a{color:#007185}.rt span{color:#c45500;font-size:13px}
.price{display:flex;gap:12px;align-items:baseline;margin:16px 0 6px;flex-wrap:wrap}.cur{font:700 2rem 'Sora'}.price s{color:#565959}.price em{color:#cc0c39;font-style:normal;font-weight:700}
.fr{color:#067d62;font-size:14px}.opts{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:14px 0}.opts button{border:1px solid #888;background:#fff;border-radius:8px;padding:6px 14px;cursor:pointer;font:inherit}.opts .on{border:2px solid #007185;background:#edfdff}
.bul{padding-left:20px}.bul li{margin:4px 0}
.add,.now{display:block;width:100%;text-align:center;border:0;border-radius:30px;padding:14px;font:600 15px 'Sora';cursor:pointer;margin:8px 0;text-decoration:none}.add{background:#ffd814}.now{background:#ffa41c;color:#0f1111}.add:hover{background:#f7ca00}
.sec{font-size:12px;color:#565959}
.row{max-width:1300px;margin:auto;padding:30px 4vw;border-top:1px solid #e7e7e7}.row h2{font:700 1.4rem 'Sora';margin:0 0 14px}.row h2 small{color:#565959;font-weight:400}
.desc{font-size:1.15rem;max-width:860px}.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}
table{width:100%;border-collapse:collapse}th{text-align:left;background:#f3f3f3;padding:8px 12px;width:42%;font-weight:600}td{padding:8px 12px;border-bottom:1px solid #eee}.sb{height:8px;background:#eee;border-radius:4px}.sb i{display:block;height:100%;width:var(--v);background:#ff9900;border-radius:4px;transition:width 1.2s}
.js [data-r]:not(.in) .sb i{width:0}.box{list-style:none;padding:0}.box li{padding:8px 0;border-bottom:1px dashed #e7e7e7}
.rvs{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-bottom:16px}.rv{border:1px solid #e7e7e7;border-radius:12px;padding:16px}.stars{color:#ff9900}.rv small{display:block;color:#c45500;margin-top:6px}
.ver{border:1px solid #e7e7e7;border-radius:10px;padding:12px 16px;margin-bottom:8px}.ver summary{cursor:pointer}.ver summary span{color:#565959;float:right}
.sup{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.sup a{display:flex;gap:10px;align-items:center;border:1px solid #d5d9d9;border-radius:10px;padding:14px;text-decoration:none;overflow-wrap:anywhere}.sup a:hover{border-color:#ff9900;box-shadow:0 0 0 3px #ff990033}
.also{color:#565959}
.fly{position:fixed;z-index:30;width:60px;height:60px;border-radius:50%;background:#ff9900;display:none;place-items:center;font:800 1.2rem 'Sora';pointer-events:none}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:820px){.prod,.two{grid-template-columns:1fr}.gal{position:relative;top:0}.nav input{display:none}}
"""
    js = r"""
$$('.th button').forEach(function(b){b.onclick=function(){$('#gm').style.setProperty('--gh',b.dataset.h)}});
$$('.opts button').forEach(function(b){b.onclick=function(){$$('.opts button').forEach(function(x){x.classList.remove('on')});b.classList.add('on')}});
var n=0;$('#add').onclick=function(){var a=this.getBoundingClientRect(),c=$('#cart').getBoundingClientRect(),f=$('#fly');f.style.display='grid';
f.animate([{left:a.left+a.width/2-30+'px',top:a.top+'px',transform:'scale(1)'},{left:(a.left+c.left)/2+'px',top:a.top-200+'px',transform:'scale(1.2)'},{left:c.left+'px',top:c.top+'px',transform:'scale(.2)'}],{duration:CALM?1:800,easing:'ease-in-out'}).onfinish=function(){f.style.display='none';$('#cc').textContent=++n;var ct=$('#cart');ct.classList.remove('bump');void ct.offsetWidth;ct.classList.add('bump');$('#add').textContent='✓ Added to team · Hire now ↓'}};
"""
    return dict(title="Product Page", fonts=["Sora:wght@400;600;700;800"], vars={}, css=css, body=body, js=js)


# 38 ─────────────────────────────────────────── Thermal receipt printing
def c38(p):
    X = ex(p)
    items = "".join(f'<div class="it"><span>{x["n"]}x {e(x["role"].upper())}</span><span>{x["n"]*1000:,}.00</span></div><div class="sub">  @ {e(x["co"])} · {e(x["dates"])}</div>' + "".join(f'<div class="sub">  + {e(b)}</div>' for b in x["pts"]) for x in X)
    sk = "".join(f'<div class="it"><span>{e(n.upper())}</span><span>{v}.00</span></div>' for n, v in p["skills"])
    tot = sum(x["n"] * 1000 for x in X) + sum(v for _, v in p["skills"])
    body = f"""<div class="counter"><div class="printer"><div class="slot"></div><div class="led" id="led"></div></div>
<div class="roll" id="roll"><article class="rc" id="rc"><div class="logo">✦ {e(last(p).upper())} &amp; CO ✦</div><p class="c">{e(p['title'].upper())}<br>{e(p['location'].upper())}<br>TEL {e(p['phone'])}</p>
<p class="c">================================</p><div class="it"><span>CASHIER: {e(p['name'].upper())}</span></div><div class="it"><span id="dt">DATE</span><span>#{abs(hash(p['name']))%99999:05d}</span></div><p class="c">--------------------------------</p>
<p class="hd">EXPERIENCE</p>{items}<p class="c">--------------------------------</p><p class="hd">SKILLS</p>{sk}<p class="c">--------------------------------</p>
<p class="hd">EDUCATION (INCLUDED)</p>{''.join(f'<div class="it"><span>{e(x["deg"].upper())}</span><span>FREE</span></div><div class="sub">  {e(x["sch"])} · {e(x["dates"])}</div>' for x in ed(p))}{''.join(f'<div class="it"><span>{e(a.upper())}</span><span>{b}</span></div>' for a,b in p['certs'])}
<p class="c">================================</p><div class="it big"><span>TOTAL VALUE</span><span>{tot:,}.00</span></div><div class="it"><span>YEARS IN SERVICE</span><span>{yrs(p)}</span></div><div class="it"><span>CHANGE DUE</span><span>YOUR TEAM</span></div>
<p class="c">--------------------------------</p><p class="sm">{e(p['summary'])}</p><p class="c">--------------------------------</p>
<p class="hd">CONTACT</p>{''.join(f'<a class="it" href="{h}"><span>{["EMAIL","PHONE","STORE","WEB","SOCIAL"][k]}</span><span>{e(l)}</span></a>' for k,(i,l,h) in enumerate(contacts(p)))}
<p class="c">LANG: {' / '.join(e(n.upper()) for n,_ in p['languages'])}</p><div class="bc"></div><p class="c">THANK YOU · PLEASE HIRE AGAIN</p><p class="c">* {' * '.join(e(x.upper()) for x in p['interests'])} *</p><div class="tear"></div></article></div>
<button class="rp noprint" id="rp">↻ Print again</button></div>"""
    css = r"""
body{background:#2d3436;color:#222;font:14px/1.45 'Azeret Mono',monospace;overflow-x:clip;background-image:radial-gradient(#ffffff0d 1px,transparent 1px);background-size:16px 16px}
.counter{display:flex;flex-direction:column;align-items:center;padding:40px 16px 80px}
.printer{width:min(460px,100%);height:110px;background:linear-gradient(#4b5563,#1f2937);border-radius:20px 20px 8px 8px;position:relative;box-shadow:0 20px 40px #0008;z-index:2}
.slot{position:absolute;left:8%;right:8%;bottom:16px;height:10px;background:#000;border-radius:6px}.led{position:absolute;top:20px;right:24px;width:12px;height:12px;border-radius:50%;background:#22c55e;box-shadow:0 0 10px #22c55e}.led.on{animation:bk .2s steps(1) infinite}@keyframes bk{50%{background:#14532d;box-shadow:none}}
.roll{width:min(400px,92%);margin-top:-30px;overflow:hidden;position:relative;z-index:1}
.rc{background:#fdfdf8;padding:40px 26px 30px;box-shadow:0 10px 30px #0006;background-image:linear-gradient(#0000 96%,#00000006 96%);background-size:100% 24px;transform-origin:top}
.js .rc.printing{animation:pr var(--d,6s) steps(60) both}@keyframes pr{from{clip-path:inset(0 0 100% 0);transform:translateY(-40px)}to{clip-path:inset(0 0 0 0);transform:none}}
.logo{text-align:center;font:700 1.4rem 'Azeret Mono';letter-spacing:.1em}.c{text-align:center;margin:6px 0;white-space:pre-wrap;word-break:break-word}.hd{font-weight:700;margin:10px 0 4px;text-decoration:underline}
.it{display:flex;justify-content:space-between;gap:12px;text-decoration:none}.it span:last-child{text-align:right;overflow-wrap:anywhere}.sub{color:#555;font-size:12px;padding-left:1ch}
.big{font-size:1.3rem;font-weight:700;margin:6px 0}.sm{font-size:12px;text-align:justify}
a.it:hover{background:#222;color:#fdfdf8}
.bc{height:60px;margin:16px 0 6px;background:repeating-linear-gradient(90deg,#222 0 2px,transparent 2px 4px,#222 4px 7px,transparent 7px 8px,#222 8px 9px,transparent 9px 12px)}
.tear{height:16px;margin:20px -26px -30px;background:linear-gradient(-45deg,#2d3436 8px,transparent 0) 0 0/16px 16px,linear-gradient(45deg,#2d3436 8px,transparent 0) 0 0/16px 16px;background-color:#fdfdf8}
.rp{margin-top:20px;background:#fdfdf8;border:0;padding:10px 18px;font:700 13px 'Azeret Mono';border-radius:30px;cursor:pointer}
"""
    js = r"""
$('#dt').textContent=new Date().toLocaleDateString('en-GB')+' '+new Date().toTimeString().slice(0,5);
function prt(){var r=$('#rc'),h=r.offsetHeight;r.style.setProperty('--d',Math.min(9,h/380)+'s');r.classList.remove('printing');void r.offsetWidth;if(!CALM){r.classList.add('printing');$('#led').classList.add('on');setTimeout(function(){$('#led').classList.remove('on')},Math.min(9,h/380)*1000)}}
prt();$('#rp').onclick=prt;
"""
    return dict(title="Thermal Receipt", fonts=["Azeret Mono:wght@400;700"], vars={}, css=css, body=body, js=js)


# 39 ─────────────────────────────────────────── Boarding-pass wallet
def c39(p):
    X = ex(p)
    cols = ["#ff5a5f", "#00a699", "#fc642d", "#484848", "#7b61ff", "#ffb400"]
    def code(s):
        return "".join(c for c in s.upper() if c.isalpha())[:3].ljust(3, "X")
    passes = [("Profile", e(p["title"]), code(p["location"]), "YOU", f"<p>{e(p['summary'])}</p><p>📍 {e(p['location'])} · {yrs(p)} years flying</p>", cols[0])]
    passes += [(e(x["co"]), e(x["role"]), code(x["loc"]), code(x["co"]), f"<p class='dt'>{e(x['dates'])} · {e(x['loc'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul>", cols[(k + 1) % 6]) for k, x in enumerate(X)]
    passes += [("Skills", "Frequent flyer status", "SKL", "PRO", "".join(f"<div class='mi'><span>{e(n)}</span><i style='--v:{v}%'></i><b>{v}</b></div>" for n, v in p["skills"]), cols[4])]
    passes += [("Education", "Training flights", "EDU", "GRD", "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])}</p>" for x in ed(p)) + "".join(f"<p>✈ {e(a)} ({b})</p>" for a, b in p["certs"]), cols[5])]
    passes += [("Contact", "Book a flight", "HQ", "YOU", "".join(f"<a href='{h}'>{ic(i,16)} {e(l)}</a>" for i, l, h in contacts(p)) + "<p>" + " · ".join(e(n) for n, _ in p["languages"]) + "</p>", cols[3])]
    cards = "".join(f'<div class="ps" style="--c:{c};--k:{k}" tabindex="0"><div class="pt"><div class="row"><b>{t}</b><span>✈ FLIGHT {k+1:02d}</span></div><div class="rt"><div><small>FROM</small><strong>{a}</strong></div><div class="pl">✈</div><div><small>TO</small><strong>{b}</strong></div></div><p class="sb">{s}</p></div><div class="pd">{d}<div class="qr"></div></div></div>' for k, (t, s, a, b, d, c) in enumerate(passes))
    body = f"""<main class="wal"><header><small>Wallet</small><h1>{e(p['name'])}</h1><p>{len(passes)} passes · tap one to open</p></header><div class="stack" id="stk">{cards}</div><p class="hint">Tip: tap a pass to open it, tap again to put it back</p></main>"""
    css = r"""
body{background:#f2f2f7;color:#1c1c1e;font:15px/1.45 'Lexend',sans-serif;overflow-x:clip}
.wal{max-width:460px;margin:auto;padding:40px 16px 80px}
header small{color:#8e8e93;font-weight:600}h1{font:700 2.2rem/1.1 'Lexend';margin:0}header p{color:#8e8e93;margin:4px 0 24px}
.stack{position:relative}
.ps{position:relative;margin-top:-150px;border-radius:18px;background:var(--c);color:#fff;box-shadow:0 -4px 14px #0002;cursor:pointer;transition:margin .5s cubic-bezier(.3,1.3,.5,1),transform .4s;transform-origin:top;outline:none}
.ps:first-child{margin-top:0}.js .ps{animation:dl .7s calc(var(--k) * 90ms) both cubic-bezier(.3,1.3,.5,1)}@keyframes dl{from{transform:translateY(80px);opacity:0}}
.ps:hover{transform:translateY(-10px)}
.pt{padding:18px 20px 22px;height:190px}.row{display:flex;justify-content:space-between;align-items:center}.row b{font:700 1.2rem 'Lexend'}.row span{font-size:12px;opacity:.8}
.rt{display:flex;justify-content:space-between;align-items:center;margin-top:16px}.rt small{display:block;font-size:11px;opacity:.75}.rt strong{font:700 2.4rem/1 'Lexend'}
.pl{flex:1;text-align:center;font-size:1.4rem;position:relative}.pl::before{content:"";position:absolute;left:10%;right:10%;top:50%;border-top:2px dashed #fff8}
.ps.open .pl{animation:fly 1.4s ease-in-out}@keyframes fly{from{transform:translateX(-40%)}to{transform:translateX(0)}}
.sb{margin:12px 0 0;opacity:.9;font-size:14px}
.pd{max-height:0;overflow:hidden;background:#fff;color:#1c1c1e;border-radius:0 0 18px 18px;transition:max-height .6s ease,padding .4s;padding:0 20px;position:relative}
.pd::before{content:"";position:absolute;left:-10px;right:-10px;top:-10px;height:20px;background:radial-gradient(circle at 10px 10px,#f2f2f7 9px,transparent 10px) -10px 0/calc(100% + 20px) 20px no-repeat,radial-gradient(circle at calc(100% - 10px) 10px,#f2f2f7 9px,transparent 10px) 10px 0/calc(100% - 0px) 20px no-repeat}
.ps.open{margin-bottom:170px;z-index:5;transform:none}.ps.open+.ps{margin-top:16px}.ps.open .pd{max-height:900px;padding:20px}
.dt{color:var(--c);font-weight:700}.pd ul{padding-left:18px}.pd a{display:flex;gap:8px;align-items:center;padding:6px 0;text-decoration:none;color:var(--c);font-weight:600;overflow-wrap:anywhere}
.mi{display:grid;grid-template-columns:1fr 100px 30px;gap:8px;align-items:center;font-size:14px;margin:6px 0}.mi i{height:6px;border-radius:3px;background:linear-gradient(90deg,var(--c) var(--v),#eee var(--v))}
.qr{width:110px;height:110px;margin:16px auto 0;background:conic-gradient(#1c1c1e 25%,#fff 0 50%,#1c1c1e 0 75%,#fff 0) 0 0/22px 22px;box-shadow:0 0 0 6px #fff,0 0 0 7px #ddd;border-radius:4px;-webkit-mask:radial-gradient(#000 60%,#000c)}
.hint{text-align:center;color:#8e8e93;font-size:13px;margin-top:40px}
html.thumb .ps{margin-top:16px}html.thumb .pd{max-height:none;padding:20px}
"""
    js = r"""
var P=$$('.ps');P.forEach(function(x){x.onclick=function(){var o=x.classList.contains('open');P.forEach(function(y){y.classList.remove('open')});if(!o){x.classList.add('open');setTimeout(function(){x.scrollIntoView({behavior:'smooth',block:'start'})},200)}};x.onkeydown=function(ev){if(ev.key==='Enter')x.click()}});
if(!CALM)setTimeout(function(){P[0].classList.add('open')},1200);
"""
    return dict(title="Boarding Pass Wallet", fonts=["Lexend:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 40 ─────────────────────────────────────────── Phone lock screen → home screen apps
def c40(p):
    X = ex(p)
    notes = [("💼", x["co"], f"{x['role']} · {x['dates']}", x["pts"][0]) for x in X] + [("🎓", ed(p)[0]["sch"], ed(p)[0]["deg"], ed(p)[0]["dates"]), ("✉️", "Mail", "New message", f"Let's talk: {p['email']}")]
    nt = "".join(f'<div class="nt" style="--k:{k}"><span class="ai">{a}</span><div><b>{e(b)}</b><small>{e(c)}</small><p>{e(d)}</p></div><em>{["now","2m","1h","3h","1d","2d"][k%6]}</em></div>' for k, (a, b, c, d) in enumerate(notes))
    apps = [("👤", "About", "#ff7eb3", f"<h3>{e(p['name'])}</h3><p class='t'>{e(p['title'])} · {e(p['location'])}</p><p>{e(p['summary'])}</p>"),
            ("💼", "Work", "#5b8cff", "".join(f"<div class='w'><b>{e(x['role'])}</b><small>{e(x['co'])} · {e(x['dates'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul></div>" for x in X)),
            ("📊", "Skills", "#2ec4b6", "".join(f"<div class='sk'><span>{e(n)}</span><div><i style='--v:{v}%'></i></div><b>{v}</b></div>" for n, v in p["skills"])),
            ("🎓", "Study", "#ff9f1c", "".join(f"<div class='w'><b>{e(x['deg'])}</b><small>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</small></div>" for x in ed(p)) + "".join(f"<div class='w'><b>🏅 {e(a)}</b><small>{b}</small></div>" for a, b in p["certs"])),
            ("🧩", "Projects", "#9b5de5", "".join(f"<div class='w'><b>{e(a)}</b><small>{e(b)}</small></div>" for a, b in p["projects"])),
            ("🌍", "Languages", "#00bbf9", "".join(f"<div class='sk'><span>{e(n)}</span><div><i style='--v:{v*20}%'></i></div><b>{v}/5</b></div>" for n, v in p["languages"])),
            ("❤️", "Hobbies", "#f15bb5", "<div class='tg'>" + "".join(f"<span>{e(x)}</span>" for x in p["interests"]) + "</div>"),
            ("📞", "Contact", "#06d6a0", "".join(f"<a href='{h}'>{ic(i,18)} {e(l)}</a>" for i, l, h in contacts(p)))]
    ap = "".join(f'<button class="app" data-a="{k}" style="--c:{c};--k:{k}"><span>{a}</span><em>{t}</em></button>' for k, (a, t, c, _) in enumerate(apps))
    sheets = "".join(f'<section class="sheet" id="a{k}" style="--c:{c}"><header><button class="bk">‹ Home</button><b>{t}</b></header><div class="sc">{h}</div></section>' for k, (a, t, c, h) in enumerate(apps))
    body = f"""<div class="wrap"><div class="dev" id="dev"><div class="isl"></div><div class="wall"></div>
<div class="lock" id="lock"><p class="dt" id="dt"></p><p class="tm" id="tm">9:41</p><p class="who">{e(p['name'])} · {e(p['title'])}</p><div class="nts">{nt}</div><div class="sw">⌃<br>Swipe up or tap to unlock</div></div>
<div class="home" id="home"><div class="wd"><div class="w1"><small>EXPERIENCE</small><b>{yrs(p)}</b><span>years</span></div><div class="w2"><small>{e(p['location'])}</small><b>☀ {max(v for _,v in p['skills'])}°</b><span>Top skill: {e(p['skills'][0][0])}</span></div></div><div class="grid">{ap}</div>
<div class="dock">{''.join(f'<a href="{h}" class="app" style="--c:{c}"><span>{ic(i,22)}</span></a>' for (i,l,h),c in zip(contacts(p)[:4],['#06d6a0','#5b8cff','#ff9f1c','#ff7eb3']))}</div></div>{sheets}<div class="bar"></div></div>
<aside class="cap"><h1>{e(first(p))}<span>OS</span></h1><p>Unlock the phone to explore {e(first(p))}'s CV. Every app is a section.</p></aside></div>"""
    css = r"""
body{background:#0d0d12;color:#fff;font:15px/1.45 'Urbanist',sans-serif;overflow-x:clip}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;gap:60px;padding:30px 16px;flex-wrap:wrap-reverse}
.cap{max-width:340px}.cap h1{font:800 clamp(3rem,7vw,5rem)/1 'Urbanist';margin:0}.cap h1 span{color:#ff7eb3}.cap p{color:#aaa;font-size:1.1rem}
.dev{width:min(380px,100%);aspect-ratio:9/19.5;border-radius:54px;border:12px solid #1d1d24;box-shadow:0 0 0 2px #3a3a44,0 50px 100px -20px #000;position:relative;overflow:hidden;background:#000}
.isl{position:absolute;top:10px;left:50%;transform:translateX(-50%);width:110px;height:32px;border-radius:20px;background:#000;z-index:30}
.wall{position:absolute;inset:0;background:radial-gradient(circle at 20% 20%,#ff7eb3,transparent 45%),radial-gradient(circle at 80% 40%,#5b8cff,transparent 50%),radial-gradient(circle at 40% 90%,#2ec4b6,transparent 50%),#20123a;animation:wl 14s ease-in-out infinite alternate}@keyframes wl{to{filter:hue-rotate(60deg) saturate(1.3)}}
.lock{position:absolute;inset:0;z-index:10;padding:60px 16px 20px;text-align:center;transition:transform .6s cubic-bezier(.6,0,.2,1),opacity .6s;cursor:pointer;backdrop-filter:blur(2px)}
.unl .lock{transform:translateY(-100%);opacity:0;pointer-events:none}
.dt{margin:0;font-weight:600;opacity:.85}.tm{font:200 5.4rem/1 'Urbanist';margin:0}.who{margin:0 0 16px;font-size:13px;opacity:.8}
.nts{display:flex;flex-direction:column;gap:8px;text-align:left}
.nt{display:flex;gap:10px;background:#ffffff2a;backdrop-filter:blur(20px);border-radius:18px;padding:10px 12px;font-size:12px;animation:nd .6s calc(var(--k) * .35s + .4s) both cubic-bezier(.3,1.3,.5,1)}@keyframes nd{from{transform:translateY(-30px) scale(.9);opacity:0}}
.ai{width:34px;height:34px;flex:none;border-radius:9px;background:#fff;display:grid;place-items:center;font-size:1rem}.nt b{display:block;font-size:13px}.nt small{opacity:.8}.nt p{margin:2px 0 0;opacity:.9}.nt em{margin-left:auto;font-style:normal;opacity:.6}
.sw{position:absolute;bottom:30px;left:0;right:0;font-size:12px;opacity:.8;animation:up 1.6s ease-in-out infinite}@keyframes up{50%{transform:translateY(-8px)}}
.home{position:absolute;inset:0;padding:60px 18px 20px;transform:scale(1.15);opacity:0;transition:.6s .1s}.unl .home{transform:none;opacity:1}
.wd{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:20px}.wd>div{background:#ffffff26;backdrop-filter:blur(20px);border-radius:22px;padding:14px;display:flex;flex-direction:column}.wd small{font-size:11px;opacity:.8}.wd b{font:700 2.4rem/1 'Urbanist'}.wd span{font-size:12px}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px 10px}
.app{background:none;border:0;color:#fff;display:flex;flex-direction:column;align-items:center;gap:5px;cursor:pointer;font:600 11px 'Urbanist';text-decoration:none}
.app span{width:60px;height:60px;border-radius:16px;background:linear-gradient(145deg,var(--c),color-mix(in srgb,var(--c),#000 30%));display:grid;place-items:center;font-size:1.7rem;box-shadow:0 6px 14px #0005;transition:transform .2s}.app:hover span{transform:scale(1.1)}.app:active span{transform:scale(.9)}
.unl .grid .app{animation:pi .5s calc(var(--k) * 50ms + .3s) both cubic-bezier(.3,1.5,.5,1)}@keyframes pi{from{transform:scale(0)}}
.app em{font-style:normal}.dock{position:absolute;left:12px;right:12px;bottom:26px;display:flex;justify-content:space-around;background:#ffffff2a;backdrop-filter:blur(20px);border-radius:28px;padding:12px}
.sheet{position:absolute;inset:0;z-index:20;background:#f6f6fb;color:#16161d;transform:scale(.3);opacity:0;pointer-events:none;transition:transform .45s cubic-bezier(.3,1.2,.5,1),opacity .3s;border-radius:40px;display:flex;flex-direction:column}
.sheet.on{transform:none;opacity:1;pointer-events:auto;border-radius:0}
.sheet header{padding:54px 16px 12px;background:var(--c);color:#fff;display:flex;align-items:center;gap:12px}.sheet header b{font:700 1.4rem 'Urbanist'}.bk{background:#ffffff33;border:0;color:#fff;border-radius:20px;padding:4px 12px;font:600 14px 'Urbanist';cursor:pointer}
.sc{padding:16px;overflow-y:auto;flex:1}.sc h3{margin:0;font-size:1.5rem}.t{color:var(--c);font-weight:700}
.w{background:#fff;border-radius:14px;padding:12px;margin-bottom:10px;box-shadow:0 2px 8px #0001}.w b{display:block}.w small{color:#777}.w ul{padding-left:16px;margin:6px 0 0;font-size:13px}
.sk{display:grid;grid-template-columns:1fr 80px 34px;gap:8px;align-items:center;margin:8px 0;font-size:14px}.sk div{height:8px;border-radius:4px;background:#e4e4ee}.sk i{display:block;height:100%;width:var(--v);border-radius:4px;background:var(--c)}
.tg{display:flex;flex-wrap:wrap;gap:8px}.tg span{background:var(--c);color:#fff;border-radius:20px;padding:6px 14px}
.sc a{display:flex;gap:10px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin-bottom:8px;text-decoration:none;color:#16161d;overflow-wrap:anywhere}
.bar{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:130px;height:5px;border-radius:3px;background:#fff;z-index:40;cursor:pointer}
html.thumb .lock{display:none}html.thumb .home{opacity:1;transform:none}
"""
    js = r"""
var dev=$('#dev');function tm(){var d=new Date();$('#tm').textContent=d.getHours()+':'+String(d.getMinutes()).padStart(2,'0');$('#dt').textContent=d.toLocaleDateString([], {weekday:'long',month:'long',day:'numeric'})}tm();setInterval(tm,10000);
$('#lock').onclick=function(){dev.classList.add('unl')};var sy;$('#lock').addEventListener('touchstart',function(ev){sy=ev.touches[0].clientY},{passive:true});$('#lock').addEventListener('touchend',function(ev){if(sy-ev.changedTouches[0].clientY>40)dev.classList.add('unl')});
$$('.grid .app').forEach(function(a){a.onclick=function(){$('#a'+a.dataset.a).classList.add('on')}});
$$('.bk').forEach(function(b){b.onclick=function(){b.closest('.sheet').classList.remove('on')}});
$('.bar').onclick=function(){var o=$('.sheet.on');if(o)o.classList.remove('on');else dev.classList.remove('unl')};
if(CALM)dev.classList.add('unl');else{setTimeout(function(){dev.classList.add('unl')},5200);setTimeout(function(){if(!$('.sheet.on'))$('#a0').classList.add('on')},7000)}
"""
    return dict(title="Phone Lock Screen", fonts=["Urbanist:wght@200;600;700;800"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c31, c32, c33, c34, c35, c36, c37, c38, c39, c40]
