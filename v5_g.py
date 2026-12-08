"""v5 batch G (61-70): interaction mechanics."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


def _sections(p):
    """Shared content blocks (HTML only) - each concept styles them its own way."""
    X = ex(p)
    return dict(
        about=f"<p class='lead'>{e(p['summary'])}</p><p class='mu'>{e(p['title'])} · {e(p['location'])} · {yrs(p)} years</p>",
        exp="".join(f"<div class='job'><small>{e(x['dates'])}</small><h3>{e(x['role'])}</h3><b>{e(x['co'])} · {e(x['loc'])}</b><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul></div>" for x in X),
        skills="".join(f"<div class='sk'><span>{e(n)}</span><i style='--v:{v}%'></i><b>{v}</b></div>" for n, v in p["skills"]),
        edu="".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>✦ {e(a)} ({b})</p>" for a, b in p["certs"]),
        extra="".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p>{' · '.join(e(n) for n,_ in p['languages'])}</p><p>{' · '.join(e(x) for x in p['interests'])}</p>",
        contact="".join(f"<a href='{h}'>{ic(i,18)} <span>{e(l)}</span></a>" for i, l, h in contacts(p)),
    )


# 61 ─────────────────────────────────────────── Horizontal scroll track
def c61(p):
    S = _sections(p)
    X = ex(p)
    panels = [("01", "Hello", f"<h1>{e(p['name'])}</h1>{S['about']}", "#ff5d73"), ("02", "Experience", S["exp"], "#ffd23f"), ("03", "Skills", S["skills"], "#3bceac"),
              ("04", "Education", S["edu"], "#0ead69"), ("05", "Projects & more", S["extra"], "#540d6e"), ("06", "Contact", S["contact"], "#ee4266")]
    n = len(panels)
    pn = "".join(f'<section class="pn" style="--c:{c}"><div class="num">{k}</div><div class="in"><h2>{t}</h2>{h}</div></section>' for k, t, h, c in panels)
    body = f"""<div class="hz" id="hz" style="height:{n*100}vh"><div class="stick"><div class="track" id="tr">{pn}</div><div class="prog"><i id="pg"></i></div><div class="dots">{''.join(f'<span>{k}</span>' for k,_,_,_ in panels)}</div></div></div>"""
    css = r"""
