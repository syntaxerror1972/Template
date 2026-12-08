"""v5 batch A (1-10): sci-fi / machine worlds."""
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 1 ─────────────────────────────────────────── Starship cockpit HUD
def c1(p):
    X = ex(p)
    miss = "".join(f"""<article class="mi" data-r="{k*120}"><div class="mh"><b>MISSION {k+1:02d}</b><span>{e(x['dates'])}</span></div>
<h3>{e(x['co'])}</h3><p class="rl">{e(x['role'])} · {e(x['loc'])}</p>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul><div class="fuel"><i style="--w:{min(100,x['n']*18)}%"></i><em>DURATION {x['n']} YR</em></div></article>""" for k, x in enumerate(X))
    gauges = "".join(f"""<div class="g" data-r="{k*80}"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" class="tr"/>
<circle cx="60" cy="60" r="50" class="vl" style="--v:{v}"/><g class="tk">{''.join(f'<line x1="60" y1="6" x2="60" y2="12" transform="rotate({a} 60 60)"/>' for a in range(0,360,30))}</g></svg>
<b>{v}<small>%</small></b><span>{e(n)}</span></div>""" for k, (n, v) in enumerate(p["skills"]))
    edu = "".join(f"""<div class="bd" data-r="{k*150}"><div class="hx">{['α','β','γ'][k%3]}</div><h4>{e(x['deg'])}</h4><p>{e(x['sch'])}<br>{e(x['dates'])} · {e(x['note'])}</p></div>""" for k, x in enumerate(ed(p)))
    com = "".join(f'<a href="{h}" class="cm">{ic(i)}<span>{e(l)}</span></a>' for i, l, h in contacts(p))
    body = f"""<canvas id="warp"></canvas>
<div class="hud noprint"><i class="k tl"></i><i class="k tr"></i><i class="k bl"></i><i class="k br"></i>
<div class="top"><span>STARHELM // PILOT FILE</span><span id="sec">SECTOR: BRIDGE</span><span id="clk">00:00:00</span></div>
<div class="alt"><i id="altb"></i><span id="altn">000</span></div><div class="radar"><i></i></div></div>
<main>
<section class="hero" data-s="BRIDGE"><p class="tag" data-r>◈ IDENTITY VERIFIED</p><h1 data-r="200"><span>{e(first(p))}</span><span>{e(last(p))}</span></h1>
<p class="ro" data-r="400">{e(p['title'])} · CLASS-{yrs(p)} VETERAN</p>
<div class="stats" data-r="600"><div><b data-c="{yrs(p)}">0</b>YEARS IN ORBIT</div><div><b data-c="{len(X)}">0</b>MISSIONS</div><div><b data-c="{len(p['skills'])}">0</b>SYSTEMS</div></div>
<p class="sum" data-r="800">{e(p['summary'])}</p><div class="scr">▼ ENGAGE THRUSTERS</div></section>
<section data-s="MISSION LOG"><h2 data-r>Mission Log</h2><div class="ml">{miss}</div></section>
<section data-s="ENGINE ROOM"><h2 data-r>Engine Room</h2><div class="gs">{gauges}</div>
<div class="lng" data-r>{''.join(f'<span>{e(n)} <i>{"▮"*v}{"▯"*(5-v)}</i></span>' for n,v in p['languages'])}</div></section>
<section data-s="ACADEMY"><h2 data-r>Flight Academy</h2><div class="bds">{edu}</div>
<div class="crt" data-r>{''.join(f'<span>✦ {e(a)} <i>{b}</i></span>' for a,b in p['certs'])}</div></section>
<section class="comms" data-s="COMMS"><h2 data-r>Open Comms Channel</h2><canvas id="wave"></canvas><div class="cms" data-r>{com}</div>
<p class="fin">END OF TRANSMISSION · {e(p['name'].upper())}</p></section></main>"""
    css = r"""
body{background:var(--bg);color:var(--ink);font:15px/1.6 'Share Tech Mono',monospace;overflow-x:clip}
#warp{position:fixed;inset:0;width:100%;height:100%;z-index:0}
.hud{position:fixed;inset:14px;pointer-events:none;z-index:5}
.k{position:absolute;width:42px;height:42px;border:2px solid var(--a1);opacity:.8}.tl{top:0;left:0;border-right:0;border-bottom:0}.tr{top:0;right:0;border-left:0;border-bottom:0}.bl{bottom:0;left:0;border-right:0;border-top:0}.br{bottom:0;right:0;border-left:0;border-top:0}
.top{position:absolute;top:8px;left:60px;right:60px;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.2em;color:var(--a1)}
#sec{color:var(--a2);text-shadow:0 0 10px var(--a2)}
.alt{position:absolute;right:6px;top:25%;height:50%;width:6px;background:#ffffff14}.alt i{position:absolute;left:0;right:0;bottom:0;background:var(--a1);box-shadow:0 0 12px var(--a1)}
.alt span{position:absolute;right:14px;bottom:-6px;font-size:11px;color:var(--a1)}
.radar{position:absolute;left:8px;bottom:8px;width:110px;height:110px;border-radius:50%;border:1px solid #3ef0ff55;background:repeating-radial-gradient(#3ef0ff10 0 1px,transparent 1px 18px);overflow:hidden}
.radar i{position:absolute;inset:0;background:conic-gradient(from 0deg,#3ef0ff66,transparent 60deg);animation:sp 3s linear infinite}
@keyframes sp{to{transform:rotate(1turn)}}
main{position:relative;z-index:2;max-width:1060px;margin:auto;padding:0 28px}
section{min-height:100vh;padding:120px 0 80px}
.hero{display:flex;flex-direction:column;justify-content:center}
.tag{color:var(--a2);letter-spacing:.3em;font-size:13px}
h1{font:900 clamp(3rem,10vw,8.4rem)/.9 'Orbitron',sans-serif;margin:.2em 0;text-transform:uppercase}
h1 span{display:block}h1 span:last-child{color:transparent;-webkit-text-stroke:2px var(--a1);text-shadow:0 0 40px #3ef0ff55}
.ro{color:var(--a1);letter-spacing:.25em;font-size:14px}
.stats{display:flex;gap:40px;margin:28px 0;flex-wrap:wrap}.stats div{font-size:11px;letter-spacing:.2em;color:#9fb3c8}.stats b{display:block;font:700 3rem 'Orbitron';color:var(--ink)}
.sum{max-width:620px;border-left:2px solid var(--a2);padding-left:18px;color:#c9d6e6}
.scr{margin-top:40px;color:var(--a1);animation:bl 1.4s infinite;letter-spacing:.3em;font-size:12px}@keyframes bl{50%{opacity:.2}}
h2{font:700 clamp(1.8rem,4vw,3rem) 'Orbitron';text-transform:uppercase;letter-spacing:.08em;margin:0 0 40px;display:flex;align-items:center;gap:18px}
h2::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--a1),transparent)}
.ml{display:grid;gap:26px}
.mi{background:linear-gradient(135deg,#0c1a2bcc,#06101ccc);border:1px solid #3ef0ff44;padding:24px 28px;clip-path:polygon(0 0,calc(100% - 26px) 0,100% 26px,100% 100%,26px 100%,0 calc(100% - 26px));backdrop-filter:blur(4px);position:relative}
.mi::before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 50%,#3ef0ff08 50%);background-size:100% 4px;pointer-events:none}
.mh{display:flex;justify-content:space-between;color:var(--a2);font-size:12px;letter-spacing:.2em}
.mi h3{font:700 1.6rem 'Orbitron';margin:.3em 0 0}.rl{color:var(--a1);margin:.2em 0 .8em}.mi ul{margin:0;padding-left:18px;color:#c9d6e6}.mi li::marker{content:"▸ ";color:var(--a1)}
.fuel{margin-top:14px;height:8px;background:#ffffff10;position:relative}.fuel i{position:absolute;inset:0 auto 0 0;width:var(--w);background:repeating-linear-gradient(90deg,var(--a1) 0 8px,transparent 8px 11px)}
.fuel em{position:absolute;right:0;top:12px;font-size:10px;font-style:normal;color:#7f93a8;letter-spacing:.2em}
.gs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:22px}
.g{position:relative;text-align:center;padding:12px;border:1px solid #ffffff14;background:#06101caa}
.g svg{width:120px;transform:rotate(-90deg)}.tr{fill:none;stroke:#ffffff12;stroke-width:8}
.vl{fill:none;stroke:var(--a1);stroke-width:8;stroke-dasharray:314;stroke-dashoffset:calc(314 - 314*var(--v)/100);filter:drop-shadow(0 0 6px var(--a1));transition:stroke-dashoffset 1.6s cubic-bezier(.2,.8,.2,1)}
.tk line{stroke:#ffffff40;stroke-width:2}
.g b{position:absolute;top:52px;left:0;right:0;font:700 1.7rem 'Orbitron'}.g b small{font-size:.7rem;color:var(--a1)}.g span{display:block;font-size:12px;letter-spacing:.1em;color:#9fb3c8;margin-top:6px}
.js .g:not(.in) .vl{stroke-dashoffset:314}
.lng{display:flex;gap:30px;flex-wrap:wrap;margin-top:36px;letter-spacing:.15em}.lng i{color:var(--a2);font-style:normal;letter-spacing:2px}
.bds{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px}
.bd{border:1px solid #ffb34755;padding:26px;background:#140d02aa;display:flex;gap:18px;align-items:flex-start;flex-wrap:wrap}
.hx{width:64px;height:72px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:var(--a2);color:var(--bg);display:grid;place-items:center;font:900 1.8rem 'Orbitron';flex:none}
.bd h4{font:700 1.15rem 'Orbitron';margin:0;flex:1 1 150px}.bd p{margin:6px 0 0;width:100%;color:#c9d6e6}
.crt{display:flex;gap:16px;flex-wrap:wrap;margin-top:30px}.crt span{border:1px dashed var(--a1);padding:8px 14px}.crt i{color:var(--a2);font-style:normal}
.comms{text-align:center}#wave{width:100%;height:140px;display:block;margin-bottom:30px}
.cms{display:flex;flex-wrap:wrap;justify-content:center;gap:14px}
.cm{display:flex;align-items:center;gap:10px;padding:14px 20px;border:1px solid var(--a1);text-decoration:none;background:#3ef0ff0d;transition:.3s}
.cm:hover{background:var(--a1);color:var(--bg);box-shadow:0 0 30px var(--a1)}
.fin{margin-top:60px;color:#5f7389;letter-spacing:.4em;font-size:11px}
.js [data-r]{transition:opacity .8s,transform .8s cubic-bezier(.2,.8,.2,1),clip-path 1s,filter .8s}
.js [data-r]:not(.in){opacity:0;transform:translateX(-24px);filter:brightness(3) blur(3px)}
.js [data-r].in{animation:mat 1s steps(14)}@keyframes mat{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@media(max-width:640px){.radar,.alt{display:none}.top span:first-child{display:none}.top{left:20px;right:20px}}
"""
    js = r"""
var c=$('#warp'),x=c.getContext('2d'),S=[],W,H,v=0,ls=scrollY;
function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<420;i++)S.push({x:Math.random()*2-1,y:Math.random()*2-1,z:Math.random()});
loop(function(t,dt){var sv=Math.abs(scrollY-ls);ls=scrollY;v+=(Math.min(sv,80)/80*.04-v)*.08;var sp=.0025+v;
x.fillStyle=CALM?'#02060f':'rgba(2,6,15,.35)';x.fillRect(0,0,W,H);
S.forEach(function(s){var pz=s.z;s.z-=sp;if(s.z<=.01){s.z=1;s.x=Math.random()*2-1;s.y=Math.random()*2-1;pz=1}
var k=W*.5,a=W/2+s.x/s.z*k,b=H/2+s.y/s.z*k,a0=W/2+s.x/pz*k,b0=H/2+s.y/pz*k;x.strokeStyle='rgba(190,240,255,'+(1-s.z)+')';x.lineWidth=(1-s.z)*2.2;x.beginPath();x.moveTo(a0,b0);x.lineTo(a+.5,b+.5);x.stroke()})});
$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1600)})});
var secs=$$('section[data-s]');addEventListener('scroll',function(){var m=secs.filter(function(s){return s.getBoundingClientRect().top<innerHeight*.5}).pop();if(m)$('#sec').textContent='SECTOR: '+m.dataset.s;
var pr=scrollP();$('#altb').style.height=pr*100+'%';$('#altn').textContent=String(Math.round(pr*999)).padStart(3,'0')});
setInterval(function(){$('#clk').textContent=new Date().toTimeString().slice(0,8)},1000);
var w=$('#wave'),wx=w.getContext('2d');function wr(){w.width=w.clientWidth;w.height=140}wr();addEventListener('resize',wr);
loop(function(t){wx.clearRect(0,0,w.width,140);[['#3ef0ff',1],['#ffb347',.6]].forEach(function(cc,j){wx.strokeStyle=cc[0];wx.lineWidth=2;wx.beginPath();for(var i=0;i<w.width;i+=4){var y=70+Math.sin(i*.02+t*3*cc[1]+j)*30*Math.sin(i*.004+t)*cc[1]+Math.sin(i*.09+t*7)*6;i?wx.lineTo(i,y):wx.moveTo(i,y)}wx.stroke()})});
"""
    return dict(title="Starship Cockpit", fonts=["Orbitron:wght@500;700;900", "Share Tech Mono"],
                vars=dict(bg="#02060f", ink="#eaf6ff", a1="#3ef0ff", a2="#ffb347"), css=css, body=body, js=js)


