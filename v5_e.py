"""v5 batch E (41-50): nature & physical worlds."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 41 ─────────────────────────────────────────── Ocean dive (depth zones)
def c41(p):
    X = ex(p)
    zones = [("0 m", "Sunlight Zone", f"<p class='lead'>{e(p['summary'])}</p><p>📍 {e(p['location'])} · {e(p['title'])}</p>"),
             ("200 m", "Twilight Zone · Experience", "".join(f"<div class='cd'><small>{e(x['dates'])}</small><h3>{e(x['role'])}</h3><b>{e(x['co'])} · {e(x['loc'])}</b><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul></div>" for x in X)),
             ("1000 m", "Midnight Zone · Skills", "<div class='jl'>" + "".join(f"<div class='jf' style='--v:{v};--h:{(k*40+170)%360};--d:{k*.4}s'><div class='bell'></div><div class='tn'></div><b>{e(n)}</b><span>{v}%</span></div>" for k, (n, v) in enumerate(p["skills"])) + "</div>"),
             ("4000 m", "Abyss · Education", "".join(f"<div class='cd'><h3>{e(x['deg'])}</h3><b>{e(x['sch'])}</b><p>{e(x['dates'])} · {e(x['note'])}</p></div>" for x in ed(p)) + "".join(f"<div class='cd'><h3>🐚 {e(a)}</h3><p>{b}</p></div>" for a, b in p["certs"])),
             ("6000 m", "Sea Floor · Treasure", f"<div class='chest' id='chest'><div class='lid'></div><div class='box'></div><div class='gl'></div></div><div class='tr'>" + "".join(f"<a href='{h}'>{ic(i)} {e(l)}</a>" for i, l, h in contacts(p)) + f"</div><p class='lng'>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p>")]
    secs = "".join(f'<section class="zn" data-r><p class="dp">▼ {d}</p><h2>{t}</h2>{c}</section>' for d, t, c in zones)
    body = f"""<div class="sea" id="sea"></div><canvas id="bub"></canvas><div class="fish f1">🐟</div><div class="fish f2">🐠</div><div class="fish f3">🐡</div><div class="rays"></div>
<div class="gauge noprint"><div class="gt"><i id="gi"></i></div><b id="dm">0 m</b></div>
<header class="surf"><div class="wave"></div><div class="wave w2"></div><h1>{e(p['name'])}</h1><p>{e(p['title'])} · dive in ↓</p><div class="boat">⛵</div></header><main>{secs}</main>"""
    css = r"""