body{background:#111;color:#111;font:16px/1.55 'Be Vietnam Pro',sans-serif;overflow-x:clip}
.stick{position:sticky;top:0;height:100vh;overflow:hidden}
.track{display:flex;height:100%;width:calc(var(--n) * 100vw);transform:translateX(calc(var(--p,0) * -1 * (var(--n) - 1) * 100vw));will-change:transform}
.pn{width:100vw;height:100%;flex:none;background:var(--c);display:grid;grid-template-columns:30vw 1fr;align-items:center;padding:6vw;gap:4vw;position:relative;overflow:hidden}
.pn:nth-child(5){color:#f6f1ff}
.num{font:400 clamp(8rem,26vw,24rem)/.8 'Krona One',sans-serif;opacity:.18;transform:translateX(calc((var(--p,0) * 100vw * (var(--n) - 1) - var(--i) * 100vw) * .3));letter-spacing:-.06em}
.in{max-height:80vh;overflow:auto;scrollbar-width:none}
h1{font:400 clamp(2.2rem,5vw,4.6rem)/1 'Krona One';margin:0 0 20px}h2{font:400 clamp(1.4rem,3vw,2.6rem) 'Krona One';margin:0 0 20px;text-transform:uppercase}
.lead{font-size:1.3rem;max-width:640px}.mu{opacity:.75}
.job{padding:12px 0;border-top:2px solid currentColor}.job h3{margin:0;font-size:1.3rem}.job ul{margin:6px 0 0;padding-left:18px}
.sk{display:grid;grid-template-columns:200px 1fr 40px;gap:12px;align-items:center;margin:10px 0;font-weight:600}.sk i{height:16px;border:2px solid #111;border-radius:10px;background:linear-gradient(90deg,#111 var(--v),transparent var(--v))}
.in a{display:flex;gap:12px;align-items:center;font:400 clamp(1rem,2.4vw,1.8rem) 'Krona One';padding:12px 0;border-bottom:2px solid #111;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.in a:hover{padding-left:20px}
.prog{position:absolute;left:0;right:0;bottom:0;height:6px;background:#0002}.prog i{display:block;height:100%;width:calc(var(--p,0) * 100%);background:#111}
.dots{position:absolute;bottom:22px;right:30px;display:flex;gap:10px;font:400 12px 'Krona One'}.dots span{opacity:.4}.dots span.on{opacity:1}
html.thumb .hz{height:auto!important}html.thumb .stick{position:relative;height:auto}html.thumb .track{flex-direction:column;width:100%;transform:none}html.thumb .pn{min-height:100vh}
@media(max-width:760px){.pn{grid-template-columns:1fr;padding:10vh 6vw}.num{position:absolute;top:2vh;right:4vw}.sk{grid-template-columns:1fr 40px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    css = css.replace("var(--n)", str(n))
    pn_i = "".join(f".pn:nth-child({k+1}){{--i:{k}}}" for k in range(n))
    css += pn_i
    js = r"""
var hz=$('#hz'),D=$$('.dots span');function up(){var r=hz.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1);hz.style.setProperty('--p',k);var i=Math.round(k*(D.length-1));D.forEach(function(d,j){d.classList.toggle('on',j===i)})}
addEventListener('scroll',up);up();
"""
    return dict(title="Horizontal Track", fonts=["Krona One", "Be Vietnam Pro:wght@400;600"], vars={}, css=css, body=body, js=js)


# 62 ─────────────────────────────────────────── Rotating 3D cube
def c62(p):
    S = _sections(p)
    faces = [("front", "Profile", f"<h1>{e(p['name'])}</h1>{S['about']}"), ("right", "Experience", S["exp"]), ("back", "Skills", S["skills"]),
             ("left", "Education", S["edu"]), ("top", "More", S["extra"]), ("bottom", "Contact", S["contact"])]
    fc = "".join(f'<div class="f {k}"><h2>{t}</h2><div class="sc">{h}</div></div>' for k, t, h in faces)
    nav = "".join(f'<button data-f="{k}">{t}</button>' for k, t, h in faces)
    body = f"""<div class="bgg"></div><header class="hd"><span>{ini(p)}</span> {e(p['name'])} — {e(p['title'])}</header><div class="sceneC"><div class="cube" id="cube">{fc}</div></div>
<nav class="nav">{nav}</nav><p class="hint">Drag the cube · use arrow keys · or pick a face</p>
<div class="flat">{''.join(f'<section data-r><h2>{t}</h2>{h}</section>' for k,t,h in faces)}</div>"""
    css = r"""
body{background:#05060f;color:#e9ecff;font:15px/1.55 'Onest',sans-serif;overflow-x:clip}
.bgg{position:fixed;inset:0;z-index:-1;background:radial-gradient(circle at 50% 40%,#1b2a6b,#05060f 65%),repeating-linear-gradient(90deg,#ffffff06 0 1px,transparent 1px 60px),repeating-linear-gradient(#ffffff06 0 1px,transparent 1px 60px)}
.hd{text-align:center;padding:24px;font:400 14px 'Michroma',sans-serif;letter-spacing:.12em}.hd span{display:inline-grid;place-items:center;width:40px;height:40px;border:1px solid #7aa2ff;border-radius:50%;margin-right:8px;color:#7aa2ff}
.sceneC{height:min(72vh,620px);display:grid;place-items:center;perspective:1600px}
.cube{--s:min(56vh,480px);width:var(--s);height:var(--s);position:relative;transform-style:preserve-3d;transform:rotateX(var(--rx,-14deg)) rotateY(var(--ry,22deg));transition:transform 1s cubic-bezier(.3,1.2,.5,1);cursor:grab;touch-action:none}
.cube.drag{transition:none;cursor:grabbing}
.f{position:absolute;inset:0;background:linear-gradient(135deg,#121a40f2,#0a0f2af2);border:1px solid #7aa2ff88;padding:28px;box-shadow:inset 0 0 60px #7aa2ff22;overflow:hidden;display:flex;flex-direction:column;backface-visibility:hidden}
.f::before{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 40%,#7aa2ff22 50%,transparent 60%);background-size:300% 100%;animation:sh 6s linear infinite;pointer-events:none}@keyframes sh{to{background-position:-300% 0}}
.front{transform:translateZ(calc(var(--s) / 2))}.back{transform:rotateY(180deg) translateZ(calc(var(--s) / 2))}.right{transform:rotateY(90deg) translateZ(calc(var(--s) / 2))}.left{transform:rotateY(-90deg) translateZ(calc(var(--s) / 2))}.top{transform:rotateX(90deg) translateZ(calc(var(--s) / 2))}.bottom{transform:rotateX(-90deg) translateZ(calc(var(--s) / 2))}
.f h2{font:400 12px 'Michroma';letter-spacing:.3em;color:#7aa2ff;margin:0 0 12px;text-transform:uppercase}.sc{overflow:auto;flex:1;scrollbar-width:thin;font-size:14px}
h1{font:400 clamp(1.4rem,3.4vh,2.2rem)/1.15 'Michroma';margin:0 0 10px}.lead{font-size:15px}.mu{color:#9fb0e8}
.job{padding:8px 0;border-top:1px solid #7aa2ff33}.job h3{margin:0;font-size:1rem}.job small,.job b{color:#9fb0e8;font-weight:400}.job ul{margin:4px 0 0;padding-left:16px}
.sk{display:grid;grid-template-columns:1fr 90px 30px;gap:8px;align-items:center;margin:8px 0}.sk i{height:6px;border-radius:3px;background:linear-gradient(90deg,#7aa2ff var(--v),#ffffff1a var(--v));box-shadow:0 0 10px #7aa2ff55}
.sc a,.flat a{display:flex;gap:10px;align-items:center;padding:10px;margin:6px 0;border:1px solid #7aa2ff55;border-radius:10px;text-decoration:none;overflow-wrap:anywhere}.sc a:hover{background:#7aa2ff;color:#05060f}
.nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:10px}.nav button{background:none;border:1px solid #7aa2ff66;color:#e9ecff;border-radius:30px;padding:8px 16px;cursor:pointer;font:400 11px 'Michroma';letter-spacing:.1em}.nav button.on,.nav button:hover{background:#7aa2ff;color:#05060f}
.hint{text-align:center;color:#6c7bb0;font-size:13px}
.flat{max-width:900px;margin:60px auto;padding:0 20px;display:grid;gap:16px}.flat section{border:1px solid #7aa2ff33;border-radius:16px;padding:22px;background:#0a0f2a99}.flat h2{font:400 12px 'Michroma';letter-spacing:.3em;color:#7aa2ff}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:600px){.cube{--s:78vw}.sceneC{height:96vw}.f{padding:16px}}
"""
    js = r"""
var c=$('#cube'),R={front:[-8,0],right:[-8,-90],back:[-8,-180],left:[-8,90],top:[-90,0],bottom:[90,0]},rx=-14,ry=22,keys=Object.keys(R),ki=0;
function set(a,b){rx=a;ry=b;c.style.setProperty('--rx',a+'deg');c.style.setProperty('--ry',b+'deg')}
function go(k){ki=keys.indexOf(k);set(R[k][0],R[k][1]);$$('.nav button').forEach(function(b){b.classList.toggle('on',b.dataset.f===k)})}
$$('.nav button').forEach(function(b){b.onclick=function(){go(b.dataset.f);clearInterval(auto)}});
var sx,sy,d=false;c.addEventListener('pointerdown',function(ev){d=true;sx=ev.clientX;sy=ev.clientY;c.classList.add('drag');c.setPointerCapture(ev.pointerId);clearInterval(auto)});
c.addEventListener('pointermove',function(ev){if(!d)return;set(clamp(rx-(ev.clientY-sy)*.4,-90,90),ry+(ev.clientX-sx)*.4);sx=ev.clientX;sy=ev.clientY});c.addEventListener('pointerup',function(){d=false;c.classList.remove('drag')});
addEventListener('keydown',function(ev){if(ev.key==='ArrowRight'){ki=(ki+1)%6;go(keys[ki])}if(ev.key==='ArrowLeft'){ki=(ki+5)%6;go(keys[ki])}});
var auto=CALM?0:setInterval(function(){ki=(ki+1)%6;go(keys[ki])},4500);if(!CALM)setTimeout(function(){go('front')},400);
"""
    return dict(title="3D Cube", fonts=["Michroma", "Onest:wght@400;600"], vars={}, css=css, body=body, js=js)


# 63 ─────────────────────────────────────────── Origami unfolding panels
def c63(p):
    S = _sections(p)
    X = ex(p)
    folds = [("Profile", S["about"]), *[(f"{e(x['co'])}", f"<small>{e(x['dates'])} · {e(x['loc'])}</small><h3>{e(x['role'])}</h3><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in X],
             ("Skills", S["skills"]), ("Education", S["edu"]), ("Also", S["extra"]), ("Write to me", S["contact"])]
    fl = "".join(f'<div class="fold" style="--k:{k}"><div class="leaf"><span class="crane">{["◆","◇","❖","✧"][k%4]}</span><h2>{t}</h2>{h}</div></div>' for k, (t, h) in enumerate(folds))
    body = f"""<header class="hd"><svg viewBox="0 0 120 100" class="crane2"><path d="M10 70 L50 40 L60 10 L70 40 L110 60 L70 55 L60 90 L50 55Z"/><path d="M50 40 L60 55 L70 40" class="c2"/></svg><h1>{e(p['name'])}</h1><p>{e(p['title'])} · unfold the story</p></header>
<main class="paper" id="ppr">{fl}</main>"""
    css = r"""
body{background:#efe7dc;color:#2e2a26;font:17px/1.6 'Source Sans 3',sans-serif;overflow-x:clip}
.hd{min-height:70vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:30px}
.crane2{width:160px}.crane2 path{fill:#e85d5d;stroke:#2e2a26;stroke-width:1.5;stroke-linejoin:round}.crane2 .c2{fill:#c94444}
.js .crane2{animation:cr 4s ease-in-out infinite}@keyframes cr{50%{transform:translateY(-14px) rotate(-6deg)}}
h1{font:700 clamp(2.8rem,8vw,6rem)/1 'Gelasio',serif;margin:.2em 0}.hd p{letter-spacing:.2em;text-transform:uppercase;font-size:13px}
.paper{max-width:820px;margin:0 auto 120px;perspective:1600px}
.fold{transform-style:preserve-3d}
.leaf{background:#fffaf2;padding:34px 40px;position:relative;transform-origin:top center;transform:rotateX(calc(var(--f,1) * -92deg));transition:transform .9s cubic-bezier(.4,1.3,.5,1),box-shadow .9s;box-shadow:0 1px 0 #0001;
background-image:linear-gradient(180deg,#00000008,transparent 30%);border-left:6px solid hsl(calc(var(--k) * 40 + 0),60%,62%)}
.fold:nth-child(odd) .leaf{background-color:#fff4e6}
.fold.open .leaf{--f:0;box-shadow:0 20px 30px -24px #0006}
.leaf::after{content:"";position:absolute;inset:0;background:linear-gradient(#0000,#0002);opacity:calc(var(--f,1));pointer-events:none;transition:opacity .9s}
.crane{position:absolute;right:20px;top:18px;color:hsl(calc(var(--k) * 40),60%,55%);font-size:1.4rem}
h2{font:700 1.8rem 'Gelasio';margin:0 0 10px}h3{margin:.2em 0;font-family:'Gelasio'}small{color:#8a7f72}
.lead{font-size:1.2rem}.mu{color:#8a7f72}.job{padding:10px 0;border-top:1px dashed #0002}.job ul,.leaf ul{padding-left:18px}
.sk{display:grid;grid-template-columns:180px 1fr 34px;gap:10px;align-items:center;margin:8px 0}.sk i{height:10px;background:linear-gradient(90deg,#e85d5d var(--v),#0001 var(--v));clip-path:polygon(0 0,100% 0,98% 100%,0 100%)}
.leaf a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px dashed #0002;text-decoration:none;overflow-wrap:anywhere}.leaf a:hover{color:#e85d5d}
html.thumb .leaf{--f:0}
@media(max-width:640px){.leaf{padding:26px 22px}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var F=$$('.fold');function up(){F.forEach(function(f){if(f.classList.contains('open'))return;var r=f.getBoundingClientRect();if(CALM||r.top<innerHeight*.8)f.classList.add('open')})}
addEventListener('scroll',up);setTimeout(up,300);
"""
    return dict(title="Origami Unfold", fonts=["Gelasio:wght@700", "Source Sans 3:wght@400;600"], vars={}, css=css, body=body, js=js)


# 64 ─────────────────────────────────────────── Scratch-off cards
def c64(p):
    S = _sections(p)
    cards = [("Who?", f"<h1>{e(p['name'])}</h1>{S['about']}", "#ff4d6d"), ("Where I've worked", S["exp"], "#4361ee"), ("What I'm great at", S["skills"], "#f9c74f"),
             ("Where I learned", S["edu"], "#43aa8b"), ("Bonus prizes", S["extra"], "#9d4edd"), ("Claim your prize", S["contact"], "#f3722c")]
    cs = "".join(f'<div class="tk" style="--c:{c}"><div class="lbl">{t}<span>SCRATCH ME</span></div><div class="pz">{h}</div><canvas class="foil"></canvas></div>' for t, h, c in cards)
    body = f"""<header class="hd"><div class="logo">INSTANT<b>WIN</b></div><h2 class="nm">{e(p['name'])}</h2><p>{e(p['title'])} · Scratch each card to reveal it. 100% winning tickets!</p><button id="all">✨ Reveal all</button></header>
<main class="grid">{cs}</main><div class="conf" id="conf"></div>"""
    css = r"""
body{background:#1b1b3a;color:#1b1b3a;font:16px/1.5 'Hind',sans-serif;overflow-x:clip;background-image:radial-gradient(#ffffff10 2px,transparent 2px);background-size:30px 30px}
.hd{text-align:center;padding:50px 20px 20px;color:#fff}
.logo{display:inline-block;font:400 clamp(2.6rem,8vw,5.4rem)/1 'Titan One',cursive;color:#ffd60a;text-shadow:0 6px 0 #c9184a,0 12px 30px #0008;transform:rotate(-4deg)}.logo b{color:#4cc9f0;font-weight:400}
.nm{font:400 clamp(1.6rem,4vw,2.6rem) 'Titan One';margin:12px 0 0}.hd button{background:#ffd60a;border:0;border-radius:30px;padding:10px 22px;font:400 1rem 'Titan One';cursor:pointer;box-shadow:0 5px 0 #c9184a}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:26px;max-width:1150px;margin:auto;padding:30px 20px 80px}
.tk{position:relative;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 16px 0 -6px var(--c),0 20px 40px #0008;min-height:360px;display:flex;flex-direction:column}
.lbl{background:var(--c);color:#fff;font:400 1.3rem 'Titan One';padding:14px 18px;display:flex;justify-content:space-between;align-items:center;position:relative;z-index:3}.lbl span{font-size:11px;letter-spacing:.15em;background:#0003;padding:3px 8px;border-radius:10px}
.pz{padding:18px;flex:1}.foil{position:absolute;left:0;right:0;bottom:0;top:52px;width:100%;height:calc(100% - 52px);z-index:2;cursor:crosshair;touch-action:none;transition:opacity .6s}.tk.done .foil{opacity:0;pointer-events:none}
h1{font:400 1.8rem/1.1 'Titan One';margin:0 0 8px}.lead{margin:0 0 8px}.mu{color:#666}
.job{padding:8px 0;border-top:2px dashed #0001}.job h3{margin:0;font-size:1.05rem}.job small{color:var(--c);font-weight:700}.job ul{margin:4px 0 0;padding-left:16px;font-size:14px}
.sk{display:grid;grid-template-columns:1fr 100px 30px;gap:8px;align-items:center;margin:6px 0;font-size:14px}.sk i{height:10px;border-radius:6px;background:linear-gradient(90deg,var(--c) var(--v),#eee var(--v))}
.pz p{margin:6px 0}.pz a{display:flex;gap:8px;align-items:center;padding:9px 12px;margin:6px 0;border-radius:12px;background:#f4f4f8;text-decoration:none;font-weight:600;overflow-wrap:anywhere}.pz a:hover{background:var(--c);color:#fff}
.conf{position:fixed;inset:0;pointer-events:none;z-index:9}.conf i{position:absolute;width:10px;height:14px;top:-20px}
html.thumb .foil{display:none}
"""
    js = r"""
function burst(){if(CALM)return;var cf=$('#conf');for(var i=0;i<60;i++){var d=document.createElement('i');d.style.left=Math.random()*100+'%';d.style.background=['#ffd60a','#4cc9f0','#ff4d6d','#43aa8b','#9d4edd'][i%5];cf.appendChild(d);
d.animate([{transform:'translateY(0) rotate(0)'},{transform:'translateY('+(innerHeight+40)+'px) rotate('+(Math.random()*720)+'deg)'}],{duration:1500+Math.random()*1500,easing:'cubic-bezier(.3,.6,.6,1)'}).onfinish=function(){this.effect.target.remove()}}}
$$('.tk').forEach(function(tk,ti){var c=$('canvas',tk),x=c.getContext('2d'),down=false,last=0;
function paint(){var r=c.getBoundingClientRect();c.width=r.width;c.height=r.height;var g=x.createLinearGradient(0,0,c.width,c.height);g.addColorStop(0,'#c0c0c8');g.addColorStop(.5,'#f2f2f7');g.addColorStop(1,'#a8a8b4');x.fillStyle=g;x.fillRect(0,0,c.width,c.height);
x.fillStyle='#8a8a96';x.font='bold 18px Hind, sans-serif';x.textAlign='center';for(var yy=40;yy<c.height;yy+=60)for(var xx=40;xx<c.width;xx+=110)x.fillText(['$','★','?','✦'][(xx+yy)%4],xx,yy);x.fillStyle='#55556a';x.font='bold 20px Hind, sans-serif';x.fillText('✋ scratch here',c.width/2,c.height/2)}
paint();addEventListener('resize',function(){if(!tk.classList.contains('done'))paint()});
function sc(ev){var r=c.getBoundingClientRect();x.globalCompositeOperation='destination-out';x.beginPath();x.arc(ev.clientX-r.left,ev.clientY-r.top,26,0,7);x.fill();
if(Date.now()-last>250){last=Date.now();var d=x.getImageData(0,0,c.width,c.height).data,n=0;for(var i=3;i<d.length;i+=64)if(d[i]===0)n++;if(n/(d.length/64)>.45&&!tk.classList.contains('done')){tk.classList.add('done');burst()}}}
c.addEventListener('pointerdown',function(ev){down=true;c.setPointerCapture(ev.pointerId);sc(ev)});c.addEventListener('pointermove',function(ev){if(down)sc(ev)});c.addEventListener('pointerup',function(){down=false});
c.addEventListener('dblclick',function(){tk.classList.add('done')})});
$('#all').onclick=function(){$$('.tk').forEach(function(t,i){setTimeout(function(){t.classList.add('done')},i*150)});burst()};
if(CALM)$$('.tk').forEach(function(t){t.classList.add('done')});
"""
    return dict(title="Scratch Cards", fonts=["Titan One", "Hind:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 65 ─────────────────────────────────────────── Infinite zoom
def c65(p):
    S = _sections(p)
    lv = [("I", e(p["name"]), S["about"], "#f6f0e8", "#1d1d1b"), ("II", "Experience", S["exp"], "#1d1d1b", "#f6f0e8"), ("III", "Skills", S["skills"], "#c8553d", "#f6f0e8"),
          ("IV", "Education", S["edu"], "#f28f3b", "#1d1d1b"), ("V", "Elsewhere", S["extra"], "#588b8b", "#f6f0e8"), ("VI", "Contact", S["contact"], "#ffd5c2", "#1d1d1b")]
    n = len(lv)
    L = "".join(f'<div class="lv" style="--k:{k};--b:{b};--f:{f}"><div class="frame"><span class="rn">{r}</span><h2>{t}</h2><div class="ct">{h}</div><div class="win"></div></div></div>' for k, (r, t, h, b, f) in enumerate(lv))
    body = f"""<div class="zoom" id="zm" style="height:{n*130}vh"><div class="stage" id="st">{L}</div></div><div class="hud noprint"><span id="lvn">I</span> / {['I','II','III','IV','V','VI'][n-1]} · scroll to zoom in</div>"""
    css = r"""
body{background:#1d1d1b;color:#1d1d1b;font:16px/1.6 'Sen',sans-serif;overflow-x:clip}
.stage{position:sticky;top:0;height:100vh;overflow:hidden}
.lv{position:absolute;inset:0;display:grid;place-items:center;transform:scale(var(--s,1));opacity:var(--o,1);transform-origin:50% 62%;will-change:transform,opacity;pointer-events:none}
.lv.act{pointer-events:auto}
.frame{width:min(980px,92vw);height:min(86vh,760px);background:var(--b);color:var(--f);padding:40px 50px;position:relative;overflow:hidden;box-shadow:0 30px 80px #0008;display:grid;grid-template-columns:1fr 34%;grid-template-rows:auto auto 1fr;column-gap:30px}
.rn{font:italic 400 1rem 'Playfair Display',serif;letter-spacing:.3em;opacity:.7;grid-column:1}
h2{font:700 clamp(2.2rem,6vw,4.6rem)/1 'Playfair Display',serif;margin:.1em 0 .3em;grid-column:1}
.ct{grid-column:1;overflow:auto;scrollbar-width:none}.win{grid-column:2;grid-row:1/4;align-self:center;aspect-ratio:3/4;border:2px solid var(--f);opacity:.5;position:relative}
.win::after{content:"↘";position:absolute;inset:0;display:grid;place-items:center;font-size:2rem}
.lead{font-size:1.2rem}.mu{opacity:.75}.job{padding:10px 0;border-top:1px solid currentColor}.job h3{margin:0;font-family:'Playfair Display'}.job ul{padding-left:18px;margin:4px 0 0}
.sk{display:grid;grid-template-columns:180px 1fr 34px;gap:10px;align-items:center;margin:8px 0}.sk i{height:4px;background:linear-gradient(90deg,currentColor var(--v),#0000 var(--v));outline:1px solid currentColor;outline-offset:3px}
.ct a{display:flex;gap:10px;align-items:center;font:700 clamp(1rem,2.4vw,1.6rem) 'Playfair Display';padding:10px 0;border-bottom:1px solid currentColor;text-decoration:none;overflow-wrap:anywhere}
.hud{position:fixed;left:20px;bottom:20px;color:#f6f0e8;background:#0008;padding:6px 14px;border-radius:20px;font-size:13px;z-index:5}
html.thumb .zoom{height:auto!important}html.thumb .stage{position:relative;height:auto}html.thumb .lv{position:relative;transform:none;opacity:1;height:100vh}
@media(max-width:700px){.frame{grid-template-columns:1fr;padding:28px 24px}.win{display:none}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var zm=$('#zm'),LV=$$('.lv'),N=LV.length,R=['I','II','III','IV','V','VI'];
function up(){var r=zm.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1)*(N-1);var cur=Math.round(k);$('#lvn').textContent=R[cur];
LV.forEach(function(l,i){var d=k-i;var s=d>=0?1+d*d*6:Math.pow(.3,-d);var o=d>=0?clamp(1-d*1.6,0,1):1;l.style.setProperty('--s',s);l.style.setProperty('--o',o);l.style.zIndex=N-i;l.classList.toggle('act',i===cur)})}
addEventListener('scroll',up);up();
"""
    return dict(title="Infinite Zoom", fonts=["Playfair Display:ital,wght@0,700;1,400", "Sen:wght@400;700"], vars={}, css=css, body=body, js=js)


# 66 ─────────────────────────────────────────── Swipe card stack
def c66(p):
    S = _sections(p)
    cards = [("👋", "Meet", f"<h1>{e(p['name'])}</h1>{S['about']}", "#ff7a7a"), ("💼", "Experience", S["exp"], "#7a9cff"), ("⚡", "Skills", S["skills"], "#ffc857"),
             ("🎓", "Education", S["edu"], "#5ed6a0"), ("✨", "Extras", S["extra"], "#c38bff"), ("💌", "It's a match!", S["contact"], "#ff8fc7")]
    n = len(cards)
    cs = "".join(f'<article class="cd" style="--c:{c};--z:{n-k}" data-k="{k}"><header><span>{ico}</span><h2>{t}</h2><em>{k+1}/{n}</em></header><div class="bd">{h}</div><div class="st like">HIRE</div><div class="st nope">NEXT</div></article>' for k, (ico, t, h, c) in enumerate(cards))
    body = f"""<main class="app"><div class="top"><b>{e(first(p))}</b><span>Swipe right to hire · left for next card</span></div><div class="deck" id="dk">{cs}<div class="end"><h2>That's everything!</h2><p>Liked what you saw?</p><a href="mailto:{e(p['email'])}">Send a match request 💘</a><button id="again">↺ Start over</button></div></div>
<div class="acts"><button id="no" aria-label="next">✕</button><button id="sup" aria-label="super">★</button><button id="yes" aria-label="hire">♥</button></div></main>"""
    css = r"""
body{background:linear-gradient(160deg,#fff0f5,#eef3ff);color:#22213a;font:15px/1.5 'Gabarito',sans-serif;overflow-x:clip;min-height:100vh}
.app{max-width:440px;margin:auto;padding:20px 16px 40px}
.top{display:flex;justify-content:space-between;align-items:center;padding:10px 4px 20px}.top b{font:800 1.6rem 'Gabarito';background:linear-gradient(90deg,#ff5f8f,#7a5cff);-webkit-background-clip:text;color:transparent}.top span{font-size:12px;color:#888;text-align:right}
.deck{position:relative;height:min(68vh,600px)}
.cd{position:absolute;inset:0;background:#fff;border-radius:26px;box-shadow:0 20px 40px -16px #22213a55;overflow:hidden;display:flex;flex-direction:column;z-index:var(--z);transform:translate(var(--dx,0),var(--dy,0)) rotate(var(--rt,0deg)) scale(var(--sc,1));transition:transform .45s cubic-bezier(.3,1.2,.5,1),opacity .45s;touch-action:none;cursor:grab;user-select:none}
.cd.drag{transition:none;cursor:grabbing}.cd.gone{opacity:0;pointer-events:none}
.cd header{background:var(--c);padding:22px 22px 16px;display:flex;align-items:center;gap:12px;color:#fff}.cd header span{font-size:2rem;background:#fff4;width:52px;height:52px;border-radius:16px;display:grid;place-items:center}.cd h2{margin:0;font:800 1.6rem 'Gabarito';flex:1}.cd em{font-style:normal;opacity:.85}
.bd{padding:18px 22px;overflow:auto;flex:1}h1{font:800 1.9rem/1.1 'Gabarito';margin:0 0 8px}.lead{font-size:1.05rem}.mu{color:#777}
.job{padding:10px 0;border-top:1px solid #eee}.job small{color:var(--c);font-weight:800}.job h3{margin:0;font-size:1.1rem}.job ul{margin:4px 0 0;padding-left:16px}
.sk{display:grid;grid-template-columns:1fr 110px 30px;gap:8px;align-items:center;margin:8px 0}.sk i{height:10px;border-radius:6px;background:linear-gradient(90deg,var(--c) var(--v),#f0f0f5 var(--v))}
.bd a{display:flex;gap:10px;align-items:center;padding:12px;border-radius:14px;background:#f6f6fb;margin:8px 0;text-decoration:none;font-weight:600;overflow-wrap:anywhere}.bd a:hover{background:var(--c);color:#fff}
.st{position:absolute;top:30px;font:800 2rem 'Gabarito';border:4px solid;padding:2px 14px;border-radius:10px;opacity:0;transform:rotate(-14deg)}.like{left:24px;color:#2ec27e;opacity:var(--lk,0)}.nope{right:24px;color:#ff5f6d;transform:rotate(14deg);opacity:var(--np,0)}
.end{position:absolute;inset:0;border-radius:26px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:30px;z-index:0}.end h2{font:800 2rem 'Gabarito';margin:0}
.end a{background:linear-gradient(90deg,#ff5f8f,#7a5cff);color:#fff;padding:14px 24px;border-radius:30px;text-decoration:none;font-weight:800;margin:10px 0}.end button{background:none;border:0;color:#7a5cff;font:700 15px 'Gabarito';cursor:pointer}
.acts{display:flex;justify-content:center;gap:24px;margin-top:24px}.acts button{width:66px;height:66px;border-radius:50%;border:0;background:#fff;font-size:1.6rem;cursor:pointer;box-shadow:0 10px 24px -8px #22213a66;transition:transform .2s}.acts button:hover{transform:scale(1.12)}
#no{color:#ff5f6d}#yes{color:#2ec27e}#sup{color:#4a90ff;width:54px;height:54px;align-self:center}
html.thumb .deck{height:auto}html.thumb .cd{position:relative;margin-bottom:16px;transform:none}html.thumb .end{display:none}
"""
    js = r"""
var C=$$('.cd'),i=0;function top(){return C[i]}
function out(dir){var c=top();if(!c)return;c.style.setProperty('--dx',dir*140+'%');c.style.setProperty('--rt',dir*30+'deg');c.style.setProperty(dir>0?'--lk':'--np',1);c.classList.add('gone');i++;stack()}
function stack(){C.forEach(function(c,j){if(j<i)return;var d=j-i;c.style.setProperty('--sc',1-d*.05);c.style.setProperty('--dy',d*14+'px')})}stack();
C.forEach(function(c){var sx,sy,dn=false;c.addEventListener('pointerdown',function(ev){if(c!==top()||ev.target.closest('a'))return;dn=true;sx=ev.clientX;sy=ev.clientY;c.classList.add('drag');c.setPointerCapture(ev.pointerId)});
c.addEventListener('pointermove',function(ev){if(!dn)return;var dx=ev.clientX-sx,dy=ev.clientY-sy;c.style.setProperty('--dx',dx+'px');c.style.setProperty('--dy',dy+'px');c.style.setProperty('--rt',dx/14+'deg');c.style.setProperty('--lk',clamp(dx/120,0,1));c.style.setProperty('--np',clamp(-dx/120,0,1))});
c.addEventListener('pointerup',function(ev){if(!dn)return;dn=false;c.classList.remove('drag');var dx=ev.clientX-sx;if(Math.abs(dx)>110)out(dx>0?1:-1);else{c.style.setProperty('--dx',0);c.style.setProperty('--dy',0);c.style.setProperty('--rt','0deg');c.style.setProperty('--lk',0);c.style.setProperty('--np',0)}})});
$('#yes').onclick=function(){out(1)};$('#no').onclick=function(){out(-1)};$('#sup').onclick=function(){var c=top();if(!c)return;c.style.setProperty('--dy','-140%');c.classList.add('gone');i++;stack()};
$('#again').onclick=function(){i=0;C.forEach(function(c){c.classList.remove('gone');['--dx','--dy','--rt','--lk','--np'].forEach(function(v){c.style.removeProperty(v)})});stack()};
addEventListener('keydown',function(ev){if(ev.key==='ArrowRight')out(1);if(ev.key==='ArrowLeft')out(-1)});
if(!CALM){var c0=C[0];setTimeout(function(){c0.style.setProperty('--dx','60px');c0.style.setProperty('--rt','6deg');c0.style.setProperty('--lk',.6);setTimeout(function(){c0.style.setProperty('--dx',0);c0.style.setProperty('--rt','0deg');c0.style.setProperty('--lk',0)},700)},1200)}
"""
    return dict(title="Swipe Cards", fonts=["Gabarito:wght@400;600;800"], vars={}, css=css, body=body, js=js)


# 67 ─────────────────────────────────────────── 3D carousel ring
def c67(p):
    S = _sections(p)
    X = ex(p)
    items = [("PROFILE", S["about"])] + [(e(x["co"]).upper(), f"<small>{e(x['dates'])}</small><h3>{e(x['role'])}</h3><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in X] + \
            [("SKILLS", S["skills"]), ("EDUCATION", S["edu"]), ("EXTRAS", S["extra"]), ("CONTACT", S["contact"])]
    n = len(items)
    pn = "".join(f'<div class="it" style="--i:{k}"><div class="pnl"><h2>{t}</h2><div class="sc">{h}</div></div></div>' for k, (t, h) in enumerate(items))
    body = f"""<header class="hd"><h1 data-t="{e(p['name'].upper())}">{e(p['name'].upper())}</h1><p>{e(p['title'])} // {e(p['location'])}</p></header>
<div class="ringw"><div class="ring" id="ring" style="--n:{n}">{pn}</div><div class="floor"></div></div><div class="ctl"><button id="pv">◀</button><span id="lab">PROFILE</span><button id="nx">▶</button></div>
<div class="flat">{''.join(f'<section data-r><h2>{t}</h2>{h}</section>' for t,h in items)}</div>"""
    css = r"""
body{background:#07070c;color:#eaf0ff;font:14px/1.55 'Oxanium',sans-serif;overflow-x:clip}
.hd{text-align:center;padding:40px 20px 0}h1{font:800 clamp(2.2rem,6vw,4.6rem)/1 'Oxanium';margin:0;letter-spacing:.1em;position:relative;color:#fff}
h1::before,h1::after{content:attr(data-t);position:absolute;inset:0;opacity:.7}h1::before{color:#ff2bd6;transform:translate(-3px,0);clip-path:inset(0 0 55% 0);animation:gl 3s steps(1) infinite}h1::after{color:#00e5ff;transform:translate(3px,0);clip-path:inset(55% 0 0 0);animation:gl 2.4s steps(1) infinite reverse}
@keyframes gl{0%,90%{transform:none}92%{transform:translate(-6px,2px)}96%{transform:translate(5px,-2px)}}
.hd p{color:#8b93b8;letter-spacing:.2em}
.ringw{height:min(66vh,560px);perspective:1400px;display:grid;place-items:center;position:relative;overflow:hidden}
.ring{--w:min(300px,70vw);--r:calc(var(--w) * .82 * var(--n) / 3.2);width:var(--w);height:min(440px,58vh);position:relative;transform-style:preserve-3d;transform:translateZ(calc(var(--r) * -1)) rotateY(var(--a,0deg));transition:transform 1s cubic-bezier(.3,1.1,.4,1);cursor:grab;touch-action:pan-y}
.ring.drag{transition:none}
.it{position:absolute;inset:0;transform:rotateY(calc(var(--i) * 360deg / var(--n))) translateZ(var(--r))}
.pnl{width:100%;height:100%;background:linear-gradient(160deg,#141a3acc,#0a0c18ee);border:1px solid #00e5ff55;border-radius:18px;padding:22px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 0 40px #00e5ff22;backface-visibility:hidden}
.pnl h2{font:700 14px 'Oxanium';letter-spacing:.3em;color:#00e5ff;margin:0 0 10px}.sc{overflow:auto;flex:1;scrollbar-width:thin}
.it.on .pnl{border-color:#ff2bd6;box-shadow:0 0 60px #ff2bd655}
.floor{position:absolute;bottom:0;left:-20%;right:-20%;height:40%;background:radial-gradient(ellipse at top,#00e5ff22,transparent 60%),repeating-linear-gradient(90deg,#00e5ff18 0 1px,transparent 1px 50px);transform:perspective(400px) rotateX(70deg);transform-origin:bottom}
.lead{font-size:15px}.mu{color:#8b93b8}.job{padding:8px 0;border-top:1px solid #ffffff14}.job h3,.pnl h3{margin:0;font-size:1.05rem}.job b{font-weight:400;color:#8b93b8}.job ul,.pnl ul{padding-left:16px;margin:4px 0 0}.pnl small{color:#ff2bd6}
.sk{display:grid;grid-template-columns:1fr 70px 28px;gap:8px;align-items:center;margin:6px 0}.sk i{height:6px;background:linear-gradient(90deg,#ff2bd6,#00e5ff) 0/var(--v) 100% no-repeat,#ffffff14;border-radius:3px}
.pnl a,.flat a{display:flex;gap:8px;align-items:center;padding:8px;margin:6px 0;border:1px solid #00e5ff44;border-radius:10px;text-decoration:none;overflow-wrap:anywhere}.pnl a:hover{background:#00e5ff;color:#07070c}
.ctl{display:flex;justify-content:center;align-items:center;gap:20px;margin-top:10px}.ctl button{width:48px;height:48px;border-radius:50%;border:1px solid #00e5ff;background:none;color:#00e5ff;cursor:pointer;font-size:1rem}.ctl button:hover{background:#00e5ff;color:#07070c}#lab{min-width:180px;text-align:center;letter-spacing:.3em;color:#ff2bd6;font-weight:700}
.flat{max-width:900px;margin:60px auto;padding:0 20px;display:grid;gap:14px}.flat section{border:1px solid #ffffff1a;border-radius:14px;padding:20px}.flat h2{color:#00e5ff;font-size:13px;letter-spacing:.3em;margin:0 0 8px}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
"""
    js = r"""
var R=$('#ring'),I=$$('.it'),N=I.length,k=0,a=0;function go(j){k=(j%N+N)%N;a=-j*360/N;R.style.setProperty('--a',a+'deg');I.forEach(function(x,q){x.classList.toggle('on',q===k)});$('#lab').textContent=I[k].querySelector('h2').textContent;go.j=j}go.j=0;go(0);
$('#nx').onclick=function(){go(go.j+1)};$('#pv').onclick=function(){go(go.j-1)};addEventListener('keydown',function(ev){if(ev.key==='ArrowRight')go(go.j+1);if(ev.key==='ArrowLeft')go(go.j-1)});
var sx,d=false,a0;R.addEventListener('pointerdown',function(ev){if(ev.target.closest('a'))return;d=true;sx=ev.clientX;a0=a;R.classList.add('drag')});addEventListener('pointermove',function(ev){if(!d)return;R.style.setProperty('--a',a0+(ev.clientX-sx)*.3+'deg')});
addEventListener('pointerup',function(ev){if(!d)return;d=false;R.classList.remove('drag');var da=(ev.clientX-sx)*.3;go(Math.round(-(a0+da)/(360/N)))});
var au=CALM?0:setInterval(function(){go(go.j+1)},3800);R.addEventListener('pointerenter',function(){clearInterval(au)});
"""
    return dict(title="3D Carousel Ring", fonts=["Oxanium:wght@400;700;800"], vars={}, css=css, body=body, js=js)


# 68 ─────────────────────────────────────────── Velocity marquee
def c68(p):
    S = _sections(p)
    words = [p["name"], p["title"]] + [n for n, _ in p["skills"]]
    rows = "".join(f'<div class="row r{k}" data-d="{1 if k%2==0 else -1}"><div class="tr">{" ✺ ".join(e(w).upper() for w in (words[k:]+words[:k])*2)} ✺ </div></div>' for k in range(4))
    blocks = [("About", S["about"]), ("Experience", S["exp"]), ("Skills", S["skills"]), ("Education", S["edu"]), ("Elsewhere", S["extra"]), ("Contact", S["contact"])]
    body = f"""<header class="hero"><p class="k">{e(p['location'])} — {yrs(p)} years</p><h1>{e(first(p))}<br><i>{e(last(p))}</i></h1></header>
<div class="mq">{rows}</div><main>{''.join(f'<section class="bl" data-r><h2><span>{k+1:02d}</span>{t}</h2><div>{h}</div></section>' for k,(t,h) in enumerate(blocks))}</main><div class="mq b2">{rows}</div>"""
    css = r"""
body{background:#f4f1ea;color:#121212;font:16px/1.55 'Golos Text',sans-serif;overflow-x:clip}
.hero{min-height:80vh;display:flex;flex-direction:column;justify-content:flex-end;padding:4vw}
.k{text-transform:uppercase;letter-spacing:.2em;font-size:13px}
h1{font:400 clamp(3.4rem,13vw,12rem)/.86 'Climate Crisis',sans-serif;margin:0;text-transform:uppercase}h1 i{font-style:normal;color:#ff3d00}
.mq{background:#121212;color:#f4f1ea;padding:2vw 0;transform:rotate(-2deg);margin:4vw -2vw}.mq.b2{transform:rotate(2deg);background:#ff3d00}
.row{overflow:hidden;white-space:nowrap;font:400 clamp(1.6rem,5vw,4rem)/1.2 'Climate Crisis';letter-spacing:-.01em}.row .tr{display:inline-block;will-change:transform}
.r1,.r3{color:transparent;-webkit-text-stroke:1.5px #f4f1ea}.b2 .r1,.b2 .r3{-webkit-text-stroke-color:#121212}.b2{color:#121212}
main{max-width:1150px;margin:auto;padding:4vw}
.bl{display:grid;grid-template-columns:320px 1fr;gap:4vw;padding:6vh 0;border-top:2px solid #121212}
h2{font:400 clamp(1.4rem,3vw,2.4rem)/1 'Climate Crisis';margin:0;text-transform:uppercase;display:flex;flex-direction:column;gap:10px}h2 span{font:700 14px 'Golos Text';color:#ff3d00}
.lead{font-size:1.3rem;margin-top:0}.mu{color:#555}.job{padding:12px 0;border-bottom:1px solid #12121233}.job h3{margin:0;font-size:1.3rem}.job ul{margin:6px 0 0;padding-left:18px}.job small{color:#ff3d00;font-weight:700}
.sk{display:grid;grid-template-columns:200px 1fr 40px;gap:12px;align-items:center;margin:10px 0;font-weight:600}.sk i{height:22px;background:repeating-linear-gradient(90deg,#121212 0 4px,transparent 4px 8px) 0/var(--v) 100% no-repeat}
.bl a{display:flex;gap:12px;align-items:center;font:400 clamp(1rem,2.4vw,1.8rem) 'Climate Crisis';padding:12px 0;border-bottom:2px solid #121212;text-decoration:none;overflow-wrap:anywhere;transition:color .3s}.bl a:hover{color:#ff3d00}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:translateY(60px)}
@media(max-width:760px){.bl{grid-template-columns:1fr}.sk{grid-template-columns:1fr 40px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var R=$$('.row'),off=R.map(function(){return Math.random()*-500}),v=0,ly=scrollY;
loop(function(t,dt){var dy=scrollY-ly;ly=scrollY;v+=(dy-v)*.1;R.forEach(function(r,i){var d=+r.dataset.d,tr=r.firstChild,w=tr.offsetWidth/2;off[i]-=(1.2+Math.abs(v)*.6)*d*(v<0?-1:1);if(off[i]<-w)off[i]+=w;if(off[i]>0)off[i]-=w;tr.style.transform='translateX('+off[i]+'px) skewX('+clamp(-v*.4,-14,14)+'deg)'})});
"""
    return dict(title="Velocity Marquee", fonts=["Climate Crisis", "Golos Text:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 69 ─────────────────────────────────────────── Liquid blob + magnetic UI
def c69(p):
    S = _sections(p)
    blocks = [("About", S["about"]), ("Experience", S["exp"]), ("Skills", S["skills"]), ("Learning", S["edu"]), ("More", S["extra"])]
    body = f"""<svg class="blobs" viewBox="0 0 600 600" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="bg1" x1="0" x2="1"><stop offset="0" stop-color="#ff9a9e"/><stop offset="1" stop-color="#fad0c4"/></linearGradient><linearGradient id="bg2" x1="0" x2="1"><stop offset="0" stop-color="#a18cd1"/><stop offset="1" stop-color="#fbc2eb"/></linearGradient></defs>
<path id="b1" fill="url(#bg1)"/><path id="b2" fill="url(#bg2)" opacity=".8"/></svg><div class="dot" id="dot"></div>
<header class="hero"><h1 class="mag">{e(first(p))}<br><span>{e(last(p))}</span></h1><p>{e(p['title'])} · {e(p['location'])}</p><a class="btn mag" href="mailto:{e(p['email'])}">Say hello ✦</a></header>
<main>{''.join(f'<section class="gl" data-r><h2>{t}</h2>{h}</section>' for t,h in blocks)}<section class="gl ct" data-r><h2>Contact</h2><div class="cl">{''.join(f'<a class="mag pill" href="{h}">{ic(i,18)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{background:#fff5f3;color:#2a1b3d;font:17px/1.6 'Lato',sans-serif;overflow-x:clip;cursor:none}
.blobs{position:fixed;inset:0;width:100%;height:100%;z-index:-1;filter:blur(6px)}
.dot{position:fixed;width:46px;height:46px;border-radius:50%;border:2px solid #2a1b3d;pointer-events:none;z-index:99;transform:translate(-50%,-50%);transition:width .25s,height .25s,background .25s;left:-100px;mix-blend-mode:difference;background:#fff}
.dot.h{width:90px;height:90px}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
h1{font:400 clamp(4rem,13vw,10rem)/.85 'Gluten',cursive;margin:0;display:inline-block;transition:transform .3s}h1 span{color:#ff6f91}
.hero p{font-size:1.2rem;letter-spacing:.1em}
.btn{display:inline-block;margin-top:20px;padding:18px 34px;border-radius:60px;background:#2a1b3d;color:#fff;text-decoration:none;font:400 1.3rem 'Gluten';transition:transform .25s}
main{max-width:900px;margin:auto;padding:0 20px 100px;display:grid;gap:28px}
.gl{background:#ffffffaa;backdrop-filter:blur(14px);border-radius:40px 40px 40px 10px;padding:34px;box-shadow:0 20px 40px -24px #2a1b3d55}.gl:nth-child(even){border-radius:40px 10px 40px 40px}
h2{font:400 2.4rem 'Gluten';margin:0 0 10px;color:#845ec2}
.lead{font-size:1.2rem}.mu{color:#6d5a80}.job{padding:10px 0;border-top:2px dotted #845ec244}.job h3{margin:0}.job ul{padding-left:18px;margin:4px 0 0}.job small{color:#ff6f91;font-weight:700}
.sk{display:grid;grid-template-columns:180px 1fr 36px;gap:10px;align-items:center;margin:8px 0}.sk i{height:14px;border-radius:10px;background:linear-gradient(90deg,#ff9a9e,#a18cd1) 0/var(--v) 100% no-repeat,#2a1b3d14}
.cl{display:flex;flex-wrap:wrap;gap:12px}.pill{display:flex;gap:8px;align-items:center;padding:14px 20px;border-radius:40px;background:#2a1b3d;color:#fff;text-decoration:none;transition:transform .25s;overflow-wrap:anywhere}
.js [data-r]{transition:opacity .9s,transform .9s cubic-bezier(.3,1.4,.5,1),border-radius .9s}.js [data-r]:not(.in){opacity:0;transform:scale(.8);border-radius:50%}
@media(max-width:640px){body{cursor:auto}.dot{display:none}.sk{grid-template-columns:1fr 36px}.sk i{grid-column:1/-1;grid-row:2}}
@media(hover:none){body{cursor:auto}.dot{display:none}}
"""
    js = r"""
function blob(t,cx,cy,r,ph){var n=8,pts=[];for(var i=0;i<n;i++){var a=i/n*6.283,rr=r*(1+.18*Math.sin(t*1.3+i*1.7+ph)+.08*Math.sin(t*2.1+i*3+ph));pts.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}
var d='M'+pts[0];for(var i=0;i<n;i++){var p0=pts[(i-1+n)%n],p1=pts[i],p2=pts[(i+1)%n],p3=pts[(i+2)%n];d+=' C'+(p1[0]+(p2[0]-p0[0])/6)+','+(p1[1]+(p2[1]-p0[1])/6)+' '+(p2[0]-(p3[0]-p1[0])/6)+','+(p2[1]-(p3[1]-p1[1])/6)+' '+p2[0]+','+p2[1]}return d+'Z'}
var k=0;loop(function(t){k=scrollP();$('#b1').setAttribute('d',blob(t,180+k*240,200+k*120,150,0));$('#b2').setAttribute('d',blob(t*.8,430-k*200,400-k*100,130,2))});
var dot=$('#dot');addEventListener('pointermove',function(ev){dot.style.left=ev.clientX+'px';dot.style.top=ev.clientY+'px'});
$$('.mag').forEach(function(m){m.addEventListener('pointermove',function(ev){var r=m.getBoundingClientRect(),x=ev.clientX-r.left-r.width/2,y=ev.clientY-r.top-r.height/2;m.style.transform='translate('+x*.25+'px,'+y*.35+'px)';dot.classList.add('h')});
m.addEventListener('pointerleave',function(){m.style.transform='';dot.classList.remove('h')})});
$$('a,.gl').forEach(function(a){a.addEventListener('pointerenter',function(){if(a.tagName==='A')dot.classList.add('h')});a.addEventListener('pointerleave',function(){dot.classList.remove('h')})});
"""
    return dict(title="Liquid Magnetic", fonts=["Gluten:wght@400", "Lato:wght@400;700"], vars={}, css=css, body=body, js=js)


# 70 ─────────────────────────────────────────── Opposite-scroll split screen
def c70(p):
    S = _sections(p)
    X = ex(p)
    L = [("Profile", f"<h1>{e(p['name'])}</h1>{S['about']}"), ("Experience", S["exp"]), ("Education", S["edu"])]
    Rr = [("Contact", S["contact"]), ("More", S["extra"]), ("Skills", S["skills"])]
    lc = "".join(f'<section class="cell"><h2>{t}</h2>{h}</section>' for t, h in L)
    rc = "".join(f'<section class="cell"><h2>{t}</h2>{h}</section>' for t, h in Rr)
    body = f"""<div class="split" id="sp"><div class="stk"><div class="col l"><div class="inner" id="L">{lc}</div></div><div class="col r"><div class="inner" id="R">{rc}</div></div><div class="mid">{e(ini(p))}</div></div></div>"""
    css = r"""
body{background:#101010;color:#101010;font:16px/1.6 'Montserrat',sans-serif;overflow-x:clip}
.split{height:300vh}.stk{position:sticky;top:0;height:100vh;display:grid;grid-template-columns:1fr 1fr;overflow:hidden}
.col{overflow:hidden;position:relative}.l{background:#f3ede4}.r{background:#1f2a44;color:#f3ede4}
.inner{will-change:transform}.r .inner{transform:translateY(calc(-200vh + var(--k,0) * 200vh))}.l .inner{transform:translateY(calc(var(--k,0) * -200vh))}
.cell{height:100vh;padding:8vh 5vw;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.mid{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(calc(var(--k,0) * 360deg));width:90px;height:90px;border-radius:50%;background:#c9a227;color:#101010;display:grid;place-items:center;font:600 1.6rem 'Cormorant Garamond',serif;z-index:3;box-shadow:0 0 0 8px #10101022}
h1{font:600 clamp(2.4rem,5vw,4.6rem)/1 'Cormorant Garamond',serif;margin:0 0 14px}h2{font:600 12px 'Montserrat';letter-spacing:.4em;text-transform:uppercase;color:#c9a227;margin:0 0 16px}
.lead{font:500 clamp(1.1rem,1.8vw,1.4rem)/1.5 'Cormorant Garamond'}.mu{opacity:.7;font-size:14px}
.job{padding:10px 0;border-top:1px solid currentColor}.job h3{margin:0;font:600 1.4rem 'Cormorant Garamond'}.job ul{margin:4px 0 0;padding-left:18px;font-size:14px}.job small{color:#c9a227}
.sk{display:grid;grid-template-columns:160px 1fr 34px;gap:10px;align-items:center;margin:8px 0;font-size:14px}.sk i{height:2px;background:linear-gradient(90deg,#c9a227 var(--v),#f3ede433 var(--v))}
.cell a{display:flex;gap:12px;align-items:center;font:600 clamp(1rem,2vw,1.6rem) 'Cormorant Garamond';padding:10px 0;border-bottom:1px solid #f3ede444;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.cell a:hover{color:#c9a227;padding-left:10px}
.cell p{margin:6px 0}
html.thumb .split{height:auto}html.thumb .stk{position:relative;height:auto;grid-template-columns:1fr 1fr}html.thumb .inner{transform:none!important}
@media(max-width:760px){.split{height:auto}.stk{position:relative;height:auto;grid-template-columns:1fr}.inner{transform:none!important}.cell{height:auto;min-height:80vh}.mid{display:none}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var sp=$('#sp');function up(){var r=sp.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1);sp.style.setProperty('--k',k)}addEventListener('scroll',up);up();
"""
    return dict(title="Opposite Split Scroll", fonts=["Cormorant Garamond:wght@500;600", "Montserrat:wght@400;600"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c61, c62, c63, c64, c65, c66, c67, c68, c69, c70]
