"""v5 batch I (81-90): physical objects & machines."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


def _cl(p, sz=16):
    return "".join(f"<a href='{h}'>{ic(i,sz)}<span>{e(l)}</span></a>" for i, l, h in contacts(p))


# 81 ─────────────────────────────────────────── Investigation corkboard
def c81(p):
    X = ex(p)
    notes = [("photo", 8, 6, -3, f'<div class="pol"><div class="face">{e(ini(p))}</div><b>{e(p["name"])}</b></div>'),
             ("card", 36, 4, 2, f'<h3>SUBJECT PROFILE</h3><p>{e(p["summary"])}</p><p class="hand">{e(p["title"])} — {e(p["location"])}</p>')]
    px = [(66, 6, -2), (6, 40, 3), (36, 38, -1), (66, 40, 2)]
    for k, x in enumerate(X[:3]):
        a, b, r = px[k]
        notes.append(("case", a, b, r, f'<small>CASE #{x["y0"]}</small><h3>{e(x["co"])}</h3><b>{e(x["role"])}</b><p class="hand">{e(x["dates"])} · {e(x["loc"])}</p><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul>'))
    notes.append(("sticky", 66, 40 if len(X) < 3 else 74, 4, "<h3>KNOWN SKILLS</h3>" + "".join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i></div>' for n, v in p["skills"])))
    notes.append(("clip", 6, 74, -2, "<h3>📰 EDUCATION</h3>" + "".join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}<br><i>{e(x["note"])}</i></p>' for x in ed(p)) + "".join(f"<p>✓ {e(a)} ({b})</p>" for a, b in p["certs"])))
    notes.append(("card", 36, 74, 1, "<h3>OTHER LEADS</h3>" + "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f'<p class="hand">Speaks {", ".join(e(n) for n,_ in p["languages"])}. Seen at: {", ".join(e(i) for i in p["interests"])}</p>'))
    notes.append(("env", 36, 108, -1, f'<h3>✉ HOW TO REACH</h3>{_cl(p)}'))
    nt = "".join(f'<div class="nt {k}" style="--x:{x}%;--y:{y};--r:{r}deg" data-r="{j*120}"><span class="pin"></span>{h}</div>' for j, (k, x, y, r, h) in enumerate(notes))
    body = f"""<header class="hd"><span class="tape">CONFIDENTIAL</span><h1>THE CASE OF <em>{e(p['name'].upper())}</em></h1><p class="hand">Every clue points to one conclusion: hire this person.</p></header>
<main class="board" id="bd"><svg class="str" id="str"></svg>{nt}<div class="stamp">SOLVED ✓</div></main>"""
    css = r"""