body{color:#e8fbff;font:16px/1.6 'Bricolage Grotesque',sans-serif;overflow-x:clip;background:#012}
.sea{position:fixed;inset:0;z-index:-2;background:linear-gradient(180deg,#5fd3f3 0%,#1688c7 20%,#0b3c78 45%,#06163a 70%,#010412 100%);background-size:100% 500%;background-position:0 var(--y,0%)}
#bub{position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.rays{position:fixed;inset:0;z-index:-1;background:repeating-linear-gradient(100deg,#ffffff10 0 40px,transparent 40px 120px);opacity:calc(1 - var(--k,0) * 3);animation:ry 8s ease-in-out infinite alternate;pointer-events:none}@keyframes ry{to{transform:translateX(60px) skewX(-6deg)}}
.fish{position:fixed;font-size:2.4rem;z-index:-1;animation:sw 22s linear infinite}.f1{top:30%}.f2{top:60%;animation-duration:30s;animation-delay:-10s;font-size:1.6rem}.f3{top:78%;animation-duration:40s;animation-delay:-20s}
@keyframes sw{from{transform:translateX(-10vw) scaleX(-1)}to{transform:translateX(110vw) scaleX(-1)}}
.gauge{position:fixed;right:20px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:8px;z-index:5}.gt{width:8px;height:40vh;border-radius:4px;background:#ffffff22;position:relative}.gt i{position:absolute;top:0;left:0;right:0;height:var(--k100,0%);background:linear-gradient(#5fd3f3,#ff6b6b);border-radius:4px}
.gauge b{font-size:13px;background:#0008;padding:4px 8px;border-radius:6px}
.surf{height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;position:relative;overflow:hidden;color:#053a5c}
.wave{position:absolute;left:0;right:0;top:20%;height:60px;background:radial-gradient(circle at 50% -40%,transparent 62%,#ffffff66 63%) 0 0/120px 60px repeat-x;animation:wv 6s linear infinite}.w2{top:22%;opacity:.5;animation-duration:9s}@keyframes wv{to{background-position:120px 0}}
.surf h1{font:800 clamp(3rem,10vw,8rem)/.95 'Bricolage Grotesque';margin:0;color:#fff;text-shadow:0 4px 30px #0369a1}.surf p{color:#fff;font-weight:600}
.boat{position:absolute;top:calc(20% - 40px);font-size:3rem;animation:bo 4s ease-in-out infinite;left:20%}@keyframes bo{50%{transform:translateY(-8px) rotate(-4deg)}}
main{max-width:1000px;margin:auto;padding:0 24px 40vh}
.zn{min-height:100vh;padding:14vh 0}.dp{font-weight:800;letter-spacing:.2em;color:#9be7ff;margin:0}.zn h2{font:800 clamp(2rem,5vw,3.8rem)/1 'Bricolage Grotesque';margin:.1em 0 30px}
.lead{font-size:1.4rem;max-width:720px}
.cd{background:#ffffff12;border:1px solid #ffffff22;border-radius:20px;padding:20px 24px;margin-bottom:18px;backdrop-filter:blur(6px)}.cd small{color:#9be7ff}.cd h3{margin:.1em 0;font-size:1.4rem}.cd b{color:#9be7ff;font-weight:600}.cd ul{padding-left:18px;margin:8px 0 0}
.jl{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:30px 20px}
.jf{display:flex;flex-direction:column;align-items:center;text-align:center;animation:bob 5s var(--d) ease-in-out infinite}@keyframes bob{50%{transform:translateY(-22px)}}
.bell{width:calc(30px + var(--v) * .7px);height:calc(20px + var(--v) * .45px);border-radius:50% 50% 12% 12%/90% 90% 20% 20%;background:radial-gradient(circle at 50% 30%,#fff,hsl(var(--h),100%,70%) 40%,hsl(var(--h),100%,40%));box-shadow:0 0 30px hsl(var(--h),100%,60%),0 0 70px hsl(var(--h),100%,50%);animation:pu 2.4s var(--d) ease-in-out infinite}@keyframes pu{50%{transform:scaleX(.85) scaleY(1.1)}}
.tn{width:40px;height:60px;background:repeating-linear-gradient(90deg,hsl(var(--h),100%,70%) 0 2px,transparent 2px 8px);-webkit-mask:linear-gradient(#000,transparent);mask:linear-gradient(#000,transparent);animation:wg 2s ease-in-out infinite alternate}@keyframes wg{to{transform:skewX(12deg)}}
.jf b{font-size:14px}.jf span{color:hsl(var(--h),100%,75%);font-weight:800}
.chest{position:relative;width:200px;height:150px;margin:20px auto 40px;cursor:pointer}.box{position:absolute;bottom:0;left:0;right:0;height:90px;background:linear-gradient(#a0522d,#6b3410);border:5px solid #d4a017;border-radius:6px}
.lid{position:absolute;bottom:85px;left:0;right:0;height:60px;background:linear-gradient(#b5652f,#7a3f15);border:5px solid #d4a017;border-radius:60px 60px 4px 4px;transform-origin:bottom;transition:transform .8s cubic-bezier(.3,1.5,.5,1);z-index:2}
.chest.op .lid{transform:rotateX(110deg) translateY(-10px)}.gl{position:absolute;left:20px;right:20px;bottom:80px;height:0;background:radial-gradient(ellipse at bottom,#ffe066,transparent 70%);transition:height .8s}.chest.op .gl{height:160px}
.tr{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.tr a{display:flex;gap:10px;align-items:center;background:#ffd16622;border:1px solid #ffd166;color:#ffe9a8;padding:14px;border-radius:14px;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.tr a:hover{background:#ffd166;color:#06163a}
.lng{text-align:center;color:#9be7ff;margin-top:30px}
.js [data-r]{transition:opacity 1s,transform 1s}.js [data-r]:not(.in){opacity:0;transform:translateY(60px)}
@media(max-width:640px){.gauge{right:6px}.gt{height:30vh}}
"""
    js = r"""
var c=$('#bub'),x=c.getContext('2d'),W,H,B=[];function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<60;i++)B.push({x:Math.random()*2000,y:Math.random()*1200,r:1+Math.random()*5,v:.3+Math.random()*1.2,w:Math.random()*6});
loop(function(t){x.clearRect(0,0,W,H);B.forEach(function(b){b.y-=b.v;if(b.y<-10){b.y=H+10;b.x=Math.random()*W}var bx=b.x%W+Math.sin(t+b.w)*6;x.beginPath();x.arc(bx,b.y,b.r,0,7);x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=1.2;x.stroke();x.beginPath();x.arc(bx-b.r*.35,b.y-b.r*.35,b.r*.25,0,7);x.fillStyle='rgba(255,255,255,.7)';x.fill()})});
function up(){var k=scrollP();document.documentElement.style.setProperty('--k',k);$('#sea').style.setProperty('--y',k*100+'%');$('.gt').style.setProperty('--k100',k*100+'%');$('#dm').textContent=Math.round(k*6000)+' m'}addEventListener('scroll',up);up();
onView($('#chest'),function(ch){setTimeout(function(){ch.classList.add('op')},CALM?0:500)},.6);$('#chest').onclick=function(){this.classList.toggle('op')};
"""
    return dict(title="Ocean Dive", fonts=["Bricolage Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800"], vars={}, css=css, body=body, js=js)


# 42 ─────────────────────────────────────────── Solar system
def c42(p):
    X = ex(p)
    planets = [("About", "#f4a261", 26, f"<h3>{e(p['name'])}</h3><p class='t'>{e(p['title'])} · {e(p['location'])}</p><p>{e(p['summary'])}</p>"),
               ("Experience", "#e76f51", 34, "".join(f"<div class='it'><b>{e(x['role'])}</b> · {e(x['co'])}<small>{e(x['dates'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul></div>" for x in X)),
               ("Skills", "#2a9d8f", 40, "".join(f"<div class='sk'><span>{e(n)}</span><i style='--v:{v}%'></i><b>{v}</b></div>" for n, v in p["skills"])),
               ("Education", "#8ab4f8", 30, "".join(f"<div class='it'><b>{e(x['deg'])}</b><small>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</small></div>" for x in ed(p)) + "".join(f"<div class='it'><b>✦ {e(a)}</b><small>{b}</small></div>" for a, b in p["certs"])),
               ("Projects", "#c77dff", 24, "".join(f"<div class='it'><b>{e(a)}</b><small>{e(b)}</small></div>" for a, b in p["projects"]) + "<p>" + " · ".join(e(n) for n, _ in p["languages"]) + "</p>"),
               ("Contact", "#ffd166", 28, "".join(f"<a href='{h}'>{ic(i,16)} {e(l)}</a>" for i, l, h in contacts(p)))]
    orb = "".join(f'<div class="orbit" style="--r:{130+k*62}px;--t:{18+k*9}s;--o:{k*47}deg"><button class="pl" data-k="{k}" style="--c:{c};--s:{s}px" aria-label="{t}"><span>{t}</span>{"<i class=ring></i>" if k==2 else ""}{"<i class=moon></i>" if k in (1,3) else ""}</button></div>' for k, (t, c, s, _) in enumerate(planets))
    pans = "".join(f'<article class="pan" id="pp{k}" style="--c:{c}"><button class="x">✕</button><small>PLANET {k+1}</small><h2>{t}</h2>{h}</article>' for k, (t, c, s, h) in enumerate(planets))
    body = f"""<canvas id="st"></canvas><header class="hd"><h1>{e(p['name'])}</h1><p>{e(p['title'])} · a system of {len(planets)} worlds · click a planet</p></header>
<div class="sys" id="sys"><div class="sun"><span>{ini(p)}</span></div>{orb}</div>{pans}
<section class="list">{''.join(f'<div class="li" data-r style="--c:{c}"><h2><i></i>{t}</h2>{h}</div>' for t,c,s,h in planets)}</section>"""
    css = r"""
body{background:#03030a;color:#eef;font:15px/1.6 'Syncopate',sans-serif;overflow-x:clip}
body,p,li,small,a{font-family:'Space Grotesk',sans-serif}
#st{position:fixed;inset:0;width:100%;height:100%;z-index:-1}
.hd{text-align:center;padding:40px 20px 0}h1{font:700 clamp(1.8rem,5vw,3.6rem)/1.1 'Syncopate';margin:0;letter-spacing:.08em;background:linear-gradient(90deg,#ffd166,#f4a261,#e76f51);-webkit-background-clip:text;color:transparent}.hd p{color:#9aa}
.sys{position:relative;height:min(880px,100vw);max-height:92vh;margin:auto;display:grid;place-items:center;--sc:1}
.sun{position:absolute;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fff6c2,#ffd166 35%,#f77f00 70%);box-shadow:0 0 60px #ffb703,0 0 140px #f77f0088;display:grid;place-items:center;animation:sb 4s ease-in-out infinite;z-index:2}
@keyframes sb{50%{box-shadow:0 0 90px #ffb703,0 0 200px #f77f00aa}}.sun span{font:700 2rem 'Syncopate';color:#7a2e00}
.orbit{position:absolute;width:calc(var(--r) * 2 * var(--sc));height:calc(var(--r) * 2 * var(--sc));border-radius:50%;border:1px dashed #ffffff22;animation:rot var(--t) linear infinite;transform:rotate(var(--o))}
@keyframes rot{from{transform:rotate(var(--o))}to{transform:rotate(calc(var(--o) + 360deg))}}
.sys:hover .orbit{animation-play-state:paused}
.pl{position:absolute;top:50%;right:calc(var(--s) / -2);width:var(--s);height:var(--s);margin-top:calc(var(--s) / -2);border-radius:50%;border:0;cursor:pointer;background:radial-gradient(circle at 35% 30%,#fff9,var(--c) 40%,#000 120%);box-shadow:0 0 20px var(--c);animation:rot var(--t) linear infinite reverse;--o:0deg;transition:box-shadow .3s}
.pl:hover{box-shadow:0 0 40px var(--c),0 0 0 6px #ffffff33}
.pl span{position:absolute;top:110%;left:50%;transform:translateX(-50%);font:700 10px 'Syncopate';color:#fff;white-space:nowrap;letter-spacing:.1em;text-shadow:0 0 6px #000}
.ring{position:absolute;inset:-30% -60%;border-radius:50%;border:4px solid #e9c46a99;transform:rotateX(70deg) rotateZ(-20deg)}
.moon{position:absolute;width:8px;height:8px;border-radius:50%;background:#ddd;top:-8px;left:-8px;animation:rot 3s linear infinite;transform-origin:calc(var(--s) / 2 + 8px) calc(var(--s) / 2 + 8px);--o:0deg}
.pan{position:fixed;right:20px;top:50%;transform:translate(120%,-50%);width:min(420px,calc(100vw - 40px));max-height:80vh;overflow:auto;background:#0b0b1eee;border:1px solid var(--c);border-radius:20px;padding:26px;z-index:10;transition:transform .6s cubic-bezier(.3,1.2,.5,1);box-shadow:0 0 60px color-mix(in srgb,var(--c),transparent 60%);backdrop-filter:blur(10px)}
.pan.on{transform:translate(0,-50%)}.pan small{color:var(--c);font:700 11px 'Syncopate';letter-spacing:.2em}.pan h2{font:700 1.6rem 'Syncopate';margin:.2em 0 .6em}.x{position:absolute;right:14px;top:12px;background:none;border:0;color:#fff;font-size:1.2rem;cursor:pointer}
.t{color:#ffd166}.it{padding:8px 0;border-bottom:1px solid #ffffff14}.it small{display:block;color:#9aa}.it ul{padding-left:18px;margin:4px 0}
.sk{display:grid;grid-template-columns:1fr 90px 30px;gap:8px;align-items:center;margin:6px 0}.sk i{height:6px;border-radius:3px;background:linear-gradient(90deg,var(--c,#2a9d8f) var(--v),#ffffff22 var(--v))}
.pan a,.li a{display:flex;gap:8px;align-items:center;padding:8px 0;text-decoration:none;color:#fff;overflow-wrap:anywhere}.pan a:hover{color:var(--c)}
.list{max-width:1000px;margin:auto;padding:80px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.li{background:#ffffff08;border:1px solid #ffffff1a;border-radius:18px;padding:22px}.li h2{font:700 1rem 'Syncopate';display:flex;gap:10px;align-items:center;letter-spacing:.1em}.li h2 i{width:18px;height:18px;border-radius:50%;background:var(--c);box-shadow:0 0 12px var(--c)}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:scale(.9)}
@media(max-width:700px){.sys{--sc:.48;height:110vw}.sun{width:70px;height:70px}.sun span{font-size:1.2rem}.pl{--s:22px!important}}
"""
    js = r"""
var c=$('#st'),x=c.getContext('2d'),S=[];function rs(){c.width=innerWidth;c.height=innerHeight}rs();addEventListener('resize',rs);for(var i=0;i<300;i++)S.push([Math.random(),Math.random(),Math.random()*1.4,Math.random()*6]);
loop(function(t){x.clearRect(0,0,c.width,c.height);S.forEach(function(s){x.globalAlpha=.4+.6*Math.abs(Math.sin(t+s[3]));x.fillStyle='#fff';x.fillRect(s[0]*c.width,s[1]*c.height,s[2],s[2])})});
function open(k){$$('.pan').forEach(function(p){p.classList.remove('on')});$('#pp'+k).classList.add('on')}
$$('.pl').forEach(function(b){b.onclick=function(){open(b.dataset.k)}});$$('.x').forEach(function(b){b.onclick=function(){b.parentNode.classList.remove('on')}});
if(!CALM)setTimeout(function(){open(0)},1500);
"""
    return dict(title="Solar System", fonts=["Syncopate:wght@700", "Space Grotesk:wght@400;600"], vars={}, css=css, body=body, js=js)


# 43 ─────────────────────────────────────────── Growing tree
def c43(p):
    X = ex(p)[::-1]
    n = len(X)
    H = 300 + n * 260
    branches, labels = "", ""
    for k, x in enumerate(X):
        y = H - 300 - k * 240
        side = -1 if k % 2 == 0 else 1
        bx = 500 + side * 330
        branches += f'<path class="br" d="M500 {y+80} C {500+side*80} {y+40}, {500+side*200} {y+20}, {bx} {y-30}"/>'
        branches += "".join(f'<circle class="lf" cx="{bx + side*(j*26-40) + (j%2)*14}" cy="{y-40 - (j%3)*22 + (j*13)%17}" r="{14 + (j*7)%9}" style="--d:{j*.08}s"/>' for j in range(9))
        labels += f'<div class="lab {"l" if side<0 else "r"}" style="top:{(y-60)/H*100}%" data-r><small>{e(x["dates"])}</small><h3>{e(x["role"])}</h3><b>{e(x["co"])}</b><ul>{"".join(f"<li>{e(b)}</li>" for b in x["pts"])}</ul></div>'
    roots = "".join(f'<path class="rt" d="M500 {H} C {500 + s*60} {H+60}, {500 + s*160} {H+80}, {500 + s*260} {H+140}"/>' for s in (-1, -.4, .4, 1))
    fruit = "".join(f'<div class="fr" data-r="{k*80}" style="--v:{v}"><span>🍎</span><b>{e(n_)}</b><i>{v}%</i></div>' for k, (n_, v) in enumerate(p["skills"]))
    body = f"""<header class="sky"><div class="sunn"></div><h1>{e(p['name'])}</h1><p>{e(p['title'])} · rooted in {e(p['location'])}</p><p class="sm">{e(p['summary'])}</p><p class="go">Watch the tree grow as you scroll ↓</p></header>
<div class="treew" style="height:{H+200}px"><svg class="tree" viewBox="0 0 1000 {H+200}" preserveAspectRatio="xMidYMax meet"><path class="trunk" id="trunk" d="M500 {H} C 520 {H*0.7}, 470 {H*0.4}, 500 {H*0.08}"/>{branches}{roots}</svg>{labels}
<div class="soil"><div class="rootl"><h3>Roots · Education</h3>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>🌱 {e(a)} ({b})</p>' for a,b in p['certs'])}</div></div></div>
<section class="harvest"><h2 data-r>The Harvest · Skills</h2><div class="frs">{fruit}</div></section>
<section class="seeds"><h2 data-r>Plant a seed · Contact</h2><div class="sd">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><p>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></section>"""
    css = r"""
body{background:#eaf6e4;color:#23361f;font:17px/1.6 'Quicksand',sans-serif;overflow-x:clip}
.sky{min-height:90vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px;background:linear-gradient(#bde7ff,#eaf6e4);position:relative}
.sunn{position:absolute;top:10%;right:15%;width:110px;height:110px;border-radius:50%;background:#ffd95a;box-shadow:0 0 0 20px #ffd95a44,0 0 0 40px #ffd95a22;animation:pl 4s ease-in-out infinite}@keyframes pl{50%{box-shadow:0 0 0 30px #ffd95a44,0 0 0 60px #ffd95a11}}
h1{font:700 clamp(3.4rem,11vw,8rem)/.9 'Amatic SC',cursive;margin:0;color:#2f5d23}.sky p{margin:.3em 0;font-weight:600}.sm{max-width:620px;font-weight:400!important}.go{color:#6a8f5f}
.treew{position:relative;max-width:1100px;margin:auto}
.tree{position:absolute;inset:0;width:100%;height:100%}
.trunk{fill:none;stroke:#6b4423;stroke-width:46;stroke-linecap:round;stroke-dasharray:var(--L,3000);stroke-dashoffset:calc(var(--L,3000) * (1 - var(--g,0)))}
.br{fill:none;stroke:#7a5230;stroke-width:16;stroke-linecap:round;stroke-dasharray:600;stroke-dashoffset:600;transition:stroke-dashoffset 1.2s}
.br.on{stroke-dashoffset:0}.lf{fill:#5fb84a;opacity:.9;transform-box:fill-box;transform-origin:center;transform:scale(0);transition:transform .6s var(--d) cubic-bezier(.3,1.6,.5,1)}.lf:nth-child(3n){fill:#8fd16a}.lf:nth-child(4n){fill:#3e9a3a}.lf.on{transform:scale(1);animation:sway 4s ease-in-out infinite}@keyframes sway{50%{transform:scale(1) translateX(3px) rotate(4deg)}}
.rt{fill:none;stroke:#6b4423;stroke-width:10;stroke-linecap:round;opacity:.8}
.lab{position:absolute;width:min(330px,40%);background:#fffdf3;border-radius:18px;padding:16px 20px;box-shadow:0 10px 30px -10px #23361f55;border:2px solid #cfe7c2}
.lab.l{left:2%}.lab.r{right:2%}.lab small{color:#6a8f5f;font-weight:700}.lab h3{font:700 1.8rem/1 'Amatic SC';margin:.1em 0}.lab b{color:#6b4423}.lab ul{padding-left:18px;margin:6px 0 0;font-size:15px}
.soil{position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(#7a5230,#4a3018);border-radius:30px 30px 0 0;display:flex;justify-content:center;align-items:center}
.rootl{background:#fffdf3ee;border-radius:16px;padding:14px 22px;max-width:520px;font-size:14px}.rootl h3{font:700 1.8rem 'Amatic SC';margin:0}.rootl p{margin:4px 0}
.harvest,.seeds{max-width:1100px;margin:auto;padding:80px 24px;text-align:center}h2{font:700 clamp(2.4rem,6vw,4rem) 'Amatic SC';color:#2f5d23;margin:0 0 30px}
.frs{display:flex;flex-wrap:wrap;justify-content:center;gap:20px}.fr{width:130px;display:flex;flex-direction:column;align-items:center}.fr span{font-size:calc(30px + var(--v) * .4px);filter:drop-shadow(0 6px 4px #0002);transition:transform .6s cubic-bezier(.3,1.8,.5,1)}.fr:hover span{transform:rotate(-12deg) scale(1.1)}
.js .fr:not(.in) span{transform:translateY(-120px) scale(0)}.fr b{font-size:14px}.fr i{color:#c0392b;font-style:normal;font-weight:700}
.sd{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-bottom:20px}.sd a{display:flex;gap:10px;align-items:center;justify-content:center;background:#2f5d23;color:#eaf6e4;padding:14px;border-radius:40px;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.sd a:hover{background:#5fb84a;transform:translateY(-4px)}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:scale(.85)}
html.thumb .br{stroke-dashoffset:0}html.thumb .lf{transform:scale(1)}
@media(max-width:760px){.lab{width:46%;font-size:13px;padding:10px 12px}.lab h3{font-size:1.4rem}.lab ul{display:none}}
"""
    js = r"""
var tw=$('.treew'),tr=$('#trunk'),L=tr.getTotalLength();tr.style.setProperty('--L',L);var BR=$$('.br'),LF=$$('.lf'),G=0;
function up(){var r=tw.getBoundingClientRect();G=Math.max(G,CALM?1:clamp((innerHeight-r.top)/(r.height+innerHeight*.2),0,1));tr.style.setProperty('--g',G);
BR.forEach(function(b,i){if(b.classList.contains('on'))return;var bb=b.getBoundingClientRect();if(CALM||bb.top<innerHeight*.85){b.classList.add('on');for(var j=0;j<9;j++){LF[i*9+j]&&LF[i*9+j].classList.add('on')}}})}
addEventListener('scroll',up);up();
"""
    return dict(title="Growing Tree", fonts=["Amatic SC:wght@700", "Quicksand:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 44 ─────────────────────────────────────────── Mountain climb (altimeter + climber)
def c44(p):
    X = ex(p)[::-1]
    E = ed(p)
    camps = [("Base Camp", "0 m", "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])}</p>" for x in E))]
    for k, x in enumerate(X):
        camps.append((f"Camp {k+1}: {e(x['co'])}", f"{(k+1)*2200} m", f"<p class='rl'>{e(x['role'])} · {e(x['dates'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul>"))
    camps.append(("Summit", "8,848 m", "<div class='flag'>🚩</div>" + "".join(f"<a href='{h}'>{ic(i,16)} {e(l)}</a>" for i, l, h in contacts(p))))
    n = len(camps)
    cs = "".join(f'<section class="camp" data-r><div class="alt">{a}</div><h2>{t}</h2>{c}</section>' for t, a, c in camps)
    body = f"""<div class="mt"><svg viewBox="0 0 400 1000" preserveAspectRatio="none"><path d="M0 1000 L0 900 L60 820 L90 850 L150 700 L190 740 L240 560 L270 600 L300 420 L330 460 L360 260 L380 300 L400 120 L400 1000Z" fill="#2c3e50"/>
<path d="M330 460 L360 260 L380 300 L400 120 L400 230 L380 330 L360 300 L340 440Z" fill="#ecf0f1"/><path id="trail" d="M30 960 L80 860 L150 760 L230 600 L290 470 L350 300 L395 140" fill="none" stroke="#e67e22" stroke-width="3" stroke-dasharray="6 6"/></svg><div class="clm" id="clm">🧗</div></div>
<div class="skyb"></div><div class="snow" id="snow"></div><header class="hd"><p class="ex">EXPEDITION {2026-yrs(p)}–2026</p><h1>{e(p['name'])}</h1><p>{e(p['title'])} · {e(p['location'])}</p><p class="sm">{e(p['summary'])}</p></header>
<div class="alti noprint"><b id="am">0</b><span>m</span></div><main>{cs}
<section class="gear" data-r><h2>Gear Check · Skills</h2>{''.join(f'<div class="g"><span>{e(n_)}</span><div class="o2"><i style="--v:{v}%"></i></div><b>{v}%</b></div>' for n_,v in p['skills'])}<p class="tm">Team languages: {', '.join(e(n_) for n_,_ in p['languages'])} · Certified: {', '.join(e(a) for a,b in p['certs'])}</p></section></main>"""
    css = r"""
body{background:#1e2a44;color:#1e2a44;font:16px/1.6 'Kanit',sans-serif;font-weight:300;overflow-x:clip}
.skyb{position:fixed;inset:0;z-index:-1;background:linear-gradient(#ffecd2 0,#a1c4fd 40%,#4a6fa5 80%,#1e2a44)}.mt{position:fixed;right:0;bottom:0;width:min(45vw,520px);height:100vh;z-index:0;pointer-events:none}.mt svg{width:100%;height:100%}
.clm{position:absolute;font-size:2.4rem;transform:translate(-50%,-80%);transition:left .3s,top .3s;filter:drop-shadow(0 4px 4px #0006)}
.snow{position:fixed;inset:0;pointer-events:none;z-index:1;background-image:radial-gradient(#fff 1.5px,transparent 2px),radial-gradient(#fff 1px,transparent 1.5px);background-size:120px 120px,70px 70px;opacity:var(--sn,0);animation:sn 8s linear infinite}@keyframes sn{to{background-position:30px 120px,-20px 70px}}
.hd{min-height:90vh;display:flex;flex-direction:column;justify-content:center;padding:0 6vw;max-width:760px;position:relative;z-index:2}
.ex{letter-spacing:.4em;font-weight:600;color:#e67e22;margin:0}h1{font:800 clamp(3rem,9vw,7rem)/.9 'Kanit';margin:.1em 0;text-transform:uppercase}.sm{font-size:1.1rem}
.alti{position:fixed;left:20px;bottom:20px;z-index:5;background:#1e2a44;color:#fff;padding:10px 16px;border-radius:12px;font:600 1.6rem 'Kanit';display:flex;gap:4px;align-items:baseline;box-shadow:0 10px 20px #0004}.alti span{font-size:.9rem;color:#e67e22}
main{position:relative;z-index:2;max-width:640px;padding:0 6vw 30vh;margin-left:6vw}
.camp{margin:40vh 0 0;padding:28px 30px;position:relative;background:#ffffffe0;backdrop-filter:blur(8px);border-radius:22px;box-shadow:0 20px 40px -20px #0006}.camp:first-child{margin-top:0}.camp::before{content:"⛺";position:absolute;left:-46px;top:24px;font-size:2rem}
.alt{display:inline-block;background:#e67e22;color:#fff;font-weight:600;padding:2px 12px;border-radius:20px}.camp h2{font:800 2.2rem/1.1 'Kanit';margin:.2em 0;text-transform:uppercase}

.rl{font-weight:600}.camp ul{padding-left:30px!important}
.flag{font-size:4rem;background:none!important;animation:wv 1s ease-in-out infinite alternate;transform-origin:bottom left;display:inline-block}@keyframes wv{to{transform:skewY(-8deg)}}
.camp a{display:flex!important;gap:10px;align-items:center;text-decoration:none;font-weight:600;overflow-wrap:anywhere}.camp a:hover{color:#e67e22}
.gear{margin-top:30vh;background:#ffffffe0;border-radius:20px;padding:26px;color:#1e2a44}.gear h2{font:800 1.8rem 'Kanit';margin:0 0 14px;text-transform:uppercase}
.g{display:grid;grid-template-columns:1fr 140px 48px;gap:10px;align-items:center;margin:8px 0}.o2{height:16px;border-radius:8px;background:#1e2a4422;overflow:hidden}.o2 i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,#3498db,#2ecc71);transition:width 1.2s}
.js .gear:not(.in) .o2 i{width:0}.tm{font-size:14px;margin-top:14px}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:translateX(-40px)}
@media(max-width:760px){.mt{opacity:.35;width:100vw}.camp::before{display:none}.g{grid-template-columns:1fr 48px}.o2{grid-column:1/-1}}
"""
    js = r"""
var tr=$('#trail'),L=tr.getTotalLength(),cl=$('#clm'),sv=$('.mt svg');
function up(){var k=CALM?1:scrollP(),pt=tr.getPointAtLength(L*k),b=sv.getBoundingClientRect();cl.style.left=(pt.x/400*b.width)+'px';cl.style.top=(pt.y/1000*b.height)+'px';$('#am').textContent=Math.round(k*8848).toLocaleString();document.documentElement.style.setProperty('--sn',clamp((k-.5)*2,0,1))}
addEventListener('scroll',up);addEventListener('resize',up);up();
"""
    return dict(title="Mountain Expedition", fonts=["Kanit:wght@300;600;800"], vars={}, css=css, body=body, js=js)


# 45 ─────────────────────────────────────────── Blooming garden
def c45(p):
    X = ex(p)
    cols = ["#ff6b9d", "#ffa94d", "#ffd43b", "#b197fc", "#74c0fc", "#ff8787", "#63e6be", "#f783ac"]
    fl = "".join(f'<div class="flw" data-r="{k*120}" style="--h:{v*2.6}px;--c:{cols[k%8]};--k:{k}"><div class="head">{"".join(f"<i style=--a:{a}deg></i>" for a in range(0,360,45))}<b></b></div><div class="stem"><span class="leaf"></span></div><p><b>{e(n)}</b> {v}%</p></div>' for k, (n, v) in enumerate(p["skills"]))
    pk = "".join(f'<div class="pkt" data-r style="--c:{cols[(k*3)%8]}"><div class="top">SEED PACKET No.{k+1}</div><div class="art">{["🌻","🌷","🌼","🌹"][k%4]}</div><h3>{e(x["role"])}</h3><b>{e(x["co"])}</b><small>Planted {e(x["dates"])} · {e(x["loc"])}</small><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for k, x in enumerate(X))
    body = f"""<div class="bee b1">🐝</div><div class="bee b2">🦋</div><header class="hd"><div class="arch"><h1>{e(p['name'])}</h1><p>{e(p['title'])}'s garden · {e(p['location'])}</p></div><p class="sm">{e(p['summary'])}</p></header>
<section class="bed"><h2 data-r>In full bloom · skills</h2><div class="flws">{fl}</div><div class="grass"></div></section>
<section class="shed"><h2 data-r>Seed packets · experience</h2><div class="pkts">{pk}</div></section>
<section class="gh"><div class="pot" data-r><h2>Greenhouse · learning</h2>{''.join(f'<p>🪴 <b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</p>' for x in ed(p))}{''.join(f'<p>🏵 {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div class="pot" data-r><h2>Visit the garden</h2>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<p>Speaks {', '.join(e(n) for n,_ in p['languages'])} · loves {', '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#fff9ef;color:#3a2e39;font:17px/1.6 'Patrick Hand',cursive;overflow-x:clip}
h1,h2,h3{font-family:'Delius',cursive}
.bee{position:fixed;font-size:1.8rem;z-index:5;pointer-events:none;offset-path:path('M0 0 C 200 -100, 400 100, 600 0 S 1000 -100, 1200 50 S 800 300, 400 200 S -100 100, 0 0');animation:fly 24s linear infinite;top:20%;left:5%}.b2{top:50%;animation-duration:32s;animation-direction:reverse}@keyframes fly{to{offset-distance:100%}}
.hd{min-height:80vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:30px}
.arch{padding:70px 60px 40px;border:10px solid #7cb342;border-bottom:0;border-radius:300px 300px 0 0;background:radial-gradient(circle at 50% 100%,#e8f5e9,#fff9ef 70%);position:relative}
.arch::before{content:"🌸 🌿 🌼 🌿 🌸";position:absolute;top:-28px;left:50%;transform:translateX(-50%);font-size:1.6rem;white-space:nowrap;background:#fff9ef;padding:0 10px}
h1{font-size:clamp(2.8rem,8vw,6rem);line-height:1;margin:0;color:#c2255c}.arch p{margin:.2em 0;font-size:1.3rem}.sm{max-width:620px;font-size:1.25rem}
.bed{position:relative;padding:60px 20px 0;background:linear-gradient(#fff9ef,#e6f4d7)}h2{text-align:center;font-size:clamp(2rem,4vw,3rem);color:#2b8a3e;margin:0 0 30px}
.flws{display:flex;justify-content:center;align-items:flex-end;flex-wrap:wrap;gap:16px;max-width:1100px;margin:auto;min-height:340px}
.flw{width:110px;display:flex;flex-direction:column;align-items:center;text-align:center;font-size:15px}
.stem{width:8px;height:var(--h);background:linear-gradient(#69db7c,#2b8a3e);border-radius:4px;position:relative;transform-origin:bottom;transition:transform 1.2s cubic-bezier(.3,1.2,.5,1)}
.leaf{position:absolute;top:50%;left:6px;width:28px;height:14px;border-radius:0 100% 0 100%;background:#51cf66;transform-origin:left;animation:lv 3s ease-in-out infinite alternate}@keyframes lv{to{transform:rotate(-20deg)}}
.head{position:relative;width:70px;height:70px;margin-bottom:-6px;z-index:1;animation:sw 4s calc(var(--k) * .3s) ease-in-out infinite alternate;transition:transform 1s .9s cubic-bezier(.3,1.8,.5,1)}@keyframes sw{to{rotate:8deg}}
.head i{position:absolute;left:23px;top:0;width:24px;height:38px;border-radius:50%;background:var(--c);transform-origin:50% 35px;transform:rotate(var(--a));opacity:.92}
.head b{position:absolute;left:24px;top:24px;width:22px;height:22px;border-radius:50%;background:#ffd43b;box-shadow:inset 0 0 0 4px #f59f00}
.js .flw:not(.in) .stem{transform:scaleY(0)}.js .flw:not(.in) .head{transform:scale(0) rotate(-180deg)}
.flw p{margin:6px 0 0}.grass{height:60px;background:linear-gradient(#69db7c,#2b8a3e);clip-path:polygon(0 30%,3% 0,6% 30%,9% 5%,12% 30%,15% 0,18% 30%,21% 8%,24% 30%,27% 0,30% 30%,33% 5%,36% 30%,39% 0,42% 30%,45% 8%,48% 30%,51% 0,54% 30%,57% 5%,60% 30%,63% 0,66% 30%,69% 8%,72% 30%,75% 0,78% 30%,81% 5%,84% 30%,87% 0,90% 30%,93% 8%,96% 30%,100% 0,100% 100%,0 100%);margin:0 -20px}
.shed{padding:80px 20px;background:#2b8a3e0d}.pkts{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;max-width:1100px;margin:auto}
.pkt{background:#fff;border:3px solid #3a2e39;border-radius:6px 6px 16px 16px;overflow:hidden;box-shadow:6px 8px 0 #3a2e3922;transform:rotate(var(--r,-1deg));transition:.3s;padding-bottom:16px}.pkt:nth-child(2n){--r:1.5deg}.pkt:hover{transform:rotate(0) translateY(-6px)}
.top{background:var(--c);text-align:center;font:700 14px 'Delius';letter-spacing:.1em;padding:8px;border-bottom:3px dashed #3a2e39}.art{font-size:4rem;text-align:center;background:color-mix(in srgb,var(--c),#fff 70%);margin-bottom:10px}
.pkt h3,.pkt b,.pkt small,.pkt ul{margin:0 16px;display:block}.pkt h3{font-size:1.3rem}.pkt b{color:#c2255c}.pkt small{color:#888}.pkt ul{padding-left:18px;margin-top:6px}
.gh{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;max-width:1100px;margin:auto;padding:80px 20px}
.pot{background:#fff;border-radius:20px;padding:24px;box-shadow:0 10px 30px -10px #2b8a3e55;border-top:10px solid #c2255c}.pot h2{text-align:left;font-size:1.8rem;margin-bottom:10px}
.pot a{display:flex;gap:10px;align-items:center;text-decoration:none;padding:6px 0;font-size:1.15rem;overflow-wrap:anywhere}.pot a:hover{color:#c2255c}
.js [data-r]:not(.flw){transition:opacity .8s,transform .8s}.js [data-r]:not(.flw):not(.in){opacity:0;transform:translateY(30px)}
"""
    return dict(title="Blooming Garden", fonts=["Delius", "Patrick Hand"], vars={}, css=css, body=body, js="")


# 46 ─────────────────────────────────────────── Constellations
def c46(p):
    X = ex(p)
    import math
    cons = ""
    for k, x in enumerate(X):
        pts = [(80 + (j * 97 + k * 31) % 240, 40 + (j * 61 + k * 47) % 200) for j in range(len(x["pts"]) + 3)]
        path = "M" + " L".join(f"{a} {b}" for a, b in pts)
        stars = "".join(f'<circle cx="{a}" cy="{b}" r="{2.5 + (j%3)}" style="--d:{j*.2}s"/>' for j, (a, b) in enumerate(pts))
        cons += f"""<section class="cn" data-r><svg viewBox="0 0 400 280"><path d="{path}" class="ln"/>{stars}<text x="20" y="268">{e(x['co'].upper())}</text></svg><div class="tx"><small>{e(x['dates'])} · {e(x['loc'])}</small><h3>{e(x['role'])}</h3><b>Constellation {e(x['co'])}</b><ul>{''.join(f'<li>✦ {e(b)}</li>' for b in x['pts'])}</ul></div></section>"""
    mags = "".join(f'<div class="mg" data-r="{k*70}"><span class="st" style="--v:{v}"></span><b>{e(n)}</b><small>magnitude {round((100-v)/20,1)}</small></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<canvas id="sky"></canvas><div class="lens" id="lens"></div><header class="hd"><p class="ob">Observatory log · {e(p['location'])}</p><h1>{e(p['name'])}</h1><p class="t">{e(p['title'])}</p><p class="sm">{e(p['summary'])}</p></header>
<main><h2 data-r>Charted constellations</h2>{cons}<h2 data-r>Star catalogue · brightness</h2><div class="mgs">{mags}</div>
<h2 data-r>Academy of the Stars</h2><div class="ac">{''.join(f'<div data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])}</span></div>' for x in ed(p))}{''.join(f'<div data-r><b>☄ {e(a)}</b><span>{b}</span></div>' for a,b in p['certs'])}</div>
<h2 data-r>Send a signal</h2><div class="sig">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><p class="ft">{' · '.join(e(n) for n,_ in p['languages'])} ✦ {' · '.join(e(x) for x in p['interests'])}</p></main>"""
    css = r"""
body{background:#070b1a;color:#dfe6ff;font:16px/1.6 'Marcellus',serif;overflow-x:clip}
#sky{position:fixed;inset:0;width:100%;height:100%;z-index:-1}
.lens{position:fixed;width:220px;height:220px;border-radius:50%;pointer-events:none;z-index:-1;left:var(--x,-300px);top:var(--y,-300px);transform:translate(-50%,-50%);background:radial-gradient(#5a7dff22,transparent 70%);box-shadow:0 0 0 2px #ffffff22,0 0 0 2000px #00000033}
.hd{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px}
.ob{letter-spacing:.3em;text-transform:uppercase;font-size:12px;color:#9fb1ff}h1{font:400 clamp(3rem,10vw,7.4rem)/1 'Marcellus SC','Marcellus',serif;margin:.1em 0;color:#fff;text-shadow:0 0 30px #7f9cff}
.t{font-size:1.3rem;color:#ffd98e}.sm{max-width:640px;color:#b8c3ee}
main{max-width:1050px;margin:auto;padding:0 24px 100px}h2{font:400 clamp(1.8rem,4vw,2.8rem) 'Marcellus SC','Marcellus';text-align:center;margin:110px 0 40px;color:#fff}
.cn{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center;margin-bottom:60px}.cn:nth-of-type(even) svg{order:2}
.cn svg{width:100%;background:radial-gradient(circle,#1a2350,transparent 70%);border-radius:50%}
.ln{fill:none;stroke:#9fb1ff;stroke-width:1.2;stroke-dasharray:1200;stroke-dashoffset:1200;transition:stroke-dashoffset 2.4s ease}.cn.in .ln{stroke-dashoffset:0}
.cn circle{fill:#fff;filter:drop-shadow(0 0 4px #fff) drop-shadow(0 0 10px #9fb1ff);animation:tw 2s var(--d) ease-in-out infinite alternate}@keyframes tw{to{opacity:.4}}
.cn text{fill:#ffd98e;font:400 13px 'Marcellus';letter-spacing:.3em}
.tx small{color:#9fb1ff}.tx h3{font:400 1.8rem 'Marcellus';margin:.1em 0;color:#fff}.tx b{color:#ffd98e;font-weight:400}.tx ul{list-style:none;padding:0}.tx li{margin:6px 0}
.mgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:24px;text-align:center}
.st{display:block;margin:0 auto 14px;width:calc(var(--v) * .5px);height:calc(var(--v) * .5px);background:radial-gradient(circle,#fff 10%,#ffd98e 30%,transparent 70%);position:relative;animation:pl 3s ease-in-out infinite}
.st::before,.st::after{content:"";position:absolute;left:50%;top:-30%;bottom:-30%;width:2px;margin-left:-1px;background:linear-gradient(transparent,#fff,transparent)}.st::after{transform:rotate(90deg)}@keyframes pl{50%{transform:scale(.8) rotate(20deg)}}
.mg b{display:block}.mg small{color:#9fb1ff}
.ac{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px}.ac div{border:1px solid #9fb1ff44;border-radius:12px;padding:18px;display:flex;flex-direction:column;background:#0d1430aa}.ac span{color:#9fb1ff;font-size:14px}
.sig{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.sig a{display:flex;gap:10px;align-items:center;padding:16px;border:1px solid #ffd98e66;border-radius:40px;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.sig a:hover{background:#ffd98e;color:#070b1a;box-shadow:0 0 30px #ffd98e}
.ft{text-align:center;color:#9fb1ff;margin-top:50px}
.js [data-r]{transition:opacity 1.2s,filter 1.2s}.js [data-r]:not(.in){opacity:0;filter:blur(10px)}
@media(max-width:760px){.cn{grid-template-columns:1fr}.cn:nth-of-type(even) svg{order:0}}
"""
    js = r"""
var c=$('#sky'),x=c.getContext('2d'),S=[],M=[];function rs(){c.width=innerWidth;c.height=innerHeight}rs();addEventListener('resize',rs);for(var i=0;i<400;i++)S.push([Math.random(),Math.random(),Math.random()*1.6,Math.random()*6]);
loop(function(t){var W=c.width,H=c.height;x.clearRect(0,0,W,H);var g=x.createLinearGradient(0,H,W,0);g.addColorStop(0,'#070b1a');g.addColorStop(.5,'#151c44');g.addColorStop(1,'#070b1a');x.fillStyle=g;x.fillRect(0,0,W,H);
var o=scrollY*.05;S.forEach(function(s){x.globalAlpha=.3+.7*Math.abs(Math.sin(t*.8+s[3]));x.fillStyle='#fff';x.fillRect(s[0]*W,(s[1]*H-o*s[2]+H*10)%H,s[2],s[2])});x.globalAlpha=1;
if(Math.random()<.008)M.push({x:Math.random()*W,y:Math.random()*H*.5,l:1});M=M.filter(function(m){m.x+=9;m.y+=4;m.l-=.02;x.strokeStyle='rgba(255,255,255,'+m.l+')';x.beginPath();x.moveTo(m.x,m.y);x.lineTo(m.x-60,m.y-27);x.stroke();return m.l>0})});
addEventListener('pointermove',function(ev){$('#lens').style.setProperty('--x',ev.clientX+'px');$('#lens').style.setProperty('--y',ev.clientY+'px')});
"""
    return dict(title="Constellations", fonts=["Marcellus", "Marcellus SC"], vars={}, css=css, body=body, js=js)


# 47 ─────────────────────────────────────────── Earth strata (dig down through years)
def c47(p):
    X = ex(p)
    cols = ["#c8a165", "#a9744f", "#8a5a3b", "#6d4530", "#563525", "#3e261b"]
    layers = [("TOPSOIL", "Present day", f"<p class='lead'>{e(p['summary'])}</p>")]
    layers += [(f"{x['y0']}–{x['y1'] if x['y1']<2026 else 'NOW'}", e(x["co"]), f"<h3>{e(x['role'])}</h3><p>{e(x['loc'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul>") for x in X]
    layers += [("BEDROCK", "Education", "".join(f"<p><b>{e(x['deg'])}</b> — {e(x['sch'])}, {e(x['dates'])}</p>" for x in ed(p)) + "".join(f"<p>💎 {e(a)} ({b})</p>" for a, b in p["certs"]))]
    fossils = ["🦴", "🐚", "🦕", "💎", "🪨", "🦖"]
    ls = "".join(f'<section class="lay" style="--c:{cols[k%6]}" data-r><div class="age">{a}</div><div class="cnt"><h2>{b}</h2>{c}</div><span class="fos" style="left:{(k*37)%80+10}%">{fossils[k%6]}</span></section>' for k, (a, b, c) in enumerate(layers))
    gems = "".join(f'<div class="gem" data-r="{k*60}" style="--h:{(k*45)%360};--v:{v}"><i></i><b>{e(n)}</b><span>{v} carats</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<header class="surf"><div class="grass"></div><h1>{e(p['name'])}</h1><p>{e(p['title'])} · dig into {yrs(p)} years of layers</p><div class="drill" id="dr">⛏</div></header>
<div class="depth noprint"><span id="dp">0</span> m</div>{ls}<section class="mine"><h2 data-r>Gem deposits · skills</h2><div class="gems">{gems}</div></section>
<section class="core"><div class="glow"></div><h2 data-r>The Core · Contact</h2><div class="cts">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><p>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></section>"""
    css = r"""
body{background:#2a1810;color:#fff4e6;font:16px/1.6 'Rubik',sans-serif;overflow-x:clip}
.surf{height:80vh;background:linear-gradient(#8ecae6,#d4f1f9 80%);color:#2a1810;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;position:relative}
h1{font:400 clamp(2.4rem,8vw,6rem)/1 'Rubik Mono One',monospace;margin:0}.surf p{font-weight:600}
.grass{position:absolute;left:0;right:0;bottom:0;height:40px;background:linear-gradient(#52b788,#2d6a4f)}
.drill{position:absolute;bottom:20px;font-size:3rem;animation:dg .3s ease-in-out infinite alternate}@keyframes dg{to{transform:translateY(8px) rotate(-12deg)}}
.depth{position:fixed;left:16px;top:50%;z-index:5;background:#000a;padding:8px 12px;border-radius:10px;font:400 1rem 'Rubik Mono One';writing-mode:vertical-rl;transform:translateY(-50%) rotate(180deg)}
.lay{position:relative;min-height:60vh;background:var(--c);padding:60px 6vw 60px 18vw;display:grid;grid-template-columns:200px 1fr;gap:30px;overflow:hidden;
background-image:radial-gradient(#0000001f 2px,transparent 3px),radial-gradient(#ffffff14 1.5px,transparent 2px);background-size:26px 26px,40px 40px;background-position:0 0,13px 9px}
.lay::before{content:"";position:absolute;left:0;right:0;top:-1px;height:30px;background:var(--c);clip-path:polygon(0 0,5% 60%,12% 20%,20% 70%,28% 10%,36% 60%,44% 25%,52% 80%,60% 20%,68% 55%,76% 15%,84% 65%,92% 30%,100% 50%,100% 0)}
.age{font:400 1.2rem 'Rubik Mono One';color:#ffffffcc;border-left:4px solid #fff4e6;padding-left:12px;align-self:start}
.cnt h2{font:400 clamp(1.4rem,3vw,2.2rem) 'Rubik Mono One';margin:0}.cnt h3{margin:.3em 0 0;font-weight:700}.cnt ul{padding-left:18px}.lead{font-size:1.25rem;max-width:700px}
.fos{position:absolute;bottom:20px;font-size:3rem;opacity:.35;transform:rotate(-20deg);transition:opacity .4s,transform .4s;cursor:pointer}.fos:hover{opacity:1;transform:rotate(0) scale(1.3)}
.js .lay[data-r] .cnt{transition:opacity .8s,transform .8s}.js .lay:not(.in) .cnt{opacity:0;transform:translateY(40px)}
.mine{background:#1c0f0a;padding:80px 6vw;text-align:center}.mine h2,.core h2{font:400 clamp(1.4rem,4vw,2.6rem) 'Rubik Mono One';margin:0 0 40px}
.gems{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:24px}
.gem i{display:block;width:calc(30px + var(--v) * .5px);aspect-ratio:1;margin:0 auto 12px;background:linear-gradient(135deg,hsl(var(--h),90%,80%),hsl(var(--h),90%,50%) 50%,hsl(var(--h),90%,30%));clip-path:polygon(50% 0,100% 38%,82% 100%,18% 100%,0 38%);filter:drop-shadow(0 0 10px hsl(var(--h),90%,60%));animation:sh 3s ease-in-out infinite}
@keyframes sh{50%{filter:drop-shadow(0 0 24px hsl(var(--h),90%,60%)) brightness(1.3)}}.gem b{display:block}.gem span{color:#d9a679;font-size:13px}
.js .gem:not(.in) i{transform:scale(0) rotate(90deg)}.gem i{transition:transform .8s cubic-bezier(.3,1.6,.5,1)}
.core{position:relative;min-height:90vh;background:radial-gradient(circle at 50% 70%,#ff8c00,#c1121f 30%,#3d0c02 70%);padding:80px 6vw;text-align:center;overflow:hidden}
.glow{position:absolute;left:50%;bottom:-200px;width:600px;height:600px;margin-left:-300px;border-radius:50%;background:radial-gradient(#fff3b0,#ffb703 30%,transparent 70%);animation:pu 3s ease-in-out infinite;opacity:.8}@keyframes pu{50%{transform:scale(1.15)}}
.cts{position:relative;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;max-width:1000px;margin:0 auto 30px}.cts a{display:flex;gap:10px;align-items:center;justify-content:center;padding:16px;border:2px solid #fff4e6;border-radius:12px;text-decoration:none;background:#0004;overflow-wrap:anywhere;transition:.3s}.cts a:hover{background:#fff4e6;color:#c1121f}
.core p{position:relative}
.js [data-r]:not(.lay){transition:opacity .7s,transform .7s}.js [data-r]:not(.lay):not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:700px){.lay{grid-template-columns:1fr;padding:50px 20px 50px 50px}}
"""
    js = r"""addEventListener('scroll',function(){$('#dp').textContent=Math.round(scrollP()*YRS*120)});""".replace("YRS", str(yrs(p)))
    return dict(title="Earth Strata", fonts=["Rubik Mono One", "Rubik:wght@400;700"], vars={}, css=css, body=body, js=js)


# 48 ─────────────────────────────────────────── Four seasons
def c48(p):
    X = ex(p)
    seasons = [("spring", "Spring", "🌸", "Where it began", "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>🌱 {e(a)} ({b})</p>" for a, b in p["certs"])),
               ("summer", "Summer", "☀️", "In full swing", "".join(f"<div class='j'><small>{e(x['dates'])}</small><h3>{e(x['role'])}</h3><b>{e(x['co'])} · {e(x['loc'])}</b><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div>" for x in X)),
               ("autumn", "Autumn", "🍂", "The harvest of skills", "<div class='sk'>" + "".join(f"<div><span>{e(n)}</span><i style='--v:{v}%'></i><b>{v}</b></div>" for n, v in p["skills"]) + "</div>"),
               ("winter", "Winter", "❄️", "Come in from the cold", "".join(f"<a href='{h}'>{ic(i)} {e(l)}</a>" for i, l, h in contacts(p)) + f"<p class='fr'>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p>")]
    ss = "".join(f'<section class="ss {k}" data-s="{k}"><div class="in2" data-r><div class="em">{ico}</div><p class="sn">{t}</p><h2>{sub}</h2>{c}</div></section>' for k, t, ico, sub, c in seasons)
    body = f"""<canvas id="fx"></canvas><div class="bg" id="bg"></div><header class="hd"><h1>{e(first(p))}<em>{e(last(p))}</em></h1><p>{e(p['title'])} · a career in four seasons</p><p class="sm">{e(p['summary'])}</p></header>{ss}"""
    css = r"""
body{color:#1f2421;font:17px/1.65 'Mulish',sans-serif;overflow-x:clip}
.bg{position:fixed;inset:0;z-index:-2;background:var(--g,linear-gradient(#fde2e4,#e2ece9));transition:background 1.2s}
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.hd{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px}
h1{font:400 clamp(3.6rem,12vw,10rem)/.85 'Gloock',serif;margin:0}h1 em{display:block;font-style:italic;color:#c9184a}.hd p{font-size:1.2rem;margin:.3em 0}.sm{max-width:620px;font-size:1.05rem!important}
.ss{min-height:110vh;display:flex;align-items:center;justify-content:center;padding:80px 20px}
.in2{max-width:760px;width:100%;background:#ffffffb8;backdrop-filter:blur(10px);border-radius:30px;padding:40px;box-shadow:0 30px 60px -30px #0004}
.em{font-size:4rem;animation:bb 3s ease-in-out infinite}@keyframes bb{50%{transform:translateY(-10px) rotate(8deg)}}.sn{text-transform:uppercase;letter-spacing:.4em;font-weight:800;margin:0;color:var(--a)}
.in2 h2{font:400 clamp(2rem,5vw,3.4rem)/1.05 'Gloock';margin:.1em 0 .5em}
.spring{--a:#c9184a}.summer{--a:#e85d04}.autumn{--a:#9c4a1a}.winter{--a:#1d4e89}
.j{padding:12px 0;border-top:1px solid #0001}.j small{color:var(--a);font-weight:800}.j h3{margin:0;font:400 1.6rem 'Gloock'}.j ul{padding-left:18px;margin:6px 0 0}
.sk{display:grid;gap:10px}.sk div{display:grid;grid-template-columns:180px 1fr 36px;gap:12px;align-items:center}.sk i{height:12px;border-radius:6px;background:linear-gradient(90deg,#e85d04,#9c4a1a) 0/var(--v) 100% no-repeat,#0001;transition:background-size 1.2s}
.js .in2:not(.in) .sk i{background-size:0 100%}
.winter a{display:flex;gap:12px;align-items:center;padding:12px 16px;margin:8px 0;background:#1d4e8911;border-radius:14px;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.winter a:hover{background:#1d4e89;color:#fff}.fr{color:#555}
.js [data-r]{transition:opacity 1s,transform 1s}.js [data-r]:not(.in){opacity:0;transform:translateY(60px) rotate(-2deg)}
@media(max-width:640px){.in2{padding:26px}.sk div{grid-template-columns:1fr 36px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var G={spring:'linear-gradient(#fde2e4,#e2ece9)',summer:'linear-gradient(#ffe8a3,#9be7ff)',autumn:'linear-gradient(#f6bd60,#f28482)',winter:'linear-gradient(#cfe0f3,#f8fbff)'},cur='spring';
var c=$('#fx'),x=c.getContext('2d'),P=[];function rs(){c.width=innerWidth;c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<70;i++)P.push({x:Math.random()*2000,y:Math.random()*1200,s:4+Math.random()*8,v:.5+Math.random()*1.5,r:Math.random()*6,w:Math.random()*6});
function sec(){var s=$$('.ss').filter(function(q){return q.getBoundingClientRect().top<innerHeight*.5}).pop();cur=s?s.dataset.s:'spring';$('#bg').style.setProperty('--g',G[cur])}addEventListener('scroll',sec);sec();
loop(function(t){var W=c.width,H=c.height;x.clearRect(0,0,W,H);P.forEach(function(p){p.y+=cur==='summer'?-p.v*.4:p.v;p.r+=.02;var px=(p.x+Math.sin(t+p.w)*30)%W;if(p.y>H+20)p.y=-20;if(p.y<-20)p.y=H+20;x.save();x.translate(px,p.y);x.rotate(p.r);
if(cur==='spring'){x.fillStyle='#ffb3c6';x.beginPath();x.ellipse(0,0,p.s,p.s/2,0,0,7);x.fill()}else if(cur==='summer'){x.fillStyle='rgba(255,220,100,.6)';x.beginPath();x.arc(0,0,p.s/3,0,7);x.fill()}
else if(cur==='autumn'){x.fillStyle=['#d00000','#e85d04','#ffba08'][p.s|0%3];x.beginPath();x.moveTo(0,-p.s);x.quadraticCurveTo(p.s,0,0,p.s);x.quadraticCurveTo(-p.s,0,0,-p.s);x.fill()}else{x.fillStyle='#fff';x.beginPath();x.arc(0,0,p.s/2.5,0,7);x.fill()}x.restore()})});
"""
    return dict(title="Four Seasons", fonts=["Gloock", "Mulish:wght@400;800"], vars={}, css=css, body=body, js=js)


# 49 ─────────────────────────────────────────── Road-trip postcards
def c49(p):
    X = ex(p)[::-1]
    cards = "".join(f"""<div class="pc" data-r style="--r:{[-4,3,-2,4][k%4]}deg"><div class="inn"><div class="front" style="--h:{(k*67+20)%360}"><span class="gr">Greetings from</span><b>{e(x['loc'].split(',')[0])}</b><em>{x['y0']}</em></div>
<div class="back"><div class="msg"><p class="hi">Dear future team,</p><p>Spent {x['n']} year{'s' if x['n']!=1 else ''} at <b>{e(x['co'])}</b> as {e(x['role'])}. {' '.join(e(b) for b in x['pts'])}</p><p class="sg">— {e(first(p))}</p></div><div class="addr"><div class="stamp">{x['y0']}</div><div class="pm">{e(x['dates'])}</div><p>{e(x['co'])}<br>{e(x['loc'])}</p></div></div></div></div>""" for k, x in enumerate(X))
    body = f"""<header class="hd"><div class="van" id="van">🚐</div><div class="road"></div><h1>{e(p['name'])}</h1><p class="t">{e(p['title'])} · the road so far</p><p class="sm">{e(p['summary'])}</p></header>
<section><h2 data-r>Postcards from the road</h2><p class="hint" data-r>tap a postcard to flip it</p><div class="pcs">{cards}</div></section>
<section class="two"><div class="note" data-r><h2>Packing list · skills</h2>{''.join(f'<label><input type="checkbox" checked> {e(n)} <i>{"★"*(v//20)}</i></label>' for n,v in p['skills'])}</div>
<div class="note n2" data-r><h2>Souvenirs</h2>{''.join(f'<p>🎓 {e(x["deg"])} — {e(x["sch"])} ({e(x["dates"])})</p>' for x in ed(p))}{''.join(f'<p>🏅 {e(a)} ({b})</p>' for a,b in p['certs'])}<p>🗣 {', '.join(e(n) for n,_ in p['languages'])}</p><p>🎒 {', '.join(e(x) for x in p['interests'])}</p></div></section>
<section class="last"><h2 data-r>Next stop: your company?</h2><div class="tix">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section>"""
    css = r"""
body{background:#f4e9d8;color:#33261d;font:18px/1.5 'Kalam',cursive;overflow-x:clip;background-image:radial-gradient(#d9c3a2 1px,transparent 1.5px);background-size:22px 22px}
.hd{min-height:95vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;position:relative;padding:20px;overflow:hidden}
.road{position:absolute;left:0;right:0;bottom:12%;height:70px;background:#3d3d3d;border-top:6px solid #c9b18a}.road::after{content:"";position:absolute;left:0;right:0;top:32px;height:6px;background:repeating-linear-gradient(90deg,#f4e9d8 0 40px,transparent 40px 80px);animation:rd .8s linear infinite}@keyframes rd{to{background-position:-80px 0}}
.van{position:absolute;bottom:calc(12% + 50px);left:var(--vx,10%);font-size:4rem;transform:scaleX(-1);animation:bp .4s ease-in-out infinite alternate;z-index:2}@keyframes bp{to{margin-bottom:4px}}
h1{font:400 clamp(3rem,10vw,7.4rem)/.9 'Permanent Marker',cursive;margin:0;color:#e63946;transform:rotate(-3deg);text-shadow:4px 4px 0 #f4a261}
.t{font-size:1.4rem}.sm{max-width:640px}
section{max-width:1150px;margin:auto;padding:60px 20px}h2{font:400 clamp(2rem,5vw,3.2rem) 'Permanent Marker';text-align:center;margin:0}.hint{text-align:center;color:#8a6f55;margin:0 0 30px}
.pcs{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:34px}
.pc{perspective:1200px;aspect-ratio:3/2;cursor:pointer;transform:rotate(var(--r))}.inn{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,1.2,.5,1)}.pc.f .inn{transform:rotateY(180deg)}
.pc:hover{z-index:2}.front,.back{position:absolute;inset:0;backface-visibility:hidden;box-shadow:0 14px 30px -8px #0006;border:10px solid #fff}
.front{background:linear-gradient(160deg,hsl(var(--h),70%,65%),hsl(calc(var(--h) + 40),70%,45%));display:flex;flex-direction:column;justify-content:center;align-items:center;color:#fff;position:relative;overflow:hidden}
.front::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 75% 25%,#fff8 0 12%,transparent 13%),linear-gradient(transparent 62%,#0003 62%);}
.gr{font:400 1.2rem 'Kalam';position:relative}.front b{font:400 clamp(2rem,5vw,3.4rem)/1 'Permanent Marker';text-shadow:3px 3px 0 #0005;position:relative;text-align:center}.front em{position:absolute;bottom:10px;right:14px;font-style:normal}
.back{transform:rotateY(180deg);background:#fffdf6;display:grid;grid-template-columns:1.4fr 1fr;gap:12px;padding:14px;font-size:14px;line-height:1.35}
.msg{border-right:1px solid #ccc;padding-right:10px;overflow:auto}.hi{margin:0;font-weight:700}.sg{text-align:right;font-weight:700}
.addr{position:relative;padding-top:70px}.addr p{border-bottom:1px solid #ccc;line-height:2}.stamp{position:absolute;top:0;right:0;width:56px;height:66px;background:#e63946;color:#fff;display:grid;place-items:center;font:400 .9rem 'Permanent Marker';outline:3px dotted #fff;outline-offset:-6px}
.pm{position:absolute;top:16px;right:40px;border:2px solid #33261d88;border-radius:50%;width:70px;height:70px;display:grid;place-items:center;font-size:10px;text-align:center;transform:rotate(-15deg);color:#33261d99}
.two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.note{background:#fffbe0;padding:24px;box-shadow:0 10px 20px -6px #0004;transform:rotate(-1deg);background-image:repeating-linear-gradient(transparent 0 29px,#a6c8e0 29px 30px)}.n2{transform:rotate(1.2deg);background-color:#e8f6ff}
.note h2{font-size:1.8rem;text-align:left;margin-bottom:10px}.note label{display:block}.note input{accent-color:#e63946}.note i{color:#f4a261;font-style:normal}.note p{margin:4px 0}
.tix{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin-top:30px}.tix a{display:flex;gap:10px;align-items:center;background:#e63946;color:#fff;padding:14px 18px;text-decoration:none;border-radius:4px;-webkit-mask:radial-gradient(circle 8px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 8px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat;overflow-wrap:anywhere;transition:.3s}.tix a:hover{background:#2a9d8f;transform:rotate(-2deg)}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:translateY(60px) rotate(8deg)}
@media(max-width:700px){.two{grid-template-columns:1fr}.pcs{grid-template-columns:1fr}.back{grid-template-columns:1fr;font-size:12px}.addr{display:none}}
"""
    js = r"""
$$('.pc').forEach(function(c){c.onclick=function(){c.classList.toggle('f')}});
addEventListener('scroll',function(){$('#van').style.setProperty('--vx',(10+Math.min(80,scrollY/8))+'%')});
$$('.pc').forEach(function(c,i){onView(c,function(){if(!CALM)setTimeout(function(){c.classList.add('f');setTimeout(function(){c.classList.remove('f')},1800)},700+i*300)},.6)});
"""
    return dict(title="Road Trip Postcards", fonts=["Permanent Marker", "Kalam:wght@400;700"], vars={}, css=css, body=body, js=js)


# 50 ─────────────────────────────────────────── 70s lava lamp
def c50(p):
    X = ex(p)
    body = f"""<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="18"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 30 -12"/></filter></svg>
<div class="lamp noprint"><div class="cap"></div><div class="glass"><div class="goo">{''.join(f'<i style="--s:{60+k*14}px;--x:{(k*23)%70}%;--t:{9+k*2.3}s;--d:-{k*1.7}s"></i>' for k in range(9))}</div></div><div class="base"></div></div>
<main><header class="hd"><p class="gr">groovy · since {2026-yrs(p)}</p><h1>{e(first(p))}<br>{e(last(p))}</h1><p class="t">{e(p['title'])}</p><p class="sm">{e(p['summary'])}</p></header>
<section><h2 data-r>Far-out gigs</h2>{''.join(f'<article class="gig" data-r><div class="yr">{x["y0"]}</div><div><h3>{e(x["role"])}</h3><b>{e(x["co"])} · {e(x["loc"])} · {e(x["dates"])}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div></article>' for x in X)}</section>
<section><h2 data-r>Good vibes</h2><div class="vibes">{''.join(f'<div class="vb" data-r style="--v:{v};--c:{["#ff6b35","#f7c59f","#efa00b","#d65108","#7a306c","#ff8c42","#c2185b","#ffb627"][k%8]}"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42"/><circle cx="50" cy="50" r="42" class="f"/></svg><b>{v}</b><span>{e(n)}</span></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="two"><div class="blk" data-r><h2>School daze</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>☮ {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div class="blk" data-r><h2>Rap with me</h2>{''.join(f'<a href="{h}">{ic(i,18)} {e(l)}</a>' for i,l,h in contacts(p))}<p>☮ {' · '.join(e(n) for n,_ in p['languages'])} ✿ {' · '.join(e(x) for x in p['interests'])}</p></div></section></main>"""
    css = r"""
body{background:#2b0f3a;color:#fde8c9;font:17px/1.6 'Hanken Grotesk',sans-serif;overflow-x:clip;background-image:repeating-radial-gradient(circle at 0 100%,#3d1450 0 40px,#2b0f3a 40px 80px)}
.lamp{position:fixed;right:4vw;bottom:0;width:min(220px,26vw);height:88vh;z-index:0;display:flex;flex-direction:column;align-items:center}
.cap{width:40%;height:8%;background:linear-gradient(90deg,#8a8a8a,#eee,#8a8a8a);clip-path:polygon(20% 0,80% 0,100% 100%,0 100%)}
.glass{position:relative;width:100%;flex:1;clip-path:polygon(30% 0,70% 0,100% 82%,85% 100%,15% 100%,0 82%);background:linear-gradient(#ff8c42,#d62828);overflow:hidden;box-shadow:inset 0 0 40px #fff6}
.goo{position:absolute;inset:0;filter:url(#goo)}.goo i{position:absolute;left:var(--x);bottom:-20%;width:var(--s);height:var(--s);border-radius:50%;background:#ffd23f;animation:lava var(--t) var(--d) ease-in-out infinite}
@keyframes lava{0%,100%{transform:translateY(0)}50%{transform:translateY(-68vh) scale(.8)}}
.base{width:80%;height:16%;background:linear-gradient(90deg,#6a6a6a,#ddd,#6a6a6a);clip-path:polygon(15% 0,85% 0,100% 100%,0 100%)}
main{position:relative;z-index:1;max-width:820px;padding:0 5vw 80px;margin-right:min(30vw,300px)}
.hd{min-height:100vh;display:flex;flex-direction:column;justify-content:center}
.gr{font:400 1.3rem 'Shrikhand',cursive;color:#ffb627;margin:0}
h1{font:400 clamp(3.6rem,11vw,8.4rem)/.85 'Shrikhand',cursive;margin:.1em 0;color:#ff6b35;text-shadow:5px 5px 0 #ffb627,10px 10px 0 #c2185b,15px 15px 0 #7a306c}
.js h1{animation:wob 4s ease-in-out infinite}@keyframes wob{50%{transform:skewX(-6deg) scaleY(1.04)}}
.t{font:700 1.4rem 'Hanken Grotesk';color:#ffb627}.sm{max-width:560px}
h2{font:400 clamp(2rem,5vw,3.4rem) 'Shrikhand';color:#ffb627;margin:80px 0 30px}
.gig{display:grid;grid-template-columns:120px 1fr;gap:24px;align-items:start;padding:26px;margin-bottom:22px;background:#ff6b35;color:#2b0f3a;border-radius:60px 20px 60px 20px;box-shadow:10px 10px 0 #7a306c}
.gig:nth-child(odd){background:#ffb627;border-radius:20px 60px 20px 60px}
.yr{font:400 2.6rem 'Shrikhand';line-height:1}.gig h3{margin:0;font-size:1.4rem}.gig ul{padding-left:18px;margin:6px 0 0}
.vibes{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:20px}.vb{position:relative;text-align:center}
.vb svg{width:100%;transform:rotate(-90deg)}.vb circle{fill:none;stroke:#ffffff1a;stroke-width:12}.vb .f{stroke:var(--c);stroke-linecap:round;stroke-dasharray:264;stroke-dashoffset:calc(264 - 2.64 * var(--v));transition:stroke-dashoffset 1.6s cubic-bezier(.3,1.3,.5,1)}
.js .vb:not(.in) .f{stroke-dashoffset:264}.vb b{position:absolute;top:30%;left:0;right:0;font:400 1.8rem 'Shrikhand'}.vb span{font-weight:700;font-size:14px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px}.blk{background:#fde8c9;color:#2b0f3a;padding:26px;border-radius:30px}.blk h2{margin:0 0 10px;font-size:2rem;color:#c2185b}
.blk a{display:flex;gap:10px;align-items:center;font-weight:700;text-decoration:none;padding:6px 0;overflow-wrap:anywhere}.blk a:hover{color:#ff6b35}
.js [data-r]{transition:opacity .8s,transform .8s cubic-bezier(.3,1.4,.5,1)}.js [data-r]:not(.in){opacity:0;transform:scale(.8) rotate(-4deg)}
@media(max-width:760px){main{margin-right:0}.lamp{opacity:.35}.two{grid-template-columns:1fr}.gig{grid-template-columns:1fr}}
"""
    return dict(title="Lava Lamp 70s", fonts=["Shrikhand", "Hanken Grotesk:wght@400;700"], vars={}, css=css, body=body, js="")


CONCEPTS = [c41, c42, c43, c44, c45, c46, c47, c48, c49, c50]