# 2 ─────────────────────────────────────────── Live terminal
def c2(p):
    X = ex(p)
    h = p["name"].lower().split()[0]
    sk = "\n".join(f"{n[:22]:<22} " + "█" * (v // 5) + "░" * (20 - v // 5) + f" {v}%" for n, v in p["skills"])
    exp = "\n".join(f"drwxr-xr-x  {x['dates']:<16} <b>{e(x['co'])}/</b>\n   ├─ role: <i>{e(x['role'])}</i>  @ {e(x['loc'])}\n" + "\n".join(f"   │  • {e(b)}" for b in x['pts']) for x in X)
    edu = "\n".join(f"[✓] {e(x['deg'])}\n    {e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}" for x in ed(p))
    edu += "\n" + "\n".join(f"[★] {e(a)} ({b})" for a, b in p["certs"])
    con = "\n".join(f'  {k:<9}→ <a href="{hh}">{e(l)}</a>' for (ii, l, hh), k in zip(contacts(p), ["email", "phone", "location", "web", "linkedin"]))
    prj = "\n".join(f"  ◆ <b>{e(a)}</b> — {e(b)}" for a, b in p["projects"])
    blocks = [("whoami", f"<b class='big'>{e(p['name'])}</b>\n{e(p['title'])} · {e(p['location'])} · {yrs(p)}+ yrs uptime"),
              ("cat about.md", e(p["summary"])),
              ("ls -la ~/experience", exp),
              ("skills --chart", e(sk)),
              ("cat education.log", edu),
              ("ls ~/projects", prj),
              ("echo $LANG $HOBBIES", " · ".join(e(n) for n, _ in p["languages"]) + "\n" + " · ".join(e(x) for x in p["interests"])),
              ("contact --open", con)]
    out = "".join(f'<div class="blk" data-cmd="{e(c)}"><div class="pr"><span class="u">{h}@cv</span>:<span class="d">~</span>$ <span class="cmd">{e(c)}</span></div><pre class="o">{o}</pre></div>' for c, o in blocks)
    chips = "".join(f'<button data-run="{k}">{e(c.split()[0])}</button>' for k, (c, _) in enumerate(blocks))
    body = f"""<div class="crt"><div class="scan"></div>
<header class="bar"><i></i><i></i><i></i><span>{h}@cv — zsh — 120×40</span></header>
<div class="term" id="term"><pre class="boot" id="boot"></pre>{out}
<div class="pr live"><span class="u">{h}@cv</span>:<span class="d">~</span>$ <input id="in" autocomplete="off" spellcheck="false" aria-label="terminal input" placeholder="type 'help'"><span class="cur">█</span></div></div>
<nav class="chips noprint">{chips}</nav></div>"""
    css = r"""
body{background:#050805;color:var(--g);font:16px/1.5 'IBM Plex Mono',monospace;min-height:100vh}
.crt{max-width:1100px;margin:0 auto;min-height:100vh;padding:24px;position:relative}
.crt::before{content:"";position:fixed;inset:0;background:radial-gradient(ellipse at center,transparent 55%,#000 100%);pointer-events:none;z-index:3}
.scan{position:fixed;inset:0;background:repeating-linear-gradient(0deg,#0000 0 2px,#00000055 2px 3px);pointer-events:none;z-index:4;animation:fl 6s infinite}
@keyframes fl{0%,100%{opacity:.9}48%{opacity:.75}50%{opacity:1}}
.bar{display:flex;gap:8px;align-items:center;padding:10px 14px;border:1px solid #1f3d22;border-bottom:0;background:#0b140c;border-radius:10px 10px 0 0;color:#6c8f70;font-size:13px}
.bar i{width:12px;height:12px;border-radius:50%;background:#ff5f56}.bar i:nth-child(2){background:#ffbd2e}.bar i:nth-child(3){background:#27c93f}.bar span{margin-left:auto;margin-right:auto}
.term{border:1px solid #1f3d22;background:#071007;padding:22px 24px 140px;border-radius:0 0 10px 10px;text-shadow:0 0 6px #39ff1466;min-height:80vh}
pre{margin:0 0 6px;white-space:pre-wrap;font:inherit}
.boot{color:#4f8f55;font-family:'VT323',monospace;font-size:20px;line-height:1.2}
.pr{margin-top:16px}.u{color:var(--a)}.d{color:#5ec2ff}.cmd{color:#fff}
.o{color:var(--g);padding:6px 0 4px 2px}.o b{color:#fff}.o i{color:var(--a);font-style:normal}.o a{color:#5ec2ff}
.big{font-family:'VT323';font-size:clamp(3rem,9vw,6rem);line-height:1;display:block;color:#fff;text-shadow:0 0 18px var(--g)}
.live{display:flex;align-items:center;gap:6px}#in{background:none;border:0;outline:0;color:#fff;font:inherit;flex:1;caret-color:var(--g);min-width:0;width:100%}
.cur{display:none}
.js .blk:not(.done){display:none}
.chips{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);display:flex;gap:8px;flex-wrap:wrap;justify-content:center;z-index:5;padding:10px;background:#071007ee;border:1px solid #1f3d22;border-radius:12px;max-width:95vw}
.chips button{background:#0e1f10;border:1px solid #2c5a31;color:var(--g);font:13px 'IBM Plex Mono';padding:6px 12px;border-radius:6px;cursor:pointer}
.chips button:hover,.chips button.on{background:var(--g);color:#000}
html.thumb .blk{display:block!important}
"""
    js = r"""
var T=$('#term'),B=$$('.blk'),i=0,busy=false,lines=['NeuroBIOS v5.0  (c) 2026','Memory test ....... 65536K OK','Loading kernel modules [####################] 100%','Mounting /home/'+CV.name.split(' ')[0].toLowerCase()+' ............ done','Starting cv-daemon ................... [ OK ]',''];
function run(k,cb){var b=B[k];if(!b||b.classList.contains('done')){cb&&cb();return}busy=true;b.classList.add('done');var c=$('.cmd',b),o=$('.o',b),full=c.textContent,html=o.innerHTML;o.style.visibility='hidden';
typeIt(c,full,45,function(){setTimeout(function(){o.style.visibility='';o.style.clipPath='inset(0 0 100% 0)';o.animate([{clipPath:'inset(0 0 100% 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:CALM?0:Math.min(1600,o.textContent.length*3),easing:'steps(24)',fill:'forwards'});
$$('.chips button')[k].classList.add('on');setTimeout(function(){busy=false;cb&&cb()},CALM?0:500)},200)})}
function next(){if(i<B.length&&!busy)run(i++,function(){window.scrollTo({top:document.body.scrollHeight,behavior:CALM?'auto':'smooth'});setTimeout(next,900)})}
if(CALM){B.forEach(function(b){b.classList.add('done')});$('#boot').textContent=lines.join('\n')}else{var li=0;(function bt(){if(li<lines.length){$('#boot').textContent+=lines[li++]+'\n';setTimeout(bt,180)}else{next()}})()}
addEventListener('wheel',function(ev){if(ev.deltaY>0)next()},{passive:true});addEventListener('touchmove',next,{passive:true});addEventListener('keydown',function(ev){if(ev.key==='ArrowDown'||ev.key===' '&&document.activeElement!==$('#in'))next()});
$$('.chips button').forEach(function(b){b.onclick=function(){var k=+b.dataset.run;function go(){if(i<=k){run(i++,go)}else{B[k].scrollIntoView({behavior:'smooth'})}}go()}});
var hist=document.createElement('div');$('#in').addEventListener('keydown',function(ev){if(ev.key!=='Enter')return;var v=this.value.trim();this.value='';var r=document.createElement('pre');r.className='o';
var idx=B.findIndex(function(b){return b.dataset.cmd.split(' ')[0]===v.split(' ')[0]||b.dataset.cmd===v});
if(v==='help')r.textContent='commands: '+B.map(function(b){return b.dataset.cmd.split(' ')[0]}).join(', ')+', clear, matrix, hire';
else if(v==='clear'){$$('.o.extra').forEach(function(x){x.remove()});return}
else if(v==='hire'){r.innerHTML='<b>Great choice.</b> Opening mail client...';setTimeout(function(){location.href='mailto:'+CV.email},900)}
else if(v==='matrix'){document.body.style.filter='hue-rotate(180deg)';r.textContent='wake up, recruiter...';setTimeout(function(){document.body.style.filter=''},2500)}
else if(idx>=0){B[idx].classList.remove('done');var cl=B[idx].cloneNode(true);B[idx].classList.add('done');cl.classList.add('done');cl.querySelector('.pr').remove();r=cl}
else r.textContent='zsh: command not found: '+v+"  (try 'help')";r.classList.add('extra');$('.live').before(r);r.scrollIntoView({block:'end'})});
T.addEventListener('click',function(){$('#in').focus({preventScroll:true})});
"""
    return dict(title="Terminal", fonts=["IBM Plex Mono:wght@400;600", "VT323"],
                vars=dict(g="#39ff14", a="#ffcc00"), css=css, body=body, js=js)


# 3 ─────────────────────────────────────────── Desktop OS with windows
def c3(p):
    X = ex(p)
    wins = [
        ("about", "About_Me.txt", "📄", f"""<div class="ab"><div class="av">{ini(p)}</div><div><h1>{e(p['name'])}</h1><p class="t">{e(p['title'])}</p><p>{e(p['summary'])}</p>
<p class="mut">📍 {e(p['location'])} · {', '.join(e(x) for x in p['interests'])}</p></div></div>"""),
        ("exp", "Experience", "📁", "<div class='fl'>" + "".join(f"""<details {'open' if k==0 else ''}><summary><span class="fi">📂</span><b>{e(x['co'])}</b><span>{e(x['role'])}</span><em>{e(x['dates'])}</em></summary>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></details>""" for k, x in enumerate(X)) + "</div>"),
        ("skills", "Skills.app", "⚙️", "<div class='sk'>" + "".join(f'<div class="sl"><span>{e(n)}</span><div class="tr"><i style="--v:{v}%"></i></div><b>{v}</b></div>' for n, v in p["skills"]) + "</div>"
         + "<div class='lg'>" + "".join(f'<span>{e(n)} {"●"*v}{"○"*(5-v)}</span>' for n, v in p["languages"]) + "</div>"),
        ("edu", "Education.pdf", "🎓", "".join(f'<div class="ed"><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))
         + "".join(f'<div class="ed c"><b>🏅 {e(a)}</b><em>{b}</em></div>' for a, b in p["certs"])),
        ("proj", "Projects", "🧩", "".join(f'<div class="pj"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in p["projects"])),
        ("mail", "Mail", "✉️", f"""<form class="ml" onsubmit="location.href='mailto:{e(p['email'])}?subject='+encodeURIComponent(this.s.value)+'&body='+encodeURIComponent(this.b.value);return false">
<label>To <input value="{e(p['email'])}" readonly></label><label>Subject <input name="s" value="Let's work together"></label><textarea name="b" rows="4">Hi {e(first(p))},</textarea><button>Send ➤</button></form>
<div class="cl">{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div>"""),
    ]
    icons = "".join(f'<button class="di" data-w="{k}"><span>{ico}</span>{e(t)}</button>' for k, t, ico, _ in wins)
    ws = "".join(f"""<section class="win" id="w-{k}" data-r="{n*140}"><header><span class="dots"><i data-x></i><i></i><i data-max></i></span><b>{e(t)}</b></header><div class="wc">{c}</div></section>""" for n, (k, t, ico, c) in enumerate(wins))
    task = "".join(f'<button data-w="{k}">{ico}</button>' for k, t, ico, _ in wins)
    body = f"""<div class="desk"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
<div class="icons">{icons}</div><div class="wins">{ws}</div>
<footer class="dock noprint"><button class="st">◐ {e(first(p))}OS</button>{task}<span id="clk"></span></footer></div>"""
    css = r"""
body{font:14px/1.5 'Figtree',sans-serif;color:#1c1b29;background:#1a1440;overflow-x:hidden}
.desk{position:relative;min-height:100vh;padding:24px 24px 90px;overflow:hidden;background:linear-gradient(135deg,#2b1d6e,#6b2b8f 45%,#ff7a59)}
.blob{position:absolute;border-radius:50%;filter:blur(60px);opacity:.6;animation:fl 16s ease-in-out infinite alternate}
.b1{width:480px;height:480px;background:#ffd166;top:-120px;right:8%}.b2{width:380px;height:380px;background:#06d6a0;bottom:-100px;left:10%;animation-delay:-5s}.b3{width:300px;height:300px;background:#ef476f;top:40%;left:45%;animation-delay:-9s}
@keyframes fl{to{transform:translate(80px,-60px) scale(1.2)}}
.icons{position:relative;z-index:1;display:flex;flex-direction:column;gap:14px;width:96px;float:left}
.di{background:none;border:0;color:#fff;font:600 12px 'Figtree';display:flex;flex-direction:column;align-items:center;gap:4px;cursor:pointer;padding:6px;border-radius:10px;text-shadow:0 1px 4px #0008}
.di span{font-size:38px;transition:transform .3s}.di:hover{background:#ffffff22}.di:hover span{transform:scale(1.15) rotate(-6deg)}
.wins{position:relative;z-index:2;margin-left:120px;display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:22px;align-items:start}
.win{background:#fffffff2;border-radius:14px;box-shadow:0 30px 70px -20px #000a,0 0 0 1px #ffffff55;overflow:hidden;transition:transform .5s cubic-bezier(.2,1.3,.4,1),opacity .4s;backdrop-filter:blur(10px)}
.win header{display:flex;align-items:center;gap:10px;padding:10px 14px;background:linear-gradient(#f4f2fb,#e7e3f5);cursor:grab;user-select:none;border-bottom:1px solid #ddd8ee}
.win header b{font:700 13px 'Figtree';flex:1;text-align:center;margin-right:52px}
.dots{display:flex;gap:7px}.dots i{width:12px;height:12px;border-radius:50%;background:#ff5f56;cursor:pointer}.dots i:nth-child(2){background:#ffbd2e}.dots i:nth-child(3){background:#27c93f}
.wc{padding:20px;max-height:520px;overflow:auto}
.win.min{transform:scale(.2) translateY(200%);opacity:0;pointer-events:none}.win.max{grid-column:1/-1}.win.drag{z-index:50;box-shadow:0 40px 90px -20px #000c;transition:none}.win.top{z-index:40}
.js .win[data-r]:not(.in){transform:scale(.6) translateY(80px);opacity:0}
.ab{display:flex;gap:18px;flex-wrap:wrap}.av{width:90px;height:90px;border-radius:24px;background:conic-gradient(#ff7a59,#6b2b8f,#06d6a0,#ff7a59);display:grid;place-items:center;color:#fff;font:800 2rem 'Unbounded';animation:rot 8s linear infinite}
@keyframes rot{50%{border-radius:50%}}
.ab h1{font:800 1.8rem/1.1 'Unbounded';margin:0}.t{color:#6b2b8f;font-weight:700;margin:.2em 0}.mut{color:#777}
details{border-bottom:1px solid #eee;padding:10px 0}summary{display:grid;grid-template-columns:28px 1fr auto;gap:2px 8px;cursor:pointer;list-style:none}summary span:not(.fi){grid-column:2;color:#6b2b8f;font-size:13px}summary em{grid-row:1;grid-column:3;color:#999;font-size:12px;font-style:normal}
details ul{margin:8px 0 0 28px;padding-left:16px}
.sl{display:grid;grid-template-columns:130px 1fr 30px;gap:10px;align-items:center;margin:8px 0}.tr{height:10px;border-radius:9px;background:#eee;overflow:hidden}.tr i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,#6b2b8f,#ff7a59);border-radius:9px;transition:width 1.4s .3s cubic-bezier(.2,.8,.2,1)}
.js .win:not(.in) .tr i{width:0}.lg{display:flex;gap:14px;flex-wrap:wrap;margin-top:14px;color:#6b2b8f}
.ed{display:flex;flex-direction:column;padding:10px 12px;border-radius:10px;background:#f6f3ff;margin-bottom:8px}.ed em{color:#888;font-size:12px}.ed.c{flex-direction:row;justify-content:space-between}
.pj{padding:12px;border-left:4px solid #06d6a0;background:#effcf7;margin-bottom:10px;border-radius:0 10px 10px 0}.pj p{margin:4px 0 0}
.ml{display:grid;gap:8px}.ml label{display:grid;grid-template-columns:70px 1fr;align-items:center;color:#777}.ml input,.ml textarea{border:1px solid #ddd;border-radius:8px;padding:8px;font:inherit}
.ml button{justify-self:end;background:#6b2b8f;color:#fff;border:0;border-radius:8px;padding:8px 18px;font-weight:700;cursor:pointer}
.cl{display:grid;gap:4px;margin-top:12px}.cl a{display:flex;gap:8px;align-items:center;text-decoration:none;color:#444;padding:4px}.cl a:hover{color:#6b2b8f}
.dock{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);display:flex;align-items:center;gap:6px;padding:8px 12px;border-radius:18px;background:#ffffff40;backdrop-filter:blur(14px);border:1px solid #ffffff66;z-index:60}
.dock button{background:#ffffffaa;border:0;border-radius:12px;width:44px;height:44px;font-size:22px;cursor:pointer;transition:transform .2s}.dock button:hover{transform:translateY(-10px) scale(1.25)}
.dock .st{width:auto;padding:0 14px;font:800 13px 'Unbounded'}#clk{color:#fff;font-weight:700;padding:0 10px}
@media(max-width:700px){.icons{display:none}.wins{margin:0;grid-template-columns:1fr}.dock button{width:36px;height:36px;font-size:18px}.dock .st,#clk{display:none}.wc{max-height:none}}
"""
    js = r"""
var z=40;$$('.win').forEach(function(w){var h=$('header',w),sx,sy,ox=0,oy=0;
w.addEventListener('mousedown',function(){$$('.win.top').forEach(function(x){x.classList.remove('top')});w.classList.add('top')});
h.addEventListener('pointerdown',function(ev){if(ev.target.tagName==='I')return;sx=ev.clientX-ox;sy=ev.clientY-oy;w.classList.add('drag');h.setPointerCapture(ev.pointerId)});
h.addEventListener('pointermove',function(ev){if(!w.classList.contains('drag'))return;ox=ev.clientX-sx;oy=ev.clientY-sy;w.style.transform='translate('+ox+'px,'+oy+'px)'});
h.addEventListener('pointerup',function(){w.classList.remove('drag')});
$('[data-x]',w).onclick=function(){w.classList.add('min')};$('[data-max]',w).onclick=function(){w.classList.toggle('max')}});
$$('[data-w]').forEach(function(b){b.onclick=function(){var w=$('#w-'+b.dataset.w);w.classList.remove('min');w.classList.add('in');w.style.transform='';$$('.win.top').forEach(function(x){x.classList.remove('top')});w.classList.add('top');w.scrollIntoView({behavior:'smooth',block:'center'});w.animate([{transform:'scale(.9)'},{transform:'scale(1.03)'},{transform:'scale(1)'}],{duration:400})}});
function ck(){$('#clk').textContent=new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})}ck();setInterval(ck,5000);
"""
    return dict(title="Desktop OS", fonts=["Figtree:wght@400;600;700", "Unbounded:wght@700;800"], vars={}, css=css, body=body, js=js)


# 4 ─────────────────────────────────────────── Matrix decode
def c4(p):
    X = ex(p)
    cols = "".join(f'<div class="col" data-r="{k*70}"><div class="bar" style="--h:{v}%"><i></i></div><b>{v}</b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    exp = "".join(f"""<div class="node" data-r><div class="nd">{x['y0']}</div><div class="nb"><h3 class="dc">{e(x['role'])}</h3><p class="co dc">{e(x['co'])} // {e(x['loc'])}</p>
<ul>{''.join(f'<li class="dc">{e(b)}</li>' for b in x['pts'])}</ul></div></div>""" for x in X)
    body = f"""<canvas id="rain"></canvas><main>
<section class="hero"><p class="sys dc">&gt; connection established . . . decrypting subject file</p><h1 class="dc" id="nm">{e(p['name'].upper())}</h1>
<p class="role dc">{e(p['title'])}</p><div class="pill"><button id="red">red pill: read file</button><button id="blue">blue pill: email me</button></div></section>
<section class="pane" data-r><h2 class="dc">// SUBJECT PROFILE</h2><p class="dc big">{e(p['summary'])}</p>
<div class="meta">{''.join(f'<span class="dc">{e(l)}</span>' for i,l,h in contacts(p)[:3])}</div></section>
<section class="pane" data-r><h2 class="dc">// EXECUTION TRACE</h2><div class="trace">{exp}</div></section>
<section class="pane" data-r><h2 class="dc">// LOADED PROGRAMS</h2><div class="cols">{cols}</div>
<div class="tags">{''.join(f'<span class="dc">{e(n)}::{"I"*v}</span>' for n,v in p['languages'])}{''.join(f'<span class="dc">{e(x)}</span>' for x in p['interests'])}</div></section>
<section class="pane" data-r><h2 class="dc">// TRAINING CONSTRUCT</h2>{''.join(f'<div class="ed"><b class="dc">{e(x["deg"])}</b><span class="dc">{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</span></div>' for x in ed(p))}
{''.join(f'<div class="ed"><b class="dc">{e(a)}</b><span class="dc">certified {b}</span></div>' for a,b in p['certs'])}</section>
<section class="pane exit" data-r><h2 class="dc">// EXIT THE SYSTEM</h2><div class="phones">{''.join(f'<a href="{h}" class="ph">{ic(i,22)}<span class="dc">{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{background:#000;color:#b6ffc4;font:16px/1.65 'Fira Code',monospace}
#rain{position:fixed;inset:0;width:100%;height:100%;z-index:0;opacity:.55}
main{position:relative;z-index:1;max-width:980px;margin:auto;padding:0 24px 80px}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center}
.sys{color:#00ff41;font-size:14px}
h1{font:400 clamp(2.6rem,9vw,7rem)/1 'Major Mono Display',monospace;color:#eaffef;margin:.2em 0;text-shadow:0 0 25px #00ff41,0 0 4px #fff;word-break:break-word}
.role{font-size:1.3rem;color:#00ff41}
.pill{display:flex;gap:16px;margin-top:30px;flex-wrap:wrap}.pill button{font:600 14px 'Fira Code';padding:14px 22px;border-radius:40px;cursor:pointer;border:0;color:#fff;transition:.3s}
#red{background:radial-gradient(circle at 30% 30%,#ff6b6b,#a00000);box-shadow:0 0 30px #ff000066}#blue{background:radial-gradient(circle at 30% 30%,#6bb5ff,#002fa0);box-shadow:0 0 30px #0066ff66}
.pill button:hover{transform:scale(1.08) rotate(-3deg)}
.pane{background:#000c;border:1px solid #00ff4155;padding:32px;margin:60px 0;box-shadow:0 0 40px #00ff4122 inset;position:relative}
.pane::before{content:"";position:absolute;top:-1px;left:30px;width:80px;height:3px;background:#00ff41;box-shadow:0 0 12px #00ff41}
h2{font:400 1.4rem 'Major Mono Display';color:#00ff41;margin:0 0 20px}
.big{font-size:1.15rem;color:#eaffef}.meta{display:flex;gap:20px;flex-wrap:wrap;color:#00ff41;font-size:13px}
.trace{border-left:1px dashed #00ff41;margin-left:30px}
.node{display:flex;gap:20px;margin:0 0 30px -31px}.nd{flex:none;width:62px;height:62px;border:1px solid #00ff41;background:#001a07;display:grid;place-items:center;color:#00ff41;font-size:14px;box-shadow:0 0 18px #00ff4155}
.nb h3{margin:0;color:#eaffef;font-size:1.2rem}.co{color:#00ff41;margin:0 0 6px}.nb ul{margin:0;padding-left:18px}.nb li::marker{content:"› ";color:#00ff41}
.cols{display:flex;gap:10px;align-items:flex-end;height:280px;padding-top:10px}
.col{flex:1;display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;gap:6px;min-width:0}
.bar{width:100%;height:var(--h);background:repeating-linear-gradient(#00ff41 0 2px,transparent 2px 6px);position:relative;overflow:hidden;box-shadow:0 0 14px #00ff4166;transition:height 1.6s cubic-bezier(.2,.8,.2,1)}
.bar i{position:absolute;inset:0;background:linear-gradient(transparent,#eaffef);height:30%;animation:dr 1.4s linear infinite}@keyframes dr{from{transform:translateY(-100%)}to{transform:translateY(340%)}}
.js .col:not(.in) .bar{height:0}
.col b{color:#eaffef;font-size:13px}.col span{font-size:10px;writing-mode:vertical-rl;transform:rotate(180deg);height:110px;color:#00ff41;overflow:hidden}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}.tags span{border:1px solid #00ff4166;padding:4px 10px;font-size:13px}
.ed{display:flex;flex-direction:column;border-bottom:1px dashed #00ff4144;padding:12px 0}.ed b{color:#eaffef}.ed span{color:#00ff41;font-size:13px}
.phones{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.ph{display:flex;align-items:center;gap:12px;border:1px solid #00ff41;padding:16px;text-decoration:none;color:#eaffef;transition:.3s;background:#001a07;overflow:hidden}.ph:hover{background:#00ff41;color:#000}.ph span{overflow-wrap:anywhere}
.js [data-r]{transition:opacity .6s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:perspective(600px) rotateX(-25deg)}
"""
    js = r"""
var c=$('#rain'),x=c.getContext('2d'),W,H,D,F=18,G='アイウエオカキクケコサシスセソ01ﾊﾋﾌﾍﾎ<>{}=+*';function rs(){W=c.width=innerWidth;H=c.height=innerHeight;D=Array(Math.ceil(W/F)).fill(0).map(function(){return Math.random()*-50})}rs();addEventListener('resize',rs);
if(CALM){for(var k=0;k<40;k++)D.forEach(function(y,i){x.fillStyle='#00ff41'+(k%3?'55':'aa');x.font=F+'px monospace';x.fillText(G[(i*k)%G.length],i*F,Math.random()*H)})}
else{var lt=0;loop(function(t){if(t-lt<.05)return;lt=t;x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,0,W,H);x.font=F+'px monospace';D.forEach(function(y,i){x.fillStyle=Math.random()>.97?'#eaffef':'#00ff41';x.fillText(G[Math.random()*G.length|0],i*F,y*F);D[i]=y*F>H&&Math.random()>.975?0:y+1})})}
var GL='01アカサタナ#$%&@<>/\\';function dec(el){if(el.dataset.done)return;el.dataset.done=1;var tx=el.textContent,n=0,L=tx.length,st=Math.max(1,L/40);if(CALM)return;
var iv=setInterval(function(){n+=st;el.textContent=tx.split('').map(function(ch,i){return i<n||ch===' '?ch:GL[Math.random()*GL.length|0]}).join('');if(n>=L){clearInterval(iv);el.textContent=tx}},30)}
$$('.dc').forEach(function(el){onView(el,dec,.1)});
$('#red').onclick=function(){$('.pane').scrollIntoView({behavior:'smooth'})};$('#blue').onclick=function(){location.href='mailto:'+CV.email};
"""
    return dict(title="Matrix", fonts=["Major Mono Display", "Fira Code:wght@400;600"], vars={}, css=css, body=body, js=js)


# 5 ─────────────────────────────────────────── Circuit board
def c5(p):
    X = ex(p)
    chips = "".join(f"""<div class="chip" data-r style="--d:{k}"><div class="pins t">{'<i></i>'*8}</div><div class="die"><small>IC-{x['y0']}</small><h3>{e(x['co'])}</h3><b>{e(x['role'])}</b><em>{e(x['dates'])} · {e(x['loc'])}</em>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div><div class="pins b">{'<i></i>'*8}</div><span class="led"></span></div>""" for k, x in enumerate(X))
    leds = "".join(f"""<div class="lr" data-r="{k*60}"><span>{e(n)}</span><div class="ls">{''.join(f'<i class="{"on" if j < v//10 else ""}" style="--j:{j}"></i>' for j in range(10))}</div><b>{v}%</b></div>""" for k, (n, v) in enumerate(p["skills"]))
    body = f"""<svg class="traces" id="tr" preserveAspectRatio="none"></svg><div class="board">
<header class="hd"><div class="cpu" data-r><div class="core"><span>{ini(p)}</span></div>{''.join(f'<i class="p{s}"></i>' for s in 'tblr')}</div>
<div><p class="sk">PCB REV. {yrs(p)}.0 · SERIAL {abs(hash(p['name']))%99999:05d}</p><h1>{e(p['name'])}</h1><p class="ttl">{e(p['title'])}</p><p class="sm">{e(p['summary'])}</p>
<button class="pw" id="pw"><span></span>POWER ON</button></div></header>
<h2 data-r><i></i>Integrated Circuits · Experience</h2><div class="chips">{chips}</div>
<h2 data-r><i></i>Signal Strength · Skills</h2><div class="leds">{leds}</div>
<h2 data-r><i></i>Firmware · Education</h2><div class="fw">{''.join(f'<div class="cap" data-r><div class="cy"></div><div><b>{e(x["deg"])}</b><p>{e(x["sch"])} · {e(x["dates"])}<br>{e(x["note"])}</p></div></div>' for x in ed(p))}
{''.join(f'<div class="cap" data-r><div class="cy y"></div><div><b>{e(a)}</b><p>certified {b}</p></div></div>' for a,b in p['certs'])}</div>
<h2 data-r><i></i>I/O Ports · Contact</h2><div class="io">{''.join(f'<a href="{h}" class="port" data-r>{ic(i,20)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div>
<p class="silk">{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])} — DESIGNED IN {e(p['location'].upper())}</p></div>"""
    css = r"""
body{background:#062a1e;color:#d8f5e6;font:15px/1.6 'Chakra Petch',sans-serif;overflow-x:clip;position:relative}
body::before{content:"";position:fixed;inset:0;background:radial-gradient(#0d4a35 1.2px,transparent 1.4px) 0 0/22px 22px;opacity:.7;z-index:-1}
.traces{position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:0}
.traces path{fill:none;stroke:#b87333;stroke-width:3;opacity:.45}.traces path.f{stroke:#ffd27a;opacity:1;filter:drop-shadow(0 0 6px #ffb02e);stroke-dasharray:var(--L);stroke-dashoffset:var(--L)}
.traces circle{fill:#062a1e;stroke:#d9a55b;stroke-width:3}
.board{position:relative;z-index:1;max-width:1080px;margin:auto;padding:60px 26px}
.hd{display:grid;grid-template-columns:240px 1fr;gap:50px;align-items:center;min-height:90vh}
.cpu{width:220px;height:220px;position:relative;background:#111;border-radius:12px;display:grid;place-items:center;box-shadow:0 20px 40px #0008}
.core{width:150px;height:150px;background:linear-gradient(135deg,#bfc6cc,#6d777f);border-radius:6px;display:grid;place-items:center;box-shadow:inset 0 0 0 6px #a8b0b6}
.core span{font:700 3rem 'Orbitron','Chakra Petch';color:#1a1a1a;letter-spacing:-.05em}
.cpu i{position:absolute;background:repeating-linear-gradient(90deg,#d9a55b 0 8px,transparent 8px 18px)}
.pt{top:-12px;left:20px;right:20px;height:12px}.pb{bottom:-12px;left:20px;right:20px;height:12px}.pl,.pr{top:20px;bottom:20px;width:12px;background:repeating-linear-gradient(#d9a55b 0 8px,transparent 8px 18px)!important}.pl{left:-12px}.pr{right:-12px}
.sk{font-size:12px;letter-spacing:.3em;color:#7fd3a6}
h1{font:700 clamp(2.6rem,7vw,5.6rem)/1 'Orbitron','Chakra Petch',sans-serif;margin:.1em 0;color:#fff;text-transform:uppercase}
.ttl{font-size:1.3rem;color:#ffd27a;margin:0}.sm{max-width:560px;color:#b9dcc9}
.pw{display:inline-flex;gap:10px;align-items:center;background:#111;color:#ffd27a;border:2px solid #ffd27a;padding:12px 22px;font:700 14px 'Chakra Petch';letter-spacing:.2em;cursor:pointer;border-radius:4px}
.pw span{width:12px;height:12px;border-radius:50%;background:#400;box-shadow:inset 0 0 3px #000}.pw.on span{background:#ff3b3b;box-shadow:0 0 12px #ff3b3b}
body.lit .led{background:#3bff8f;box-shadow:0 0 14px #3bff8f}
h2{display:flex;align-items:center;gap:14px;font:700 1.5rem 'Chakra Petch';text-transform:uppercase;letter-spacing:.1em;margin:100px 0 30px;color:#ffd27a}
h2 i{width:18px;height:18px;border-radius:50%;border:4px solid #d9a55b;background:#062a1e}
.chips{display:grid;gap:44px}
.chip{position:relative;background:#121512;border-radius:8px;padding:0 30px;box-shadow:0 12px 30px #0009;width:min(100%,780px)}.chip:nth-child(even){margin-left:auto}
.pins{display:flex;justify-content:space-around;height:12px;position:absolute;left:30px;right:30px}.pins i{width:12px;background:linear-gradient(#e8c07a,#a87a33)}.pins.t{top:-12px}.pins.b{bottom:-12px}
.die{padding:26px 0}.die small{color:#6f7a70;letter-spacing:.3em}.die h3{font:700 1.7rem 'Orbitron','Chakra Petch';margin:0;color:#fff}.die b{color:#ffd27a}.die em{display:block;color:#7fd3a6;font-style:normal;font-size:13px;margin-bottom:8px}
.die ul{margin:0;padding-left:20px;color:#c9d8cf}.die li::marker{content:"⏚ ";color:#d9a55b}
.led{position:absolute;top:18px;right:20px;width:12px;height:12px;border-radius:50%;background:#1c3b29;transition:.4s calc(var(--d)*.3s)}
.leds{display:grid;gap:14px;background:#0b0f0c;padding:28px;border-radius:10px;border:2px solid #1d2a21}
.lr{display:grid;grid-template-columns:170px 1fr 50px;align-items:center;gap:14px}.lr span{font-weight:600}.lr b{color:#3bff8f}
.ls{display:grid;grid-template-columns:repeat(10,1fr);gap:5px}.ls i{height:20px;border-radius:3px;background:#1c2a21}
.ls i.on{background:hsl(calc(140 - var(--j)*12),90%,55%);box-shadow:0 0 10px hsl(calc(140 - var(--j)*12),90%,55%);transition:background .2s calc(var(--j)*.08s),box-shadow .2s calc(var(--j)*.08s)}
.js .lr:not(.in) .ls i.on{background:#1c2a21;box-shadow:none}
.fw{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.cap{display:flex;gap:18px;background:#0b0f0c;padding:22px;border-radius:10px;align-items:center}
.cy{flex:none;width:46px;height:70px;border-radius:23px/10px;background:linear-gradient(90deg,#1d4ed8,#60a5fa 40%,#1e3a8a);position:relative}.cy::after{content:"";position:absolute;right:8px;top:4px;bottom:4px;width:8px;background:#ffffff44;border-radius:4px}.cy.y{background:linear-gradient(90deg,#a16207,#facc15 40%,#854d0e)}
.cap b{color:#fff}.cap p{margin:4px 0 0;color:#9bc5ad;font-size:14px}
.io{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.port{display:flex;flex-direction:column;gap:10px;align-items:center;text-align:center;padding:22px 14px;background:linear-gradient(#c9ced3,#8a939a);color:#111;text-decoration:none;border-radius:6px;font-weight:600;box-shadow:inset 0 -6px 0 #6b747b;transition:.25s;overflow-wrap:anywhere}
.port:hover{transform:translateY(-6px);box-shadow:inset 0 -6px 0 #6b747b,0 0 26px #ffd27a}
.silk{margin-top:80px;text-align:center;font-size:12px;letter-spacing:.25em;color:#e7f5ec88;border:1px solid #e7f5ec44;padding:12px}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(40px)}
@media(max-width:760px){.hd{grid-template-columns:1fr}.cpu{margin:auto;transform:scale(.8)}.lr{grid-template-columns:1fr 50px}.lr .ls{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var sv=$('#tr'),pw=$('#pw');function draw(){var H=document.documentElement.scrollHeight,W=document.documentElement.clientWidth;sv.setAttribute('viewBox','0 0 '+W+' '+H);sv.style.height=H+'px';var s='';
var pts=$$('h2 i,.chip .led,.cpu').map(function(el){var r=el.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2+scrollY]});
var d='M'+pts[0][0]+' '+pts[0][1];for(var i=1;i<pts.length;i++){var a=pts[i-1],b=pts[i],m=(a[1]+b[1])/2;d+=' L'+a[0]+' '+m+' L'+b[0]+' '+m+' L'+b[0]+' '+b[1]}
s+='<path d="'+d+'"/><path class="f" id="fp" d="'+d+'"/>';for(var k=0;k<14;k++){var x=(k*137)%W,y=(k*913)%H;s+='<path d="M'+x+' '+y+' l60 0 l40 40 l0 120"/><circle cx="'+x+'" cy="'+y+'" r="5"/>'}
pts.forEach(function(q){s+='<circle cx="'+q[0]+'" cy="'+q[1]+'" r="7"/>'});sv.innerHTML=s;var fp=$('#fp'),L=fp.getTotalLength();fp.style.setProperty('--L',L);upd()}
function upd(){var fp=$('#fp');if(!fp)return;var L=fp.getTotalLength(),k=CALM?1:clamp((scrollY+innerHeight*.6)/document.documentElement.scrollHeight,0,1);fp.style.strokeDashoffset=L*(1-k)}
setTimeout(draw,300);addEventListener('resize',draw);addEventListener('scroll',upd);addEventListener('load',draw);
pw.onclick=function(){pw.classList.toggle('on');document.body.classList.toggle('lit');if(pw.classList.contains('on'))window.scrollBy({top:innerHeight*.8,behavior:'smooth'})};
setTimeout(function(){pw.classList.add('on');document.body.classList.add('lit')},CALM?0:1500);
"""
    return dict(title="Circuit Board", fonts=["Chakra Petch:wght@400;600;700", "Orbitron:wght@700"], vars={}, css=css, body=body, js=js)


# 6 ─────────────────────────────────────────── Robot assembly (sticky robot builds while scrolling)
def c6(p):
    X = ex(p)
    parts = [("legs", "Legs · Foundations", "".join(f'<div class="crd"><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))),
             ("torso", "Core · Experience", "".join(f'<div class="crd"><small>{e(x["dates"])}</small><b>{e(x["role"])}</b><span>{e(x["co"])} · {e(x["loc"])}</span><ul>{"".join(f"<li>{e(b)}</li>" for b in x["pts"])}</ul></div>' for x in X)),
             ("arms", "Arms · Skills & Tools", '<div class="tools">' + "".join(f'<div class="tl"><span>{e(n)}</span><div class="pis"><i style="--v:{v}%"></i></div><b>{v}</b></div>' for n, v in p["skills"]) + '</div>'),
             ("head", "Head · Languages & Certs", '<div class="chipz">' + "".join(f'<span>{e(n)} · {v}/5</span>' for n, v in p["languages"]) + "".join(f'<span>⚑ {e(a)} {b}</span>' for a, b in p["certs"]) + "</div>"),
             ("antenna", "Antenna · Transmit", '<div class="tx">' + "".join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i, l, h in contacts(p)) + "</div>")]
    secs = "".join(f'<section class="st" data-part="{k}"><div class="no">0{n+1}</div><h2>{t}</h2>{c}</section>' for n, (k, t, c) in enumerate(parts))
    body = f"""<div class="haz"></div><header class="hero"><div><p class="ey">ASSEMBLY LINE · UNIT {ini(p)}-{yrs(p)}</p><h1>{e(first(p))}<br><span>{e(last(p))}</span></h1>
<p class="rt">{e(p['title'])}</p><p class="sm">{e(p['summary'])}</p><p class="go">Scroll to assemble ↓</p></div></header>
<div class="wrap"><aside class="rig"><div class="bay"><svg viewBox="0 0 220 340" id="bot">
<g class="pt antenna"><line x1="110" y1="12" x2="110" y2="44"/><circle cx="110" cy="10" r="8" class="bulb"/></g>
<g class="pt head"><rect x="62" y="44" width="96" height="74" rx="16"/><circle cx="90" cy="80" r="10" class="eye"/><circle cx="130" cy="80" r="10" class="eye"/><rect x="88" y="100" width="44" height="6" rx="3" class="m"/></g>
<g class="pt torso"><rect x="56" y="126" width="108" height="104" rx="12"/><rect x="76" y="146" width="68" height="40" rx="6" class="scr"/><circle cx="92" cy="206" r="7" class="b1"/><circle cx="110" cy="206" r="7" class="b2"/><circle cx="128" cy="206" r="7" class="b3"/></g>
<g class="pt arms"><rect x="20" y="134" width="28" height="86" rx="12" class="la"/><rect x="172" y="134" width="28" height="86" rx="12" class="ra"/></g>
<g class="pt legs"><rect x="70" y="238" width="30" height="80" rx="10"/><rect x="120" y="238" width="30" height="80" rx="10"/><rect x="60" y="314" width="48" height="16" rx="6"/><rect x="112" y="314" width="48" height="16" rx="6"/></g></svg>
<div class="arm l"></div><div class="arm r"></div><div class="spark" id="spk"></div></div><div class="meter"><span id="pc">0</span>% ASSEMBLED</div></aside>
<div class="flow">{secs}<div class="done"><h3>UNIT COMPLETE.</h3><p>Ready for deployment at your company.</p><a href="mailto:{e(p['email'])}">Deploy {e(first(p))} →</a></div></div></div>"""
    css = r"""
body{background:#e9e6df;color:#1d1d1b;font:16px/1.6 'Exo 2',sans-serif;overflow-x:clip}
.haz{height:22px;background:repeating-linear-gradient(-45deg,#ffcc00 0 22px,#111 22px 44px);animation:mv 1.2s linear infinite;background-size:62px 22px}@keyframes mv{to{background-position:62px 0}}
.hero{min-height:88vh;display:grid;place-items:center;padding:40px 24px;background:radial-gradient(circle at 70% 40%,#fff 0,#e9e6df 60%)}
.ey{font:700 13px 'Russo One';letter-spacing:.3em;color:#a37b00}
h1{font:400 clamp(3.4rem,11vw,9rem)/.88 'Russo One',sans-serif;margin:.1em 0;text-transform:uppercase}h1 span{color:#ffcc00;-webkit-text-stroke:3px #111}
.rt{font:700 1.4rem 'Exo 2';margin:0}.sm{max-width:560px}.go{font-weight:800;letter-spacing:.2em;animation:bob 1.2s infinite alternate}@keyframes bob{to{transform:translateY(8px)}}
.wrap{display:grid;grid-template-columns:minmax(260px,38%) 1fr;max-width:1200px;margin:auto;gap:40px;padding:0 24px}
.rig{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center}
.bay{position:relative;width:min(100%,320px);aspect-ratio:220/340;background:linear-gradient(#cfd4d8,#9aa3aa);border-radius:20px;padding:20px;box-shadow:inset 0 0 0 8px #7c868e,0 30px 50px -20px #0007}
.bay::after{content:"";position:absolute;inset:auto 0 -10px;height:20px;background:repeating-linear-gradient(-45deg,#ffcc00 0 12px,#111 12px 24px);border-radius:0 0 12px 12px}
#bot{width:100%;height:100%;overflow:visible}#bot rect,#bot line{fill:#ffcc00;stroke:#111;stroke-width:4}#bot .scr{fill:#0a1a2a}#bot .eye{fill:#111;stroke:#111;stroke-width:3}#bot .m{fill:#111}
#bot .bulb{fill:#ff3b3b;stroke:#111;stroke-width:3}#bot .b1{fill:#3bd16f}#bot .b2{fill:#3bb4ff}#bot .b3{fill:#ff3b3b}#bot circle{stroke:#111;stroke-width:3}
.pt{transition:transform .9s cubic-bezier(.5,1.6,.4,1),opacity .5s;transform-box:fill-box;transform-origin:center}
.pt:not(.on){opacity:0}.legs:not(.on){transform:translateY(160px)}.torso:not(.on){transform:translateX(-260px) rotate(-30deg)}.arms:not(.on){transform:scale(.2) rotate(180deg)}.head:not(.on){transform:translateY(-260px)}.antenna:not(.on){transform:translateY(-120px)}
.full .eye{fill:#3bf0ff!important;animation:blink 3s infinite}@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
.full .la{animation:wv 1s ease-in-out infinite alternate;transform-origin:50% 10%;transform-box:fill-box}@keyframes wv{to{transform:rotate(-35deg)}}
.full .bulb{animation:bl .6s infinite alternate}@keyframes bl{to{fill:#ffcc00}}
.arm{position:absolute;top:-40px;width:14px;height:120px;background:#555;border-radius:7px;transition:transform .4s;transform-origin:top}.arm.l{left:20%}.arm.r{right:20%}
.arm::after{content:"";position:absolute;bottom:-10px;left:-8px;width:30px;height:16px;border:5px solid #555;border-top:0;border-radius:0 0 10px 10px}
.weld .arm.l{animation:wl .15s infinite alternate}.weld .arm.r{animation:wl .15s infinite alternate-reverse}@keyframes wl{to{transform:rotate(14deg)}}
.spark{position:absolute;left:50%;top:40%;width:6px;height:6px}.spark i{position:absolute;width:4px;height:4px;background:#ffdf5a;border-radius:50%;box-shadow:0 0 8px #ff9a00}
.meter{margin-top:30px;font:400 1.3rem 'Russo One';letter-spacing:.1em}.meter span{font-size:2.4rem;color:#a37b00}
.flow{padding:20vh 0}.st{min-height:80vh;padding:40px 0;position:relative}
.no{font:400 7rem/1 'Russo One';color:transparent;-webkit-text-stroke:2px #1113;position:absolute;right:0;top:0}
.st h2{font:400 2rem 'Russo One';text-transform:uppercase;border-bottom:6px solid #ffcc00;display:inline-block;margin:0 0 24px}
.crd{background:#fff;border:3px solid #111;padding:18px 22px;margin-bottom:16px;box-shadow:8px 8px 0 #111;display:flex;flex-direction:column}
.crd small{font-weight:800;color:#a37b00}.crd b{font-size:1.2rem}.crd span{color:#555}.crd em{color:#777;font-style:normal}.crd ul{margin:8px 0 0;padding-left:18px}
.tools{display:grid;gap:12px}.tl{display:grid;grid-template-columns:150px 1fr 40px;gap:12px;align-items:center;font-weight:700}
.pis{height:18px;border:3px solid #111;background:#fff;position:relative}.pis i{position:absolute;inset:0 auto 0 0;width:var(--v);background:repeating-linear-gradient(-45deg,#ffcc00 0 8px,#ffdb4d 8px 16px);transition:width 1.2s}
.st:not(.on) .pis i{width:0}
.chipz{display:flex;flex-wrap:wrap;gap:12px}.chipz span{background:#111;color:#ffcc00;padding:10px 16px;font-weight:700;border-radius:30px}
.tx{display:grid;gap:12px}.tx a{display:flex;gap:12px;align-items:center;padding:14px 18px;border:3px solid #111;background:#ffcc00;text-decoration:none;font-weight:700;box-shadow:6px 6px 0 #111;transition:.2s;overflow-wrap:anywhere}.tx a:hover{transform:translate(-3px,-3px);box-shadow:9px 9px 0 #111}
.done{text-align:center;padding:80px 0}.done h3{font:400 3rem 'Russo One';margin:0}.done a{display:inline-block;margin-top:16px;padding:16px 32px;background:#111;color:#ffcc00;text-decoration:none;font:400 1.2rem 'Russo One'}
html.thumb .pt{opacity:1!important;transform:none!important}
@media(max-width:760px){.wrap{grid-template-columns:1fr}.rig{position:sticky;top:0;height:46vh;z-index:3;background:#e9e6dfee}.bay{width:150px}.meter{margin-top:6px;font-size:.9rem}.meter span{font-size:1.4rem}.arm{display:none}.tl{grid-template-columns:1fr 40px}.pis{grid-column:1/-1}}
"""
    js = r"""
var order=['legs','torso','arms','head','antenna'],bay=$('.bay');
function sp(){if(CALM)return;var s=$('#spk');for(var i=0;i<14;i++){var d=document.createElement('i');s.appendChild(d);var a=Math.random()*6.28,r=40+Math.random()*60;d.animate([{transform:'translate(0,0)',opacity:1},{transform:'translate('+Math.cos(a)*r+'px,'+Math.sin(a)*r+'px)',opacity:0}],{duration:500+Math.random()*400}).onfinish=function(){this.effect.target.remove()}}
bay.classList.add('weld');clearTimeout(sp.t);sp.t=setTimeout(function(){bay.classList.remove('weld')},700)}
function upd(){var n=0;$$('.st').forEach(function(s){if(s.getBoundingClientRect().top<innerHeight*.65){s.classList.add('on');n++}});
order.forEach(function(k,i){var g=$('.pt.'+k),was=g.classList.contains('on');g.classList.toggle('on',i<n);if(!was&&i<n)sp()});
$('#bot').classList.toggle('full',n>=5);$('#pc').textContent=Math.round(n/5*100)}
if(CALM){$$('.st').forEach(function(s){s.classList.add('on')});$$('.pt').forEach(function(g){g.classList.add('on')});$('#bot').classList.add('full');$('#pc').textContent=100}else{addEventListener('scroll',upd);upd()}
"""
    return dict(title="Robot Assembly", fonts=["Russo One", "Exo 2:wght@400;700;800"], vars={}, css=css, body=body, js=js)


# 7 ─────────────────────────────────────────── Classified dossier
def c7(p):
    X = ex(p)
    def red(t):
        return f'<span class="rd">{e(t)}</span>'
    ops = "".join(f"""<div class="op" data-r><div class="oh"><span>OPERATION #{k+1:03d}</span><span>{e(x['dates'])}</span></div><h3>{red(x['co'])}</h3>
<p><b>Cover:</b> {e(x['role'])} · <b>Location:</b> {red(x['loc'])}</p><ol>{''.join(f'<li>{red(b)}</li>' for b in x['pts'])}</ol><div class="stamp s{k%3}">{['VERIFIED','COMPLETED','COMMENDED'][k%3]}</div></div>""" for k, x in enumerate(X))
    body = f"""<div class="desk"><div class="folder"><div class="tab">FILE № {abs(hash(p['email']))%9000+1000}-{ini(p)}</div>
<div class="paper first"><div class="clip"></div><div class="top"><div class="photo"><span>{ini(p)}</span><div class="scan"></div></div>
<div><p class="lv">TOP SECRET // EYES ONLY</p><h1 id="nm"></h1><p class="al">ALIAS: “{e(p['title'])}”</p>
<table><tr><td>Base of operations</td><td>{red(p['location'])}</td></tr><tr><td>Field experience</td><td>{yrs(p)} years</td></tr><tr><td>Known languages</td><td>{', '.join(e(n) for n,_ in p['languages'])}</td></tr><tr><td>Leisure activities</td><td>{', '.join(e(x) for x in p['interests'])}</td></tr></table></div></div>
<div class="big stamp-in">CLASSIFIED</div><h2>Subject Assessment</h2><p class="ty">{e(p['summary'])}</p>
<div class="fp"><svg viewBox="0 0 100 120">{''.join(f'<path d="M50 {10+i*6} C {20-i} {20+i*6},{14+i*2} {90+i*2},50 {112-i}" />' for i in range(0,12))}{''.join(f'<path d="M50 {10+i*6} C {80+i} {20+i*6},{86-i*2} {90+i*2},50 {112-i}"/>' for i in range(0,12))}</svg><span>PRINT MATCH 99.7%</span></div></div>
<div class="paper"><h2>Known Operations</h2><p class="hint">☞ hover or tap the black bars to declassify</p>{ops}</div>
<div class="paper two"><div><h2>Capabilities Report</h2>{''.join(f'<div class="cap" data-r="{k*60}"><span>{e(n)}</span><div class="ln"><i style="--v:{v}%"></i></div><b>{"A" if v>=90 else "B" if v>=80 else "C"}</b></div>' for k,(n,v) in enumerate(p['skills']))}</div>
<div><h2>Training Records</h2>{''.join(f'<div class="tr" data-r><b>{e(x["deg"])}</b><br>{red(x["sch"])}<br><small>{e(x["dates"])} — {e(x["note"])}</small></div>' for x in ed(p))}
<h2>Clearances</h2>{''.join(f'<div class="tr" data-r>✔ {e(a)} <small>({b})</small></div>' for a,b in p['certs'])}</div></div>
<div class="paper last"><h2>Establish Contact</h2><p class="ty">Approach with a good offer. Subject responds within 24 hours.</p>
<div class="cts">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><div class="burn noprint" id="burn">This file will self-destruct in <b>∞</b> seconds</div></div></div></div>"""
    css = r"""
body{background:#2b211a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.8'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)' opacity='.12'/%3E%3C/svg%3E");color:#231d17;font:16px/1.6 'Courier Prime',monospace;overflow-x:clip}
.desk{padding:60px 20px 120px;background:radial-gradient(ellipse at top,#5a4332,transparent 70%)}
.folder{max-width:900px;margin:auto;position:relative;background:#c99a5b;padding:40px 30px;border-radius:0 12px 12px 12px;box-shadow:0 40px 80px #000b}
.tab{position:absolute;top:-34px;left:0;background:#c99a5b;padding:8px 22px;border-radius:10px 10px 0 0;font-weight:700;letter-spacing:.1em}
.paper{background:#f4ecd8;padding:44px 48px;margin-bottom:34px;position:relative;box-shadow:0 10px 30px #0005;transform:rotate(var(--rt,-.4deg))}
.paper:nth-child(odd){--rt:.5deg}.paper::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(transparent 0 31px,#7b8dbd22 31px 32px);pointer-events:none}
.clip{position:absolute;top:-18px;left:80px;width:34px;height:80px;border:5px solid #9aa;border-radius:16px;z-index:3}
.top{display:flex;gap:30px;flex-wrap:wrap}.photo{width:170px;height:210px;background:linear-gradient(160deg,#9b8b74,#5d5244);display:grid;place-items:center;position:relative;overflow:hidden;filter:sepia(.4) contrast(1.1);box-shadow:3px 3px 0 #0003;transform:rotate(-3deg)}
.photo span{font:700 4rem 'Special Elite';color:#f4ecd8aa}.scan{position:absolute;left:0;right:0;height:3px;background:#ff3b3b;box-shadow:0 0 14px #ff3b3b;animation:sc 2.4s ease-in-out infinite alternate}@keyframes sc{from{top:0}to{top:100%}}
.lv{color:#b3261e;font-weight:700;letter-spacing:.2em;margin:0}h1{font:400 clamp(2.2rem,6vw,3.8rem)/1.05 'Special Elite',cursive;margin:.1em 0;min-height:1.1em}
.al{font-style:italic;margin:0 0 10px}table{border-collapse:collapse;font-size:14px}td{border-bottom:1px dotted #0005;padding:4px 14px 4px 0;vertical-align:top}td:first-child{color:#6b5a48;text-transform:uppercase;font-size:12px}
.big{position:absolute;right:40px;top:170px;font:400 3.6rem 'Special Elite';color:#b3261e;border:6px double #b3261e;padding:0 16px;transform:rotate(-16deg);opacity:.85;mix-blend-mode:multiply}
.js .stamp-in{animation:slam .5s 1.2s cubic-bezier(.3,1.6,.5,1) both}@keyframes slam{from{transform:rotate(-16deg) scale(3);opacity:0}}
h2{font:400 1.7rem 'Special Elite';border-bottom:2px solid #231d17;display:inline-block;margin:30px 0 14px}.ty{font-size:1.05rem}
.rd{background:#111;color:transparent;transition:color .4s,background .6s;cursor:pointer;border-radius:2px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.rd:hover,.rd.open,.op.in .rd.open{background:#ffe86b55;color:inherit}.hint{color:#b3261e;font-size:13px}
.fp{position:absolute;right:40px;bottom:30px;text-align:center;font-size:11px;color:#b3261e}.fp svg{width:70px}.fp path{fill:none;stroke:#231d1788;stroke-width:1.2}
.op{position:relative;border-left:4px solid #231d17;padding:6px 0 6px 20px;margin:26px 0}.oh{display:flex;justify-content:space-between;font-size:12px;letter-spacing:.2em;color:#6b5a48}
.op h3{font:400 1.5rem 'Special Elite';margin:.2em 0}.op ol{padding-left:22px}
.stamp{position:absolute;right:0;top:20px;border:3px solid;padding:2px 10px;font:700 14px 'Courier Prime';letter-spacing:.15em;transform:rotate(8deg);opacity:.85}
.s0{color:#1e5fb3}.s1{color:#2f7d32}.s2{color:#b3261e}
.js .op:not(.in) .stamp{transform:rotate(8deg) scale(3);opacity:0}.op .stamp{transition:.4s .5s cubic-bezier(.3,1.6,.5,1)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.cap{display:grid;grid-template-columns:1fr 90px 22px;gap:10px;align-items:center;padding:4px 0;font-size:14px}.ln{height:8px;border:1px solid #231d17}.ln i{display:block;height:100%;width:var(--v);background:#231d17;transition:width 1s}
.js .cap:not(.in) .ln i{width:0}.cap b{color:#b3261e;font:700 1.1rem 'Special Elite'}
.tr{padding:8px 0;border-bottom:1px dotted #0004}
.cts{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}.cts a{display:flex;align-items:center;gap:10px;border:2px dashed #231d17;padding:12px;text-decoration:none;overflow-wrap:anywhere}.cts a:hover{background:#231d17;color:#f4ecd8}
.burn{margin-top:30px;text-align:center;color:#b3261e;font-size:13px}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateX(-20px)}
@media(max-width:700px){.paper{padding:30px 22px}.two{grid-template-columns:1fr}.big{font-size:2rem;top:60px;right:10px}.fp{display:none}}
"""
    js = r"""
typeIt($('#nm'),CV.name,90);
$$('.rd').forEach(function(r){r.addEventListener('click',function(){r.classList.toggle('open')})});
$$('.op').forEach(function(o){onView(o,function(){if(CALM){$$('.rd',o).forEach(function(r){r.classList.add('open')});return}$$('.rd',o).forEach(function(r,i){setTimeout(function(){r.classList.add('open')},900+i*350)})},.5)});
$$('.paper.first .rd').forEach(function(r,i){setTimeout(function(){r.classList.add('open')},CALM?0:2400+i*400)});
"""
    return dict(title="Classified Dossier", fonts=["Special Elite", "Courier Prime:wght@400;700"], vars={}, css=css, body=body, js=js)


# 8 ─────────────────────────────────────────── Synthwave highway
def c8(p):
    X = ex(p)
    signs = "".join(f"""<div class="sign" data-r><div class="post"></div><div class="board"><small>EXIT {len(X)-k} · {e(x['dates'])}</small><h3>{e(x['co'])}</h3><b>{e(x['role'])}</b>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul><span class="mi">{x['n']} YRS ↗</span></div></div>""" for k, x in enumerate(X))
    eq = "".join(f'<div class="eq" data-r="{k*60}"><div class="bars" style="--v:{v}">{"".join(f"<i style=--k:{j}></i>" for j in range(12))}</div><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="sky"><div class="sun"></div><div class="mtn"></div><div class="grid"><div class="gl"></div></div></div>
<main><section class="hero"><p class="pre" data-r>★ A {yrs(p)}-YEAR ROAD TRIP ★</p><h1 data-r="200" data-text="{e(p['name'])}">{e(p['name'])}</h1><h2 class="rt" data-r="400">{e(p['title'])}</h2>
<div class="cass" data-r="600"><div class="reel"></div><div class="lbl">SIDE A · {e(p['summary'][:70])}…</div><div class="reel"></div></div></section>
<section><h2 class="sh" data-r>Now Playing</h2><p class="sum" data-r>{e(p['summary'])}</p></section>
<section><h2 class="sh" data-r>The Route</h2><div class="road">{signs}</div></section>
<section><h2 class="sh" data-r>Equalizer</h2><div class="eqs">{eq}</div></section>
<section><h2 class="sh" data-r>Pit Stops</h2><div class="pits">{''.join(f'<div class="pit" data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))}{''.join(f'<div class="pit" data-r><b>★ {e(a)}</b><em>{b}</em></div>' for a,b in p['certs'])}</div>
<p class="tags" data-r>{' / '.join(e(n) for n,_ in p['languages'])} &nbsp;✦&nbsp; {' / '.join(e(x) for x in p['interests'])}</p></section>
<section class="end"><h2 class="sh" data-r>Hit the Road Together</h2><div class="cts" data-r>{''.join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{background:#12002b;color:#ffe9fb;font:16px/1.6 'Audiowide',sans-serif;overflow-x:clip}
.sky{position:fixed;inset:0;background:linear-gradient(#12002b 0%,#3a0a5e 40%,#ff3c8e 62%,#12002b 62.2%);z-index:0;overflow:hidden}
.sun{position:absolute;left:50%;top:22%;width:min(46vw,420px);aspect-ratio:1;transform:translateX(-50%);border-radius:50%;background:linear-gradient(#ffe45e,#ff6b3d 55%,#ff2d95);
-webkit-mask:repeating-linear-gradient(#000 0 calc(8px + var(--i,0px)),transparent 0 calc(12px + var(--i,0px)));mask:linear-gradient(#000 50%,transparent 50%) top/100% 100%,repeating-linear-gradient(#000 0 14px,transparent 14px 20px);mask-composite:add;box-shadow:0 0 120px #ff3c8e}
.mtn{position:absolute;left:0;right:0;top:48%;height:14%;background:#1b0638;clip-path:polygon(0 100%,8% 40%,15% 70%,24% 10%,33% 60%,42% 30%,50% 80%,58% 20%,68% 65%,78% 5%,88% 55%,100% 25%,100% 100%)}
.grid{position:absolute;left:-50%;right:-50%;top:62%;bottom:-20%;perspective:300px}
.gl{position:absolute;inset:0;transform:rotateX(70deg);transform-origin:top;background:linear-gradient(90deg,#ff3cdc 2px,transparent 2px) 0 0/60px 60px,linear-gradient(#ff3cdc 2px,transparent 2px) 0 0/60px 60px;animation:rd 1s linear infinite;box-shadow:inset 0 80px 80px #12002b}
@keyframes rd{to{background-position:0 60px}}
main{position:relative;z-index:1;max-width:1000px;margin:auto;padding:0 24px}
section{padding:120px 0}.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding-top:40px}
.pre{letter-spacing:.3em;color:#7af8ff;text-shadow:0 0 10px #7af8ff}
h1{font:400 clamp(3rem,10vw,8rem)/1 'Monoton',cursive;margin:.1em 0;background:linear-gradient(#fff 20%,#7af8ff 45%,#1d0f63 50%,#ff3c8e 52%,#ffe45e 80%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 14px #ff3c8e) drop-shadow(0 4px 0 #2d0a59)}
.rt{font:400 clamp(1.4rem,4vw,2.6rem) 'Mr Dafoe',cursive;color:#ff6bd6;transform:rotate(-6deg);text-shadow:0 0 8px #ff3c8e,0 0 30px #ff3c8e;margin:-.2em 0 0}
.cass{margin-top:40px;display:flex;align-items:center;gap:16px;background:#1d0f45ee;border:2px solid #7af8ff;padding:14px 20px;border-radius:12px;max-width:520px;box-shadow:0 0 30px #7af8ff44}
.reel{flex:none;width:46px;height:46px;border-radius:50%;border:6px dotted #ffe9fb;animation:sp 2s linear infinite}@keyframes sp{to{transform:rotate(1turn)}}
.lbl{font-size:11px;text-align:left;color:#ffd0f1}
.sh{font:400 clamp(1.6rem,5vw,3.2rem) 'Monoton';color:#7af8ff;text-shadow:0 0 16px #7af8ff;text-align:center;margin:0 0 40px}
.sum{font-size:1.2rem;text-align:center;background:#12002bcc;padding:30px;border-radius:20px;border:1px solid #ff3c8e66}
.road{display:grid;gap:60px;perspective:900px}
.sign{display:flex;flex-direction:column;align-items:center}.sign:nth-child(odd){align-items:flex-start}.sign:nth-child(even){align-items:flex-end}
.board{background:#0d6b3a;border:4px solid #fff;border-radius:14px;padding:22px 28px;max-width:600px;color:#fff;font-family:'Overpass',sans-serif;box-shadow:0 0 0 4px #0d6b3a,0 30px 60px #000a;position:relative}
.board small{font:700 12px 'Audiowide';background:#ffe45e;color:#111;padding:2px 10px;border-radius:4px}.board h3{font:800 1.8rem 'Overpass';margin:.3em 0 0}.board b{color:#c6ffd9}.board ul{padding-left:18px;margin:8px 0 0}
.mi{position:absolute;right:16px;top:14px;font:700 13px 'Audiowide'}
.js .sign[data-r]{transition:transform 1s cubic-bezier(.2,.8,.2,1),opacity 1s}.js .sign[data-r]:not(.in){transform:translateZ(-700px) translateY(-120px);opacity:0}
.eqs{display:grid;grid-template-columns:repeat(auto-fit,minmax(100px,1fr));gap:16px;background:#12002bdd;padding:30px;border-radius:20px;border:1px solid #7af8ff55}
.eq{text-align:center;font-size:11px}.bars{display:flex;flex-direction:column-reverse;gap:4px;height:170px}
.bars i{flex:1;border-radius:3px;background:hsl(calc(300 - var(--k)*16),100%,60%);opacity:.15;transition:opacity .2s calc(var(--k)*.06s)}
.eq.in .bars i{opacity:calc((var(--v) / 8.4 - var(--k)) * 1)}
.eq.in .bars{animation:bp .5s ease-in-out infinite alternate;animation-delay:calc(var(--v)*-17ms)}@keyframes bp{to{transform:scaleY(.86)}}.bars{transform-origin:bottom}
.eq span{display:block;margin-top:8px;color:#ffd0f1}
.pits{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
.pit{background:linear-gradient(135deg,#ff3c8e,#7b2dff);padding:22px;border-radius:16px;display:flex;flex-direction:column;box-shadow:0 0 30px #ff3c8e55}.pit em{font-style:normal;color:#ffe45e;font-size:13px}.pit span{font-family:'Overpass'}
.tags{text-align:center;margin-top:40px;color:#7af8ff}
.cts{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}.cts a{display:flex;gap:10px;align-items:center;padding:14px 22px;border:2px solid #ff3c8e;border-radius:40px;text-decoration:none;background:#12002bcc;transition:.3s;font-size:14px}
.cts a:hover{background:#ff3c8e;box-shadow:0 0 30px #ff3c8e;transform:skewX(-8deg)}
.end{min-height:80vh}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:translateY(40px) scale(.95)}
"""
    js = r"""
var g=$('.gl');addEventListener('scroll',function(){g.style.animationDuration=Math.max(.15,1-Math.min(1,Math.abs(scrollY-(g._l||0))/60))+'s';g._l=scrollY;$('.sun').style.transform='translateX(-50%) translateY('+scrollP()*120+'px)'});
"""
    return dict(title="Synthwave Highway", fonts=["Monoton", "Audiowide", "Mr Dafoe", "Overpass:wght@400;800"], vars={}, css=css, body=body, js=js)


# 9 ─────────────────────────────────────────── Neon city at night (rain, signboards)
def c9(p):
    X = ex(p)
    shops = "".join(f"""<div class="shop" data-r><div class="awn"></div><div class="nsign f{k%3}">{e(x['co'])}</div><div class="win"><small>{e(x['dates'])} · {e(x['loc'])}</small><h3>{e(x['role'])}</h3>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div><div class="open">OPEN {x['y0']}–{x['y1'] if x['y1']<2026 else 'NOW'}</div></div>""" for k, x in enumerate(X))
    tubes = "".join(f'<div class="tube" data-r="{k*90}" style="--v:{v};--h:{(k*47)%360}"><div class="gl"><i></i></div><b>{v}</b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<canvas id="rain"></canvas><div class="city c1"></div><div class="city c2"></div><div class="city c3"></div>
<main><section class="hero"><div class="kanji">未来</div><h1><span class="fk">{e(first(p))}</span><span class="fk2">{e(last(p))}</span></h1><p class="ttl">{e(p['title'])}</p>
<p class="ab">{e(p['summary'])}</p><div class="hud"><span>📍 {e(p['location'])}</span><span>⚡ {yrs(p)} YRS</span><span>☂ 100% RAIN</span></div></section>
<h2 class="hd" data-r>Main Street <em>· experience</em></h2><div class="street">{shops}</div>
<h2 class="hd" data-r>Power Grid <em>· skills</em></h2><div class="tubes">{tubes}</div>
<h2 class="hd" data-r>Night School <em>· education</em></h2><div class="schools">{''.join(f'<div class="sc" data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))}{''.join(f'<div class="sc" data-r><b>{e(a)}</b><em>licensed {b}</em></div>' for a,b in p['certs'])}</div>
<div class="talk" data-r>{''.join(f'<span>{e(n)}</span>' for n,_ in p['languages'])}{''.join(f'<span>#{e(x)}</span>' for x in p['interests'])}</div>
<h2 class="hd" data-r>Payphone <em>· contact</em></h2><div class="pay" data-r><div class="pp"><div class="scr">CALLING {e(first(p).upper())}…</div>
<div class="keys">{''.join(f'<i>{k}</i>' for k in '123456789*0#')}</div></div><div class="lines">{''.join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></div></main>"""
    css = r"""
body{background:#05030c;color:#eae6ff;font:16px/1.6 'Rajdhani',sans-serif;overflow-x:clip}
#rain{position:fixed;inset:0;width:100%;height:100%;z-index:3;pointer-events:none}
.city{position:fixed;left:0;right:0;bottom:0;z-index:0;pointer-events:none}
.c1{height:70vh;background:linear-gradient(#0000,#05030c),repeating-linear-gradient(90deg,#120d2a 0 80px,#0b0820 80px 130px,#171035 130px 170px,#05030c 170px 190px);clip-path:polygon(0 30%,6% 30%,6% 12%,12% 12%,12% 40%,20% 40%,20% 5%,26% 5%,26% 26%,35% 26%,35% 0,40% 0,40% 35%,50% 35%,50% 15%,58% 15%,58% 45%,66% 45%,66% 8%,74% 8%,74% 30%,82% 30%,82% 18%,90% 18%,90% 38%,100% 38%,100% 100%,0 100%);opacity:.9}
.c1::after{content:"";position:absolute;inset:0;background:radial-gradient(#ffd34e 1px,transparent 1.5px) 0 0/22px 30px;opacity:.35}
.c2{height:40vh;background:#0a0618;clip-path:polygon(0 50%,10% 50%,10% 20%,18% 20%,18% 60%,30% 60%,30% 10%,38% 10%,38% 45%,55% 45%,55% 25%,62% 25%,62% 55%,75% 55%,75% 15%,85% 15%,85% 50%,100% 50%,100% 100%,0 100%)}
.c3{height:100vh;background:radial-gradient(ellipse at 20% 100%,#ff2a6d33,transparent 50%),radial-gradient(ellipse at 80% 100%,#05d9e833,transparent 50%);z-index:0}
main{position:relative;z-index:2;max-width:1100px;margin:auto;padding:0 24px 120px}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center;position:relative}
.kanji{position:absolute;right:0;top:12%;writing-mode:vertical-rl;font:900 clamp(4rem,14vw,10rem)/1 'Noto Sans JP',sans-serif;color:#ff2a6d;text-shadow:0 0 20px #ff2a6d,0 0 60px #ff2a6d;opacity:.8;animation:fk 5s infinite}
h1{font:400 clamp(3.4rem,11vw,9rem)/.95 'Tilt Neon',sans-serif;margin:0;display:flex;flex-direction:column}
.fk{color:#fff;text-shadow:0 0 5px #fff,0 0 20px #05d9e8,0 0 40px #05d9e8,0 0 80px #05d9e8;animation:fk 4s infinite}
.fk2{color:#fff;text-shadow:0 0 5px #fff,0 0 20px #ff2a6d,0 0 40px #ff2a6d,0 0 80px #ff2a6d;animation:fk 6s 1s infinite}
@keyframes fk{0%,18%,22%,25%,53%,57%,100%{opacity:1}20%,24%,55%{opacity:.25}}
.ttl{font:700 1.6rem 'Rajdhani';color:#d1f7ff;letter-spacing:.3em;text-transform:uppercase}.ab{max-width:560px;font-size:1.15rem;color:#c3bde0}
.hud{display:flex;gap:16px;flex-wrap:wrap}.hud span{border:1px solid #05d9e8;padding:6px 12px;font-weight:700;color:#05d9e8;background:#05d9e811}
.hd{font:400 clamp(2rem,6vw,4rem) 'Tilt Neon';color:#f9f871;text-shadow:0 0 10px #f9f871,0 0 30px #ff9f1c;margin:120px 0 40px}.hd em{font:600 1rem 'Rajdhani';color:#b8b2d6;letter-spacing:.2em;text-shadow:none}
.street{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:30px;align-items:end}
.shop{background:#100b22;border:1px solid #2b2350;position:relative;padding-bottom:50px}
.awn{height:30px;background:repeating-linear-gradient(90deg,#ff2a6d 0 30px,#f4f4f4 30px 60px);clip-path:polygon(0 0,100% 0,100% 60%,96% 100%,92% 60%,88% 100%,84% 60%,80% 100%,76% 60%,72% 100%,68% 60%,64% 100%,60% 60%,56% 100%,52% 60%,48% 100%,44% 60%,40% 100%,36% 60%,32% 100%,28% 60%,24% 100%,20% 60%,16% 100%,12% 60%,8% 100%,4% 60%,0 100%);animation:sw 3s ease-in-out infinite alternate;transform-origin:top}
@keyframes sw{to{transform:scaleY(1.15)}}
.nsign{font:400 1.8rem 'Tilt Neon';text-align:center;padding:16px 10px;margin:12px;border:3px solid currentColor;border-radius:14px;text-shadow:0 0 10px currentColor;box-shadow:0 0 18px currentColor,inset 0 0 18px currentColor}
.f0{color:#05d9e8;animation:fk 5s infinite}.f1{color:#ff2a6d;animation:fk 7s 2s infinite}.f2{color:#c56bff;animation:fk 6s 1s infinite}
.win{margin:0 16px;padding:16px;background:linear-gradient(#ffd34e18,#ff2a6d10);border:1px solid #ffd34e44}.win small{color:#ffd34e}.win h3{margin:.2em 0;font-size:1.4rem;color:#fff}.win ul{padding-left:18px;margin:0;color:#c3bde0}
.open{position:absolute;bottom:12px;left:16px;font-weight:700;color:#39ff88;text-shadow:0 0 8px #39ff88;letter-spacing:.2em}
.tubes{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:20px}
.tube{text-align:center}.gl{height:220px;width:34px;margin:auto;border:2px solid #ffffff33;border-radius:20px;position:relative;overflow:hidden;background:#ffffff08}
.gl i{position:absolute;left:0;right:0;bottom:0;height:calc(var(--v)*1%);background:hsl(var(--h),100%,60%);box-shadow:0 0 20px hsl(var(--h),100%,60%),0 0 40px hsl(var(--h),100%,60%);transition:height 1.6s cubic-bezier(.2,.9,.2,1);border-radius:20px}
.js .tube:not(.in) .gl i{height:0}.tube b{display:block;margin-top:8px;font-size:1.4rem;color:hsl(var(--h),100%,70%)}.tube span{font-weight:600;font-size:14px}
.schools{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}.sc{border:2px solid #c56bff;border-radius:12px;padding:18px;display:flex;flex-direction:column;box-shadow:0 0 18px #c56bff55;background:#100b22}.sc em{color:#c56bff;font-style:normal}
.talk{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px}.talk span{padding:6px 14px;border-radius:30px;background:#ff2a6d22;border:1px solid #ff2a6d}
.pay{display:grid;grid-template-columns:240px 1fr;gap:30px;align-items:center}
.pp{background:linear-gradient(#3a3f4a,#1c1f26);border-radius:20px;padding:20px;border:3px solid #555;box-shadow:0 0 30px #05d9e855}
.pp .scr{background:#0b2a17;color:#39ff88;font:700 14px 'Share Tech Mono',monospace;padding:10px;border-radius:6px;margin-bottom:14px;text-shadow:0 0 6px #39ff88;animation:fk 3s infinite}
.keys{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.keys i{background:#c9ccd3;color:#111;border-radius:8px;text-align:center;font:700 18px 'Rajdhani';font-style:normal;padding:6px 0;box-shadow:0 3px 0 #666;cursor:pointer}.keys i:active{transform:translateY(3px);box-shadow:none}
.lines{display:grid;gap:10px}.lines a{display:flex;gap:12px;align-items:center;padding:14px 18px;border-left:4px solid #05d9e8;background:#100b22;text-decoration:none;font-weight:600;font-size:1.1rem;transition:.3s;overflow-wrap:anywhere}.lines a:hover{background:#05d9e822;padding-left:28px;box-shadow:0 0 20px #05d9e855}
.js [data-r]{transition:opacity .9s,transform .9s,filter .9s}.js [data-r]:not(.in){opacity:0;filter:blur(8px) brightness(2);transform:scale(.96)}
@media(max-width:640px){.pay{grid-template-columns:1fr}.kanji{opacity:.25}}
"""
    js = r"""
var c=$('#rain'),x=c.getContext('2d'),W,H,R=[];function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<260;i++)R.push({x:Math.random()*2000,y:Math.random()*1200,l:10+Math.random()*20,v:8+Math.random()*10});
loop(function(){x.clearRect(0,0,W,H);x.strokeStyle='rgba(180,200,255,.35)';x.lineWidth=1;x.beginPath();R.forEach(function(r){x.moveTo(r.x%W,r.y%H);x.lineTo(r.x%W-2,r.y%H+r.l);r.y+=r.v;r.x-=.6;if(r.y>H){r.y=-20;r.x=Math.random()*W+100}});x.stroke()});
var ac;$$('.keys i').forEach(function(k,i){k.onclick=function(){try{ac=ac||new AudioContext();var o=ac.createOscillator(),g=ac.createGain();o.frequency.value=600+i*60;g.gain.value=.08;o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+.12)}catch(e){}}});
"""
    return dict(title="Neon City", fonts=["Tilt Neon", "Rajdhani:wght@500;600;700", "Noto Sans JP:wght@900", "Share Tech Mono"], vars={}, css=css, body=body, js=js)


# 10 ────────────────────────────────────────── Launch control (rocket rises with scroll)
def c10(p):
    X = ex(p)[::-1]
    stages = [("STAGE 0", "Pre-flight", "".join(f'<div class="row"><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])}</span><em>{e(x["note"])}</em></div>' for x in ed(p)))]
    for k, x in enumerate(X):
        stages.append((f"STAGE {k+1}", f"{e(x['role'])} @ {e(x['co'])}", f'<p class="dt">{e(x["dates"])} · {e(x["loc"])} · ALT {x["y1"]*7 % 900 + 100} KM</p><ul>{"".join(f"<li>{e(b)}</li>" for b in x["pts"])}</ul>'))
    st = "".join(f'<section class="stg" data-r><div class="sb">{a}</div><h3>{b}</h3>{c}</section>' for a, b, c in stages)
    tele = "".join(f'<div class="tel" data-r="{k*70}"><svg viewBox="0 0 100 60"><path d="M10 55 A40 40 0 0 1 90 55" class="bk"/><path d="M10 55 A40 40 0 0 1 90 55" class="fg" style="--v:{v}"/><line x1="50" y1="55" x2="50" y2="22" class="nd" style="--a:{-90+v*1.8}deg"/></svg><b>{v}</b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="atmo"></div><div class="track noprint"><div class="rk" id="rk"><svg viewBox="0 0 60 160"><path d="M30 2 C46 20 50 50 50 90 L50 120 L10 120 L10 90 C10 50 14 20 30 2Z" fill="#f4f1ea" stroke="#111" stroke-width="3"/>
<circle cx="30" cy="60" r="9" fill="#5ec8ff" stroke="#111" stroke-width="3"/><path d="M10 96 L0 130 L10 124Z M50 96 L60 130 L50 124Z" fill="#e4572e" stroke="#111" stroke-width="3"/><rect x="16" y="120" width="28" height="8" fill="#555"/></svg><div class="fl"></div></div><div class="pad"></div></div>
<main><section class="hero"><div class="cd" id="cd">T-10</div><p class="ms">MISSION · {e(p['title'].upper())}</p><h1>{e(p['name'])}</h1><p class="sm">{e(p['summary'])}</p>
<div class="chk"><span>☑ {yrs(p)} YRS FLIGHT TIME</span><span>☑ {len(ex(p))} SUCCESSFUL MISSIONS</span><span>☑ {e(p['location'])}</span></div></section>
<h2 data-r>Flight Plan</h2>{st}<h2 data-r>Telemetry</h2><div class="tels">{tele}</div>
<div class="crew" data-r><div><h4>Comms</h4>{''.join(f'<span>{e(n)} · {"▲"*v}</span>' for n,v in p['languages'])}</div><div><h4>Payload</h4>{''.join(f'<span>{e(a)}</span>' for a,b in p['projects'])}</div><div><h4>Certifications</h4>{''.join(f'<span>{e(a)} · {b}</span>' for a,b in p['certs'])}</div></div>
<section class="orbit"><h2 data-r>Orbit Reached — Contact Ground</h2><div class="cts">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{color:#111;font:16px/1.6 'Bai Jamjuree',sans-serif;background:#f4f1ea;overflow-x:clip}
.atmo{position:fixed;inset:0;z-index:-1;background:linear-gradient(#f4f1ea,#bcd9ef 40%,#2a3d78 75%,#05071a);background-size:100% 400%;background-position:0 var(--bp,0%)}
body.space{color:#eef2ff}
.track{position:fixed;right:5vw;top:0;bottom:0;width:90px;z-index:2;pointer-events:none}
.rk{position:absolute;left:15px;bottom:calc(30px + var(--y,0) * (100vh - 260px));width:60px;transition:bottom .2s linear}
.rk svg{width:60px;filter:drop-shadow(0 6px 10px #0004)}.fl{position:absolute;left:18px;top:126px;width:24px;height:calc(10px + var(--f,0) * 90px);background:radial-gradient(ellipse at top,#fff,#ffd23f 30%,#e4572e 60%,transparent 70%);border-radius:50% 50% 50% 50%/20% 20% 80% 80%;animation:fl .08s infinite alternate}
@keyframes fl{to{transform:scaleX(.8) scaleY(1.1)}}
.pad{position:absolute;bottom:0;left:0;right:0;height:30px;background:#333;clip-path:polygon(10% 0,90% 0,100% 100%,0 100%)}
main{max-width:900px;margin:0 0 0 max(24px,8vw);padding-right:150px}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center}
.cd{font:700 clamp(4rem,14vw,10rem)/1 'Bai Jamjuree';color:#e4572e;font-variant-numeric:tabular-nums}
.ms{letter-spacing:.4em;font-weight:700;margin:0}h1{font:400 clamp(2.6rem,8vw,6rem)/1 'Bungee',sans-serif;margin:.1em 0}
.sm{max-width:560px}.chk{display:flex;flex-direction:column;gap:6px;font-weight:700;color:#2d6a4f}
h2{font:400 clamp(1.8rem,5vw,3rem) 'Bungee';margin:120px 0 30px}
.stg{border-left:6px solid #e4572e;padding:20px 30px;margin-bottom:60px;background:#ffffffcc;backdrop-filter:blur(6px);border-radius:0 18px 18px 0;color:#111}
.sb{display:inline-block;background:#111;color:#ffd23f;font:700 12px 'Bai Jamjuree';letter-spacing:.3em;padding:4px 12px}
.stg h3{font:700 1.5rem 'Bai Jamjuree';margin:.4em 0}.dt{color:#e4572e;font-weight:700;margin:0}.stg ul{padding-left:20px}
.row{display:flex;flex-direction:column;padding:6px 0;border-bottom:1px dashed #0003}.row em{font-style:normal;color:#666}
.tels{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:18px}
.tel{background:#0a0f2ccc;color:#fff;border:1px solid #5ec8ff55;border-radius:14px;padding:16px;text-align:center}
.tel svg{width:100%}.bk{fill:none;stroke:#ffffff22;stroke-width:8}.fg{fill:none;stroke:#5ec8ff;stroke-width:8;stroke-dasharray:126;stroke-dashoffset:calc(126 - 1.26*var(--v));transition:stroke-dashoffset 1.5s}
.nd{stroke:#e4572e;stroke-width:3;transform-origin:50px 55px;transform:rotate(var(--a));transition:transform 1.5s cubic-bezier(.3,1.6,.5,1)}
.js .tel:not(.in) .fg{stroke-dashoffset:126}.js .tel:not(.in) .nd{transform:rotate(-90deg)}
.tel b{font:400 1.6rem 'Bungee';display:block}.tel span{font-size:13px;color:#9fd8ff}
.crew{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:20px;margin-top:60px}.crew div{background:#0a0f2ccc;color:#fff;padding:20px;border-radius:14px}.crew h4{margin:0 0 8px;color:#ffd23f;font:400 1rem 'Bungee'}.crew span{display:block;font-size:14px}
.orbit{min-height:90vh}.cts{display:grid;gap:12px}.cts a{display:flex;align-items:center;gap:12px;padding:16px 20px;border:2px solid #5ec8ff;border-radius:50px;text-decoration:none;color:#fff;background:#0a0f2c99;transition:.3s;overflow-wrap:anywhere}.cts a:hover{background:#5ec8ff;color:#05071a;transform:translateX(10px)}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(60px)}
@media(max-width:700px){main{padding-right:70px;margin-left:16px}.track{right:4px;width:60px}.rk{transform:scale(.7);left:0}}
"""
    js = r"""
var cd=$('#cd'),n=10;if(CALM)cd.textContent='LIFTOFF';else{var iv=setInterval(function(){n--;cd.textContent=n>0?'T-'+n:'LIFTOFF';if(n<=0)clearInterval(iv)},450)}
var ly=scrollY;function up(){var k=scrollP();document.documentElement.style.setProperty('--y',k);$('.atmo').style.setProperty('--bp',k*100+'%');document.body.classList.toggle('space',k>.55);
$('#rk').style.setProperty('--f',clamp(Math.abs(scrollY-ly)/40,.15,1));ly=scrollY}addEventListener('scroll',up);up();setInterval(function(){$('#rk').style.setProperty('--f',.15)},400);
"""
    return dict(title="Launch Control", fonts=["Bai Jamjuree:wght@400;700", "Bungee"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