body{background:#3b2a1d;color:#222;font:15px/1.5 'Cousine',monospace;overflow-x:clip}
.hand{font:400 1.35rem/1.2 'Nanum Pen Script',cursive;color:#1f3a8a}
.hd{text-align:center;padding:50px 20px 20px;color:#f6e7c8;position:relative}.tape{display:inline-block;background:#f4d35e;color:#3b2a1d;padding:4px 30px;font-weight:700;letter-spacing:.3em;transform:rotate(-2deg)}
h1{font:700 clamp(1.8rem,5vw,3.6rem)/1.1 'Cousine';margin:16px 0}h1 em{font-style:normal;color:#ff6b6b}.hd .hand{color:#f6e7c8;font-size:1.8rem}
.board{position:relative;max-width:1200px;margin:0 auto 80px;height:1500px;background:#b5835a;border:18px solid #5c3d24;border-radius:6px;box-shadow:inset 0 0 80px #0007,0 20px 40px #0008;
background-image:radial-gradient(#0000001a 1px,transparent 1.5px),radial-gradient(#ffffff14 1px,transparent 1.5px);background-size:7px 7px,11px 11px}
.str{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}.str line{stroke:#c1121f;stroke-width:2.5;filter:drop-shadow(0 2px 1px #0006);stroke-dasharray:var(--L);stroke-dashoffset:var(--L);transition:stroke-dashoffset 1.2s ease}.str.go line{stroke-dashoffset:0}
.nt{position:absolute;left:var(--x);top:calc(var(--y) * 13px);width:min(28%,320px);background:#fffdf5;padding:24px 18px 16px;box-shadow:0 10px 20px #0006;transform:rotate(var(--r));z-index:2;transition:transform .3s,box-shadow .3s;cursor:grab;touch-action:none}
.nt:hover{transform:rotate(0) scale(1.04);z-index:4;box-shadow:0 20px 40px #0008}.nt.dg{cursor:grabbing;transition:none;z-index:6}
.pin{position:absolute;top:6px;left:50%;width:18px;height:18px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8787,#c1121f);box-shadow:0 3px 4px #0007;transform:translateX(-50%)}
.nt h3{margin:0 0 6px;font-size:14px;letter-spacing:.15em}.nt small{color:#c1121f;font-weight:700}.nt ul{padding-left:16px;margin:6px 0 0;font-size:13px}.nt p{margin:6px 0;font-size:13px}
.photo{background:#fff;padding:12px 12px 14px;width:min(22%,240px)}.pol .face{aspect-ratio:1;background:linear-gradient(135deg,#6d597a,#355070);color:#fff;display:grid;place-items:center;font:700 4rem 'Cousine';filter:sepia(.4) contrast(1.1)}.pol b{display:block;text-align:center;font:400 1.6rem 'Nanum Pen Script';margin-top:6px}
.sticky{background:#fff176;width:min(26%,280px)}.case{background:#f5ecd7}.clip{background:#efe9dc;font-family:'Times New Roman',serif}.env{background:#e9dcc2;width:min(30%,340px)}
.sk{display:grid;grid-template-columns:1fr 70px;gap:6px;align-items:center;font:400 1.2rem/1.1 'Nanum Pen Script'}.sk i{height:8px;background:linear-gradient(90deg,#c1121f var(--v),transparent var(--v));border:1px solid #c1121f}
.env a{display:flex;gap:8px;align-items:center;padding:6px 0;border-bottom:1px dashed #0003;text-decoration:none;font-size:13px;overflow-wrap:anywhere}.env a:hover{color:#c1121f}
.stamp{position:absolute;right:4%;bottom:3%;border:5px solid #c1121f;color:#c1121f;font:700 2.6rem 'Cousine';padding:4px 20px;transform:rotate(-14deg) scale(var(--s,3));opacity:var(--o,0);transition:transform .5s cubic-bezier(.3,1.6,.5,1),opacity .3s;z-index:5}.stamp.on{--s:1;--o:.85}
.js .nt[data-r]{transition:opacity .5s,transform .5s cubic-bezier(.3,1.5,.5,1)}.js .nt[data-r]:not(.in){opacity:0;transform:rotate(var(--r)) translateY(-40px) scale(1.1)}
@media(max-width:860px){.board{height:auto;display:grid;gap:26px;padding:30px 16px;border-width:10px}.nt,.photo,.sticky,.env{position:relative;left:auto;top:auto;width:auto}.str{display:none}.stamp{position:relative;justify-self:center;right:auto;bottom:auto}}
"""
    js = r"""
var bd=$('#bd'),sv=$('#str'),N=$$('.nt');function draw(){if(innerWidth<=860)return;var b=bd.getBoundingClientRect(),h='';for(var i=0;i<N.length-1;i++){var a=N[i].getBoundingClientRect(),c=N[(i*2+3)%N.length].getBoundingClientRect(),d=N[i+1].getBoundingClientRect();
[[a,d],[a,c]].forEach(function(pr,j){if(j&&i%2)return;var x1=pr[0].left+pr[0].width/2-b.left,y1=pr[0].top+12-b.top,x2=pr[1].left+pr[1].width/2-b.left,y2=pr[1].top+12-b.top,L=Math.hypot(x2-x1,y2-y1);h+='<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" style="--L:'+L+'"/>'})}sv.innerHTML=h}
setTimeout(function(){draw();onView(bd,function(){setTimeout(function(){sv.classList.add('go')},700)})},500);addEventListener('resize',draw);
onView($('.stamp'),function(){setTimeout(function(){$('.stamp').classList.add('on')},500)});
N.forEach(function(n){var sx,sy,ox,oy,dn=false;n.addEventListener('pointerdown',function(ev){if(innerWidth<=860||ev.target.closest('a'))return;dn=true;n.classList.add('dg');sx=ev.clientX;sy=ev.clientY;ox=n.offsetLeft;oy=n.offsetTop;n.setPointerCapture(ev.pointerId)});
n.addEventListener('pointermove',function(ev){if(!dn)return;n.style.left=ox+ev.clientX-sx+'px';n.style.top=oy+ev.clientY-sy+'px';sv.classList.remove('go');draw();sv.classList.add('go')});n.addEventListener('pointerup',function(){dn=false;n.classList.remove('dg')})});
"""
    return dict(title="Investigation Board", fonts=["Cousine:wght@400;700", "Nanum Pen Script"], vars={}, css=css, body=body, js=js)


# 82 ─────────────────────────────────────────── Top-down desk
def c82(p):
    X = ex(p)
    body = f"""<main class="desk" id="dk">
<div class="obj lap" data-r style="--r:-2deg"><div class="scr"><div class="tb"><i></i><i></i><i></i><span>{e(first(p).lower())}.cv</span></div><div class="sc"><h1>{e(p['name'])}</h1><p class="role">{e(p['title'])} · {e(p['location'])}</p><p>{e(p['summary'])}</p>
<h3>Experience</h3>{''.join(f'<div class="job"><b>{e(x["role"])}</b> — {e(x["co"])} <small>{e(x["dates"])}</small><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for x in X)}</div></div><div class="kb">{''.join('<i></i>' for _ in range(42))}</div></div>
<div class="obj mug" data-r style="--r:0deg"><div class="cof"></div><div class="steam"><i></i><i></i><i></i></div><span>{yrs(p)} YRS<br>OF COFFEE</span></div>
<div class="obj pad" data-r style="--r:4deg"><h3>skills.txt ✎</h3>{''.join(f'<div class="sk"><span>{e(n)}</span><svg viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M0 5 Q {v/4} 1 {v/2} 5 T {v} 5" pathLength="1"/></svg></div>' for n,v in p['skills'])}</div>
<div class="obj diploma" data-r style="--r:-5deg"><h3>— Certificate of Learning —</h3>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])}<br><small>{e(x["dates"])} · {e(x["note"])}</small></p>' for x in ed(p))}<div class="seal">★</div></div>
<div class="obj phone" data-r style="--r:8deg"><div class="ps"><b>Contact</b>{_cl(p,14)}</div></div>
<div class="obj polaroids" data-r style="--r:-3deg">{''.join(f'<div class="pp" style="--k:{k}"><div class="ph">{["⛰","♟","☕","✈","📷","🎨","🧘","🎧"][k%8]}</div><span>{e(i)}</span></div>' for k,i in enumerate(p['interests']))}</div>
<div class="obj post" data-r style="--r:6deg"><b>Projects</b>{''.join(f'<p><u>{e(a)}</u> — {e(b)}</p>' for a,b in p['projects'])}</div>
<div class="obj badge" data-r style="--r:-8deg"><div class="clipb"></div><div class="bd"><small>VISITOR → TEAM</small><b>{e(p['name'])}</b><span>{' · '.join(e(n) for n,_ in p['languages'])}</span><div class="bc"></div></div></div>
<div class="obj pen" style="--r:30deg"></div><div class="obj plant"><i></i><i></i><i></i><i></i><i></i></div>
</main><p class="tip">↔ Everything on the desk can be dragged around</p>"""
    css = r"""
body{background:#5b4636;color:#2b2b2b;font:14px/1.5 'Spline Sans',sans-serif;overflow-x:clip}
.desk{position:relative;max-width:1300px;height:1250px;margin:30px auto;border-radius:14px;background:#8a6a4f;background-image:repeating-linear-gradient(92deg,#0000 0 30px,#00000010 30px 32px,#0000 32px 70px),repeating-linear-gradient(88deg,#ffffff08 0 4px,transparent 4px 120px),linear-gradient(#a07a59,#7d5e45);box-shadow:inset 0 0 120px #0006}
.obj{position:absolute;transform:rotate(var(--r));box-shadow:0 14px 30px #0006,0 2px 4px #0004;cursor:grab;touch-action:none;transition:box-shadow .3s}.obj:hover{box-shadow:0 30px 50px #0007}.obj.dg{cursor:grabbing;z-index:20}
.lap{left:22%;top:40px;width:min(640px,56%);background:#c9ccd1;border-radius:16px;padding:14px}.scr{background:#fdfdfd;border-radius:8px;border:10px solid #1d1d1f;height:470px;display:flex;flex-direction:column;overflow:hidden}
.tb{display:flex;gap:6px;align-items:center;padding:6px 10px;background:#eee}.tb i{width:10px;height:10px;border-radius:50%;background:#ff5f57}.tb i:nth-child(2){background:#febc2e}.tb i:nth-child(3){background:#28c840}.tb span{margin-left:auto;font-size:11px;color:#777}
.sc{overflow:auto;padding:18px 22px;flex:1}h1{font:400 2.2rem 'Homemade Apple',cursive;margin:6px 0}.role{color:#b5651d;font-weight:600}h3{margin:14px 0 6px;font-size:13px;letter-spacing:.15em;text-transform:uppercase}.job{border-top:1px solid #eee;padding:6px 0}.job small{color:#888}.job ul{margin:4px 0;padding-left:18px}
.kb{display:grid;grid-template-columns:repeat(14,1fr);gap:4px;padding:14px 6px 4px}.kb i{height:16px;background:#2b2b2e;border-radius:3px;transition:background .1s}.kb i.hit{background:#b5651d}
.mug{left:4%;top:70px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#f2f2f2 58%,#ddd 60%,#fff 66%);display:grid;place-items:center}.mug::after{content:"";position:absolute;right:-34px;top:50px;width:46px;height:50px;border:12px solid #eee;border-radius:50%;z-index:-1}
.cof{position:absolute;inset:18%;border-radius:50%;background:radial-gradient(circle at 40% 40%,#7b4a2a,#3b2112)}.mug span{position:relative;color:#f6e7c8;font:700 11px/1.2 'Spline Sans';text-align:center;letter-spacing:.1em}
.steam{position:absolute;inset:0;pointer-events:none}.steam i{position:absolute;left:45%;top:30%;width:20px;height:40px;border-radius:50%;background:#fff6;filter:blur(8px);animation:stm 3s ease-in infinite}.steam i:nth-child(2){left:35%;animation-delay:1s}.steam i:nth-child(3){left:55%;animation-delay:2s}@keyframes stm{from{transform:translateY(0) scale(.5);opacity:0}40%{opacity:1}to{transform:translateY(-90px) scale(1.4);opacity:0}}
.pad{left:3%;top:300px;width:250px;background:#fffbe6;padding:18px 18px 22px;background-image:repeating-linear-gradient(#0000 0 25px,#9ec5ff66 25px 26px);border-top:26px solid #e34b4b}.pad h3{font:400 1.1rem 'Homemade Apple';margin:0 0 6px;text-transform:none;letter-spacing:0}
.sk{display:grid;grid-template-columns:1fr;font-size:13px;margin-bottom:4px}.sk svg{height:10px;width:100%}.sk path{fill:none;stroke:#1f3a8a;stroke-width:2.5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s}.pad.in path{stroke-dashoffset:0}
.diploma{right:3%;top:50px;width:270px;background:#fdf6e3;padding:20px;border:8px double #b08d57;text-align:center;font-family:Georgia,serif}.diploma h3{font:400 1rem 'Homemade Apple';text-transform:none;letter-spacing:0}.diploma small{color:#776}
.seal{width:60px;height:60px;border-radius:50%;margin:10px auto 0;background:radial-gradient(#e63946,#9d0208);color:#ffd166;display:grid;place-items:center;font-size:1.6rem;box-shadow:0 0 0 4px #e6394655}
.phone{right:6%;top:470px;width:220px;height:420px;background:#111;border-radius:34px;padding:12px}.ps{background:linear-gradient(160deg,#ffecd2,#fcb69f);height:100%;border-radius:24px;padding:40px 14px 14px;overflow:hidden}.ps b{display:block;font-size:1.3rem;margin-bottom:8px}
.ps a{display:flex;gap:8px;align-items:center;background:#ffffffaa;border-radius:12px;padding:8px 10px;margin:6px 0;text-decoration:none;font-size:12px;overflow-wrap:anywhere;min-width:0}.ps a span{min-width:0}
.polaroids{left:30%;top:700px;width:420px;height:260px;box-shadow:none}.pp{position:absolute;left:calc(var(--k) * 90px);top:calc(var(--k) * 14px);width:130px;background:#fff;padding:8px 8px 4px;box-shadow:0 8px 16px #0005;transform:rotate(calc(var(--k) * 9deg - 12deg))}.ph{aspect-ratio:1;background:linear-gradient(135deg,#a8dadc,#457b9d);display:grid;place-items:center;font-size:2.6rem}.pp span{display:block;text-align:center;font:400 13px 'Homemade Apple';padding-top:4px}
.post{left:6%;top:820px;width:230px;background:#ff9ec7;padding:16px}.post p{font-size:13px;margin:6px 0}
.badge{right:30%;top:1000px;width:200px;background:none;box-shadow:none}.clipb{width:40px;height:16px;margin:auto;background:#aaa;border-radius:4px}.bd{background:#fff;border-radius:10px;padding:14px;text-align:center;box-shadow:0 10px 20px #0005;border-top:16px solid #2a9d8f}.bd small{font-size:10px;letter-spacing:.2em;color:#2a9d8f;font-weight:700}.bd b{display:block;font-size:1.1rem}.bd span{font-size:11px;color:#777}.bc{height:30px;margin-top:8px;background:repeating-linear-gradient(90deg,#111 0 2px,#fff 2px 4px,#111 4px 5px,#fff 5px 8px)}
.pen{left:62%;top:620px;width:200px;height:14px;background:linear-gradient(90deg,#222 0 10%,#e63946 10% 85%,#ddd 85%);border-radius:7px 2px 2px 7px;clip-path:polygon(0 0,92% 0,100% 50%,92% 100%,0 100%)}
.plant{right:2%;top:960px;width:150px;height:150px;border-radius:50%;background:radial-gradient(#5e3b20 30%,#c96f3b 32% 45%,transparent 46%);box-shadow:none}.plant i{position:absolute;left:50%;top:50%;width:70px;height:26px;background:#2d6a4f;border-radius:0 100% 0 100%;transform-origin:0 50%;transform:rotate(calc(var(--n) * 72deg));animation:sw 4s ease-in-out infinite}.plant i:nth-child(1){--n:0}.plant i:nth-child(2){--n:1}.plant i:nth-child(3){--n:2}.plant i:nth-child(4){--n:3}.plant i:nth-child(5){--n:4}
@keyframes sw{50%{transform:rotate(calc(var(--n) * 72deg + 6deg))}}
.tip{text-align:center;color:#f6e7c8;font:400 1.1rem 'Homemade Apple'}
.js .obj[data-r]{transition:opacity .7s,transform .7s cubic-bezier(.3,1.4,.5,1),box-shadow .3s}.js .obj[data-r]:not(.in){opacity:0;transform:rotate(var(--r)) translateY(-30px) scale(1.08)}
@media(max-width:900px){.desk{height:auto;display:flex;flex-direction:column;align-items:center;gap:30px;padding:30px 14px}.obj{position:relative;left:auto!important;right:auto!important;top:auto!important}.lap{width:100%}.polaroids{width:100%;max-width:420px}.pp{width:110px;left:calc(var(--k) * 22%)}.pen{display:none}.mug::after{right:-30px}}
"""
    js = r"""
var dk=$('#dk'),z=10;$$('.obj').forEach(function(o){var sx,sy,ox,oy,dn=false;o.addEventListener('pointerdown',function(ev){if(innerWidth<=900||ev.target.closest('a,.sc'))return;dn=true;o.classList.add('dg');o.style.zIndex=++z;sx=ev.clientX;sy=ev.clientY;ox=o.offsetLeft;oy=o.offsetTop;o.style.right='auto';o.style.left=ox+'px';o.setPointerCapture(ev.pointerId)});
o.addEventListener('pointermove',function(ev){if(!dn)return;o.style.left=ox+ev.clientX-sx+'px';o.style.top=oy+ev.clientY-sy+'px'});o.addEventListener('pointerup',function(){dn=false;o.classList.remove('dg')})});
var K=$$('.kb i');if(!CALM)setInterval(function(){var k=K[Math.floor(Math.random()*K.length)];k.classList.add('hit');setTimeout(function(){k.classList.remove('hit')},120)},140);
"""
    return dict(title="Top-down Desk", fonts=["Homemade Apple", "Spline Sans:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 83 ─────────────────────────────────────────── Vending machine
def c83(p):
    X = ex(p)
    items = [("A1", "🧑", "Profile", f"<h2>{e(p['name'])}</h2><p>{e(p['summary'])}</p><p><b>{e(p['title'])}</b> · {e(p['location'])} · {yrs(p)} yrs</p>", "#ff6b6b")]
    for k, x in enumerate(X):
        items.append((f"A{k+2}", "💼", x["co"], f"<h2>{e(x['role'])}</h2><p><b>{e(x['co'])}</b> · {e(x['dates'])} · {e(x['loc'])}</p><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>", ["#4ecdc4", "#ffd93d", "#6c5ce7", "#ff9f43"][k % 4]))
    items.append(("B1", "⚡", "Skills", "<h2>Skills</h2>" + "".join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for n, v in p["skills"]), "#00b894"))
    items.append(("B2", "🎓", "Education", "<h2>Education</h2>" + "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>🏅 {e(a)} ({b})</p>" for a, b in p["certs"]), "#fd79a8"))
    items.append(("B3", "🚀", "Projects", "<h2>Projects</h2>" + "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]), "#74b9ff"))
    items.append(("B4", "🌍", "Extras", f"<h2>Extras</h2><p>Languages: {', '.join(e(n) for n,_ in p['languages'])}</p><p>Interests: {', '.join(e(i) for i in p['interests'])}</p>", "#a29bfe"))
    items.append(("C1", "☎️", "Contact", f"<h2>Contact</h2><div class='cl'>{_cl(p)}</div>", "#e17055"))
    slots = "".join(f'<button class="slot" data-c="{c}" style="--c:{col}"><div class="coil"></div><div class="snack"><span>{em}</span><b>{e(n)}</b></div><em>{c} · ${(k+1)*0.25:.2f}</em></button>' for k, (c, em, n, _, col) in enumerate(items))
    data = json.dumps({c: [h, col, em] for c, em, n, h, col in items}).replace("</", "<\\/")
    keys = "".join(f"<button data-k='{k}'>{k}</button>" for k in "ABC123456789")
    body = f"""<header class="hd"><h1>{e(p['name'])}</h1><p>{e(p['title'])} · insert curiosity, choose a snack</p></header>
<main class="vm"><div class="top"><span class="lg">SNAC<b>CV</b></span><span class="led">● OPEN 24/7</span></div><div class="glass"><div class="grid">{slots}</div><div class="glare"></div></div>
<aside class="ctrl"><div class="lcd" id="lcd">SELECT ITEM</div><div class="keys">{keys}<button data-k="CLR" class="clr">CLR</button><button data-k="OK" class="ok">OK</button></div><div class="coin"><span>INSERT COIN</span><i></i></div><button class="all" id="all">🍫 Dispense everything</button></aside>
<div class="tray" id="tray"><span>PUSH</span></div></main>
<section class="out" id="out"></section>
<script>window.VM={data};</script>"""
    css = r"""
body{background:radial-gradient(circle at 50% 0,#2d3561,#0f0f1e 70%);color:#222;font:15px/1.5 'M PLUS Rounded 1c',sans-serif;overflow-x:clip;min-height:100vh}
.hd{text-align:center;color:#fff;padding:30px 20px 10px}h1{font:400 clamp(2rem,6vw,4rem) 'Rampart One',cursive;margin:0;color:#ffe66d;text-shadow:0 0 20px #ffe66d66}.hd p{opacity:.8}
.vm{max-width:900px;margin:10px auto;background:linear-gradient(90deg,#c0392b,#e74c3c 10%,#e74c3c 90%,#a93226);border-radius:24px 24px 10px 10px;padding:20px;display:grid;grid-template-columns:1fr 200px;gap:20px;box-shadow:0 30px 60px #0009,inset 0 2px 0 #fff4;position:relative}
.top{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;background:#1e1e2e;border-radius:12px;padding:10px 20px}.lg{font:400 2rem 'Rampart One';color:#fff}.lg b{color:#ffe66d;font-weight:400}.led{color:#55efc4;animation:fl 2s infinite}@keyframes fl{50%{opacity:.4}}
.glass{position:relative;background:#16213e;border-radius:12px;padding:14px;border:6px solid #95a5a6;overflow:hidden}.glare{position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,#ffffff18 35%,transparent 45%,transparent 60%,#ffffff10 63%,transparent 68%);pointer-events:none}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.slot{background:linear-gradient(#22305a,#1a2546);border:0;border-bottom:4px solid #95a5a6;border-radius:6px;padding:8px 4px 4px;cursor:pointer;position:relative;color:#fff;font-family:inherit;min-width:0}
.coil{height:10px;background:repeating-linear-gradient(90deg,#bdc3c7 0 3px,transparent 3px 9px);border-radius:5px;margin-bottom:4px;transition:background-position 1s}.slot.spin .coil{background-position:60px 0}
.snack{background:var(--c);border-radius:8px;padding:8px 4px;display:flex;flex-direction:column;align-items:center;box-shadow:inset 0 -6px 0 #0002,0 4px 8px #0006;transition:transform .9s cubic-bezier(.6,-0.3,.7,1),opacity .9s}.snack span{font-size:1.8rem}.snack b{font-size:11px;color:#1e1e2e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
.slot.drop .snack{transform:translateY(400px) rotate(40deg);opacity:0}.slot em{font-style:normal;font-size:10px;color:#ffe66d;display:block;margin-top:4px}.slot:hover .snack{transform:translateY(-4px) rotate(-2deg)}
.ctrl{background:#2c3e50;border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:12px}
.lcd{background:#0b3d0b;color:#7dff7d;font:700 16px 'M PLUS Rounded 1c';padding:12px;border-radius:6px;text-align:center;text-shadow:0 0 8px #7dff7d;letter-spacing:.1em;box-shadow:inset 0 2px 6px #000;min-height:48px}
.keys{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.keys button{background:linear-gradient(#ecf0f1,#bdc3c7);border:0;border-radius:6px;padding:10px 0;font:700 15px 'M PLUS Rounded 1c';cursor:pointer;box-shadow:0 3px 0 #7f8c8d}.keys button:active{transform:translateY(3px);box-shadow:none}.keys .clr{background:#e17055;color:#fff}.keys .ok{background:#00b894;color:#fff;grid-column:span 2}
.coin{display:flex;align-items:center;gap:10px;color:#ffe66d;font-size:12px}.coin i{width:8px;height:44px;background:#111;border-radius:4px;box-shadow:0 0 0 4px #7f8c8d}
.all{background:#ffe66d;border:0;border-radius:10px;padding:12px;font:700 14px 'M PLUS Rounded 1c';cursor:pointer;box-shadow:0 4px 0 #c9a227}
.tray{grid-column:1;height:70px;background:#111;border-radius:10px;display:grid;place-items:center;color:#555;font-weight:800;letter-spacing:.3em;box-shadow:inset 0 10px 20px #000}
.out{max-width:900px;margin:30px auto 80px;padding:0 20px;display:grid;gap:16px}
.wrap{background:#fff;border-radius:16px;padding:22px 26px;position:relative;border-left:14px solid var(--c);box-shadow:0 20px 40px #0006;animation:dr .7s cubic-bezier(.3,1.5,.5,1)}@keyframes dr{from{transform:translateY(-60px) rotate(-4deg);opacity:0}}
.wrap::before{content:attr(data-e);position:absolute;right:20px;top:14px;font-size:2.4rem}.wrap h2{font:400 1.6rem 'Rampart One';margin:0 0 8px}.wrap ul{padding-left:18px}
.sk{display:grid;grid-template-columns:1fr 130px 30px;gap:8px;align-items:center;margin:6px 0}.sk i{height:12px;border-radius:6px;background:linear-gradient(90deg,var(--c) var(--v),#eee var(--v))}
.cl a{display:flex;gap:8px;align-items:center;padding:10px;border-radius:10px;background:#f4f4f8;margin:6px 0;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{background:var(--c);color:#fff}
@media(max-width:760px){.vm{grid-template-columns:1fr;margin:10px}.grid{grid-template-columns:repeat(3,1fr)}.tray{grid-column:1}}
"""
    js = r"""
var V=window.VM,lcd=$('#lcd'),out=$('#out'),buf='',got={};
function vend(c,quiet){var d=V[c];if(!d){lcd.textContent='SOLD OUT';return}var s=$('.slot[data-c="'+c+'"]');lcd.textContent='VENDING '+c+'…';if(s&&!CALM){s.classList.add('spin');setTimeout(function(){s.classList.add('drop')},300);setTimeout(function(){s.classList.remove('spin','drop')},1600)}
setTimeout(function(){if(!got[c]){got[c]=1;var w=document.createElement('article');w.className='wrap';w.style.setProperty('--c',d[1]);w.dataset.e=d[2];w.innerHTML=d[0];out.appendChild(w);if(!quiet)w.scrollIntoView({behavior:'smooth',block:'center'})}lcd.textContent='ENJOY! ☺'},CALM?0:900)}
$$('.slot').forEach(function(s){s.onclick=function(){vend(s.dataset.c)}});
$$('.keys button').forEach(function(b){b.onclick=function(){var k=b.dataset.k;if(k==='CLR'){buf='';lcd.textContent='SELECT ITEM';return}if(k==='OK'){vend(buf);buf='';return}buf=(buf+k).slice(-2);lcd.textContent='» '+buf}});
$('#all').onclick=function(){Object.keys(V).forEach(function(c,i){setTimeout(function(){vend(c,true)},i*(CALM?0:250))})};
Object.keys(V).forEach(function(c,i){setTimeout(function(){vend(c,true)},CALM?0:800+i*350)});
"""
    return dict(title="Vending Machine", fonts=["Rampart One", "M PLUS Rounded 1c:wght@400;700;800"], vars={}, css=css, body=body, js=js)


# 84 ─────────────────────────────────────────── Jukebox
def c84(p):
    X = ex(p)
    songs = [("A1", "The Introduction", e(p["summary"]), "#ff477e")]
    for k, x in enumerate(X):
        songs.append((f"A{k+2}", f"{e(x['role'])}", f"<b>{e(x['co'])}</b> · {e(x['dates'])} · {e(x['loc'])}<ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>", ["#ffbe0b", "#3a86ff", "#8338ec", "#06d6a0"][k % 4]))
    songs.append(("B1", "Greatest Hits (Skills)", "".join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i></div>' for n, v in p["skills"]), "#fb5607"))
    songs.append(("B2", "School Days", "".join(f"<p><b>{e(x['deg'])}</b> — {e(x['sch'])} ({e(x['dates'])}) · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>♪ {e(a)} ({b})</p>" for a, b in p["certs"]), "#ff006e"))
    songs.append(("B3", "B-Sides", "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p>Languages: {', '.join(e(n) for n,_ in p['languages'])} · Loves: {', '.join(e(i) for i in p['interests'])}</p>", "#00f5d4"))
    songs.append(("B4", "Call Me (Contact)", f'<div class="cl">{_cl(p)}</div>', "#f15bb5"))
    sel = "".join(f'<button class="sg" data-i="{k}" style="--c:{c}"><em>{n}</em><span>{t}</span></button>' for k, (n, t, _, c) in enumerate(songs))
    data = json.dumps([[n, t, h, c] for n, t, h, c in songs]).replace("</", "<\\/")
    body = f"""<main class="jb"><div class="arch"><div class="bub">{''.join(f'<i style="--k:{k}"></i>' for k in range(14))}</div><div class="crown">{e(first(p).upper())}'S</div><h1>JUKEBOX</h1><p class="sub">{e(p['title'])} · {e(p['location'])}</p>
<div class="window"><div class="rec" id="rec"><div class="lbl" id="lbl">{e(ini(p))}</div></div><div class="arm" id="arm"></div><div class="eq" id="eq">{''.join('<i></i>' for _ in range(16))}</div></div></div>
<div class="panel"><div class="np"><small>NOW PLAYING</small><b id="nt">—</b></div><div class="sel">{sel}</div></div><div class="grill">{''.join('<i></i>' for _ in range(9))}</div></main>
<section class="liner" id="ln"><h2 id="lt"></h2><div id="lh"></div></section>
<section class="all">{''.join(f'<article data-r style="--c:{c}"><em>{n}</em><h3>{t}</h3><div>{h}</div></article>' for n,t,h,c in songs)}</section>
<script>window.JB={data};</script>"""
    css = r"""
body{background:#12002b;color:#fff;font:15px/1.55 'Cabin',sans-serif;overflow-x:clip;background-image:radial-gradient(circle at 50% 30%,#3c096c,#12002b 60%)}
.jb{max-width:560px;margin:40px auto 0;position:relative}
.arch{background:linear-gradient(90deg,#7b2cbf,#c77dff 20%,#ff9e00 50%,#c77dff 80%,#7b2cbf);border-radius:280px 280px 0 0;padding:40px 40px 20px;text-align:center;position:relative;overflow:hidden;box-shadow:0 0 80px #c77dff66,inset 0 0 0 8px #ffd60a}
.bub{position:absolute;inset:0;pointer-events:none}.bub i{position:absolute;bottom:-20px;left:calc(var(--k) * 7.3%);width:12px;height:12px;border-radius:50%;background:#fff8;animation:bb calc(3s + var(--k) * .3s) linear infinite;animation-delay:calc(var(--k) * -.4s)}@keyframes bb{to{transform:translateY(-600px);opacity:0}}
.crown{font:400 1.3rem 'Lobster',cursive;color:#12002b}h1{font:400 clamp(3rem,10vw,5rem)/1 'Lobster';margin:0;color:#fff;text-shadow:0 4px 0 #ff006e,0 0 30px #ffd60a}.sub{color:#12002b;font-weight:700}
.window{position:relative;height:260px;background:radial-gradient(#240046,#10002b);border-radius:20px;margin-top:12px;border:6px solid #ffd60a;overflow:hidden}
.rec{position:absolute;left:50%;top:50%;width:220px;height:220px;margin:-110px;border-radius:50%;background:repeating-radial-gradient(#111 0 2px,#1c1c1c 2px 4px);box-shadow:0 0 0 3px #000;display:grid;place-items:center;animation:sp 2s linear infinite;animation-play-state:var(--ps,paused)}
@keyframes sp{to{transform:rotate(360deg)}}.lbl{width:76px;height:76px;border-radius:50%;background:var(--lc,#ff477e);display:grid;place-items:center;font:400 1.4rem 'Lobster';color:#12002b;box-shadow:inset 0 0 0 3px #0002}
.rec::after{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 30deg,transparent,#ffffff22 10%,transparent 20%,transparent 50%,#ffffff18 60%,transparent 70%)}
.arm{position:absolute;right:30px;top:20px;width:10px;height:160px;background:linear-gradient(90deg,#999,#eee,#999);border-radius:5px;transform-origin:50% 10px;transform:rotate(var(--ar,0deg));transition:transform .8s}.arm::after{content:"";position:absolute;bottom:-8px;left:-6px;width:22px;height:30px;background:#ccc;border-radius:4px}
.eq{position:absolute;left:10px;bottom:10px;display:flex;gap:3px;align-items:flex-end;height:60px}.eq i{width:6px;background:linear-gradient(#ff006e,#ffd60a);height:calc(var(--h,0) * 1%);border-radius:2px}
.panel{background:linear-gradient(#3c096c,#240046);padding:16px;border:6px solid #ffd60a;border-top:0}
.np{background:#10002b;border-radius:10px;padding:10px 14px;margin-bottom:10px;overflow:hidden}.np small{color:#ffd60a;letter-spacing:.2em;font-size:10px}.np b{display:block;font:400 1.3rem 'Lobster';white-space:nowrap}
.sel{display:grid;grid-template-columns:1fr 1fr;gap:6px}.sg{display:flex;gap:8px;align-items:center;background:#fff;border:0;border-left:8px solid var(--c);border-radius:4px;padding:6px 8px;cursor:pointer;text-align:left;font:600 12px 'Cabin';color:#240046;min-width:0}.sg em{font-style:normal;font-weight:700;color:var(--c);background:#240046;border-radius:4px;padding:0 5px}.sg span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.sg.on{background:#ffd60a}
.grill{display:grid;grid-template-columns:repeat(9,1fr);gap:4px;background:#240046;padding:16px;border:6px solid #ffd60a;border-top:0;border-radius:0 0 20px 20px}.grill i{height:60px;border-radius:20px;background:linear-gradient(90deg,#10002b,#3c096c,#10002b);animation:gl 1.5s ease-in-out infinite alternate;animation-delay:calc(var(--n,0) * .1s)}@keyframes gl{to{box-shadow:inset 0 0 12px #ff9e00}}
.liner{max-width:640px;margin:30px auto;background:#fff;color:#240046;border-radius:16px;padding:24px 28px;border-top:10px solid var(--c,#ff477e);min-height:120px;transition:border-color .5s}.liner h2{font:400 2rem 'Lobster';margin:0 0 8px}
.sk{display:grid;grid-template-columns:1fr 160px;gap:8px;align-items:center;margin:6px 0}.sk i{height:10px;border-radius:5px;background:linear-gradient(90deg,#ff006e,#ffd60a) 0/var(--v) 100% no-repeat,#eee}
.cl a{display:flex;gap:8px;align-items:center;padding:8px 10px;margin:4px 0;border-radius:8px;background:#f3e8ff;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{background:#ffd60a}
.liner ul,.all ul{padding-left:18px}
.all{max-width:1100px;margin:0 auto 80px;padding:0 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}.all article{background:#ffffff10;border:1px solid #ffffff22;border-top:6px solid var(--c);border-radius:14px;padding:18px}.all em{font-style:normal;color:var(--c);font-weight:700}.all h3{font:400 1.5rem 'Lobster';margin:4px 0}.all .cl a{background:#ffffff14}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px) rotate(-1deg)}
@media(max-width:560px){.jb{margin:20px 10px 0}.arch{padding:30px 16px 16px}.sel{grid-template-columns:1fr}.rec{width:180px;height:180px;margin:-90px}}
"""
    js = r"""
var S=window.JB,rec=$('#rec'),arm=$('#arm'),E=$$('#eq i'),cur=-1,playing=false;
function play(i){cur=i;var d=S[i];playing=true;$('#nt').textContent=d[0]+' — '+d[1].replace(/&amp;/g,'&');$('#lbl').style.setProperty('--lc',d[3]);rec.style.setProperty('--ps','running');arm.style.setProperty('--ar','24deg');
$$('.sg').forEach(function(s,j){s.classList.toggle('on',j===i)});var ln=$('#ln');ln.style.setProperty('--c',d[3]);$('#lt').innerHTML=d[1];$('#lh').innerHTML=d[2];
try{if(!window.AC)window.AC=new(window.AudioContext||window.webkitAudioContext)();var a=AC,o=a.createOscillator(),g=a.createGain();o.type='triangle';o.frequency.value=[262,294,330,349,392,440,494,523,587,659][i%10];g.gain.setValueAtTime(.08,a.currentTime);g.gain.exponentialRampToValueAtTime(.001,a.currentTime+.6);o.connect(g).connect(a.destination);o.start();o.stop(a.currentTime+.6)}catch(err){}}
$$('.sg').forEach(function(s){s.onclick=function(){play(+s.dataset.i)}});
$$('.grill i').forEach(function(g,i){g.style.setProperty('--n',i)});
loop(function(t){E.forEach(function(e,i){e.style.setProperty('--h',playing?20+75*Math.abs(Math.sin(t*(4+i*.5)+i)):6)})});
$('#ln').querySelector('#lt').innerHTML=S[0][1];$('#lh').innerHTML=S[0][2];
if(!CALM){var k=0;play(0);var iv=setInterval(function(){k=(k+1)%S.length;play(k)},4000);$('.sel').addEventListener('click',function(){clearInterval(iv)},{once:true})}
"""
    return dict(title="Jukebox", fonts=["Lobster", "Cabin:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 85 ─────────────────────────────────────────── Elevator
def c85(p):
    X = ex(p)
    floors = [("L", "LOBBY", f"<h1>{e(p['name'])}</h1><p class='t'>{e(p['title'])}</p><p>{e(p['summary'])}</p><p class='m'>{e(p['location'])} · {yrs(p)} years</p>", "#e9c46a")]
    for k, x in enumerate(reversed(X)):
        floors.append((str(k + 1), e(x["co"]).upper(), f"<small>{e(x['dates'])} · {e(x['loc'])}</small><h2>{e(x['role'])}</h2><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>", ["#2a9d8f", "#e76f51", "#264653", "#f4a261"][k % 4]))
    n = len(floors)
    floors.append((str(n), "SKILLS LAB", "<h2>Skills Lab</h2>" + "".join(f'<div class="sk"><span>{e(a)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for a, v in p["skills"]), "#8ecae6"))
    floors.append((str(n + 1), "LIBRARY", "<h2>Education</h2>" + "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>◆ {e(a)} ({b})</p>" for a, b in p["certs"]), "#ffb703"))
    floors.append((str(n + 2), "STUDIO", "<h2>Projects & more</h2>" + "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p>{' · '.join(e(a) for a,_ in p['languages'])}<br>{' · '.join(e(i) for i in p['interests'])}</p>", "#b5838d"))
    floors.append(("PH", "PENTHOUSE", f"<h2>Let's talk at the top</h2><div class='cl'>{_cl(p)}</div>", "#d4af37"))
    N = len(floors)
    fl = "".join(f'<section class="fl" style="--c:{c}" data-f="{k}"><div class="sign"><b>{f}</b><span>{t}</span></div><div class="room">{h}</div></section>' for k, (f, t, h, c) in enumerate(floors))
    btn = "".join(f'<button data-f="{k}">{f}</button>' for k, (f, _, _, _) in enumerate(floors))
    body = f"""<div class="shaft" id="sh" style="height:{N*100}vh"><div class="car"><div class="ind"><span class="arr" id="ar">▲</span><span id="fn">L</span><small id="fname">LOBBY</small></div>
<div class="view"><div class="floors" id="fls" style="--N:{N}">{fl}</div><div class="door l"></div><div class="door r"></div></div>
<div class="pnl"><div class="btns">{btn}</div><p>Scroll or press a floor</p></div></div></div>"""
    css = r"""
body{background:#1a1a1a;color:#222;font:15px/1.55 'Questrial',sans-serif;overflow-x:clip}
.car{position:sticky;top:0;height:100vh;display:grid;grid-template-columns:1fr 150px;grid-template-rows:80px 1fr;background:linear-gradient(90deg,#3a3a3a,#6b6b6b 30%,#8a8a8a 50%,#6b6b6b 70%,#3a3a3a);padding:16px;gap:16px}
.ind{grid-column:1/-1;background:#0a0a0a;border-radius:10px;display:flex;align-items:center;justify-content:center;gap:20px;color:#ff7b00;font:400 2.6rem 'Wallpoet',sans-serif;text-shadow:0 0 12px #ff7b00;box-shadow:inset 0 0 20px #000}.ind small{font:400 1rem 'Wallpoet';letter-spacing:.2em}.arr{transition:transform .3s}.arr.dn{transform:rotate(180deg)}
.view{position:relative;overflow:hidden;border-radius:6px;background:#111;box-shadow:inset 0 0 30px #000}
.floors{position:absolute;left:0;right:0;top:0;height:calc(var(--N) * 100%);transform:translateY(calc(var(--k,0) * -100% / var(--N)))}
.fl{height:calc(100% / var(--N));background:var(--c);display:grid;grid-template-columns:200px 1fr;gap:30px;padding:40px;align-items:center;position:relative;overflow:hidden}
.fl::before{content:"";position:absolute;left:0;right:0;bottom:0;height:14px;background:repeating-linear-gradient(90deg,#222 0 20px,#444 20px 40px)}
.sign{border:4px solid #fff;color:#fff;padding:20px;text-align:center;align-self:center;background:#0002}.sign b{display:block;font:400 4rem 'Wallpoet'}.sign span{letter-spacing:.2em;font-size:13px}
.room{background:#fffffff2;border-radius:12px;padding:26px 30px;max-height:calc(100% - 20px);overflow:auto;box-shadow:0 20px 40px #0004}
h1{font:400 clamp(1.8rem,4vw,3rem) 'Wallpoet';margin:0 0 6px}h2{font:400 1.6rem 'Wallpoet';margin:0 0 10px}.t{font-weight:700;color:#e76f51}.m{color:#777}small{color:#999}.room ul{padding-left:18px}
.sk{display:grid;grid-template-columns:180px 1fr 30px;gap:8px;align-items:center;margin:6px 0}.sk i{height:10px;background:linear-gradient(90deg,#264653 var(--v),#ddd var(--v));border-radius:5px}
.cl a{display:flex;gap:10px;align-items:center;padding:12px;border-radius:10px;background:#f6f0dc;margin:8px 0;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{background:#d4af37}
.door{position:absolute;top:0;bottom:0;width:50%;background:linear-gradient(90deg,#9a9a9a,#d0d0d0 40%,#a8a8a8);z-index:3;transition:transform .5s ease-in-out;box-shadow:inset -2px 0 0 #555}.door.l{left:0;transform:translateX(calc(var(--d,0) * -100%))}.door.r{right:0;transform:translateX(calc(var(--d,0) * 100%));box-shadow:inset 2px 0 0 #555}
.view{--d:1}.view.shut{--d:0}
.pnl{background:linear-gradient(#bbb,#888);border-radius:10px;padding:16px;display:flex;flex-direction:column;align-items:center;gap:10px;box-shadow:inset 0 0 0 2px #555}
.btns{display:grid;grid-template-columns:1fr 1fr;gap:10px}.btns button{width:48px;height:48px;border-radius:50%;border:3px solid #555;background:radial-gradient(#eee,#aaa);font:400 13px 'Wallpoet';cursor:pointer;transition:.2s}.btns button.on{background:radial-gradient(#ffd27a,#ff7b00);box-shadow:0 0 16px #ff7b00;color:#fff}
.pnl p{font-size:11px;text-align:center;color:#333}
html.thumb .shaft{height:auto!important}
@media(max-width:760px){.car{grid-template-columns:1fr;grid-template-rows:70px 1fr auto}.pnl{flex-direction:row;padding:8px}.btns{display:flex;flex-wrap:wrap;gap:6px}.btns button{width:38px;height:38px;font-size:10px}.pnl p{display:none}.fl{grid-template-columns:1fr;padding:16px;gap:10px;align-content:start}.sign{padding:6px}.sign b{font-size:1.8rem}.room{padding:16px}.ind{font-size:1.8rem}.sk{grid-template-columns:1fr 30px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
var sh=$('#sh'),fls=$('#fls'),view=$('.view'),F=$$('.fl'),N=F.length,B=$$('.btns button'),cur=0,last=-1,tm;
function at(){var r=sh.getBoundingClientRect();return clamp(-r.top/(r.height-innerHeight),0,1)*(N-1)}
function up(){var k=at();fls.style.setProperty('--k',k);var f=Math.round(k);if(Math.abs(k-f)>.08){view.classList.add('shut')}else view.classList.remove('shut');
if(f!==last){$('#ar').classList.toggle('dn',f<last);last=f;$('#fn').textContent=F[f].querySelector('.sign b').textContent;$('#fname').textContent=F[f].querySelector('.sign span').textContent;B.forEach(function(b,i){b.classList.toggle('on',i===f)})}}
addEventListener('scroll',up);up();
B.forEach(function(b){b.onclick=function(){var r=sh.getBoundingClientRect(),top=scrollY+r.top;scrollTo({top:top+(+b.dataset.f)/(N-1)*(r.height-innerHeight),behavior:'smooth'})}});
"""
    return dict(title="Elevator", fonts=["Wallpoet", "Questrial"], vars={}, css=css, body=body, js=js)


# 86 ─────────────────────────────────────────── Rail journey ticket
def c86(p):
    X = ex(p)
    st = [(x["y0"], x["co"], x["role"], x["loc"], x["pts"]) for x in reversed(X)]
    stations = "".join(f'<div class="stn" data-r="{k*100}"><div class="dot"></div><div class="tm">{y}</div><div class="si"><h3>{e(c)}</h3><b>{e(r)}</b><small>Platform {k+1} · {e(l)}</small><ul>{"".join(f"<li>{e(q)}</li>" for q in pts)}</ul></div></div>' for k, (y, c, r, l, pts) in enumerate(st))
    body = f"""<header class="hd"><div class="tkt" data-r><div class="tl"><small>ONE-WAY · FIRST CLASS</small><div class="rt"><div><b>{e(ed(p)[-1]['sch'].split()[0][:3].upper())}</b><span>{e(ed(p)[-1]['dates'][:4])}</span></div><div class="ln"><i class="tr">🚆</i></div><div><b>YOU</b><span>NEXT</span></div></div>
<div class="fields"><div><small>PASSENGER</small><b>{e(p['name'])}</b></div><div><small>CLASS</small><b>{e(p['title'])}</b></div><div><small>DEPARTS</small><b>{e(p['location'])}</b></div><div><small>JOURNEY</small><b>{yrs(p)} YEARS</b></div></div></div>
<div class="stub"><small>ADMIT ONE</small><b>{e(ini(p))}</b><div class="bc"></div><button id="punch">✂ Punch ticket</button></div></div></header>
<main class="route"><div class="track"><div class="fill" id="fill"></div><div class="train" id="train">🚆</div></div><h2 class="sec">ROUTE MAP · CALLING AT</h2>{stations}
<div class="stn" data-r><div class="dot end"></div><div class="tm">NOW</div><div class="si dest"><h3>Final destination: your team?</h3><p>{e(p['summary'])}</p></div></div></main>
<section class="board"><div class="bx" data-r><h2>ONBOARD SERVICES · SKILLS</h2>{''.join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}%</b></div>' for n,v in p['skills'])}</div>
<div class="bx" data-r><h2>DEPARTURE STATION · EDUCATION</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}<br><small>{e(x["note"])}</small></p>' for x in ed(p))}{''.join(f'<p>✓ {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}</div>
<div class="bx" data-r><h2>SCENIC DETOURS · PROJECTS</h2>{''.join(f'<p><b>{e(a)}</b><br><small>{e(b)}</small></p>' for a,b in p['projects'])}<p>🗣 {' · '.join(e(n) for n,_ in p['languages'])}</p><p>♥ {' · '.join(e(i) for i in p['interests'])}</p></div>
<div class="bx ct" data-r><h2>TICKET OFFICE · CONTACT</h2>{_cl(p)}</div></section>"""
    css = r"""
body{background:#f2efe6;color:#1d2d44;font:15px/1.55 'Overpass Mono',monospace;overflow-x:clip}
.hd{padding:60px 20px 30px;display:grid;place-items:center;background:#1d2d44}
.tkt{display:flex;max-width:900px;width:100%;filter:drop-shadow(0 20px 30px #0008)}
.tl{flex:1;background:#fdf6e3;padding:24px 30px;border-radius:14px 0 0 14px;background-image:linear-gradient(90deg,#e63946 0 10px,transparent 10px)}
.tl>small,.stub small{letter-spacing:.2em;color:#e63946;font-weight:700}
.rt{display:flex;align-items:center;gap:20px;margin:16px 0}.rt b{display:block;font:700 2.8rem/1 'Oswald',sans-serif}.rt span{color:#888}.ln{flex:1;height:3px;background:repeating-linear-gradient(90deg,#1d2d44 0 10px,transparent 10px 16px);position:relative}.ln .tr{position:absolute;top:-22px;left:0;font-style:normal;font-size:1.6rem;animation:go 4s ease-in-out infinite alternate}@keyframes go{to{left:calc(100% - 30px)}}
.fields{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;border-top:2px dashed #1d2d4433;padding-top:14px}.fields small{font-size:10px;color:#888;display:block}.fields b{font:600 1rem 'Oswald'}
.stub{width:200px;background:#fdf6e3;border-left:3px dashed #1d2d44;border-radius:0 14px 14px 0;padding:24px 18px;text-align:center;position:relative;transition:transform .8s cubic-bezier(.3,1.4,.5,1)}.stub b{display:block;font:700 3rem 'Oswald';margin:10px 0}
.stub::before,.stub::after{content:"";position:absolute;left:-14px;width:24px;height:24px;border-radius:50%;background:#1d2d44}.stub::before{top:-12px}.stub::after{bottom:-12px}
.bc{height:40px;background:repeating-linear-gradient(90deg,#1d2d44 0 2px,transparent 2px 5px,#1d2d44 5px 6px,transparent 6px 9px)}
.stub button{margin-top:12px;background:#e63946;color:#fff;border:0;padding:8px 12px;border-radius:20px;font:600 12px 'Overpass Mono';cursor:pointer}.stub.punched{transform:translateX(30px) rotate(8deg)}.stub.punched::after{content:"";}
.stub .hole{position:absolute;width:20px;height:20px;border-radius:50%;background:#1d2d44;animation:ph .3s}@keyframes ph{from{transform:scale(3);opacity:0}}
.route{max-width:900px;margin:0 auto;padding:40px 20px;position:relative}.sec{font:700 1.4rem 'Oswald';letter-spacing:.15em;margin:0 0 30px 100px}
.track{position:absolute;left:78px;top:40px;bottom:40px;width:8px;background:#ccc;border-radius:4px}.fill{width:100%;height:calc(var(--p,0) * 100%);background:#e63946;border-radius:4px}.train{position:absolute;left:50%;top:calc(var(--p,0) * 100%);transform:translate(-50%,-50%) rotate(90deg);font-size:2rem}
.stn{display:grid;grid-template-columns:60px 40px 1fr;gap:10px;align-items:start;margin-bottom:40px;position:relative}.tm{font:700 1.2rem 'Oswald';text-align:right;order:-1;grid-column:1}.dot{grid-column:2;width:26px;height:26px;border-radius:50%;background:#fff;border:6px solid #1d2d44;margin:2px auto 0;position:relative;z-index:2}.dot.end{background:#e63946}
.stn.in .dot{border-color:#e63946;animation:pp .5s}@keyframes pp{50%{transform:scale(1.4)}}
.si{grid-column:3;background:#fff;border-radius:10px;padding:16px 20px;box-shadow:0 6px 20px #1d2d441a;border-top:6px solid #e63946}.si h3{font:700 1.5rem 'Oswald';margin:0}.si b{color:#e63946}.si small{display:block;color:#888}.si ul{margin:8px 0 0;padding-left:18px}.dest{background:#1d2d44;color:#fdf6e3}
.board{max-width:1100px;margin:0 auto 80px;padding:0 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.bx{background:#1d2d44;color:#ffd166;border-radius:10px;padding:18px 20px;font-size:14px}.bx h2{font:700 1rem 'Oswald';letter-spacing:.15em;color:#fff;border-bottom:1px solid #ffd16655;padding-bottom:8px;margin:0 0 10px}.bx small{color:#adb5bd}
.sk{display:grid;grid-template-columns:1fr 90px 44px;gap:8px;align-items:center;margin:4px 0}.sk i{height:8px;background:repeating-linear-gradient(90deg,#ffd166 0 6px,transparent 6px 8px) 0/var(--v) 100% no-repeat,#ffffff14}
.ct a{display:flex;gap:8px;align-items:center;padding:8px 0;border-bottom:1px dashed #ffd16644;text-decoration:none;overflow-wrap:anywhere}.ct a:hover{color:#fff}
.js [data-r]{transition:opacity .6s,transform .6s}.js .stn[data-r]:not(.in) .si{opacity:0;transform:translateX(40px)}.stn .si{transition:opacity .6s,transform .6s}.js .bx[data-r]:not(.in),.js .tkt[data-r]:not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:700px){.tkt{flex-direction:column}.tl{border-radius:14px 14px 0 0}.stub{width:auto;border-left:0;border-top:3px dashed #1d2d44;border-radius:0 0 14px 14px}.stub::before,.stub::after{display:none}.fields{grid-template-columns:1fr 1fr}.rt b{font-size:2rem}
.stn{grid-template-columns:40px 1fr}.tm{grid-column:2;text-align:left;order:0}.dot{grid-column:1;grid-row:1/3}.si{grid-column:2}.track{left:32px}.sec{margin-left:50px}}
"""
    js = r"""
var rt=$('.route'),tr=$('.track');function up(){var r=rt.getBoundingClientRect();rt.style.setProperty('--p',clamp((innerHeight*.6-r.top)/r.height,0,1))}addEventListener('scroll',up);up();
$('#punch').onclick=function(){var s=$('.stub');var h=document.createElement('span');h.className='hole';h.style.left=(20+Math.random()*140)+'px';h.style.top=(20+Math.random()*100)+'px';s.appendChild(h);s.classList.toggle('punched');this.textContent=s.classList.contains('punched')?'✓ Validated':'✂ Punch ticket'};
"""
    return dict(title="Rail Journey", fonts=["Oswald:wght@600;700", "Overpass Mono:wght@400;600"], vars={}, css=css, body=body, js=js)


# 87 ─────────────────────────────────────────── Passport
def c87(p):
    X = ex(p)
    mrz1 = f"P&lt;CV{last(p).upper()}&lt;&lt;{first(p).upper()}".ljust(60, "<").replace("<", "&lt;")[:120]
    stamps = "".join(f'<div class="stp" style="--r:{(k*37)%30-15}deg;--c:{["#c1121f","#1d3557","#2a9d8f","#6a4c93"][k%4]}" data-r="{k*150}"><small>{e(x["loc"]).upper()}</small><b>{e(x["co"]).upper()}</b><span>{e(x["dates"])}</span><em>{e(x["role"])}</em></div>' for k, x in enumerate(X))
    visas = "".join(f'<div class="visa" data-r><h4>{e(x["role"])} <small>· {e(x["co"])}</small></h4><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for x in X)
    body = f"""<div class="intro"><div class="book" id="book"><div class="cover"><div class="emb">✦</div><h2>PASSPORT</h2><p>REPUBLIC OF<br>TALENT</p><div class="chip"></div><small>Tap to open</small></div><div class="inside"><small>THE BEARER</small><b>{e(p['name'])}</b><span>{e(p['title'])}</span><em>is cleared for hiring ✓</em><i>↓ scroll to read</i></div></div></div>
<main class="pages"><section class="pg id" data-r><div class="hdr">PASSPORT · PASSEPORT · PASAPORTE</div><div class="idg"><div class="ph">{e(ini(p))}</div><dl>
<dt>Surname / Nom</dt><dd>{e(last(p).upper())}</dd><dt>Given names / Prénoms</dt><dd>{e(first(p).upper())}</dd><dt>Profession</dt><dd>{e(p['title'])}</dd><dt>Place of residence</dt><dd>{e(p['location'])}</dd><dt>Years of service</dt><dd>{yrs(p)}</dd><dt>Languages</dt><dd>{', '.join(e(n) for n,_ in p['languages'])}</dd></dl></div>
<p class="sum">{e(p['summary'])}</p><div class="mrz">{mrz1}<br>{e(ini(p))}{yrs(p):02d}&lt;&lt;&lt;HIRE&lt;READY&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;</div></section>
<section class="pg"><div class="hdr">ENTRIES · VISAS (EXPERIENCE)</div><div class="stamps">{stamps}</div>{visas}</section>
<section class="pg"><div class="hdr">ENDORSEMENTS (SKILLS)</div>{''.join(f'<div class="sk" data-r><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for n,v in p['skills'])}</section>
<section class="pg"><div class="hdr">ISSUING AUTHORITIES (EDUCATION)</div>{''.join(f'<div class="edu" data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])}</span><small>{e(x["note"])}</small><i class="seal">✓</i></div>' for x in ed(p))}{''.join(f'<div class="edu" data-r><b>{e(a)}</b><span>Certified {b}</span><i class="seal">★</i></div>' for a,b in p['certs'])}</section>
<section class="pg"><div class="hdr">SOUVENIRS (PROJECTS & INTERESTS)</div>{''.join(f'<p data-r><b>{e(a)}</b> — {e(b)}</p>' for a,b in p['projects'])}<div class="tags">{''.join(f'<span>{e(i)}</span>' for i in p['interests'])}</div></section>
<section class="pg ct" data-r><div class="hdr">EMERGENCY CONTACT · HIRING</div>{_cl(p)}<div class="big">APPROVED</div></section></main>"""
    css = r"""
body{background:#e9e4d8;color:#1d1a2f;font:15px/1.55 'Sono',monospace;overflow-x:clip}
.intro{height:100vh;display:grid;place-items:center;perspective:1600px;background:radial-gradient(#f5f1e6,#cfc8b6)}
.book{width:min(340px,80vw);aspect-ratio:.7;position:relative;transform-style:preserve-3d;cursor:pointer}
.cover{position:absolute;inset:0;background:linear-gradient(135deg,#14213d,#1d3557);border-radius:6px 16px 16px 6px;color:#e9c46a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;transform-origin:left;transition:transform 1.4s cubic-bezier(.5,0,.2,1);box-shadow:0 30px 60px #0007,inset 6px 0 0 #0a1428}
.cover{backface-visibility:hidden;z-index:2}.book.open .cover{transform:rotateY(-160deg)}.inside{position:absolute;inset:4px;border-radius:4px 14px 14px 4px;background:#fbf8ef;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;padding:24px;background-image:repeating-radial-gradient(circle at 50% 50%,transparent 0 16px,#1d355710 16px 17px)}.inside small{letter-spacing:.3em;font-size:11px;color:#6c757d}.inside b{font:700 1.6rem 'Libre Baskerville'}.inside em{color:#2a9d8f;font-weight:700}.inside i{font-size:12px;color:#6c757d;animation:pu 1.5s infinite}.book::before{content:"";position:absolute;inset:4px;background:repeating-linear-gradient(90deg,#fdfaf2 0 2px,#ece5d2 2px 3px);border-radius:4px 14px 14px 4px;z-index:-1}
.emb{font-size:4rem;text-shadow:0 2px 0 #0006}.cover h2{font:400 2.4rem 'Libre Baskerville',serif;letter-spacing:.2em;margin:0}.cover p{letter-spacing:.3em;font-size:12px}.chip{width:50px;height:34px;border:2px solid #e9c46a;border-radius:6px}.cover small{opacity:.6;animation:pu 1.5s infinite}@keyframes pu{50%{opacity:.2}}
.pages{max-width:780px;margin:0 auto 80px;padding:0 16px;display:grid;gap:30px}
.pg{background:#fbf8ef;border-radius:8px;padding:30px;box-shadow:0 14px 30px #0002;position:relative;overflow:hidden;background-image:radial-gradient(circle at 80% 30%,#a8dadc33,transparent 40%),repeating-radial-gradient(circle at 20% 80%,transparent 0 14px,#e76f5110 14px 15px),repeating-linear-gradient(45deg,transparent 0 30px,#1d355708 30px 31px)}
.hdr{font:700 11px 'Sono';letter-spacing:.2em;color:#1d3557;border-bottom:1px solid #1d355733;padding-bottom:6px;margin-bottom:18px}
.idg{display:grid;grid-template-columns:150px 1fr;gap:24px}.ph{aspect-ratio:.8;background:linear-gradient(160deg,#a8dadc,#457b9d);display:grid;place-items:center;font:400 3rem 'Libre Baskerville';color:#fff;filter:grayscale(.3);border-radius:4px;box-shadow:inset 0 0 0 4px #fff}
dl{margin:0;display:grid;grid-template-columns:1fr;gap:0}dt{font-size:10px;color:#6c757d;text-transform:uppercase}dd{margin:0 0 8px;font:700 1.05rem 'Libre Baskerville'}
.sum{font-family:'Libre Baskerville';font-style:italic}
.mrz{font:600 14px/1.6 'Sono';letter-spacing:.18em;background:#fff;padding:10px;margin-top:14px;word-break:break-all;color:#333;border-top:1px dashed #0003}
.stamps{display:flex;flex-wrap:wrap;gap:20px;justify-content:center;margin-bottom:20px}
.stp{width:180px;height:180px;border:4px double var(--c);border-radius:50%;color:var(--c);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(var(--r));padding:16px;opacity:.85;mix-blend-mode:multiply}
.stp:nth-child(even){border-radius:12px;width:200px;height:140px}.stp small{font-size:10px;letter-spacing:.15em}.stp b{font:700 1.1rem 'Libre Baskerville';line-height:1.1}.stp span{font-size:11px;border-top:1px solid;border-bottom:1px solid;margin:4px 0;padding:1px 6px}.stp em{font-size:10px}
.js .stp[data-r]{transition:transform .35s cubic-bezier(.5,2,.5,1),opacity .3s}.js .stp[data-r]:not(.in){transform:rotate(var(--r)) scale(2.2);opacity:0}
.visa{border-left:3px solid #e76f51;padding:4px 14px;margin:12px 0}.visa h4{margin:0;font-family:'Libre Baskerville'}.visa small{color:#6c757d;font-weight:400}.visa ul{margin:4px 0;padding-left:18px;font-size:14px}
.sk{display:grid;grid-template-columns:200px 1fr 40px;gap:10px;align-items:center;margin:8px 0}.sk i{height:12px;background:repeating-linear-gradient(-45deg,#1d3557 0 3px,transparent 3px 6px) 0/var(--v) 100% no-repeat;border:1px solid #1d355755}
.edu{display:grid;grid-template-columns:1fr 50px;padding:12px 0;border-bottom:1px dashed #0002}.edu b{font-family:'Libre Baskerville'}.edu span,.edu small{grid-column:1;color:#6c757d;font-size:13px}.seal{grid-row:1/4;grid-column:2;align-self:center;width:46px;height:46px;border-radius:50%;background:radial-gradient(#e9c46a,#b08d2a);color:#fff;display:grid;place-items:center;font-style:normal;font-weight:700}
.tags{display:flex;flex-wrap:wrap;gap:8px}.tags span{border:1px dashed #1d3557;padding:4px 10px;border-radius:4px;transform:rotate(-1deg)}
.ct a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px dotted #0003;text-decoration:none;overflow-wrap:anywhere}.ct a:hover{color:#c1121f}
.big{position:absolute;right:20px;bottom:30px;border:6px solid #2a9d8f;color:#2a9d8f;font:700 2.4rem 'Sono';padding:4px 16px;transform:rotate(-12deg);opacity:.75;border-radius:8px}
.js [data-r]{transition:opacity .6s,transform .6s}.js .pg[data-r]:not(.in),.js .sk[data-r]:not(.in),.js .edu[data-r]:not(.in),.js .visa[data-r]:not(.in),.js p[data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:600px){.idg{grid-template-columns:1fr}.ph{width:130px}.sk{grid-template-columns:1fr 40px}.sk i{grid-column:1/-1;grid-row:2}.pg{padding:20px}.big{position:relative;display:inline-block;right:auto;bottom:auto;margin-top:16px;font-size:1.8rem}}
"""
    js = r"""
var b=$('#book');b.onclick=function(){b.classList.toggle('open')};if(!CALM)setTimeout(function(){b.classList.add('open')},900);else b.classList.add('open');
"""
    return dict(title="Passport", fonts=["Libre Baskerville:ital,wght@0,400;0,700;1,400", "Sono:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 88 ─────────────────────────────────────────── Library card catalogue
def c88(p):
    X = ex(p)
    drawers = [("A–B", "About", f"<h3>{e(p['name'])}</h3><p class='call'>CALL NO. {yrs(p)}.{len(X)} {e(ini(p))}</p><p>{e(p['summary'])}</p><p><b>Subject:</b> {e(p['title'])}<br><b>Location:</b> {e(p['location'])}</p>")]
    for k, x in enumerate(X):
        drawers.append((f"{chr(67+k*2)}–{chr(68+k*2)}", e(x["co"]), f"<h3>{e(x['role'])}</h3><p class='call'>{e(x['co'])} · {e(x['dates'])} · {e(x['loc'])}</p><ol>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ol>"))
    drawers.append(("S", "Skills", "<h3>Subject headings</h3>" + "".join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for n, v in p["skills"])))
    drawers.append(("E", "Education", "<h3>Bibliography</h3>" + "".join(f"<p><b>{e(x['deg'])}</b>. {e(x['sch'])}, {e(x['dates'])}. <i>{e(x['note'])}</i>.</p>" for x in ed(p)) + "".join(f"<p>{e(a)}. {b}.</p>" for a, b in p["certs"])))
    drawers.append(("P", "Projects", "<h3>Related works</h3>" + "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p><b>See also:</b> {', '.join(e(i) for i in p['interests'])}</p><p><b>Languages:</b> {', '.join(e(n) for n,_ in p['languages'])}</p>"))
    drawers.append(("Z", "Contact", f"<h3>Borrow this author</h3><div class='cl'>{_cl(p)}</div>"))
    dr = "".join(f'<button class="dw" data-i="{k}"><span class="lbl"><b>{a}</b><small>{t}</small></span><i class="knob"></i></button>' for k, (a, t, _) in enumerate(drawers))
    cards = "".join(f'<article class="card" data-r data-i="{k}"><div class="hole"></div><small class="cn">{a} · {t}</small>{h}<div class="due"><span>DATE DUE</span>{"".join(f"<i>{d}</i>" for d in ["MAR 12","JUN 04","SEP 21"][:k%3+1])}</div></article>' for k, (a, t, h) in enumerate(drawers))
    body = f"""<header class="hd"><p class="k">PUBLIC LIBRARY OF CAREERS · EST. {X[-1]['y0']}</p><h1>{e(p['name'])}</h1><p class="s">{e(p['title'])}</p></header>
<section class="cab"><div class="top">CARD CATALOG</div><div class="dws">{dr}</div><div class="legs"><i></i><i></i></div></section>
<main class="cards" id="cards">{cards}</main>"""
    css = r"""
body{background:#2b1d14;color:#2b2118;font:16px/1.6 'Spectral',serif;overflow-x:clip;background-image:repeating-linear-gradient(90deg,#00000010 0 2px,transparent 2px 80px)}
.hd{text-align:center;color:#f3e6cf;padding:60px 20px 30px}.k{font:400 13px 'Xanh Mono',monospace;letter-spacing:.3em;color:#d4a373}h1{font:700 clamp(2.4rem,7vw,5rem)/1 'Spectral';margin:10px 0}.s{font-style:italic;font-size:1.3rem;color:#d4a373}
.cab{max-width:820px;margin:0 auto;background:linear-gradient(#8b5a2b,#6f4518);border-radius:8px 8px 0 0;padding:18px;box-shadow:0 30px 60px #0008,inset 0 0 0 4px #5a3614}
.top{text-align:center;font:400 1.4rem 'Xanh Mono';color:#f3e6cf;letter-spacing:.4em;padding-bottom:12px}
.dws{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.dw{background:linear-gradient(#a0703f,#7f5226);border:3px solid #5a3614;border-radius:4px;height:90px;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;box-shadow:inset 0 2px 0 #c89660,0 4px 0 #3e2510;transition:transform .3s,box-shadow .3s;font-family:'Xanh Mono'}
.dw:hover,.dw.on{transform:translateY(6px) scale(1.04);box-shadow:inset 0 2px 0 #c89660,0 10px 20px #0007}.dw.on{background:linear-gradient(#c89660,#a0703f)}
.lbl{background:#f3e6cf;border:2px solid #b08d57;padding:2px 10px;min-width:80px;text-align:center}.lbl b{display:block;font-size:14px}.lbl small{font-size:10px;display:block;max-width:120px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.knob{width:34px;height:10px;border-radius:5px;background:linear-gradient(#e9c46a,#9c7a2e);box-shadow:0 2px 2px #0006}
.legs{display:flex;justify-content:space-between;margin:18px -18px -40px}.legs i{width:30px;height:40px;background:#5a3614}
.cards{max-width:820px;margin:70px auto 100px;padding:0 20px;display:grid;gap:30px}
.card{background:#fdf9ef;border-radius:4px;padding:26px 34px 20px;position:relative;box-shadow:0 10px 24px #0006;background-image:repeating-linear-gradient(#0000 0 27px,#9fc5e866 27px 28px);background-position:0 60px;border-top:3px solid #e07a5f;transition:transform .4s}
.card.hl{animation:hl 1s}@keyframes hl{30%{transform:translateY(-14px) rotate(-1deg);box-shadow:0 30px 40px #0008}}
.hole{position:absolute;left:50%;bottom:10px;width:16px;height:16px;border-radius:50%;background:#2b1d14;transform:translateX(-50%)}
.cn{font:400 12px 'Xanh Mono';color:#e07a5f;letter-spacing:.15em}.card h3{font:700 1.6rem 'Spectral';margin:4px 0 8px}.call{font:400 14px 'Xanh Mono';color:#6b4f3a}.card ol{padding-left:22px}
.sk{display:grid;grid-template-columns:200px 1fr 34px;gap:10px;align-items:center;font-family:'Xanh Mono';font-size:14px}.sk i{height:12px;background:linear-gradient(90deg,#3d5a80 var(--v),transparent var(--v));border-bottom:1px solid #3d5a80}
.due{display:flex;gap:10px;align-items:center;margin-top:14px;font:400 12px 'Xanh Mono';color:#c1121f;flex-wrap:wrap}.due span{color:#6b4f3a}.due i{font-style:normal;border:1px solid #c1121f;padding:0 6px;transform:rotate(-3deg)}
.cl a{display:flex;gap:10px;align-items:center;padding:6px 0;text-decoration:none;font-family:'Xanh Mono';overflow-wrap:anywhere}.cl a:hover{color:#e07a5f}
.js .card[data-r]{transition:opacity .7s,transform .7s cubic-bezier(.3,1.3,.5,1)}.js .card[data-r]:not(.in){opacity:0;transform:translateY(50px) rotate(2deg)}
@media(max-width:640px){.dws{grid-template-columns:repeat(2,1fr)}.card{padding:22px 18px 30px}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
$$('.dw').forEach(function(d){d.onclick=function(){$$('.dw').forEach(function(x){x.classList.toggle('on',x===d)});var c=$('.card[data-i="'+d.dataset.i+'"]');c.scrollIntoView({behavior:'smooth',block:'center'});c.classList.remove('hl');void c.offsetWidth;c.classList.add('hl')}});
var C=$$('.card'),D=$$('.dw');addEventListener('scroll',function(){var m=innerHeight/2,b=-1,bd=1e9;C.forEach(function(c,i){var r=c.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-m);if(d<bd&&r.top<innerHeight){bd=d;b=i}});D.forEach(function(x,i){x.classList.toggle('on',i===b&&scrollY>200)})});
"""
    return dict(title="Card Catalogue", fonts=["Spectral:ital,wght@0,400;0,700;1,400", "Xanh Mono"], vars={}, css=css, body=body, js=js)


# 89 ─────────────────────────────────────────── Laboratory
def c89(p):
    X = ex(p)
    col = ["#00f5d4", "#f15bb5", "#fee440", "#9b5de5", "#00bbf9", "#ff9770", "#70e000", "#ff4d6d"]
    beakers = "".join(f'<div class="bk" style="--v:{v};--c:{col[k%8]}" data-r="{k*90}"><div class="glass"><div class="liq"><i></i><i></i><i></i></div><div class="ticks"></div></div><b>{v}<small>ml</small></b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    exps = "".join(f'<article class="xp" data-r><div class="tube" style="--c:{col[(k+3)%8]}"><i></i></div><div><small>EXPERIMENT #{k+1:03d} · {e(x["dates"])}</small><h3>{e(x["role"])}</h3><b>{e(x["co"])} · {e(x["loc"])}</b><p class="hyp">Hypothesis → Result:</p><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div></article>' for k, x in enumerate(X))
    body = f"""<canvas id="bub" class="bubc"></canvas><header class="hd"><div class="flask"><svg viewBox="0 0 120 160"><path d="M45 10h30M50 10v45L15 140a10 10 0 0 0 9 15h72a10 10 0 0 0 9-15L70 55V10" class="fo"/><path id="fl" d="M30 110 L90 110 L105 140a10 10 0 0 1-9 15H24a10 10 0 0 1-9-15Z" class="fi"/></svg></div>
<div><p class="k">LAB REPORT · SPECIMEN {e(ini(p))}-{yrs(p):03d}</p><h1>{e(p['name'])}</h1><p class="t">{e(p['title'])} · {e(p['location'])}</p><p class="abs"><b>Abstract.</b> {e(p['summary'])}</p></div></header>
<section class="sec"><h2>§1 Compound analysis <small>(skills, measured in ml of expertise)</small></h2><div class="rack">{beakers}</div></section>
<section class="sec"><h2>§2 Experiments conducted <small>(experience)</small></h2>{exps}</section>
<section class="sec two"><div data-r><h2>§3 Prior research</h2>{''.join(f'<p><b>{e(x["deg"])}</b> — {e(x["sch"])} ({e(x["dates"])})<br><small>{e(x["note"])}</small></p>' for x in ed(p))}{''.join(f'<p>⚗ {e(a)} <small>({b})</small></p>' for a,b in p['certs'])}</div>
<div data-r><h2>§4 Side reactions</h2>{''.join(f'<p><b>{e(a)}</b> — {e(b)}</p>' for a,b in p['projects'])}<p><b>Catalysts:</b> {', '.join(e(i) for i in p['interests'])}</p><p><b>Languages:</b> {', '.join(e(n) for n,_ in p['languages'])}</p></div></section>
<section class="sec ct" data-r><h2>§5 Conclusion & correspondence</h2><p class="conc">Results are conclusive: a strong reaction is expected when combined with your team.</p><div class="cl">{_cl(p)}</div></section>"""
    css = r"""
body{background:#0b132b;color:#e0fbfc;font:15px/1.6 'Mukta',sans-serif;overflow-x:clip;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:30px 30px}
.bubc{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.hd,.sec{position:relative;z-index:1}
.hd{max-width:1100px;margin:auto;padding:70px 24px 40px;display:grid;grid-template-columns:200px 1fr;gap:40px;align-items:center}
.flask svg{width:100%}.fo{fill:#ffffff10;stroke:#e0fbfc;stroke-width:3;stroke-linejoin:round}.fi{fill:#00f5d4;opacity:.85;animation:fz 3s ease-in-out infinite}@keyframes fz{50%{fill:#f15bb5}}
.k{font:400 13px 'Nova Mono',monospace;letter-spacing:.2em;color:#00f5d4}h1{font:400 clamp(2.4rem,6vw,4.4rem)/1 'Nova Square',sans-serif;margin:6px 0}.t{color:#f15bb5;font-weight:600}.abs{max-width:700px;color:#bfe9ea}
.sec{max-width:1100px;margin:0 auto;padding:30px 24px}h2{font:400 1.5rem 'Nova Square';color:#fee440;border-bottom:1px solid #ffffff22;padding-bottom:8px}h2 small{font:400 13px 'Mukta';color:#8fa9c4}
.rack{display:flex;flex-wrap:wrap;gap:22px;justify-content:center;padding:30px 0 10px;border-bottom:10px solid #3a506b;border-radius:4px}
.bk{width:100px;display:flex;flex-direction:column;align-items:center;gap:4px}.glass{width:80px;height:140px;border:3px solid #e0fbfcbb;border-top:0;border-radius:0 0 14px 14px;position:relative;overflow:hidden;background:#ffffff08}
.glass::before{content:"";position:absolute;top:0;left:-6px;right:-6px;height:3px;background:#e0fbfc}
.liq{position:absolute;left:0;right:0;bottom:0;height:calc(var(--v) * 1%);background:linear-gradient(var(--c),color-mix(in srgb,var(--c) 60%,#000));transition:height 1.6s cubic-bezier(.3,1.2,.5,1);box-shadow:0 0 20px var(--c)}.liq::before{content:"";position:absolute;left:-10%;right:-10%;top:-6px;height:12px;background:var(--c);border-radius:50%;animation:wv 2s ease-in-out infinite}@keyframes wv{50%{transform:translateY(3px) scaleX(.95)}}
.liq i{position:absolute;bottom:0;width:8px;height:8px;border-radius:50%;background:#fff8;animation:rs 2.4s linear infinite}.liq i:nth-child(1){left:20%}.liq i:nth-child(2){left:55%;animation-delay:.8s}.liq i:nth-child(3){left:75%;animation-delay:1.6s}@keyframes rs{to{transform:translateY(-130px);opacity:0}}
.js .bk:not(.in) .liq{height:0}
.ticks{position:absolute;right:4px;top:10px;bottom:10px;width:10px;background:repeating-linear-gradient(#e0fbfc88 0 1px,transparent 1px 12px)}
.bk b{font:400 1.2rem 'Nova Mono';color:var(--c)}.bk b small{font-size:10px}.bk span{font-size:12px;text-align:center;color:#bfe9ea;line-height:1.2}
.xp{display:grid;grid-template-columns:60px 1fr;gap:20px;padding:20px 0;border-bottom:1px dashed #ffffff22}.tube{width:30px;height:150px;border:3px solid #e0fbfcaa;border-top:0;border-radius:0 0 15px 15px;margin:auto;position:relative;overflow:hidden}.tube i{position:absolute;left:0;right:0;bottom:0;height:70%;background:var(--c);transition:height 1.4s .3s}.js .xp:not(.in) .tube i{height:0}
.xp small{font-family:'Nova Mono';color:#8fa9c4}.xp h3{font:400 1.4rem 'Nova Square';margin:2px 0}.xp b{color:#00f5d4;font-weight:600}.hyp{margin:6px 0 0;color:#fee440;font-size:13px}.xp ul{margin:4px 0;padding-left:18px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.two small{color:#8fa9c4}
.conc{font-size:1.2rem;font-style:italic}.cl{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.cl a{display:flex;gap:8px;align-items:center;padding:12px;border:1px solid #00f5d466;border-radius:30px;text-decoration:none;overflow-wrap:anywhere;min-width:0}.cl a:hover{background:#00f5d4;color:#0b132b}
.js [data-r]{transition:opacity .6s,transform .6s}.js .xp[data-r]:not(.in),.js .two>[data-r]:not(.in),.js .ct[data-r]:not(.in){opacity:0;transform:translateY(24px)}
@media(max-width:700px){.hd{grid-template-columns:1fr;text-align:center}.flask{width:120px;margin:auto}.two{grid-template-columns:1fr}.bk{width:80px}.glass{width:62px;height:110px}}
"""
    js = r"""
var c=$('#bub'),x=c.getContext('2d'),B=[];function rs(){c.width=innerWidth;c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<40;i++)B.push({x:Math.random(),y:Math.random(),r:2+Math.random()*6,s:.0005+Math.random()*.0015,h:['#00f5d4','#f15bb5','#fee440','#9b5de5'][i%4]});
loop(function(t){x.clearRect(0,0,c.width,c.height);B.forEach(function(b){b.y-=b.s;if(b.y<-.05)b.y=1.05;x.beginPath();x.arc((b.x+Math.sin(t+b.r)*.01)*c.width,b.y*c.height,b.r,0,7);x.strokeStyle=b.h+'88';x.lineWidth=1.5;x.stroke()})});
"""
    return dict(title="Laboratory", fonts=["Nova Square", "Nova Mono", "Mukta:wght@400;600"], vars={}, css=css, body=body, js=js)


# 90 ─────────────────────────────────────────── Retro TV channels
def c90(p):
    X = ex(p)
    chans = [("CH 1", "NEWS", f"<h2>{e(p['name'])}</h2><p class='t'>{e(p['title'])} · LIVE FROM {e(p['location']).upper()}</p><p>{e(p['summary'])}</p>", "#e63946")]
    for k, x in enumerate(X):
        chans.append((f"CH {k+2}", "DRAMA" if k % 2 == 0 else "DOCUMENTARY", f"<h2>{e(x['role'])}</h2><p class='t'>{e(x['co'])} · {e(x['dates'])} · {e(x['loc'])}</p><ul>{''.join(f'<li>{e(q)}</li>' for q in x['pts'])}</ul>", ["#2a9d8f", "#f4a261", "#457b9d", "#9b5de5"][k % 4]))
    n = len(chans)
    chans.append((f"CH {n+1}", "SPORTS · STATS", "<h2>Skill scoreboard</h2>" + "".join(f'<div class="sk"><span>{e(a)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for a, v in p["skills"]), "#ffb703"))
    chans.append((f"CH {n+2}", "EDUCATIONAL", "<h2>School report</h2>" + "".join(f"<p><b>{e(x['deg'])}</b> — {e(x['sch'])} ({e(x['dates'])}) · {e(x['note'])}</p>" for x in ed(p)) + "".join(f"<p>★ {e(a)} ({b})</p>" for a, b in p["certs"]), "#06d6a0"))
    chans.append((f"CH {n+3}", "LIFESTYLE", "<h2>After hours</h2>" + "".join(f"<p><b>{e(a)}</b> — {e(b)}</p>" for a, b in p["projects"]) + f"<p>Speaks {', '.join(e(a) for a,_ in p['languages'])} · Into {', '.join(e(i) for i in p['interests'])}</p>", "#ff70a6"))
    chans.append((f"CH {n+4}", "SHOPPING · CALL NOW", f"<h2>Call now! Operators standing by</h2><div class='cl'>{_cl(p)}</div>", "#ef233c"))
    data = json.dumps([[a, b, h, c] for a, b, h, c in chans]).replace("</", "<\\/")
    body = f"""<main class="room"><div class="tv"><div class="ant"><i></i><i></i></div><div class="cab"><div class="bez"><div class="scr" id="scr"><div class="prog" id="prog"></div><canvas id="st"></canvas><div class="scan"></div><div class="osd" id="osd">CH 1</div></div></div>
<div class="side"><div class="dial" id="dial"><i></i></div><small>CHANNEL</small><div class="dial v"><i></i></div><small>VOLUME</small><div class="spk">{''.join('<i></i>' for _ in range(8))}</div><button id="pw" class="pw">⏻</button></div></div><div class="feet"><i></i><i></i></div></div>
<div class="remote"><b>{e(first(p).upper())}·VISION</b><div class="nums">{''.join(f'<button data-c="{k}">{k+1}</button>' for k in range(len(chans)))}</div><div class="ud"><button id="cu">CH ▲</button><button id="cd">CH ▼</button></div></div></main>
<section class="guide"><h1>TV GUIDE · {e(p['name'].upper())}</h1>{''.join(f'<article data-r style="--c:{c}"><em>{a}</em><small>{b}</small><div>{h}</div></article>' for a,b,h,c in chans)}</section>
<script>window.TV={data};</script>"""
    css = r"""
body{background:#2d1e2f;color:#2d1e2f;font:15px/1.5 'Atkinson Hyperlegible',sans-serif;overflow-x:clip;background-image:repeating-linear-gradient(90deg,#3c2a3e 0 40px,#34233a 40px 80px)}
.room{min-height:100vh;display:flex;align-items:center;justify-content:center;gap:40px;padding:40px 20px;flex-wrap:wrap}
.tv{position:relative;width:min(760px,100%)}
.ant{height:90px;position:relative}.ant i{position:absolute;bottom:0;left:50%;width:4px;height:120px;background:#999;transform-origin:bottom;transform:rotate(-30deg)}.ant i:nth-child(2){transform:rotate(25deg)}.ant::after{content:"";position:absolute;bottom:-10px;left:calc(50% - 30px);width:60px;height:24px;background:#222;border-radius:30px 30px 0 0}
.cab{background:linear-gradient(135deg,#8d5524,#c68642 40%,#8d5524);border-radius:30px;padding:26px;display:grid;grid-template-columns:1fr 120px;gap:20px;box-shadow:0 30px 60px #0009,inset 0 0 0 6px #6b3e1a}
.bez{background:#1a1a1a;border-radius:40px;padding:22px;box-shadow:inset 0 0 30px #000}
.scr{aspect-ratio:4/3;border-radius:30px/40px;overflow:hidden;position:relative;background:#111;box-shadow:inset 0 0 60px #000c;transform:scale(1);transition:transform .4s,filter .4s}
.scr.off{transform:scaleY(.005);filter:brightness(4)}
.prog{position:absolute;inset:0;padding:8% 9%;overflow:auto;background:var(--c,#e63946);color:#fff;scrollbar-width:none}.prog h2{font:400 clamp(1.4rem,3.6vw,2.6rem)/1.05 'Vast Shadow',serif;margin:0 0 10px;text-shadow:3px 3px 0 #0005}.prog .t{font-weight:700;background:#0004;display:inline-block;padding:2px 8px}.prog ul{padding-left:20px}
.prog .sk{display:grid;grid-template-columns:1fr 40% 30px;gap:8px;align-items:center;margin:4px 0;font-weight:700}.prog .sk i{height:12px;background:linear-gradient(90deg,#fff var(--v),#0003 var(--v))}
.prog .cl a{display:flex;gap:8px;align-items:center;background:#fff;color:#2d1e2f;padding:8px 12px;margin:6px 0;border-radius:6px;text-decoration:none;font-weight:700;overflow-wrap:anywhere}.prog .cl a:hover{background:#ffd60a}
.prog::after{content:"";position:absolute;inset:0;background:radial-gradient(transparent 55%,#0008);pointer-events:none}
#st{position:absolute;inset:0;width:100%;height:100%;opacity:var(--so,0);transition:opacity .15s;pointer-events:none}
.scan{position:absolute;inset:0;background:repeating-linear-gradient(#0000 0 2px,#0003 2px 4px);pointer-events:none;animation:sc 8s linear infinite}@keyframes sc{to{background-position:0 100px}}
.osd{position:absolute;right:20px;top:14px;font:400 1.4rem 'Vast Shadow';color:#7fff00;text-shadow:0 0 8px #7fff00;opacity:0;transition:opacity .3s}.osd.on{opacity:1}
.side{background:#3b2a1a;border-radius:14px;padding:16px 10px;display:flex;flex-direction:column;align-items:center;gap:6px;color:#e9c46a;font-size:10px;letter-spacing:.15em}
.dial{width:70px;height:70px;border-radius:50%;background:radial-gradient(#ddd,#888);box-shadow:0 4px 8px #000a,inset 0 0 0 6px #aaa;position:relative;cursor:pointer;transform:rotate(var(--a,0deg));transition:transform .4s cubic-bezier(.3,1.6,.5,1)}.dial i{position:absolute;left:50%;top:6px;width:6px;height:24px;background:#333;transform:translateX(-50%);border-radius:3px}.dial.v{width:50px;height:50px}
.spk{display:grid;gap:4px;width:80px;margin:10px 0}.spk i{height:4px;background:#1a1a1a;border-radius:2px}
.pw{width:40px;height:40px;border-radius:50%;border:0;background:#e63946;color:#fff;font-size:1.1rem;cursor:pointer;box-shadow:0 0 12px #e63946}
.feet{display:flex;justify-content:space-between;padding:0 80px}.feet i{width:20px;height:40px;background:#3b2a1a;transform:skewX(-10deg)}.feet i:last-child{transform:skewX(10deg)}
.remote{background:#222;border-radius:30px;padding:20px 16px;width:150px;box-shadow:0 20px 40px #000a;text-align:center;color:#e9c46a;font-size:11px;letter-spacing:.1em}.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:14px 0}.nums button,.ud button{background:#444;color:#fff;border:0;border-radius:50%;height:36px;font:700 13px 'Atkinson Hyperlegible';cursor:pointer}.nums button.on{background:#e9c46a;color:#222}.ud{display:grid;gap:8px}.ud button{border-radius:14px}
.guide{max-width:1000px;margin:0 auto 80px;background:#fdf0d5;border-radius:10px;padding:30px;box-shadow:0 20px 40px #0008}.guide h1{font:400 clamp(1.4rem,4vw,2.4rem) 'Vast Shadow';margin:0 0 20px;color:#e63946}
.guide article{display:grid;grid-template-columns:70px 140px 1fr;gap:16px;padding:14px 0;border-top:2px solid #2d1e2f}.guide em{font:400 1rem 'Vast Shadow';font-style:normal;color:var(--c)}.guide small{font-weight:700;letter-spacing:.1em}.guide h2{margin:0;font-size:1.1rem}.guide ul{padding-left:18px;margin:4px 0}
.guide .sk{display:grid;grid-template-columns:1fr 120px 30px;gap:8px;align-items:center}.guide .sk i{height:8px;background:linear-gradient(90deg,var(--c) var(--v),#0001 var(--v))}.guide .t{font-weight:700}.guide .cl a{display:flex;gap:8px;align-items:center;padding:4px 0;overflow-wrap:anywhere}
.js [data-r]{transition:opacity .5s,transform .5s}.js [data-r]:not(.in){opacity:0;transform:translateX(-20px)}
@media(max-width:700px){.cab{grid-template-columns:1fr;padding:14px}.side{flex-direction:row;flex-wrap:wrap;justify-content:center}.spk{display:none}.bez{padding:10px;border-radius:24px}.prog{padding:7%;font-size:13px}.remote{width:100%;max-width:360px}.nums{grid-template-columns:repeat(5,1fr)}.feet{padding:0 40px}.guide article{grid-template-columns:1fr}.guide{padding:18px;margin:0 10px 60px}}
"""
    js = r"""
var T=window.TV,cur=0,pr=$('#prog'),scr=$('#scr'),st=$('#st'),sx=st.getContext('2d'),osd=$('#osd'),on=true,stat=0,ot;
function noise(){var w=st.width=160,h=st.height=120,id=sx.createImageData(w,h);for(var i=0;i<id.data.length;i+=4){var v=Math.random()*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255}sx.putImageData(id,0,0)}
function tune(k){if(!on)return;cur=(k+T.length)%T.length;var d=T[cur];stat=CALM?0:1;scr.style.setProperty('--so',stat);setTimeout(function(){pr.style.setProperty('--c',d[3]);pr.innerHTML=d[2];pr.scrollTop=0;scr.style.setProperty('--so',0);stat=0},CALM?0:350);
osd.textContent=d[0]+' · '+d[1];osd.classList.add('on');clearTimeout(ot);ot=setTimeout(function(){osd.classList.remove('on')},1800);$('#dial').style.setProperty('--a',cur*36+'deg');$$('.nums button').forEach(function(b,i){b.classList.toggle('on',i===cur)});
try{if(window.AC&&!CALM){var a=AC,n=a.createBufferSource(),b=a.createBuffer(1,a.sampleRate*.25,a.sampleRate),dd=b.getChannelData(0);for(var i=0;i<dd.length;i++)dd[i]=(Math.random()*2-1)*.05;n.buffer=b;n.connect(a.destination);n.start()}}catch(err){}}
loop(function(){if(stat)noise()});
$$('.nums button').forEach(function(b){b.onclick=function(){if(!window.AC)try{window.AC=new(window.AudioContext||window.webkitAudioContext)()}catch(err){};tune(+b.dataset.c);clearInterval(iv)}});
$('#cu').onclick=function(){tune(cur+1);clearInterval(iv)};$('#cd').onclick=function(){tune(cur-1);clearInterval(iv)};$('#dial').onclick=function(){tune(cur+1);clearInterval(iv)};
$('#pw').onclick=function(){on=!on;scr.classList.toggle('off',!on);if(on)tune(cur)};
tune(0);var iv=CALM?0:setInterval(function(){tune(cur+1)},4500);
"""
    return dict(title="Retro TV", fonts=["Vast Shadow", "Atkinson Hyperlegible:wght@400;700"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c81, c82, c83, c84, c85, c86, c87, c88, c89, c90]
