"""v5 batch J (91-100): abstract, generative & cinematic."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


def _cl(p, sz=16):
    return "".join(f"<a href='{h}'>{ic(i,sz)}<span>{e(l)}</span></a>" for i, l, h in contacts(p))


def _sk(p):
    return "".join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for n, v in p["skills"])


def _ed(p):
    return "".join(f"<p><b>{e(x['deg'])}</b><br><small>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</small></p>" for x in ed(p)) + "".join(f"<p>✦ {e(a)} <small>({b})</small></p>" for a, b in p["certs"])


def _pr(p):
    return "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p><small>{' · '.join(e(n) for n,_ in p['languages'])} — {' · '.join(e(i) for i in p['interests'])}</small></p>"


# 91 ─────────────────────────────────────────── Particle morph
def c91(p):
    X = ex(p)
    words = [ini(p), first(p).upper()] + [x["co"].split()[0].upper() for x in X] + ["HIRE ME"]
    secs = [("ABOUT", f"<p class='lead'>{e(p['summary'])}</p><p><small>{e(p['title'])} · {e(p['location'])} · {yrs(p)} years</small></p>")] + \
           [(e(x["co"]).upper(), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} · {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in X] + \
           [("SKILLS", _sk(p)), ("EDUCATION", _ed(p)), ("MORE", _pr(p)), ("CONTACT", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<canvas id="pc"></canvas><header class="hero"><h1 class="sr">{e(p['name'])}</h1><p class="cap">{e(p['title'])}<br><span>move your cursor through the particles</span></p></header>
<main>{''.join(f'<section class="blk" data-w="{k}" data-r><h2>{t}</h2><div class="bd">{h}</div></section>' for k,(t,h) in enumerate(secs))}</main>
<script>window.PW={json.dumps(words)};</script>"""
    css = r"""
body{background:#05010d;color:#ece6ff;font:16px/1.6 'Darker Grotesque',sans-serif;font-size:19px;overflow-x:clip}
#pc{position:fixed;inset:0;width:100%;height:100%;z-index:0}
.hero{height:100vh;position:relative;z-index:1;display:flex;align-items:flex-end;justify-content:center;padding-bottom:8vh;pointer-events:none}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.cap{text-align:center;font:400 1.4rem 'Unica One',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#c6b8ff}.cap span{font-size:.7rem;opacity:.6}
main{position:relative;z-index:1;max-width:1200px;margin:auto;padding:0 6vw 20vh}
.blk{min-height:90vh;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:6vw}.blk:nth-child(odd) .bd{grid-column:2}.blk:nth-child(odd) h2{grid-column:1;grid-row:1}
h2{font:400 clamp(2rem,5vw,4rem)/1 'Unica One';letter-spacing:.1em;margin:0;color:transparent;-webkit-text-stroke:1px #a78bfa}
.bd{background:#0d0620cc;backdrop-filter:blur(10px);border:1px solid #a78bfa44;border-radius:20px;padding:28px 32px}
.lead{font-size:1.4rem;line-height:1.35;margin-top:0}small{color:#a99bd6}h3{font:400 1.6rem 'Unica One';margin:0}.bd ul{padding-left:20px}
.sk{display:grid;grid-template-columns:1fr 120px 34px;gap:10px;align-items:center;margin:4px 0}.sk i{height:4px;border-radius:2px;background:linear-gradient(90deg,#f0abfc,#818cf8) 0/var(--v) 100% no-repeat,#ffffff14}
.cl a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #a78bfa33;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:#f0abfc}
.js [data-r] .bd{transition:opacity .8s,transform .8s}.js [data-r]:not(.in) .bd{opacity:0;transform:translateY(40px)}
@media(max-width:760px){.blk{grid-template-columns:1fr;min-height:auto;padding:16vh 0 0;gap:20px}.blk:nth-child(odd) .bd,.blk:nth-child(odd) h2{grid-column:1;grid-row:auto}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var c=$('#pc'),x=c.getContext('2d'),W,H,P=[],N=innerWidth<700?1100:2200,mx=-999,my=-999,word=0,off=document.createElement('canvas'),ox=off.getContext('2d');
function rs(){W=c.width=innerWidth;H=c.height=innerHeight;target(word)}
function target(k){var t=window.PW[k],fs=Math.min(W/(t.length*.62),H*.42);off.width=W;off.height=H;ox.clearRect(0,0,W,H);ox.fillStyle='#fff';ox.font='900 '+fs+'px "Darker Grotesque",sans-serif';ox.textAlign='center';ox.textBaseline='middle';ox.fillText(t,W/2,H*.45);
var d=ox.getImageData(0,0,W,H).data,pts=[],st=Math.max(3,Math.floor(Math.sqrt(W*H/N/3.2)));for(var y=0;y<H;y+=st)for(var xx=0;xx<W;xx+=st)if(d[(y*W+xx)*4+3]>128)pts.push([xx,y]);
for(var i=0;i<N;i++){if(!P[i])P[i]={x:Math.random()*W,y:Math.random()*H,vx:0,vy:0,h:Math.random()};var q=pts.length?pts[i%pts.length]:[Math.random()*W,Math.random()*H];P[i].tx=q[0]+(i>=pts.length?(Math.random()-.5)*W*.9:0);P[i].ty=q[1]+(i>=pts.length?(Math.random()-.5)*H*.9:0);P[i].free=i>=pts.length}}
addEventListener('resize',rs);addEventListener('pointermove',function(ev){mx=ev.clientX;my=ev.clientY});
document.fonts&&document.fonts.ready.then(function(){target(word)});rs();
$$('.blk').forEach(function(b){onView(b,function(){})});var bl=$$('.blk');addEventListener('scroll',function(){var k=0;if(scrollY>innerHeight*.5){bl.forEach(function(b,i){if(b.getBoundingClientRect().top<innerHeight*.6)k=Math.min(i+1,window.PW.length-1)})}var w=scrollY<innerHeight*.5?0:Math.min(k,window.PW.length-1);if(w!==word){word=w;target(w)}});
if(CALM){P.forEach(function(p){p.x=p.tx;p.y=p.ty})}
loop(function(t){x.fillStyle='rgba(5,1,13,.28)';x.fillRect(0,0,W,H);for(var i=0;i<P.length;i++){var p=P[i],dx=p.tx-p.x,dy=p.ty-p.y;p.vx+=dx*.012;p.vy+=dy*.012;var ex=p.x-mx,ey=p.y-my,d2=ex*ex+ey*ey;if(d2<9000){var f=600/d2;p.vx+=ex*f*.06;p.vy+=ey*f*.06}
if(p.free){p.tx+=Math.sin(t+i)*.6;p.ty+=Math.cos(t*.7+i)*.6}p.vx*=.86;p.vy*=.86;p.x+=p.vx;p.y+=p.vy;x.fillStyle='hsl('+(260+p.h*80+Math.sin(t+i*.01)*20)+',95%,'+(p.free?40:74)+'%)';var z=p.free?1.5:(W<700?2.8:3);x.fillRect(p.x,p.y,z,z)}});
"""
    return dict(title="Particle Morph", fonts=["Darker Grotesque:wght@400;600;900", "Unica One"], vars={}, css=css, body=body, js=js)


# 92 ─────────────────────────────────────────── Kaleidoscope
def c92(p):
    X = ex(p)
    gems = [("I", "Essence", f"<p class='lead'>{e(p['summary'])}</p>"), *[(r, e(x['co']), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} · {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for r, x in zip(["II", "III", "IV", "V"], X)],
            ("✦", "Facets", _sk(p)), ("✧", "Learning", _ed(p)), ("❂", "Reflections", _pr(p)), ("◈", "Contact", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<div class="kw"><canvas id="kc"></canvas><div class="mid"><h1>{e(p['name'])}</h1><p>{e(p['title'])}</p><small>drag or scroll to turn the kaleidoscope</small></div></div>
<main class="gems">{''.join(f'<section class="gm" data-r style="--k:{k}"><div class="hx"><span>{r}</span></div><div class="gb"><h2>{t}</h2>{h}</div></section>' for k,(r,t,h) in enumerate(gems))}</main>"""
    css = r"""
body{background:#120c1c;color:#f8f1ff;font:16px/1.6 'Philosopher',sans-serif;overflow-x:clip}
.kw{height:100vh;position:relative;display:grid;place-items:center;overflow:hidden;touch-action:pan-y}#kc{position:absolute;width:min(140vh,140vw);height:min(140vh,140vw);cursor:grab}
.mid{position:relative;text-align:center;background:#120c1ccc;border-radius:50%;width:min(420px,78vw);aspect-ratio:1;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:30px;box-shadow:0 0 0 2px #ffd16655,0 0 80px #000;backdrop-filter:blur(6px)}
h1{font:400 clamp(2rem,6vw,3.6rem)/1 'Federo',sans-serif;margin:0;background:linear-gradient(90deg,#ffd166,#ef476f,#06d6a0,#118ab2,#ffd166);background-size:300%;-webkit-background-clip:text;color:transparent;animation:sh 8s linear infinite}@keyframes sh{to{background-position:300%}}
.mid p{letter-spacing:.2em;text-transform:uppercase;font-size:13px}.mid small{opacity:.5}
.gems{max-width:1000px;margin:0 auto;padding:60px 20px 100px;display:grid;gap:40px}
.gm{display:grid;grid-template-columns:140px 1fr;gap:30px;align-items:center}.gm:nth-child(even){grid-template-columns:1fr 140px}.gm:nth-child(even) .hx{order:2}
.hx{width:140px;aspect-ratio:1;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%);background:conic-gradient(from calc(var(--k) * 40deg),#ffd166,#ef476f,#7b2cbf,#118ab2,#06d6a0,#ffd166);display:grid;place-items:center;animation:rt 12s linear infinite}@keyframes rt{to{filter:hue-rotate(360deg)}}
.hx span{font:400 2.4rem 'Federo';color:#120c1c;background:#f8f1ffdd;width:60%;aspect-ratio:1;clip-path:inherit;display:grid;place-items:center}
.gb{background:linear-gradient(135deg,#ffffff0d,#ffffff05);border:1px solid #ffffff1f;border-radius:20px;padding:26px 30px;position:relative;overflow:hidden}
.gb::before{content:"";position:absolute;inset:-1px;border-radius:20px;padding:1px;background:conic-gradient(from calc(var(--k) * 40deg),#ffd166,#ef476f,#118ab2,#06d6a0,#ffd166);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
h2{font:400 1.8rem 'Federo';margin:0 0 10px}h3{margin:0;font-family:'Federo'}small{color:#c7b8e0}.lead{font-size:1.2rem;margin:0}.gb ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 140px 34px;gap:10px;align-items:center;margin:5px 0}.sk i{height:8px;border-radius:4px;background:conic-gradient(from 90deg,#ffd166,#ef476f,#118ab2,#06d6a0) 0/var(--v) 100% no-repeat,#ffffff14}
.cl a{display:flex;gap:10px;align-items:center;padding:10px 14px;margin:6px 0;border-radius:30px;background:#ffffff0d;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{background:#ffd166;color:#120c1c}
.js [data-r]{transition:opacity .8s,transform .8s cubic-bezier(.3,1.3,.5,1)}.js [data-r]:not(.in){opacity:0;transform:scale(.85) rotate(-4deg)}
@media(max-width:640px){.gm,.gm:nth-child(even){grid-template-columns:1fr;justify-items:center}.gm:nth-child(even) .hx{order:0}.hx{width:100px}.gb{width:100%;padding:20px}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var c=$('#kc'),x=c.getContext('2d'),S,rot=0,vr=.002,dg=false,lx;function rs(){var r=c.getBoundingClientRect();S=c.width=c.height=Math.min(1400,r.width*(devicePixelRatio>1?1.5:1))}rs();addEventListener('resize',rs);
var seg=12,sh=[];for(var i=0;i<26;i++)sh.push({r:Math.random(),a:Math.random()*Math.PI/seg*2,s:10+Math.random()*50,h:Math.random()*360,k:Math.floor(Math.random()*3),sp:(Math.random()-.5)*.6});
c.addEventListener('pointerdown',function(ev){dg=true;lx=ev.clientX});addEventListener('pointerup',function(){dg=false});addEventListener('pointermove',function(ev){if(dg){vr=(ev.clientX-lx)*.0008;lx=ev.clientX}});
var ls=scrollY;loop(function(t){vr+=(scrollY-ls)*.00002;ls=scrollY;vr*=.985;if(Math.abs(vr)<.002)vr=.002*Math.sign(vr||1);rot+=vr;
x.setTransform(1,0,0,1,0,0);x.fillStyle='#120c1c';x.fillRect(0,0,S,S);x.translate(S/2,S/2);var R=S/2,w=Math.PI*2/seg;
for(var k=0;k<seg;k++){x.save();x.rotate(k*w+rot);if(k%2)x.scale(1,-1);x.beginPath();x.moveTo(0,0);x.arc(0,0,R,-w/2,w/2);x.closePath();x.clip();
sh.forEach(function(s){var rr=s.r*R*.95,a=s.a-w/2+Math.sin(t*s.sp+s.h)*.2,px=Math.cos(a)*rr,py=Math.sin(a)*rr;x.fillStyle='hsla('+(s.h+t*20)%360+',85%,60%,.75)';x.beginPath();
if(s.k===0)x.arc(px,py,s.s*.6,0,7);else if(s.k===1){x.moveTo(px,py-s.s*.7);x.lineTo(px+s.s*.6,py+s.s*.4);x.lineTo(px-s.s*.6,py+s.s*.4)}else x.rect(px-s.s/3,py-s.s/3,s.s*.66,s.s*.66);x.fill()});x.restore()}});
"""
    return dict(title="Kaleidoscope", fonts=["Federo", "Philosopher:wght@400;700"], vars={}, css=css, body=body, js=js)


# 93 ─────────────────────────────────────────── Giant typography scroll
def c93(p):
    X = ex(p)
    body = f"""<section class="mega" id="m1"><div class="stk"><h1 class="huge" id="hg">{e(first(p).upper())}</h1><p class="un">{e(last(p).upper())} — {e(p['title'].upper())}</p></div></section>
<section class="stmt"><p class="words" id="wd">{''.join(f'<span>{e(w)} </span>' for w in p['summary'].split())}</p></section>
{''.join(f'<section class="job" data-r><div class="yr">{x["y0"]}</div><div class="jc"><h2>{e(x["role"])}</h2><h3>{e(x["co"])} <em>/ {e(x["loc"])} / {e(x["dates"])}</em></h3><ol>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ol></div></section>' for x in X)}
<section class="skl"><h2 class="lbl">Capabilities</h2>{''.join(f'<div class="sw" data-r><span class="t" style="--v:{v}">{e(n)}</span><b>{v}</b></div>' for n,v in p['skills'])}</section>
<section class="two"><div data-r><h2 class="lbl">Education</h2>{_ed(p)}</div><div data-r><h2 class="lbl">Also</h2>{_pr(p)}</div></section>
<section class="end"><h2 class="huge2" data-r>LET'S<br>TALK.</h2><div class="cl">{_cl(p,22)}</div></section>"""
    css = r"""
body{background:#efeee9;color:#0e0e0e;font:18px/1.55 'Familjen Grotesk',sans-serif;overflow-x:clip}
.mega{height:220vh}.stk{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.huge{font:400 calc(var(--fs,30) * 1vw)/.8 'Dela Gothic One',sans-serif;margin:0;white-space:nowrap;text-align:center;letter-spacing:-.04em;transform:translateX(calc(var(--k,0) * -30vw)) ;color:#0e0e0e}
.un{text-align:center;letter-spacing:.3em;font-size:clamp(.8rem,1.4vw,1.1rem);opacity:calc(1 - var(--k,0) * 2)}
.stmt{max-width:1200px;margin:0 auto;padding:20vh 5vw}.words{font:400 clamp(1.8rem,4.6vw,4rem)/1.12 'Dela Gothic One';margin:0}.words span{opacity:.12;transition:opacity .3s}.words span.on{opacity:1}
.job{display:grid;grid-template-columns:40vw 1fr;gap:4vw;padding:12vh 5vw;border-top:2px solid #0e0e0e;align-items:start}
.yr{font:400 clamp(5rem,16vw,15rem)/.8 'Dela Gothic One';color:transparent;-webkit-text-stroke:2px #0e0e0e;position:sticky;top:10vh}
.jc h2{font:400 clamp(1.6rem,3.4vw,3rem)/1.05 'Dela Gothic One';margin:0}.jc h3{font-weight:600;margin:10px 0 20px}.jc em{font-weight:400;font-style:normal;opacity:.6}.jc ol{padding-left:24px;font-size:1.15rem}.jc li{margin:10px 0}
.skl{padding:10vh 5vw;background:#0e0e0e;color:#efeee9}.lbl{font:600 14px 'Familjen Grotesk';letter-spacing:.3em;text-transform:uppercase;margin:0 0 30px;opacity:.6}
.sw{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid #efeee933;overflow:hidden}.sw .t{font:400 calc(1.4rem + var(--v) * .045vw)/1.1 'Dela Gothic One';white-space:nowrap;transition:transform .9s cubic-bezier(.2,1,.3,1),color .3s;display:inline-block}.sw b{font-size:1rem;opacity:.6}.sw:hover .t{color:#ff4f00;transform:translateX(20px)}
.js .sw:not(.in) .t{transform:translateY(110%)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:6vw;padding:14vh 5vw}.two small{opacity:.6}
.end{background:#ff4f00;padding:14vh 5vw}.huge2{font:400 clamp(4rem,18vw,18rem)/.82 'Dela Gothic One';margin:0 0 6vh}.cl{display:grid;gap:0}
.cl a{display:flex;gap:16px;align-items:center;font:400 clamp(1.2rem,3vw,2.6rem) 'Dela Gothic One';padding:16px 0;border-top:2px solid #0e0e0e;text-decoration:none;overflow-wrap:anywhere;transition:padding .3s}.cl a:hover{padding-left:30px}.cl a span{min-width:0}
.js .job[data-r]{transition:opacity .8s}.js .job[data-r]:not(.in){opacity:0}.js .two>[data-r],.js .huge2{transition:opacity .8s,transform .8s}.js .two>[data-r]:not(.in),.js .huge2:not(.in){opacity:0;transform:translateY(50px)}
@media(max-width:760px){.job{grid-template-columns:1fr}.yr{position:relative;top:0}.two{grid-template-columns:1fr}.mega{height:160vh}}
"""
    js = r"""
var m=$('#m1'),hg=$('#hg');function fit(){var n=hg.textContent.length;hg.style.setProperty('--fs',Math.min(30,88/n))}fit();
var W=$$('#wd span');function up(){var r=m.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1);m.style.setProperty('--k',k);hg.style.transform='scale('+(1+k*2.5)+') translateX('+(-k*10)+'vw)';hg.style.opacity=1-k*.8;
var wr=$('#wd').getBoundingClientRect(),q=clamp((innerHeight*.8-wr.top)/(wr.height+innerHeight*.2),0,1),n=Math.floor(q*W.length);W.forEach(function(s,i){s.classList.toggle('on',CALM||i<n)})}
addEventListener('scroll',up);up();
"""
    return dict(title="Giant Type", fonts=["Dela Gothic One", "Familjen Grotesk:wght@400;600"], vars={}, css=css, body=body, js=js)


# 94 ─────────────────────────────────────────── Ribbon / thread timeline
def c94(p):
    X = ex(p)
    items = [("Origin", f"<p class='lead'>{e(p['summary'])}</p>")] + [(f"{x['y0']}", f"<h3>{e(x['role'])}</h3><b>{e(x['co'])} · {e(x['loc'])}</b><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in reversed(X)] + \
            [("Threads", _sk(p)), ("Roots", _ed(p)), ("Knots", _pr(p)), ("Tie in", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<header class="hd"><p class="k">{e(p['location'])}</p><h1>{e(p['name'])}</h1><p class="t">{e(p['title'])}</p></header>
<main class="tl" id="tl"><svg class="rib" id="rib" preserveAspectRatio="none"><defs><linearGradient id="rg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8fab"/><stop offset=".5" stop-color="#fb6f92"/><stop offset="1" stop-color="#c9184a"/></linearGradient></defs><path id="rp" class="rp"/><path id="rp2" class="rp2"/></svg>
{''.join(f'<section class="it {"r" if k%2 else "l"}" data-r><div class="knot"></div><div class="cd"><span class="tag">{t}</span>{h}</div></section>' for k,(t,h) in enumerate(items))}</main>"""
    css = r"""
body{background:#fff5f7;color:#3d1f2b;font:16px/1.65 'Readex Pro',sans-serif;overflow-x:clip}
.hd{min-height:80vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px}.k{letter-spacing:.4em;text-transform:uppercase;font-size:12px;color:#c9184a}
h1{font:400 clamp(3rem,11vw,8.5rem)/.95 'Italiana',serif;margin:10px 0}.t{font-size:1.2rem;color:#8a5a6a}
.tl{position:relative;max-width:1100px;margin:0 auto;padding:40px 20px 160px}
.rib{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}.rp{fill:none;stroke:url(#rg);stroke-width:14;stroke-linecap:round;stroke-dasharray:var(--L) var(--L);stroke-dashoffset:calc(var(--L) * (1 - var(--k,0)));filter:drop-shadow(0 6px 6px #c9184a44)}.rp2{fill:none;stroke:#fff;stroke-width:2;stroke-dasharray:4 10;opacity:.7;stroke-dashoffset:0}
.it{display:flex;margin:90px 0;position:relative}.it.r{justify-content:flex-end}
.cd{width:min(44%,460px);background:#fff;border-radius:24px;padding:26px 30px;box-shadow:0 20px 50px -20px #c9184a55;position:relative;z-index:1}
.knot{position:absolute;left:50%;top:40px;width:30px;height:30px;margin-left:-15px;border-radius:50%;background:#fb6f92;box-shadow:0 0 0 8px #fff5f7,0 0 0 10px #fb6f92;z-index:2;transform:scale(0);transition:transform .6s cubic-bezier(.3,1.8,.5,1)}.it.in .knot{transform:scale(1)}
.tag{font:400 2.2rem 'Italiana';color:#c9184a;display:block;line-height:1}.lead{font-size:1.15rem}h3{margin:6px 0 2px;font-size:1.2rem}.cd b{color:#8a5a6a;font-weight:400}.cd ul{padding-left:18px}.cd small{color:#8a5a6a}
.sk{display:grid;grid-template-columns:1fr 100px 30px;gap:8px;align-items:center;margin:4px 0}.sk i{height:6px;border-radius:3px;background:linear-gradient(90deg,#fb6f92 var(--v),#ffe5ec var(--v))}
.cl a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px dashed #fb6f9255;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:#c9184a}
.js .it[data-r] .cd{transition:opacity .8s,transform .8s cubic-bezier(.3,1.2,.5,1)}.js .it.l[data-r]:not(.in) .cd{opacity:0;transform:translateX(-60px) rotate(-3deg)}.js .it.r[data-r]:not(.in) .cd{opacity:0;transform:translateX(60px) rotate(3deg)}
@media(max-width:760px){.it,.it.r{justify-content:flex-end}.cd{width:calc(100% - 50px)}.knot{left:22px}.it{margin:50px 0}}
"""
    js = r"""
var tl=$('#tl'),rp=$('#rp'),rp2=$('#rp2'),sv=$('#rib');function build(){var b=tl.getBoundingClientRect(),K=$$('.knot'),pts=K.map(function(k){var r=k.getBoundingClientRect();return[r.left+r.width/2-b.left,r.top+r.height/2-b.top]});if(!pts.length)return;
var W=b.width,d='M'+pts[0][0]+' 0 ';var pv=[pts[0][0],0];pts.forEach(function(q,i){var sw=(i%2?-1:1)*Math.min(W*.35,260);d+='C'+(pv[0]+sw)+' '+(pv[1]+(q[1]-pv[1])*.4)+' '+(q[0]-sw)+' '+(q[1]-(q[1]-pv[1])*.4)+' '+q[0]+' '+q[1]+' ';pv=q});d+='L'+pv[0]+' '+(b.height);
sv.setAttribute('viewBox','0 0 '+W+' '+b.height);rp.setAttribute('d',d);rp2.setAttribute('d',d);var L=rp.getTotalLength();tl.style.setProperty('--L',L);up()}
function up(){var b=tl.getBoundingClientRect();tl.style.setProperty('--k',CALM?1:clamp((innerHeight*.7-b.top)/b.height,0,1))}
addEventListener('scroll',up);addEventListener('resize',build);setTimeout(build,200);document.fonts&&document.fonts.ready.then(build);
loop(function(t){rp2.style.strokeDashoffset=-t*30});
"""
    return dict(title="Ribbon Timeline", fonts=["Italiana", "Readex Pro:wght@400;600"], vars={}, css=css, body=body, js=js)


# 95 ─────────────────────────────────────────── Neon sign gallery
def c95(p):
    X = ex(p)
    cols = ["#ff2a6d", "#05d9e8", "#f9f871", "#7cff6b", "#d16ba5", "#ff9f1c"]
    signs = [("OPEN FOR WORK", f"<p class='lead'>{e(p['summary'])}</p><p><small>{e(p['title'])} · {e(p['location'])}</small></p>")] + \
            [(e(x["co"]), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} · {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in X] + \
            [("SKILLS", _sk(p)), ("SCHOOLED", _ed(p)), ("AFTER DARK", _pr(p)), ("CALL ME", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<header class="hd"><div class="tube big" style="--c:#ff2a6d" data-t>{e(first(p))}</div><div class="tube sub" style="--c:#05d9e8" data-t>{e(p['title'])}</div><div class="brick"></div></header>
<main class="wall">{''.join(f'<section class="sg" style="--c:{cols[k%6]}" data-r><div class="tube h" data-t>{t}</div><div class="plate">{h}</div><i class="wire"></i></section>' for k,(t,h) in enumerate(signs))}</main>
<footer class="sw"><button id="sw" aria-label="power">⏻ <span>LIGHTS</span></button></footer>"""
    css = r"""
body{background:#0c0a10;color:#e8e3f0;font:16px/1.6 'Sarabun',sans-serif;overflow-x:clip;background-image:linear-gradient(#ffffff06 2px,transparent 2px),linear-gradient(90deg,#ffffff06 2px,transparent 2px);background-size:120px 60px,120px 60px;background-position:0 0,60px 30px}
body.off .tube{color:#3a3440;text-shadow:none}
.hd{min-height:90vh;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:10px;text-align:center;padding:30px}
.tube{font:400 clamp(1.8rem,4vw,3rem)/1.1 'Neonderthaw',cursive;color:#fff;text-shadow:0 0 4px #fff,0 0 10px var(--c),0 0 24px var(--c),0 0 50px var(--c),0 0 90px var(--c);transition:color .2s,text-shadow .2s}
.tube.big{font-size:clamp(5rem,18vw,13rem)}.tube.sub{font:600 clamp(1rem,2.4vw,1.6rem) 'Sarabun';letter-spacing:.4em;text-transform:uppercase}
.tube.flk{animation:fk 3s infinite}@keyframes fk{0%,19%,21%,23%,55%,57%,100%{opacity:1}20%,22%,56%{opacity:.25}}
.tube.dead{color:#3a3440;text-shadow:none}
.wall{max-width:1200px;margin:0 auto;padding:40px 20px 120px;display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:60px 40px}
.sg{position:relative;padding-top:20px}.tube.h{text-align:center;font-size:clamp(1.8rem,3.4vw,2.6rem);margin-bottom:16px;overflow-wrap:anywhere}
.plate{border:2px solid var(--c);border-radius:16px;padding:22px 26px;background:#14101acc;box-shadow:0 0 20px color-mix(in srgb,var(--c) 40%,transparent),inset 0 0 20px color-mix(in srgb,var(--c) 15%,transparent)}
.wire{position:absolute;left:50%;top:-40px;width:2px;height:60px;background:#333}
.lead{margin:0}small{color:#9c93ad}h3{margin:0;font-size:1.2rem;color:var(--c)}.plate ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 110px 30px;gap:8px;align-items:center;margin:4px 0}.sk i{height:4px;border-radius:2px;background:var(--c);width:var(--v);box-shadow:0 0 8px var(--c)}.sk b{color:var(--c)}
.cl a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #ffffff14;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:var(--c);text-shadow:0 0 10px var(--c)}
.js .sg[data-r] .tube{transition:color .1s,text-shadow .1s}.js .sg[data-r]:not(.in) .tube{color:#3a3440;text-shadow:none}.js .sg[data-r] .plate{transition:opacity .6s .3s}.js .sg[data-r]:not(.in) .plate{opacity:0}
.sw{position:fixed;right:20px;bottom:20px;z-index:5}.sw button{background:#14101a;border:2px solid #05d9e8;color:#05d9e8;border-radius:30px;padding:10px 18px;cursor:pointer;font:600 13px 'Sarabun';letter-spacing:.2em;box-shadow:0 0 14px #05d9e866}
@media(max-width:420px){.wall{grid-template-columns:1fr}.sk{grid-template-columns:1fr 30px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var T=$$('[data-t]');T.forEach(function(t,i){if(i%3===1)t.classList.add('flk')});
if(!CALM){var hd=$$('.hd .tube');hd.forEach(function(t){t.classList.add('dead')});hd.forEach(function(t,i){var n=0;var iv=setInterval(function(){t.classList.toggle('dead');if(++n>5+i*2){clearInterval(iv);t.classList.remove('dead')}},110)})}
var b=$('#sw');b.onclick=function(){document.body.classList.toggle('off');try{var a=new(window.AudioContext||window.webkitAudioContext)(),o=a.createOscillator(),g=a.createGain();o.frequency.value=120;o.type='sawtooth';g.gain.setValueAtTime(.05,a.currentTime);g.gain.exponentialRampToValueAtTime(.001,a.currentTime+.15);o.connect(g).connect(a.destination);o.start();o.stop(a.currentTime+.15)}catch(err){}};
"""
    return dict(title="Neon Gallery", fonts=["Neonderthaw", "Sarabun:wght@400;600"], vars={}, css=css, body=body, js=js)


# 96 ─────────────────────────────────────────── Glitch art
def c96(p):
    X = ex(p)
    secs = [("0x01", "PROFILE", f"<p class='lead'>{e(p['summary'])}</p><p><small>{e(p['title'])} // {e(p['location'])} // {yrs(p)}Y</small></p>")] + \
           [(f"0x{k+2:02X}", e(x["co"]).upper(), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} // {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for k, x in enumerate(X)] + \
           [("0xSK", "SKILLS", _sk(p)), ("0xED", "EDUCATION", _ed(p)), ("0xXT", "EXTRA", _pr(p)), ("0xFF", "CONTACT", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<div class="noise"></div><div class="rgb"></div><header class="hd"><h1 class="gl" data-t="{e(p['name'].upper())}">{e(p['name'].upper())}</h1><p class="sub"><span id="sc"></span><i>_</i></p><div class="bars">{''.join(f'<i style="--k:{k}"></i>' for k in range(7))}</div></header>
<main>{''.join(f'<section class="blk" data-r><div class="adr">{a}</div><div class="bx"><h2 class="gl" data-t="{t}">{t}</h2>{h}</div></section>' for a,t,h in secs)}</main>"""
    css = r"""
body{background:#050505;color:#e7e7e7;font:15px/1.6 'Chivo Mono',monospace;overflow-x:clip}
.noise{position:fixed;inset:-50%;z-index:50;pointer-events:none;opacity:.07;background:repeating-conic-gradient(#fff 0 1%,transparent 0 2%) 0 0/3px 3px;animation:nz .4s steps(3) infinite}@keyframes nz{33%{transform:translate(1%,2%)}66%{transform:translate(-2%,-1%)}}
.rgb{position:fixed;inset:0;z-index:49;pointer-events:none;background:repeating-linear-gradient(#0000 0 2px,#0003 2px 3px)}
.hd{min-height:100vh;display:flex;flex-direction:column;justify-content:center;padding:6vw;position:relative;overflow:hidden}
h1{font:900 clamp(3rem,12vw,10rem)/.85 'Tourney',sans-serif;margin:0;letter-spacing:-.02em}
.gl{position:relative;display:inline-block}.gl::before,.gl::after{content:attr(data-t);position:absolute;left:0;top:0;width:100%;overflow:hidden}
.gl::before{color:#ff0055;transform:translate(var(--gx,-3px),0);clip-path:inset(var(--c1,20%) 0 var(--c2,60%) 0);mix-blend-mode:screen}.gl::after{color:#00ffd5;transform:translate(calc(var(--gx,-3px) * -1),0);clip-path:inset(var(--c3,60%) 0 var(--c4,10%) 0);mix-blend-mode:screen}
.sub{font-size:clamp(1rem,2vw,1.4rem);color:#00ffd5;margin-top:20px}.sub i{animation:bk 1s steps(1) infinite;font-style:normal}@keyframes bk{50%{opacity:0}}
.bars{position:absolute;right:6vw;top:10vh;bottom:10vh;display:flex;gap:4px}.bars i{width:clamp(6px,1.2vw,16px);background:hsl(calc(var(--k) * 50),100%,55%);animation:br calc(.6s + var(--k) * .13s) steps(4) infinite alternate;transform-origin:bottom}@keyframes br{from{transform:scaleY(.2)}to{transform:scaleY(1)}}
main{max-width:1100px;margin:0 auto;padding:0 5vw 120px}
.blk{display:grid;grid-template-columns:110px 1fr;gap:30px;padding:60px 0;border-top:1px dashed #333}.adr{color:#ff0055;font-size:13px}
h2{font:900 clamp(1.8rem,5vw,3.6rem)/1 'Tourney';margin:0 0 16px}.lead{font-size:1.15rem}small{color:#888}h3{color:#00ffd5;margin:0;font-weight:600}.bx ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 180px 34px;gap:10px;align-items:center;margin:6px 0}.sk i{height:12px;background:repeating-linear-gradient(90deg,#00ffd5 0 3px,transparent 3px 5px) 0/var(--v) 100% no-repeat,#151515}
.cl a{display:flex;gap:10px;align-items:center;padding:12px;margin:6px 0;border:1px solid #333;text-decoration:none;overflow-wrap:anywhere;transition:.15s}.cl a:hover{background:#ff0055;color:#000;transform:translate(3px,-3px);box-shadow:-3px 3px 0 #00ffd5}
.js .blk[data-r] .bx{transition:opacity .15s steps(2),transform .3s steps(3),filter .4s}.js .blk[data-r]:not(.in) .bx{opacity:0;transform:skewX(30deg);filter:blur(4px)}
@media(max-width:640px){.blk{grid-template-columns:1fr;gap:8px}.bars{opacity:.35}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var G=$$('.gl');function gl(){G.forEach(function(g){var on=Math.random()<.35;g.style.setProperty('--gx',(on?(Math.random()*16-8):-2)+'px');['--c1','--c2','--c3','--c4'].forEach(function(v){g.style.setProperty(v,Math.random()*80+'%')})})}
if(!CALM)setInterval(gl,140);var s=$('#sc');typeIt(s,'> '+window.CV.title.toUpperCase()+' :: SIGNAL ACQUIRED',40);
addEventListener('pointermove',function(ev){document.body.style.setProperty('filter',Math.random()<.04?'hue-rotate('+(Math.random()*90)+'deg)':'')});
"""
    return dict(title="Glitch Art", fonts=["Tourney:wght@900", "Chivo Mono:wght@400;600"], vars={}, css=css, body=body, js=js)


# 97 ─────────────────────────────────────────── Generative flow field
def c97(p):
    X = ex(p)
    secs = [("Prologue", f"<p class='lead'>{e(p['summary'])}</p>")] + [(e(x["co"]), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} · {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for x in X] + \
           [("Medium", _sk(p)), ("Training", _ed(p)), ("Studies", _pr(p)), ("Commission", f"<div class='cl'>{_cl(p)}</div>")]
    body = f"""<canvas id="ff"></canvas><header class="hd"><p class="k">A generative portrait · seed {yrs(p)}{len(X)}</p><h1><i>{e(first(p))}</i><br>{e(last(p))}</h1><p class="t">{e(p['title'])} — {e(p['location'])}</p><button id="rs">↻ New seed</button></header>
<main class="gal">{''.join(f'<section class="pl" data-r><span class="no">No. {k+1:02d}</span><h2>{t}</h2><div class="tx">{h}</div></section>' for k,(t,h) in enumerate(secs))}</main>"""
    css = r"""
body{background:#f7f3ea;color:#1b1b1b;font:16px/1.65 'Geologica',sans-serif;overflow-x:clip}
#ff{position:fixed;inset:0;width:100%;height:100%;z-index:0}
.hd,.gal{position:relative;z-index:1}
.hd{min-height:100vh;display:flex;flex-direction:column;justify-content:center;padding:6vw;max-width:900px}
.k{letter-spacing:.25em;text-transform:uppercase;font-size:12px}h1{font:400 clamp(3.6rem,12vw,10rem)/.88 'Instrument Serif',serif;margin:10px 0}h1 i{color:#d1495b}.t{font-size:1.2rem}
#rs{align-self:flex-start;background:#1b1b1b;color:#f7f3ea;border:0;border-radius:30px;padding:10px 20px;cursor:pointer;font:500 14px 'Geologica';margin-top:10px}
.gal{max-width:1200px;margin:0 auto;padding:0 6vw 140px;display:grid;grid-template-columns:repeat(2,1fr);gap:40px}
.pl{background:#f7f3eaee;backdrop-filter:blur(6px);padding:30px;border:1px solid #1b1b1b;box-shadow:12px 12px 0 #1b1b1b}.pl:nth-child(3n+1){grid-column:span 2}
.no{font:italic 400 1.2rem 'Instrument Serif';color:#d1495b}h2{font:400 2.6rem/1 'Instrument Serif';margin:4px 0 14px}h3{margin:0;font-weight:600}small{color:#6b6459}.lead{font:400 1.6rem/1.35 'Instrument Serif';margin:0}.tx ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 150px 30px;gap:10px;align-items:center;margin:4px 0}.sk i{height:2px;background:linear-gradient(90deg,#1b1b1b var(--v),#1b1b1b22 var(--v))}
.cl a{display:flex;gap:10px;align-items:center;padding:12px 0;border-bottom:1px solid #1b1b1b;text-decoration:none;font:400 1.3rem 'Instrument Serif';overflow-wrap:anywhere}.cl a:hover{color:#d1495b}
.js [data-r]{transition:opacity .9s,transform .9s,box-shadow .9s}.js [data-r]:not(.in){opacity:0;transform:translate(12px,12px);box-shadow:0 0 0 #1b1b1b}
@media(max-width:760px){.gal{grid-template-columns:1fr}.pl:nth-child(3n+1){grid-column:auto}.sk{grid-template-columns:1fr 30px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var c=$('#ff'),x=c.getContext('2d'),W,H,P=[],seed=1,mx=-1,my=-1,pal=[['#d1495b','#edae49','#00798c','#30638e','#003d5b'],['#264653','#2a9d8f','#e9c46a','#f4a261','#e76f51'],['#5f0f40','#9a031e','#fb8b24','#e36414','#0f4c5c']],pi=0;
function rs(){W=c.width=innerWidth;H=c.height=innerHeight;x.fillStyle='#f7f3ea';x.fillRect(0,0,W,H);P=[];for(var i=0;i<(innerWidth<700?500:1200);i++)P.push({x:Math.random()*W,y:Math.random()*H,l:Math.random()*200,c:pal[pi][i%5]})}
function ang(px,py,t){return(Math.sin(px*.004+seed)+Math.cos(py*.005-seed*.7)+Math.sin((px+py)*.002+t*.1))*Math.PI}
rs();addEventListener('resize',rs);addEventListener('pointermove',function(ev){mx=ev.clientX;my=ev.clientY});
$('#rs').onclick=function(){seed=Math.random()*100;pi=(pi+1)%pal.length;rs()};
var steps=CALM?400:0;function frame(t){x.globalAlpha=.03;x.fillStyle='#f7f3ea';x.fillRect(0,0,W,H);x.globalAlpha=.55;x.lineWidth=1.1;
P.forEach(function(p){var a=ang(p.x,p.y+scrollY*.3,t),vx=Math.cos(a)*1.6,vy=Math.sin(a)*1.6;if(mx>0){var dx=p.x-mx,dy=p.y-my,d=dx*dx+dy*dy;if(d<14000){vx+=dx/Math.sqrt(d)*2;vy+=dy/Math.sqrt(d)*2}}
x.strokeStyle=p.c;x.beginPath();x.moveTo(p.x,p.y);p.x+=vx;p.y+=vy;x.lineTo(p.x,p.y);x.stroke();if(--p.l<0||p.x<0||p.x>W||p.y<0||p.y>H){p.x=Math.random()*W;p.y=Math.random()*H;p.l=100+Math.random()*200}})}
if(CALM){for(var i=0;i<steps;i++)frame(i/60)}else loop(frame);
"""
    return dict(title="Generative Flow", fonts=["Instrument Serif:ital@0;1", "Geologica:wght@400;500;600"], vars={}, css=css, body=body, js=js)


# 98 ─────────────────────────────────────────── Work / life split slider
def c98(p):
    X = ex(p)
    work = f"""<h2>At work</h2><p class="lead">{e(p['summary'])}</p>{''.join(f'<div class="job"><small>{e(x["dates"])}</small><h3>{e(x["role"])} · {e(x["co"])}</h3><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for x in X)}<h2>Toolkit</h2>{_sk(p)}"""
    life = f"""<h2>Off the clock</h2><p class="lead">When I'm not working, you'll find me into {', '.join(e(i).lower() for i in p['interests'])}.</p><div class="chips">{''.join(f'<span>{e(i)}</span>' for i in p['interests'])}</div>
<h2>Languages I speak</h2>{''.join(f'<p><b>{e(n)}</b> {"●"*l}{"○"*(5-l)}</p>' for n,l in p['languages'])}<h2>Things I made for fun</h2>{_pr(p)}<h2>Where I learned</h2>{_ed(p)}"""
    body = f"""<header class="hd"><h1><span class="w">{e(first(p))}</span><span class="amp">&amp;</span><span class="l">{e(last(p))}</span></h1><p>{e(p['title'])} · {e(p['location'])} · drag the handle to balance work &amp; life</p></header>
<section class="cmp" id="cmp"><div class="side work"><div class="in2">{work}</div></div><div class="side life" id="life"><div class="in2">{life}</div></div><div class="hdl" id="hdl"><span>⟷</span></div><div class="pct"><b id="pw">50</b>% work · <b id="pl">50</b>% life</div></section>
<footer class="ft"><h2>Whichever side you like — let's talk.</h2><div class="cl">{_cl(p)}</div></footer>"""
    css = r"""
body{background:#fbf7f0;color:#1e1b18;font:16px/1.6 'Alexandria',sans-serif;overflow-x:clip}
.hd{text-align:center;padding:60px 20px 30px}h1{font:400 clamp(3rem,10vw,8rem)/.9 'Abril Fatface',serif;margin:0;display:flex;justify-content:center;flex-wrap:wrap;gap:.2em;align-items:center}.w{color:#1d3557}.l{color:#e76f51}.amp{font-size:.6em;color:#bbb;animation:sp 6s linear infinite;display:inline-block}@keyframes sp{to{transform:rotate(360deg)}}.hd p{color:#77706a}
.cmp{position:relative;max-width:1300px;margin:0 auto;height:min(82vh,780px);border-radius:24px;overflow:hidden;box-shadow:0 30px 60px -30px #0006;--s:50%;touch-action:pan-y}
.side{position:absolute;inset:0;overflow:auto;scrollbar-width:thin}.work{background:#1d3557;color:#f1faee}.life{background:#ffe8d6;color:#3d2c22;clip-path:inset(0 0 0 var(--s))}
.in2{padding:40px 5%;width:100%}.work .in2{padding-right:calc(100% - var(--s) + 5%)}.life .in2{padding-left:calc(var(--s) + 5%)}
h2{font:400 2rem 'Abril Fatface';margin:24px 0 10px}.lead{font-size:1.2rem}.job{border-top:1px solid #f1faee33;padding:12px 0}.job h3{margin:0;font-size:1.1rem}.job small{color:#a8dadc}.job ul{padding-left:18px;margin:4px 0}
.sk{display:grid;grid-template-columns:1fr 100px 30px;gap:8px;align-items:center;margin:4px 0}.sk i{height:8px;border-radius:4px;background:linear-gradient(90deg,#a8dadc var(--v),#ffffff1a var(--v))}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips span{background:#e76f51;color:#fff;border-radius:30px;padding:6px 16px;font-weight:600;animation:bo 3s ease-in-out infinite}.chips span:nth-child(2){animation-delay:.4s}.chips span:nth-child(3){animation-delay:.8s}.chips span:nth-child(4){animation-delay:1.2s}@keyframes bo{50%{transform:translateY(-5px) rotate(-2deg)}}
.life small{color:#9a7b66}
.hdl{position:absolute;top:0;bottom:0;left:var(--s);width:4px;margin-left:-2px;background:#fff;cursor:ew-resize;z-index:3;touch-action:none}.hdl span{position:absolute;top:50%;left:50%;width:56px;height:56px;margin:-28px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.4rem;box-shadow:0 6px 20px #0005;transition:transform .2s}.hdl:hover span{transform:scale(1.12)}
.pct{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);background:#fffd;color:#1e1b18;padding:6px 16px;border-radius:20px;font-size:13px;z-index:3;white-space:nowrap}
.ft{max-width:1000px;margin:0 auto;padding:60px 20px 100px;text-align:center}.ft h2{font-size:clamp(1.6rem,4vw,2.6rem)}.cl{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}.cl a{display:flex;gap:8px;align-items:center;padding:12px 18px;border-radius:30px;border:2px solid #1d3557;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{background:#1d3557;color:#fff}
@media(max-width:700px){.cmp{height:auto;border-radius:0}.side{position:relative;overflow:visible}.life{clip-path:none}.in2,.work .in2,.life .in2{padding:30px 20px}.hdl,.pct{display:none}.sk{grid-template-columns:1fr 30px}.sk i{grid-column:1/-1;grid-row:2}}
html.thumb .cmp{--s:50%}
"""
    js = r"""
var cm=$('#cmp'),h=$('#hdl'),dn=false;function set(v){v=clamp(v,8,92);cm.style.setProperty('--s',v+'%');$('#pw').textContent=Math.round(v);$('#pl').textContent=100-Math.round(v)}
function at(ev){var r=cm.getBoundingClientRect();set((ev.clientX-r.left)/r.width*100)}
h.addEventListener('pointerdown',function(ev){dn=true;h.setPointerCapture(ev.pointerId)});h.addEventListener('pointermove',function(ev){if(dn)at(ev)});h.addEventListener('pointerup',function(){dn=false});
var auto=!CALM;cm.addEventListener('pointerdown',function(){auto=false});onView(cm,function(){if(!auto)return;var t0=performance.now();loop(function(){if(!auto)return false;var t=(performance.now()-t0)/1000;set(50+Math.sin(t*1.2)*30*Math.max(0,1-t/5));return t<5})});
"""
    return dict(title="Work / Life", fonts=["Abril Fatface", "Alexandria:wght@400;600"], vars={}, css=css, body=body, js=js)


# 99 ─────────────────────────────────────────── Radio frequency tuner
def c99(p):
    X = ex(p)
    st = [(88.1, "KPRO", "Profile", f"<p class='lead'>{e(p['summary'])}</p><p><small>{e(p['title'])} · {e(p['location'])}</small></p>")]
    fq = [91.5, 94.7, 97.3, 99.9]
    for k, x in enumerate(X):
        st.append((fq[k % 4], f"K{e(x['co'][:3]).upper()}", e(x["co"]), f"<h3>{e(x['role'])}</h3><small>{e(x['dates'])} · {e(x['loc'])}</small><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>"))
    st += [(101.1, "KSKL", "Skills FM", _sk(p)), (103.5, "KEDU", "Education", _ed(p)), (105.9, "KFUN", "Side Projects", _pr(p)), (107.7, "KCALL", "Request line", f"<div class='cl'>{_cl(p)}</div>")]
    data = json.dumps([[f, c, n, h] for f, c, n, h in st]).replace("</", "<\\/")
    marks = "".join(f'<i class="mk" style="--f:{(f-87.5)/21*100:.2f}%"><span>{f}</span></i>' for f, _, _, _ in st)
    body = f"""<main class="radio"><div class="top"><div class="hndl"></div></div><div class="face"><div class="spk">{''.join('<i></i>' for _ in range(60))}</div>
<div class="panel"><div class="brand">{e(first(p).upper())} <span>WAVE</span> {yrs(p)}00</div><div class="dial" id="dial"><div class="scale">{''.join(f'<em style="--f:{(v-87.5)/21*100:.2f}%">{v}</em>' for v in range(88,109,2))}</div>{marks}<div class="ndl" id="ndl"></div></div>
<div class="disp"><b id="fq">88.1</b><span id="cs">KPRO</span><span id="sig">▂▄▆█</span></div><div class="knobs"><div class="knob" id="tk"><i></i></div><input type="range" id="tune" min="875" max="1085" value="881" aria-label="tune"><div class="knob v"><i></i></div></div><p class="hint">drag the tuner or tap a station</p>
<div class="presets">{''.join(f'<button data-f="{f}">{n}</button>' for f,_,n,_ in st)}</div></div></div><div class="feet"><i></i><i></i></div></main>
<section class="air" id="air"><canvas id="wave"></canvas><div class="onair">● ON AIR</div><h1>{e(p['name'])}</h1><h2 id="sn"></h2><div id="sb"></div></section>
<section class="log">{''.join(f'<article data-r><em>{f} · {c}</em><h3>{n}</h3><div>{h}</div></article>' for f,c,n,h in st)}</section>
<script>window.RD={data};</script>"""
    css = r"""
body{background:#e8dcc4;color:#2b211a;font:15px/1.6 'Encode Sans',sans-serif;overflow-x:clip;background-image:radial-gradient(#00000010 1px,transparent 1px);background-size:6px 6px}
.radio{max-width:980px;margin:40px auto 0;padding:0 16px}.top{height:50px;display:flex;justify-content:center}.hndl{width:50%;height:60px;border:14px solid #5c3d24;border-bottom:0;border-radius:40px 40px 0 0}
.face{background:linear-gradient(#8b5a2b,#6f4518);border-radius:30px;padding:26px;display:grid;grid-template-columns:240px 1fr;gap:24px;box-shadow:0 30px 60px #0006,inset 0 2px 0 #c89660}
.spk{background:#3b2a1a;border-radius:20px;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;padding:20px;box-shadow:inset 0 0 20px #000a}.spk i{aspect-ratio:1;border-radius:50%;background:radial-gradient(#111 40%,#2a1c10 70%);transform:scale(var(--b,1));transition:transform .05s}
.panel{background:#f3e9d2;border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:12px;box-shadow:inset 0 0 0 3px #c9a66b}
.brand{font:400 1.4rem 'Turret Road',sans-serif;letter-spacing:.2em;color:#6f4518;text-align:center}.brand span{color:#c1121f}
.dial{position:relative;height:90px;background:linear-gradient(#fff7e0,#f0dcae);border:3px solid #6f4518;border-radius:10px;overflow:hidden}
.scale{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#6f451866 0 1px,transparent 1px 1%)}.scale em{position:absolute;left:var(--f);top:6px;font:700 12px 'Turret Road';font-style:normal;transform:translateX(-50%)}
.mk{position:absolute;left:var(--f);bottom:0;width:2px;height:30px;background:#c1121f}.mk span{position:absolute;bottom:32px;left:50%;transform:translateX(-50%);font-size:9px;color:#c1121f;font-weight:700;white-space:nowrap}
.ndl{position:absolute;top:0;bottom:0;left:var(--n,2.86%);width:3px;margin-left:-1px;background:#c1121f;box-shadow:0 0 10px #ff4d4d}
.disp{display:flex;align-items:center;gap:14px;background:#0f1d0f;border-radius:8px;padding:8px 16px;color:#a7ff83;font:400 1.6rem 'Turret Road';text-shadow:0 0 8px #a7ff83}.disp b{font-weight:400}#sig{margin-left:auto;font-size:1rem;letter-spacing:2px;opacity:var(--sg,1)}
.knobs{display:flex;align-items:center;gap:16px}.knob{width:64px;height:64px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#d9b77a,#6f4518);box-shadow:0 4px 10px #0006;position:relative;transform:rotate(var(--a,0deg));flex:none}.knob i{position:absolute;left:50%;top:6px;width:4px;height:16px;background:#2b211a;transform:translateX(-50%);border-radius:2px}.knob.v{width:48px;height:48px}
#tune{flex:1;accent-color:#c1121f}.hint{margin:0;font-size:12px;color:#8a6a4a;text-align:center}
.presets{display:flex;flex-wrap:wrap;gap:6px}.presets button{flex:1 1 auto;background:#2b211a;color:#f3e9d2;border:0;border-radius:6px;padding:8px 10px;font:600 12px 'Encode Sans';cursor:pointer;box-shadow:0 3px 0 #000}.presets button.on{background:#c1121f;transform:translateY(2px);box-shadow:0 1px 0 #000}
.feet{display:flex;justify-content:space-between;padding:0 60px}.feet i{width:50px;height:16px;background:#3b2a1a;border-radius:0 0 10px 10px}
.air{max-width:980px;margin:30px auto;padding:30px;background:#2b211a;color:#f3e9d2;border-radius:20px;position:relative;overflow:hidden;min-height:300px}
#wave{position:absolute;left:0;right:0;top:0;width:100%;height:100px;opacity:.5}.onair{position:relative;display:inline-block;background:#c1121f;color:#fff;font:700 12px 'Turret Road';letter-spacing:.2em;padding:4px 12px;border-radius:4px;animation:oa 1.2s infinite}@keyframes oa{50%{opacity:.5}}
.air h1{position:relative;font:400 clamp(2rem,6vw,3.6rem) 'Turret Road';margin:40px 0 0}.air h2{position:relative;color:#f6bd60;font:400 1.4rem 'Turret Road';margin:0 0 10px}#sb{position:relative;transition:opacity .3s}#sb.fz{opacity:.1;filter:blur(3px)}
.lead{font-size:1.15rem}small{opacity:.7}.air ul,.log ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 140px 30px;gap:10px;align-items:center;margin:4px 0}.sk i{height:10px;background:repeating-linear-gradient(90deg,#f6bd60 0 4px,transparent 4px 6px) 0/var(--v) 100% no-repeat,#ffffff14}
.cl a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #ffffff22;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:#f6bd60}
.log{max-width:980px;margin:0 auto 80px;padding:0 16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}.log article{background:#f3e9d2;border-radius:14px;padding:18px;border-left:6px solid #c1121f}.log em{font:400 13px 'Turret Road';font-style:normal;color:#c1121f}.log h3{margin:2px 0 6px}.log .sk i{background:repeating-linear-gradient(90deg,#c1121f 0 4px,transparent 4px 6px) 0/var(--v) 100% no-repeat,#0001}.log .cl a{border-color:#0002}
.js [data-r]{transition:opacity .5s,transform .5s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:760px){.face{grid-template-columns:1fr;padding:14px}.spk{grid-template-columns:repeat(12,1fr);gap:4px;padding:10px}.spk i:nth-child(n+25){display:none}.sk{grid-template-columns:1fr 30px}.sk i{grid-column:1/-1;grid-row:2}.mk span{display:none}}
"""
    js = r"""
var S=window.RD,tn=$('#tune'),ndl=$('#ndl'),cur=-1,SP=$$('.spk i'),wv=$('#wave'),wx=wv.getContext('2d'),sig=0,tgt=881;
function near(f){var b=0,bd=99;S.forEach(function(s,i){var d=Math.abs(s[0]-f);if(d<bd){bd=d;b=i}});return[b,bd]}
function setF(v){tn.value=v;var f=v/10;ndl.style.setProperty('--n',(f-87.5)/21*100+'%');$('#fq').textContent=f.toFixed(1);$('#tk').style.setProperty('--a',(v-875)*1.6+'deg');var r=near(f);sig=clamp(1-r[1]/.6,0,1);$('#sig').style.setProperty('--sg',.2+sig*.8);
var sb=$('#sb');if(sig>.6){if(r[0]!==cur){cur=r[0];$('#cs').textContent=S[cur][1];$('#sn').textContent=S[cur][0]+' FM · '+S[cur][2];sb.innerHTML=S[cur][3];$$('.presets button').forEach(function(b,i){b.classList.toggle('on',i===cur)})}sb.classList.remove('fz')}else{sb.classList.add('fz');$('#cs').textContent='~ static ~'}}
tn.addEventListener('input',function(){tgt=+tn.value;setF(+tn.value);auto=false});
$$('.presets button').forEach(function(b){b.onclick=function(){tgt=Math.round(+b.dataset.f*10);auto=false}});
var dl=$('#dial'),dn=false;dl.addEventListener('pointerdown',function(ev){dn=true;mv(ev)});addEventListener('pointerup',function(){dn=false});addEventListener('pointermove',function(ev){if(dn)mv(ev)});function mv(ev){var r=dl.getBoundingClientRect();tgt=Math.round(875+clamp((ev.clientX-r.left)/r.width,0,1)*210);auto=false}
var auto=!CALM,ai=0,at=0;setF(881);var cv=881;
loop(function(t){if(auto&&t-at>3.5){at=t;ai=(ai+1)%S.length;tgt=Math.round(S[ai][0]*10)}cv+=(tgt-cv)*(CALM?1:.08);if(Math.abs(tgt-cv)>.3||CALM)setF(Math.round(cv));
var W=wv.width=wv.clientWidth,H=wv.height=100;wx.strokeStyle='#f6bd60';wx.lineWidth=2;wx.beginPath();for(var i=0;i<W;i+=3){var y=H/2+Math.sin(i*.04+t*6)*20*sig+(Math.random()-.5)*30*(1-sig);i?wx.lineTo(i,y):wx.moveTo(i,y)}wx.stroke();
SP.forEach(function(s,i){s.style.setProperty('--b',1+(Math.sin(t*12+i)*.06+Math.random()*.04)*(sig+.2))})});
"""
    return dict(title="Radio Tuner", fonts=["Turret Road:wght@400;700", "Encode Sans:wght@400;600"], vars={}, css=css, body=body, js=js)


# 100 ────────────────────────────────────────── Cinematic finale
def c100(p):
    X = ex(p)
    scenes = [("SCENE 1", "EXT. THE BEGINNING — DAY", f"<p class='lead'>{e(p['summary'])}</p>")] + \
             [(f"SCENE {k+2}", f"INT. {e(x['co']).upper()} — {e(x['loc']).upper()} — {x['y0']}", f"<h3>{e(p['name'].split()[0]).upper()} <small>(as {e(x['role'])})</small></h3><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>") for k, x in enumerate(reversed(X))]
    n = len(scenes)
    scenes += [(f"SCENE {n+1}", "MONTAGE — SKILLS", _sk(p)), (f"SCENE {n+2}", "FLASHBACK — EDUCATION", _ed(p)), (f"SCENE {n+3}", "B-ROLL — PROJECTS", _pr(p))]
    body = f"""<div class="intro" id="intro"><div class="clap" id="clap"><div class="stick"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="slate"><div class="r"><span>PROD.</span><b>THE {e(last(p).upper())} STORY</b></div><div class="r3"><div><span>ROLL</span><b>{yrs(p):02d}</b></div><div><span>SCENE</span><b>01</b></div><div><span>TAKE</span><b>1</b></div></div><div class="r"><span>DIRECTOR</span><b>{e(p['name'])}</b></div></div></div><div class="cd" id="cd">3</div></div>
<div class="bars t"></div><div class="bars b"></div><div class="grain"></div>
<header class="title"><p class="pres">A {e(p['location'].split(',')[0])} PRODUCTION</p><h1>{e(p['name'])}</h1><p class="tag">{e(p['title'])} · {yrs(p)} years in the making</p><div class="stars">★★★★★ <span>"A career you can't look away from." — Every Recruiter</span></div></header>
<main class="script">{''.join(f'<section class="scn" data-r><div class="sh"><span>{a}</span><b>{b}</b></div><div class="sb">{h}</div></section>' for a,b,h in scenes)}</main>
<section class="credits" id="cr"><div class="roll" id="roll"><h2>STARRING</h2><p class="big">{e(p['name'])}</p><h2>AS</h2><p>{e(p['title'])}</p><h2>FEATURING</h2>{''.join(f'<p>{e(x["co"])} <small>as</small> {e(x["role"])}</p>' for x in X)}<h2>SPECIAL EFFECTS</h2>{''.join(f'<p>{e(n)}</p>' for n,_ in p['skills'])}
<h2>FILMED ON LOCATION IN</h2><p>{' · '.join(sorted(set(e(x['loc']) for x in X)))}</p><h2>SOUNDTRACK</h2><p>{' · '.join(e(i) for i in p['interests'])}</p><h2>COMING SOON TO YOUR TEAM</h2><div class="cl">{_cl(p)}</div><p class="end">THE END?</p></div></section>"""
    css = r"""
body{background:#0a0a0a;color:#efe6d6;font:17px/1.65 'Crimson Text',serif;overflow-x:clip}
.intro{position:fixed;inset:0;z-index:60;background:#0a0a0a;display:grid;place-items:center;transition:opacity .8s,visibility .8s}.intro.gone{opacity:0;visibility:hidden}
.clap{width:min(460px,86vw);transition:transform .5s}.stick{height:56px;background:repeating-linear-gradient(-60deg,#111 0 30px,#f5f5f5 30px 60px);border:3px solid #f5f5f5;transform-origin:4px 100%;transform:rotate(-24deg);transition:transform .18s cubic-bezier(.6,0,1,.6)}.clap.snap .stick{transform:rotate(0)}.stick i{display:none}
.slate{background:#141414;border:3px solid #f5f5f5;border-top:0;padding:14px;font:400 1rem 'Bebas Neue',sans-serif;letter-spacing:.06em}.slate span{display:block;font-size:.8rem;color:#999}.slate b{font-weight:400;font-size:1.5rem;color:#f5f5f5}.r{border-bottom:2px solid #f5f5f5;padding:6px 0}.r3{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:2px solid #f5f5f5}.r3>div{padding:6px;border-right:2px solid #f5f5f5}.r3>div:last-child{border:0}
.cd{position:absolute;font:400 30vh 'Bebas Neue';color:#ffffff12;pointer-events:none}
.bars{position:fixed;left:0;right:0;height:7vh;background:#000;z-index:40;pointer-events:none;transition:transform 1s}.bars.t{top:0}.bars.b{bottom:0}
.grain{position:fixed;inset:-50%;z-index:41;pointer-events:none;opacity:.08;background-image:radial-gradient(#fff 1px,transparent 1px);background-size:3px 3px;animation:gr .3s steps(2) infinite}@keyframes gr{50%{transform:translate(1%,-1%)}}
.title{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:12vh 20px;background:radial-gradient(ellipse at center,#3a2a14 0,#0a0a0a 65%)}
.pres{font:400 1rem 'Bebas Neue';letter-spacing:.5em;color:#c9a227;opacity:0;animation:fi 1.5s 3.4s forwards}h1{font:400 clamp(3.6rem,13vw,11rem)/.9 'Bebas Neue';margin:10px 0;letter-spacing:.04em;background:linear-gradient(180deg,#fff3c4,#c9a227 60%,#7a5c12);-webkit-background-clip:text;color:transparent;opacity:0;animation:zi 2.4s 3.6s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes zi{from{opacity:0;transform:scale(1.4);letter-spacing:.4em;filter:blur(10px)}to{opacity:1;transform:none;filter:none}}@keyframes fi{to{opacity:1}}
.tag{font-style:italic;font-size:1.3rem;opacity:0;animation:fi 1.5s 4.8s forwards}.stars{color:#c9a227;margin-top:20px;opacity:0;animation:fi 1.5s 5.4s forwards}.stars span{color:#bbb;font-style:italic;display:block}
html.thumb .pres,html.thumb h1,html.thumb .tag,html.thumb .stars{opacity:1;animation:none}
.script{max-width:820px;margin:0 auto;padding:10vh 24px;font-family:'Courier New',monospace}
.scn{margin:0 0 12vh}.sh{font:400 1.1rem 'Bebas Neue';letter-spacing:.1em;border-bottom:1px solid #c9a22755;padding-bottom:8px;margin-bottom:16px;display:flex;gap:16px;flex-wrap:wrap}.sh span{color:#c9a227}.sh b{font-weight:400}
.sb{font:400 1.05rem/1.7 'Crimson Text'}.sb h3{font:400 1.6rem 'Bebas Neue';letter-spacing:.06em;text-align:center;margin:0 0 6px}.sb h3 small{font:italic 400 1rem 'Crimson Text';color:#aaa;letter-spacing:0}.sb ul{list-style:none;padding:0 10%;text-align:center}.sb li{margin:8px 0}.lead{font-size:1.4rem;font-style:italic;text-align:center}small{color:#aaa}
.sk{display:grid;grid-template-columns:1fr 1fr 34px;gap:10px;align-items:center;margin:6px 0}.sk i{height:3px;background:linear-gradient(90deg,#c9a227 var(--v),#ffffff14 var(--v))}
.js .scn[data-r]{transition:opacity 1.2s,filter 1.2s,transform 1.2s}.js .scn[data-r]:not(.in){opacity:0;filter:blur(8px);transform:scale(.96)}
.credits{height:100vh;position:relative;overflow:hidden;background:#000;mask:linear-gradient(transparent,#000 15%,#000 85%,transparent)}.roll{position:absolute;left:0;right:0;top:100%;text-align:center;padding:0 20px;transform:translateY(calc(var(--k,0) * -100%))}
.roll h2{font:400 .95rem 'Bebas Neue';letter-spacing:.4em;color:#c9a227;margin:50px 0 6px}.roll p{margin:4px 0;font-size:1.3rem}.roll .big{font:400 3rem 'Bebas Neue';letter-spacing:.06em}.roll small{color:#888;font-style:italic}
.cl{display:flex;flex-direction:column;align-items:center;gap:4px}.cl a{display:flex;gap:10px;align-items:center;text-decoration:none;font-size:1.3rem;overflow-wrap:anywhere}.cl a:hover{color:#c9a227}.end{font:400 4rem 'Bebas Neue'!important;margin:30vh 0 40vh!important;color:#c9a227}
html.thumb .credits{height:auto}html.thumb .roll{position:relative;top:0;transform:none}
"""
    js = r"""
var it=$('#intro'),cl=$('#clap'),cd=$('#cd');
if(CALM){it.classList.add('gone')}else{var n=3;var iv=setInterval(function(){n--;if(n>0)cd.textContent=n;else{clearInterval(iv);cd.textContent='';cl.classList.add('snap');
try{var a=new(window.AudioContext||window.webkitAudioContext)(),b=a.createBuffer(1,a.sampleRate*.08,a.sampleRate),d=b.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,4)*.4;var s=a.createBufferSource();s.buffer=b;s.connect(a.destination);s.start()}catch(err){}
setTimeout(function(){it.classList.add('gone')},700)}},800);it.onclick=function(){clearInterval(iv);it.classList.add('gone')}}
var cr=$('#cr'),roll=$('#roll');function up(){var r=cr.getBoundingClientRect(),k=clamp((innerHeight-r.top)/(innerHeight+r.height*.0+innerHeight*1.2),0,1);roll.style.transform='translateY('+(-(k*(roll.offsetHeight+innerHeight)))+'px)'}
var spacer=document.createElement('div');spacer.style.height='180vh';cr.after(spacer);cr.style.position='sticky';cr.style.top='0';
function up2(){var r=cr.getBoundingClientRect(),st=spacer.getBoundingClientRect(),tot=innerHeight+spacer.offsetHeight,k=clamp((innerHeight-r.top-0)/1,0,1);var prog=clamp(-(st.top-innerHeight)/spacer.offsetHeight,0,1);roll.style.transform='translateY('+(-prog*(roll.offsetHeight+innerHeight*.2))+'px)'}
if(!CALM){addEventListener('scroll',up2);up2()}else{cr.style.height='auto';roll.style.position='relative';roll.style.top='0';spacer.remove()}
"""
    return dict(title="Cinematic Finale", fonts=["Bebas Neue", "Crimson Text:ital,wght@0,400;1,400"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c91, c92, c93, c94, c95, c96, c97, c98, c99, c100]
