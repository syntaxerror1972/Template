"""v5 batch H (71-80): data, tools & dashboards."""
import json, zlib
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


def _cl(p):
    return "".join(f"<a href='{h}'>{ic(i,16)}<span>{e(l)}</span></a>" for i, l, h in contacts(p))


# 71 ─────────────────────────────────────────── Stock trading terminal
def c71(p):
    X = ex(p)
    tick = "".join(f'<span>{e(n.split()[0].upper()[:5])} <b class="{"up" if v>80 else "dn"}">{v}.{(v*7)%100:02d} {"▲" if v>80 else "▼"}{abs(v-80)/10:.1f}%</b></span>' for n, v in p["skills"]) * 3
    pos = "".join(f'<tr data-r="{k*80}"><td><b>{e(x["co"])}</b><small>{e(x["role"])}</small></td><td>{e(x["dates"])}</td><td class="up">+{(x["n"]+1)*37}%</td><td><svg class="spk" viewBox="0 0 100 30"><polyline points="{" ".join(f"{i*10},{30-((i*7+k*13)%11+i*1.8)}" for i in range(11))}"/></svg></td></tr><tr class="det"><td colspan="4"><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></td></tr>' for k, x in enumerate(X))
    book = "".join(f'<div class="ob" data-r="{k*50}"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v}</b></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="tk"><div>{tick}</div></div>
<header class="top"><div class="sym"><b>${e(ini(p))}</b><span>{e(p['name'])} · {e(p['title'])}</span></div><div class="px"><b id="px">0.00</b><span class="up">▲ career growth</span></div><div class="mk"><span>MKT CAP <b>{yrs(p)}Y EXP</b></span><span>LOC <b>{e(p['location'])}</b></span><span class="live">● LIVE</span></div></header>
<main class="gridT">
<section class="pnl chart"><h2>CAREER / {X[-1]['y0']}–NOW <em>1D 1W 1M <u>ALL</u></em></h2><canvas id="cv"></canvas></section>
<section class="pnl ab"><h2>FUNDAMENTALS</h2><p>{e(p['summary'])}</p><div class="kp"><div><small>EXPERIENCE</small><b data-c="{yrs(p)}">0</b></div><div><small>ROLES</small><b data-c="{len(X)}">0</b></div><div><small>SKILLS</small><b data-c="{len(p['skills'])}">0</b></div><div><small>CERTS</small><b data-c="{len(p['certs'])}">0</b></div></div></section>
<section class="pnl pos"><h2>POSITIONS HELD <em>click a row</em></h2><table><thead><tr><th>Holding</th><th>Period</th><th>Return</th><th>Trend</th></tr></thead><tbody>{pos}</tbody></table></section>
<section class="pnl bk"><h2>ORDER BOOK · SKILLS</h2>{book}</section>
<section class="pnl"><h2>EDUCATION · BONDS</h2>{''.join(f'<p data-r><b>{e(x["deg"])}</b><br><small>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</small></p>' for x in ed(p))}{''.join(f'<p data-r>◆ {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}</section>
<section class="pnl"><h2>NEWS FEED</h2>{''.join(f'<p data-r><small>BREAKING</small> {e(a)} — {e(b)}</p>' for a,b in p['projects'])}<p data-r><small>FX</small> {' · '.join(e(n) for n,_ in p['languages'])}</p></section>
<section class="pnl ct"><h2>PLACE ORDER</h2><a class="buy" href="mailto:{e(p['email'])}">BUY · HIRE {e(first(p).upper())}</a>{_cl(p)}</section>
</main>"""
    css = r"""
body{background:#0b0e11;color:#c9d1d9;font:13px/1.5 'Barlow',sans-serif;overflow-x:clip}
.up{color:#0ecb81}.dn{color:#f6465d}
.tk{background:#161a1e;border-bottom:1px solid #2b3139;overflow:hidden;white-space:nowrap;font:12px 'Sometype Mono',monospace}.tk div{display:inline-block;animation:tk 50s linear infinite}.tk span{padding:6px 18px;display:inline-block}@keyframes tk{to{transform:translateX(-33.33%)}}
.top{display:flex;flex-wrap:wrap;gap:30px;align-items:center;padding:16px 20px;border-bottom:1px solid #2b3139}
.sym b{font:700 1.8rem 'Sometype Mono';color:#f0b90b;display:block}.sym span{color:#848e9c}
.px b{font:700 2.4rem 'Sometype Mono';color:#0ecb81;display:block}.mk{display:flex;gap:20px;flex-wrap:wrap;color:#848e9c;font-size:12px}.mk b{color:#eaecef}.live{color:#f6465d;animation:bl 1.2s infinite}@keyframes bl{50%{opacity:.3}}
.gridT{display:grid;grid-template-columns:2fr 1fr;gap:1px;background:#2b3139}
.pnl{background:#0b0e11;padding:16px 20px;min-width:0}.chart{grid-row:span 2}
h2{font:600 11px 'Sometype Mono';letter-spacing:.12em;color:#848e9c;margin:0 0 12px;display:flex;justify-content:space-between}h2 em{font-style:normal;color:#5e6673}h2 u{color:#f0b90b;text-decoration:none}
#cv{width:100%;height:380px;display:block}
.kp{display:grid;grid-template-columns:1fr 1fr;gap:10px}.kp div{background:#161a1e;padding:10px;border-radius:4px}.kp small{color:#848e9c;font-size:10px;display:block}.kp b{font:700 1.6rem 'Sometype Mono';color:#eaecef}
table{width:100%;border-collapse:collapse;font-size:13px}th{text-align:left;color:#5e6673;font-weight:400;padding:6px}td{padding:8px 6px;border-top:1px solid #1e2329}td small{display:block;color:#848e9c}tbody tr:not(.det){cursor:pointer}tbody tr:not(.det):hover{background:#161a1e}
.det td{padding:0 6px;border:0}.det ul{margin:0;padding:0 0 0 18px;max-height:0;overflow:hidden;transition:max-height .5s,padding .5s;color:#aeb4bc}.det.open ul{max-height:300px;padding:6px 0 10px 18px}
.spk{width:100px;height:30px}.spk polyline{fill:none;stroke:#0ecb81;stroke-width:1.5}
.ob{display:grid;grid-template-columns:1fr 60px;gap:8px;position:relative;padding:5px 8px;font:12px 'Sometype Mono'}.ob i{position:absolute;right:0;top:0;bottom:0;width:var(--v);background:#0ecb8118;transform-origin:right;transition:transform 1s}.ob b{text-align:right;color:#0ecb81}.ob:nth-child(even) i{background:#f6465d14}.ob:nth-child(even) b{color:#f6465d}
.js .ob:not(.in) i{transform:scaleX(0)}
.pnl p small{color:#f0b90b;font-size:10px;letter-spacing:.1em}
.ct a{display:flex;gap:8px;align-items:center;padding:8px 0;border-bottom:1px solid #1e2329;text-decoration:none;overflow-wrap:anywhere}.ct a:hover{color:#f0b90b}
.ct .buy{background:#0ecb81;color:#0b0e11;justify-content:center;font:700 14px 'Sometype Mono';border-radius:4px;padding:12px;margin-bottom:8px}.ct .buy:hover{color:#0b0e11;background:#2ee39a}
.js [data-r]{transition:opacity .5s,transform .5s}.js [data-r]:not(.in){opacity:0;transform:translateX(-10px)}
@media(max-width:860px){.gridT{grid-template-columns:1fr}.chart{grid-row:auto}#cv{height:260px}}
"""
    js = r"""
var X=window.CV.exp,c=$('#cv'),x=c.getContext('2d'),pts=[],N=120;for(var i=0;i<N;i++){var t=i/N;pts.push(20+t*70+Math.sin(i*.35)*6+Math.sin(i*1.3)*3+(i>N*.6?Math.sin(i)*2:0))}
var prog=CALM?1:0,hv=-1;function draw(){var r=c.getBoundingClientRect(),d=devicePixelRatio||1;c.width=r.width*d;c.height=r.height*d;x.setTransform(d,0,0,d,0,0);var W=r.width,H=r.height;x.clearRect(0,0,W,H);
x.strokeStyle='#1e2329';for(var g=0;g<6;g++){x.beginPath();x.moveTo(0,H*g/6);x.lineTo(W,H*g/6);x.stroke()}
var n=Math.floor(N*prog);x.beginPath();for(var i=0;i<n;i++){var px=i/(N-1)*W,py=H-pts[i]/100*H;i?x.lineTo(px,py):x.moveTo(px,py)}x.strokeStyle='#0ecb81';x.lineWidth=2;x.stroke();
if(n>1){x.lineTo((n-1)/(N-1)*W,H);x.lineTo(0,H);var gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#0ecb8144');gr.addColorStop(1,'#0ecb8100');x.fillStyle=gr;x.fill()}
for(var i=0;i<N;i+=3){if(i>=n)break;var o=pts[i]+(i%2?-3:2),cl=pts[i]+(i%2?2:-2),px=i/(N-1)*W;x.fillStyle=cl>o?'#0ecb81':'#f6465d';x.fillRect(px-2,H-Math.max(o,cl)/100*H-20,4,Math.abs(o-cl)/100*H+6)}
X.slice().reverse().forEach(function(j,k){var px=(k+.5)/X.length*W*.9+W*.05;x.fillStyle='#f0b90b';x.beginPath();x.arc(px,30+k*18,4,0,7);x.fill();x.font='11px Sometype Mono';x.fillText(j.co+' '+j.y0,px+8,34+k*18)});
if(hv>=0&&hv<n){var px=hv/(N-1)*W;x.strokeStyle='#848e9c';x.setLineDash([4,4]);x.beginPath();x.moveTo(px,0);x.lineTo(px,H);x.stroke();x.setLineDash([]);x.fillStyle='#f0b90b';x.fillText((pts[hv]).toFixed(2),px+6,H-pts[hv]/100*H-8)}
$('#px').textContent=(pts[Math.max(0,n-1)]*1.0).toFixed(2)}
addEventListener('resize',draw);c.addEventListener('pointermove',function(ev){var r=c.getBoundingClientRect();hv=Math.round((ev.clientX-r.left)/r.width*(N-1));draw()});c.addEventListener('pointerleave',function(){hv=-1;draw()});
onView(c,function(){var t0=performance.now();loop(function(){prog=CALM?1:clamp((performance.now()-t0)/2200,0,1);draw();return prog<1})});draw();
$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1200)})});
$$('tbody tr:not(.det)').forEach(function(r){r.onclick=function(){r.nextElementSibling.classList.toggle('open')}});var f=$('.det');if(f)f.classList.add('open');
"""
    return dict(title="Trading Terminal", fonts=["Sometype Mono:wght@400;600;700", "Barlow:wght@400;600"], vars={}, css=css, body=body, js=js)


# 72 ─────────────────────────────────────────── Analytics dashboard
def c72(p):
    X = ex(p)
    sk = p["skills"]
    donut = "".join(f'<circle r="15.9" cx="20" cy="20" pathLength="100" stroke-dasharray="{v/sum(s for _,s in sk[:4])*100:.1f} 100" stroke-dashoffset="{-sum(s for _,s in sk[:k])/sum(s for _,s in sk[:4])*100:.1f}" style="stroke:var(--c{k})"/>' for k, (n, v) in enumerate(sk[:4]))
    bars = "".join(f'<div class="vb" style="--v:{v}%;--d:{k*70}ms"><i></i><span>{e(n.split()[0][:8])}</span></div>' for k, (n, v) in enumerate(sk))
    body = f"""<aside class="side"><div class="logo">◐ {e(first(p))}.io</div><nav>{''.join(f'<a href="#{i}"><i>{s}</i>{t}</a>' for i,s,t in [('ov','▦','Overview'),('ex','↗','Experience'),('sk','◔','Skills'),('ed','✎','Education'),('ct','✉','Contact')])}</nav><div class="me"><b>{e(ini(p))}</b><span>{e(p['name'])}<small>{e(p['title'])}</small></span></div></aside>
<main class="dash"><header id="ov"><div><small>Dashboard / Overview</small><h1>Good to see you 👋 Meet {e(first(p))}</h1></div><div class="range"><span>Last {yrs(p)} years</span>▾</div></header>
<div class="kpis">{''.join(f'<div class="kpi" data-r="{k*90}"><small>{t}</small><b data-c="{v}" data-s="{s}">0</b><em>↑ {d}</em><svg viewBox="0 0 80 24"><path d="M0 {20-k} Q20 {8+k*2} 40 14 T80 {4+k}"/></svg></div>' for k,(t,v,s,d) in enumerate([('Years active',yrs(p),'','steady'),('Roles held',len(X),'','growth'),('Avg. skill level',round(sum(v for _,v in sk)/len(sk)),'%','top 5%'),('Certifications',len(p['certs']),'','verified')]))}</div>
<section class="card wide" data-r><h2>Summary</h2><p class="lead">{e(p['summary'])}</p></section>
<section class="card" id="sk" data-r><h2>Skill distribution</h2><div class="bars">{bars}</div></section>
<section class="card" data-r><h2>Top 4 focus areas</h2><div class="dn"><svg viewBox="0 0 40 40">{donut}</svg><ul>{''.join(f'<li><i style="background:var(--c{k})"></i>{e(n)}<b>{v}</b></li>' for k,(n,v) in enumerate(sk[:4]))}</ul></div></section>
<section class="card wide" id="ex" data-r><h2>Experience timeline <small>{X[-1]['y0']} → today</small></h2><div class="gantt">{''.join(f'<div class="gr"><span>{e(x["co"])}</span><div class="lane"><i style="--a:{(x["y0"]-X[-1]["y0"])/(2025-X[-1]["y0"])*100:.1f}%;--w:{max(6,(x["y1"]-x["y0"])/(2025-X[-1]["y0"])*100):.1f}%">{e(x["role"])}</i></div></div>' for x in X)}</div>
<div class="jobs">{''.join(f'<details {"open" if k==0 else ""}><summary><b>{e(x["role"])}</b> · {e(x["co"])} <small>{e(x["dates"])} · {e(x["loc"])}</small></summary><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></details>' for k,x in enumerate(X))}</div></section>
<section class="card" id="ed" data-r><h2>Education & certs</h2>{''.join(f'<div class="row"><b>{e(x["deg"])}</b><small>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</small></div>' for x in ed(p))}{''.join(f'<div class="row"><b>✓ {e(a)}</b><small>{b}</small></div>' for a,b in p['certs'])}</section>
<section class="card" data-r><h2>Projects & languages</h2>{''.join(f'<div class="row"><b>{e(a)}</b><small>{e(b)}</small></div>' for a,b in p['projects'])}<div class="tags">{''.join(f'<span>{e(n)} {"●"*l}{"○"*(5-l)}</span>' for n,l in p['languages'])}{''.join(f'<span>{e(i)}</span>' for i in p['interests'])}</div></section>
<section class="card wide ct" id="ct" data-r><h2>Contact</h2><div class="cg">{_cl(p)}</div></section></main>"""
    css = r"""
:root{--c0:#6c5ce7;--c1:#00b894;--c2:#fdcb6e;--c3:#e17055}
body{background:#f5f6fa;color:#2d3142;font:14px/1.55 'Geist',sans-serif;overflow-x:clip;display:grid;grid-template-columns:240px 1fr;min-height:100vh}
.side{background:#1e1f3b;color:#c7c9e6;padding:24px 16px;position:sticky;top:0;height:100vh;display:flex;flex-direction:column}
.logo{font:700 1.3rem 'Geist';color:#fff;margin-bottom:30px}.side nav{display:grid;gap:4px;flex:1}.side a{display:flex;gap:10px;padding:10px 12px;border-radius:10px;text-decoration:none;transition:.2s}.side a:hover{background:#6c5ce7;color:#fff}.side a i{font-style:normal;width:18px}
.me{display:flex;gap:10px;align-items:center}.me b{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#6c5ce7,#00b894);display:grid;place-items:center;color:#fff}.me small{display:block;font-size:11px;opacity:.7}
.dash{padding:28px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-content:start}
header{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:20px}header small{color:#8a8fa8}h1{font:700 clamp(1.4rem,2.6vw,2rem) 'Geist';margin:4px 0}
.range{background:#fff;padding:8px 14px;border-radius:10px;box-shadow:0 2px 6px #0000000d;white-space:nowrap}
.kpis{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.kpi{background:#fff;border-radius:16px;padding:18px;box-shadow:0 4px 14px #1e1f3b0d;position:relative;overflow:hidden}.kpi small{color:#8a8fa8}.kpi b{display:block;font:700 2.2rem 'Geist';margin:6px 0 2px}.kpi em{font-style:normal;color:#00b894;font-size:12px}.kpi svg{position:absolute;right:12px;bottom:14px;width:80px}.kpi path{fill:none;stroke:#6c5ce7;stroke-width:2;stroke-dasharray:120;stroke-dashoffset:120;transition:stroke-dashoffset 1.4s .3s}.kpi.in path{stroke-dashoffset:0}
.card{background:#fff;border-radius:18px;padding:22px;box-shadow:0 4px 14px #1e1f3b0d;min-width:0}.wide{grid-column:1/-1}
h2{font:600 15px 'Geist';margin:0 0 16px;display:flex;justify-content:space-between}h2 small{color:#8a8fa8;font-weight:400}.lead{font-size:1.1rem;margin:0}
.bars{display:flex;align-items:flex-end;gap:10px;height:220px}.vb{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px}.vb i{width:100%;max-width:38px;height:var(--v);background:linear-gradient(#6c5ce7,#a29bfe);border-radius:8px 8px 2px 2px;transform-origin:bottom;transition:transform 1s var(--d) cubic-bezier(.3,1.3,.5,1)}.vb span{font-size:11px;color:#8a8fa8;writing-mode:vertical-rl;transform:rotate(180deg);height:62px}
.js .card:not(.in) .vb i{transform:scaleY(0)}
.dn{display:flex;gap:20px;align-items:center;flex-wrap:wrap}.dn svg{width:170px;transform:rotate(-90deg)}.dn circle{fill:none;stroke-width:6;transition:stroke-dasharray 1.4s}.js .card:not(.in) .dn circle{stroke-dasharray:0 100}
.dn ul{list-style:none;padding:0;margin:0;flex:1;display:grid;gap:8px}.dn li{display:flex;align-items:center;gap:8px}.dn li i{width:10px;height:10px;border-radius:3px}.dn li b{margin-left:auto}
.gantt{display:grid;gap:10px;margin-bottom:16px}.gr{display:grid;grid-template-columns:150px 1fr;gap:10px;align-items:center}.gr span{font-size:13px;color:#8a8fa8}.lane{background:#f5f6fa;border-radius:8px;height:30px;position:relative}
.lane i{position:absolute;left:var(--a);width:var(--w);top:0;bottom:0;background:linear-gradient(90deg,#00b894,#55efc4);border-radius:8px;font:600 11px/30px 'Geist';color:#fff;padding:0 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-style:normal;transform-origin:left;transition:transform 1.2s cubic-bezier(.3,1,.5,1)}.js .card:not(.in) .lane i{transform:scaleX(0)}
details{border-top:1px solid #eef0f6;padding:10px 0}summary{cursor:pointer}summary small{color:#8a8fa8;margin-left:6px}details ul{margin:8px 0 0;padding-left:18px;color:#555a72}
.row{padding:8px 0;border-bottom:1px solid #eef0f6}.row small{display:block;color:#8a8fa8}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.tags span{background:#f0eeff;color:#6c5ce7;padding:4px 10px;border-radius:20px;font-size:12px}
.cg{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}.cg a{display:flex;gap:8px;align-items:center;padding:12px;border-radius:12px;background:#f5f6fa;text-decoration:none;overflow-wrap:anywhere;min-width:0}.cg a:hover{background:#6c5ce7;color:#fff}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:900px){body{grid-template-columns:1fr}.side{position:relative;height:auto;flex-direction:row;flex-wrap:wrap;align-items:center;gap:10px}.side nav{display:flex;flex-wrap:wrap}.logo{margin:0}.me{display:none}.dash{grid-template-columns:1fr;padding:16px}.kpis{grid-template-columns:1fr 1fr}.gr{grid-template-columns:90px 1fr}}
"""
    js = r"""
$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1300,b.dataset.s)})});
"""
    return dict(title="Analytics Dashboard", fonts=["Geist:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 73 ─────────────────────────────────────────── Git repository page
def c73(p):
    X = ex(p)
    user = (first(p) + last(p)).lower()
    commits = []
    for x in X:
        for q in x["pts"]:
            commits.append((x, q))
    hashes = [format(zlib.crc32(q.encode()) & 0xfffffff, "07x") for _, q in commits]
    cm = "".join(f'<div class="cm" data-r="{k*40}"><span class="dot"></span><div><b>{e(q)}</b><small><span class="av">{e(ini(p))}</span>{user} committed at <em>{e(x["co"])}</em> · {e(x["role"])} · {x["dates"]}</small></div><code>{h}</code></div>' for k, ((x, q), h) in enumerate(zip(commits, hashes)))
    langs = p["skills"][:6]
    tot = sum(v for _, v in langs)
    lb = "".join(f'<i style="flex:{v};background:hsl({k*55},65%,55%)"></i>' for k, (n, v) in enumerate(langs))
    ll = "".join(f'<span><i style="background:hsl({k*55},65%,55%)"></i>{e(n)} <small>{v/tot*100:.1f}%</small></span>' for k, (n, v) in enumerate(langs))
    readme = f"""<h1># {e(p['name'])}</h1><p>{e(p['summary'])}</p><h3>## 🚀 Projects</h3><ul>{''.join(f'<li><b>{e(a)}</b> — {e(b)}</li>' for a,b in p['projects'])}</ul><h3>## 🎓 Education</h3><ul>{''.join(f'<li><b>{e(x["deg"])}</b>, {e(x["sch"])} ({e(x["dates"])}) — {e(x["note"])}</li>' for x in ed(p))}</ul>
<h3>## 🏅 Certifications</h3><ul>{''.join(f'<li>{e(a)} ({b})</li>' for a,b in p['certs'])}</ul><h3>## 🌍 Languages & interests</h3><p>{' · '.join(e(n) for n,_ in p['languages'])}<br>{' · '.join(e(i) for i in p['interests'])}</p>
<pre><code><span class="k">$</span> git clone hire://{user}\n<span class="k">$</span> cd {user} &amp;&amp; ./start-collaboration.sh\n<span class="g">✔ Ready to ship great work together</span></code></pre>"""
    body = f"""<header class="gh"><span class="oc">◉</span><b>{user}</b> / <b>career</b> <span class="pub">Public</span><div class="sp"></div><button id="star">☆ Star <em id="sc">{yrs(p)*12}</em></button><button>⑂ Fork</button></header>
<nav class="tabs"><a class="on">‹› Code</a><a>⊙ Issues <em>0</em></a><a>⇅ Pull requests</a><a>▶ Actions</a><a>☰ Wiki</a></nav>
<main class="repo"><div class="mainc">
<div class="bar"><span class="br">⎇ main ▾</span><span>{len(X)} branches</span><span>{len(commits)} commits</span><a class="code" href="mailto:{e(p['email'])}">✉ Contact</a></div>
<div class="files"><div class="lc"><span class="av">{e(ini(p))}</span><b>{user}</b> {e(X[0]['pts'][0])[:60]}… <code>{hashes[0]}</code></div>{''.join(f'<div class="fr" data-r="{k*40}"><span>📁</span><b>{e(x["co"].lower().replace(" ","-"))}/</b><small>{e(x["role"])}</small><em>{x["dates"]}</em></div>' for k,x in enumerate(X))}<div class="fr" data-r><span>📄</span><b>skills.json</b><small>{len(p["skills"])} entries</small><em>updated today</em></div><div class="fr" data-r><span>📄</span><b>README.md</b><small>about me</small><em>pinned</em></div></div>
<section class="contrib" data-r><h2>{len(commits)*97} contributions in the last year</h2><div class="hm" id="hm"></div><div class="lg">Less <i class="l0"></i><i class="l1"></i><i class="l2"></i><i class="l3"></i><i class="l4"></i> More</div></section>
<article class="readme" data-r><div class="rh">📖 README.md</div><div class="rb">{readme}</div></article>
<section class="log"><h2>⏱ Commit history</h2>{cm}</section>
</div><aside class="about"><h2>About</h2><p>{e(p['title'])} · {e(p['location'])}</p><div class="topics">{''.join(f'<span>{e(n.lower().replace(" ","-").replace("/","").replace("--","-"))}</span>' for n,_ in p['skills'])}</div>
<ul class="meta"><li>⭐ {yrs(p)*12} stars</li><li>👁 {yrs(p)*3} watching</li><li>⑂ {len(X)*4} forks</li></ul><h2>Languages</h2><div class="lbar">{lb}</div><div class="ll">{ll}</div><h2>Contact</h2><div class="cl">{_cl(p)}</div></aside></main>"""
    css = r"""
body{background:#0d1117;color:#e6edf3;font:14px/1.5 'Mona Sans','Hubot Sans',sans-serif;overflow-x:clip}
code,pre{font-family:'Ubuntu Mono',monospace}
.gh{display:flex;align-items:center;gap:8px;padding:16px 24px;background:#010409;border-bottom:1px solid #30363d;font-size:18px;flex-wrap:wrap}.gh b{color:#4493f8;font-weight:600}.oc{font-size:24px}.pub{border:1px solid #30363d;border-radius:20px;padding:0 8px;font-size:12px;color:#9198a1}.sp{flex:1}
.gh button{background:#21262d;border:1px solid #30363d;color:#e6edf3;border-radius:6px;padding:4px 12px;cursor:pointer;font:500 13px 'Mona Sans'}.gh button em{font-style:normal;background:#30363d;border-radius:10px;padding:0 6px;margin-left:4px}#star.on{color:#e3b341}
.tabs{display:flex;gap:4px;padding:0 24px;background:#010409;border-bottom:1px solid #30363d;overflow-x:auto}.tabs a{padding:12px 14px;white-space:nowrap;color:#9198a1}.tabs a.on{color:#e6edf3;border-bottom:2px solid #f78166}.tabs em{font-style:normal;background:#30363d;border-radius:10px;padding:0 6px}
.mainc,.about{min-width:0}.repo{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px;max-width:1280px;margin:auto;padding:24px}
.bar{display:flex;gap:16px;align-items:center;margin-bottom:12px;color:#9198a1;flex-wrap:wrap}.br{background:#21262d;border:1px solid #30363d;border-radius:6px;padding:4px 10px;color:#e6edf3}.code{margin-left:auto;background:#238636;color:#fff;padding:6px 14px;border-radius:6px;text-decoration:none;font-weight:600}
.files{border:1px solid #30363d;border-radius:6px;overflow:hidden}.lc{background:#161b22;padding:12px 16px;display:flex;gap:8px;align-items:center;font-size:13px;color:#9198a1;flex-wrap:wrap}.lc b{color:#e6edf3}.lc code{margin-left:auto}
.av{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:linear-gradient(135deg,#f78166,#a371f7);font-size:10px;color:#fff;font-weight:700}
.fr{display:grid;grid-template-columns:24px 220px 1fr auto;gap:10px;padding:9px 16px;border-top:1px solid #21262d;align-items:center}.fr:hover{background:#161b22}.fr b{font-weight:400;color:#e6edf3}.fr small,.fr em{color:#9198a1;font-style:normal;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.contrib{margin:24px 0;border:1px solid #30363d;border-radius:6px;padding:16px}h2{font-size:16px;font-weight:600;margin:0 0 12px}
.hm{display:grid;grid-auto-flow:column;grid-template-rows:repeat(7,11px);gap:3px;overflow-x:auto;padding-bottom:4px}.hm i,.lg i{width:11px;height:11px;border-radius:2px;display:inline-block}.hm i{transform:scale(0);transition:transform .3s}.hm.go i{transform:none}
.l0{background:#161b22}.l1{background:#0e4429}.l2{background:#006d32}.l3{background:#26a641}.l4{background:#39d353}
.lg{display:flex;gap:3px;align-items:center;justify-content:flex-end;font-size:12px;color:#9198a1;margin-top:8px}
.readme{border:1px solid #30363d;border-radius:6px;margin-bottom:24px}.rh{padding:10px 16px;border-bottom:1px solid #30363d;font-weight:600}.rb{padding:8px 28px 24px}
.rb h1{font-size:2rem;border-bottom:1px solid #30363d;padding-bottom:8px}.rb h3{font-size:1.2rem;border-bottom:1px solid #21262d;padding-bottom:4px;margin-top:24px}
pre{background:#161b22;border-radius:6px;padding:16px;overflow-x:auto}.k{color:#ff7b72}.g{color:#3fb950}
.log{position:relative}.cm{display:grid;grid-template-columns:18px 1fr auto;gap:12px;align-items:start;padding:12px 0 12px;border-bottom:1px solid #21262d;position:relative}.cm::before{content:"";position:absolute;left:8px;top:0;bottom:0;width:2px;background:#30363d}
.dot{width:12px;height:12px;border-radius:50%;border:2px solid #9198a1;background:#0d1117;margin-top:4px;position:relative;z-index:1;transition:background .5s,border-color .5s}.cm.in .dot{border-color:#3fb950;background:#3fb950}
.cm b{font-weight:600}.cm small{display:flex;gap:6px;align-items:center;color:#9198a1;flex-wrap:wrap}.cm small em{font-style:normal;color:#4493f8}.cm code{background:#21262d;padding:2px 8px;border-radius:6px;color:#4493f8}
.about p{color:#9198a1}.topics{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}.topics span{background:#388bfd26;color:#4493f8;padding:2px 10px;border-radius:20px;font-size:12px;font-weight:500}
.meta{list-style:none;padding:0;color:#9198a1;display:grid;gap:4px;margin-bottom:20px}.lbar{display:flex;height:8px;border-radius:4px;overflow:hidden;gap:2px;margin-bottom:10px}.ll{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;margin-bottom:20px}.ll i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:4px}.ll small{color:#9198a1}
.cl a{display:flex;gap:8px;align-items:center;padding:6px 0;color:#9198a1;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:#4493f8}
.js [data-r]{transition:opacity .5s,transform .5s}.js [data-r]:not(.in){opacity:0;transform:translateY(10px)}
@media(max-width:900px){.repo{grid-template-columns:1fr;padding:12px}.fr{grid-template-columns:24px 1fr auto}.fr small{display:none}.rb{padding:8px 14px 20px}}
"""
    js = r"""
var hm=$('#hm'),h='';for(var w=0;w<53;w++)for(var d=0;d<7;d++){var s=(Math.sin(w*1.7+d*3.1)+Math.sin(w*.3))*1.3+1.6+(w>40?1:0);h+='<i class="l'+clamp(Math.floor(s),0,4)+'" style="transition-delay:'+(w*14+d*6)+'ms"></i>'}hm.innerHTML=h;
onView(hm,function(){hm.classList.add('go')});
var st=$('#star'),sc=$('#sc');st.onclick=function(){var on=st.classList.toggle('on');st.firstChild.textContent=on?'★ Starred ':'☆ Star ';sc.textContent=+sc.textContent+(on?1:-1)};
"""
    return dict(title="Git Repository", fonts=["Mona Sans:wght@400;500;600", "Ubuntu Mono"], vars={}, css=css, body=body, js=js)


# 74 ─────────────────────────────────────────── IDE / code editor
def c74(p):
    X = ex(p)
    J = lambda s: json.dumps(s)[1:-1].replace("<", "&lt;")

    def ln(s):
        return f"<span class='l'>{s}</span>"
    profile = [f"<i class='k'>export const</i> <i class='v'>profile</i> = {{", f"  name: <i class='s'>\"{J(p['name'])}\"</i>,", f"  role: <i class='s'>\"{J(p['title'])}\"</i>,", f"  location: <i class='s'>\"{J(p['location'])}\"</i>,",
               f"  yearsOfExperience: <i class='n'>{yrs(p)}</i>,", f"  <i class='c'>// {J(p['summary'])}</i>", f"  openToWork: <i class='k'>true</i>,", "};"]
    exp = ["<i class='k'>import</i> { Role } <i class='k'>from</i> <i class='s'>'./types'</i>;", "", "<i class='k'>export const</i> <i class='v'>experience</i>: Role[] = ["]
    for x in X:
        exp += ["  {", f"    company: <i class='s'>\"{J(x['co'])}\"</i>, role: <i class='s'>\"{J(x['role'])}\"</i>,", f"    period: <i class='s'>\"{J(x['dates'])}\"</i>, location: <i class='s'>\"{J(x['loc'])}\"</i>,", "    impact: ["] + [f"      <i class='s'>\"{J(q)}\"</i>," for q in x["pts"]] + ["    ],", "  },"]
    exp += ["];"]
    sk = ["<i class='c'># skills.yml — proficiency 0-100</i>"] + [f"<i class='v'>{J(n)}</i>: <i class='n'>{v}</i>  <i class='c'># {'█'*(v//10)}{'░'*(10-v//10)}</i>" for n, v in p["skills"]] + ["", "<i class='v'>languages</i>:"] + [f"  - <i class='s'>{J(n)}</i> <i class='c'># {'★'*l}</i>" for n, l in p["languages"]]
    edu = ["<i class='h'># Education</i>", ""] + sum([[f"<i class='h'>## {J(x['deg'])}</i>", f"{J(x['sch'])} · {J(x['dates'])}", f"> {J(x['note'])}", ""] for x in ed(p)], []) + ["<i class='h'>## Certifications</i>"] + [f"- [x] {J(a)} ({b})" for a, b in p["certs"]] + ["", "<i class='h'>## Projects</i>"] + [f"- **{J(a)}** — {J(b)}" for a, b in p["projects"]]
    ct = ["{"] + [f"  <i class='v'>\"{i}\"</i>: <a href='{h}' class='s'>\"{J(l)}\"</a>," for i, l, h in contacts(p)] + ["}"]
    files = [("profile.ts", "ts", profile), ("experience.ts", "ts", exp), ("skills.yml", "yml", sk), ("EDUCATION.md", "md", edu), ("contact.json", "json", ct)]
    tabs = "".join(f'<button data-t="{k}" class="{"on" if k==0 else ""}"><i class="fi {t}"></i>{n}</button>' for k, (n, t, _) in enumerate(files))
    tree = "".join(f'<button data-t="{k}" class="{"on" if k==0 else ""}"><i class="fi {t}"></i>{n}</button>' for k, (n, t, _) in enumerate(files))
    panes = "".join(f'<pre class="pane {"on" if k==0 else ""}" data-p="{k}"><code>{"".join(ln(s) for s in L)}</code></pre>' for k, (_, _, L) in enumerate(files))
    body = f"""<div class="ide"><div class="titleb"><span class="tl"><i></i><i></i><i></i></span><span>{e(first(p).lower())}-cv — Visual Editor</span></div>
<div class="act"><span class="on">⎘</span><span>⌕</span><span>⑂</span><span>▷</span><span>⊞</span></div>
<aside class="tree"><h3>EXPLORER</h3><div class="fold">▾ {e(first(p).upper())}-CV</div><div class="fl">{tree}</div><h3>OUTLINE</h3><div class="ol">{''.join(f'<span>◇ {e(x["co"])}</span>' for x in X)}</div></aside>
<main class="ed"><div class="tabs">{tabs}</div><div class="crumb">src › <b id="cr">profile.ts</b></div><div class="code">{panes}<div class="mini" aria-hidden="true"></div></div>
<div class="term"><div class="th"><b>TERMINAL</b><span>PROBLEMS <em>0</em></span><span>OUTPUT</span></div><pre id="tm"></pre></div></main>
<footer class="sb"><span>⎇ main</span><span>✓ 0 ⚠ 0</span><span class="sp"></span><span>{e(p['location'])}</span><span>UTF-8</span><span id="lang">TypeScript</span><span>✦ Hire mode</span></footer></div>"""
    css = r"""
body{background:#1b1d23;color:#c8ccd4;font:13px/1.5 'Noto Sans',sans-serif;overflow-x:clip;margin:0}
.ide{display:grid;grid-template-columns:48px 240px minmax(0,1fr);grid-template-rows:34px 1fr 24px;height:100vh;min-height:600px}
.titleb{grid-column:1/-1;background:#16181d;display:flex;align-items:center;justify-content:center;position:relative;color:#7f8491;font-size:12px}.tl{position:absolute;left:14px;display:flex;gap:7px}.tl i{width:12px;height:12px;border-radius:50%;background:#ff5f57}.tl i:nth-child(2){background:#febc2e}.tl i:nth-child(3){background:#28c840}
.act{background:#16181d;display:flex;flex-direction:column;align-items:center;gap:20px;padding-top:12px;font-size:20px;color:#5c6370}.act .on{color:#e5c07b;border-left:2px solid #e5c07b;padding-left:8px}
.tree{background:#1e2128;border-right:1px solid #111;overflow:auto}.tree h3{font-size:11px;letter-spacing:.1em;color:#7f8491;margin:12px 14px 6px;font-weight:600}.fold{padding:2px 14px;font-weight:700;font-size:12px}
.fl button,.tabs button{display:flex;gap:6px;align-items:center;background:none;border:0;color:#c8ccd4;font:13px 'Noto Sans';padding:4px 14px 4px 26px;width:100%;cursor:pointer;text-align:left}.fl button:hover{background:#2c313a}.fl button.on{background:#2c313a;color:#fff}
.fi{width:14px;height:14px;border-radius:3px;display:inline-block;flex:none}.fi.ts{background:#3178c6}.fi.yml{background:#cb4b5c}.fi.md{background:#5c9cf5}.fi.json{background:#e5c07b}
.ol span{display:block;padding:2px 26px;color:#7f8491;font-size:12px}
.ed{display:grid;grid-template-rows:36px 24px 1fr 180px;min-width:0;background:#23272e}
.tabs{display:flex;background:#1e2128;overflow-x:auto;scrollbar-width:none}.tabs button{width:auto;padding:0 16px;border-right:1px solid #16181d;white-space:nowrap;color:#7f8491}.tabs button.on{background:#23272e;color:#fff;border-top:2px solid #e5c07b}
.crumb{padding:2px 16px;color:#7f8491;font-size:12px}.crumb b{color:#c8ccd4;font-weight:400}
.code{position:relative;overflow:hidden;min-height:0}.pane{position:absolute;inset:0;margin:0;overflow:auto;padding:6px 120px 20px 0;font:14px/1.6 'Source Code Pro',monospace;counter-reset:l;display:none}.pane.on{display:block}
.pane .l{display:block;white-space:pre-wrap;padding-left:64px;text-indent:-64px;min-height:1.6em}.pane .l::before{counter-increment:l;content:counter(l);display:inline-block;width:48px;text-align:right;margin-right:16px;color:#495162;text-indent:0}
.pane .l:hover{background:#2c313a}.pane.typing .l{visibility:hidden}.pane.typing .l.v{visibility:visible}
.l.cur::after{content:"";display:inline-block;width:2px;height:1.1em;background:#e5c07b;vertical-align:middle;margin-left:2px;animation:bk 1s steps(1) infinite}@keyframes bk{50%{opacity:0}}
i{font-style:normal}.k{color:#c678dd}.v{color:#e06c75}.s{color:#98c379;text-decoration:none}a.s:hover{text-decoration:underline}.n{color:#d19a66}.c{color:#7f848e;font-style:italic}.h{color:#61afef;font-weight:700}
.mini{position:absolute;right:14px;top:6px;width:90px;bottom:6px;background:repeating-linear-gradient(#ffffff10 0 2px,transparent 2px 5px);opacity:.6;mask:linear-gradient(90deg,#000 60%,transparent)}
.term{background:#1b1d23;border-top:1px solid #111;display:flex;flex-direction:column;min-height:0}.th{display:flex;gap:20px;padding:6px 16px;font-size:11px;color:#7f8491}.th b{color:#c8ccd4;border-bottom:1px solid #e5c07b}.th em{font-style:normal;background:#2c313a;border-radius:10px;padding:0 6px}
#tm{margin:0;padding:4px 16px;overflow:auto;font:13px/1.5 'Source Code Pro';color:#98c379;flex:1}
.sb{grid-column:1/-1;background:#e5c07b;color:#1b1d23;display:flex;gap:16px;align-items:center;padding:0 12px;font-size:12px;white-space:nowrap;overflow:hidden}.sb .sp{flex:1}
@media(max-width:800px){.ide{grid-template-columns:1fr;grid-template-rows:34px auto 1fr 24px;height:auto;min-height:100vh}.act,.tree{display:none}.ed{grid-template-rows:36px 24px 70vh 160px}.pane{padding-right:10px;font-size:12px}.pane .l{padding-left:40px;text-indent:-40px}.pane .l::before{width:28px;margin-right:12px}.mini{display:none}}
html.thumb .pane.typing .l{visibility:visible}
"""
    js = r"""
var P=$$('.pane'),B=$$('[data-t]'),names=['profile.ts','experience.ts','skills.yml','EDUCATION.md','contact.json'],langs=['TypeScript','TypeScript','YAML','Markdown','JSON'],seen={};
function typeP(k){var pn=P[k];if(seen[k]||CALM){seen[k]=1;return}seen[k]=1;var L=$$('.l',pn);pn.classList.add('typing');var i=0;(function step(){if(i>0)L[i-1].classList.remove('cur');if(i>=L.length){pn.classList.remove('typing');return}L[i].classList.add('v','cur');i++;setTimeout(step,i<4?120:45)})()}
function show(k){P.forEach(function(x,j){x.classList.toggle('on',j==k)});B.forEach(function(b){b.classList.toggle('on',b.dataset.t==k)});$('#cr').textContent=names[k];$('#lang').textContent=langs[k];typeP(k)}
B.forEach(function(b){b.onclick=function(){show(+b.dataset.t)}});show(0);
var tm=$('#tm'),cmds=['$ npm run build:cv','> compiling profile.ts ... ok','> bundling experience ('+window.CV.exp.length+' roles) ... ok','> linting skills.yml ... 0 problems','✓ Built in 0.42s — candidate ready for review','$ npm run hire','> opening '+window.CV.email+' ...'],ci=0;
(function nx(){if(ci>=cmds.length)return;tm.textContent+=cmds[ci++]+'\n';tm.scrollTop=1e9;setTimeout(nx,CALM?0:700)})();
var auto=CALM?0:setInterval(function(){var k=(+$('.pane.on').dataset.p+1)%P.length;show(k);if(k===P.length-1)clearInterval(auto)},6500);B.forEach(function(b){b.addEventListener('click',function(){clearInterval(auto)})});
"""
    return dict(title="Code Editor", fonts=["Source Code Pro:wght@400;600", "Noto Sans:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 75 ─────────────────────────────────────────── Spreadsheet
def c75(p):
    X = ex(p)
    rows = [("A", "NAME", p["name"]), ("A", "TITLE", p["title"]), ("A", "LOCATION", p["location"]), ("A", "EXPERIENCE (YRS)", str(yrs(p))), ("A", "SUMMARY", p["summary"])]
    cols = "ABCDEFG"
    def cell(r, c, v, cls=""):
        return f'<td class="{cls}" data-a="{cols[c]}{r}">{v}</td>'
    tr = []
    r = 1
    tr.append(f'<tr class="hdr"><th>{r}</th>' + "".join(cell(r, c, h, "h") for c, h in enumerate(["Field", "Value", "", "", "", "", ""])) + "</tr>"); r += 1
    for _, k, v in rows:
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,e(k),"b")}<td colspan="6" class="wrap" data-a="B{r}">{e(v)}</td></tr>'); r += 1
    tr.append(f'<tr class="sec"><th>{r}</th><td colspan="7" data-a="A{r}">▼ EXPERIENCE</td></tr>'); r += 1
    tr.append(f'<tr class="hdr"><th>{r}</th>' + "".join(cell(r, c, h, "h") for c, h in enumerate(["Company", "Role", "Start", "End", "Years", "Location", "Highlights"])) + "</tr>"); r += 1
    r0 = r
    for x in X:
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,e(x["co"]),"b")}{cell(r,1,e(x["role"]))}{cell(r,2,x["y0"],"num")}{cell(r,3,x["y1"],"num")}<td class="num f" data-a="E{r}" data-f="=D{r}-C{r}">{x["y1"]-x["y0"]}</td>{cell(r,5,e(x["loc"]))}<td class="wrap" data-a="G{r}">{"<br>".join("• "+e(q) for q in x["pts"])}</td></tr>'); r += 1
    tr.append(f'<tr class="tot"><th>{r}</th><td colspan="4" data-a="A{r}">TOTAL YEARS</td><td class="num f" data-a="E{r}" data-f="=SUM(E{r0}:E{r-1})">{sum(x["y1"]-x["y0"] for x in X)}</td><td colspan="2"></td></tr>'); r += 1
    tr.append(f'<tr class="sec"><th>{r}</th><td colspan="7" data-a="A{r}">▼ SKILLS</td></tr>'); r += 1
    s0 = r
    for n, v in p["skills"]:
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,e(n),"b")}<td class="num" data-a="B{r}">{v}</td><td colspan="5" data-a="C{r}"><span class="db" style="--v:{v}%"></span></td></tr>'); r += 1
    tr.append(f'<tr class="tot"><th>{r}</th><td data-a="A{r}">AVERAGE</td><td class="num f" data-a="B{r}" data-f="=AVERAGE(B{s0}:B{r-1})">{sum(v for _,v in p["skills"])/len(p["skills"]):.1f}</td><td colspan="5"></td></tr>'); r += 1
    tr.append(f'<tr class="sec"><th>{r}</th><td colspan="7" data-a="A{r}">▼ EDUCATION & CERTIFICATIONS</td></tr>'); r += 1
    for x in ed(p):
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,e(x["deg"]),"b")}{cell(r,1,e(x["sch"]))}<td colspan="2" data-a="C{r}">{e(x["dates"])}</td><td colspan="3" data-a="E{r}">{e(x["note"])}</td></tr>'); r += 1
    for a, b in p["certs"]:
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,"✔ "+e(a),"b")}<td class="num" data-a="B{r}">{b}</td><td colspan="5"></td></tr>'); r += 1
    tr.append(f'<tr class="sec"><th>{r}</th><td colspan="7" data-a="A{r}">▼ CONTACT</td></tr>'); r += 1
    for i, l, h in contacts(p):
        tr.append(f'<tr class="rw"><th>{r}</th>{cell(r,0,i.upper(),"b")}<td colspan="6" data-a="B{r}"><a href="{h}">{e(l)}</a></td></tr>'); r += 1
    for k in range(4):
        tr.append(f'<tr><th>{r}</th>' + "".join(f"<td></td>" for _ in range(7)) + "</tr>"); r += 1
    sheets = ["CV", "Experience", "Skills", "Contact"]
    body = f"""<div class="xl"><div class="rib"><div class="app"><b>⊞</b> {e(first(p))}_CV.xlsx <span>— Saved</span></div><div class="menu"><span>File</span><span class="on">Home</span><span>Insert</span><span>Formulas</span><span>Data</span><span>View</span></div>
<div class="tools"><span class="g"><b>B</b><i>I</i><u>U</u></span><span class="g">≡ ≡ ≡</span><span class="g">$ % ,0</span><span class="g">▦ Conditional formatting</span><span class="g">Σ AutoSum</span><a class="g hire" href="mailto:{e(p['email'])}">✉ Share</a></div></div>
<div class="fx"><span id="nb">A1</span><b>fx</b><span id="fv">Field</span></div>
<div class="gridw"><table class="sh"><thead><tr><th class="corner"></th>{''.join(f'<th>{c}</th>' for c in cols)}</tr></thead><tbody>{''.join(tr)}</tbody></table></div>
<div class="tabs">{''.join(f'<span class="{"on" if k==0 else ""}">{s}</span>' for k,s in enumerate(sheets))}<span>+</span><em class="st">Ready · Average: <b>{sum(v for _,v in p['skills'])/len(p['skills']):.1f}</b> · Count: {len(p['skills'])}</em></div></div>"""
    css = r"""
body{background:#f3f3f3;color:#222;font:13px/1.4 'Arimo',sans-serif;overflow-x:clip}
.rib{background:#1d6f42;color:#fff}.app{padding:8px 16px;font-size:14px}.app span{opacity:.7}.menu{display:flex;gap:4px;padding:0 10px}.menu span{padding:6px 12px}.menu .on{background:#f3f3f3;color:#1d6f42;border-radius:4px 4px 0 0;font-weight:700}
.tools{background:#f3f3f3;color:#333;display:flex;gap:4px;padding:8px 10px;border-bottom:1px solid #d4d4d4;flex-wrap:wrap}.tools .g{padding:4px 12px;border-right:1px solid #d4d4d4;display:flex;gap:8px}.hire{background:#1d6f42;color:#fff!important;border-radius:4px;text-decoration:none;border:0!important}
.fx{display:flex;align-items:center;gap:10px;background:#fff;border-bottom:1px solid #d4d4d4;padding:4px 8px;font-family:'Inconsolata',monospace;font-size:14px}#nb{width:70px;border-right:1px solid #d4d4d4}.fx b{color:#888;font-style:italic}#fv{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gridw{overflow:auto;background:#fff;max-height:calc(100vh - 170px);min-height:500px}
.sh{border-collapse:collapse;min-width:1100px;width:100%;table-layout:fixed}.sh th{background:#f0f0f0;color:#555;font-weight:400;border:1px solid #d4d4d4;position:sticky;z-index:1;font-size:12px}.sh thead th{top:0;height:22px}.sh tbody th{left:0;width:44px}.corner{width:44px;left:0;z-index:2!important}
.sh thead th:nth-child(2){width:200px}.sh thead th:nth-child(3){width:220px}.sh thead th:nth-child(8){width:auto}
td{border:1px solid #e1e1e1;padding:4px 6px;height:22px;vertical-align:top;cursor:cell;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}td.wrap{white-space:normal}
td.b{font-weight:700}td.h{background:#e2efda;font-weight:700;color:#1d6f42}.num{text-align:right;font-family:'Inconsolata',monospace;font-size:14px}.f{color:#0b57d0}
.sec td{background:#1d6f42;color:#fff;font-weight:700;letter-spacing:.06em}.tot td{border-top:2px double #1d6f42;font-weight:700;background:#f7fbf5}
td.sel{outline:2px solid #1d6f42;outline-offset:-2px;background:#e8f2ec}
.db{display:block;height:14px;width:var(--v);background:linear-gradient(90deg,#63be7b,#c6e9cf);border:1px solid #63be7b;transform-origin:left;transition:transform 1s}.js .db{animation:db 1.2s 1s both}@keyframes db{from{transform:scaleX(0)}}
td a{color:#0b57d0}
.tabs{display:flex;gap:2px;background:#e8e8e8;border-top:1px solid #d4d4d4;padding:0 10px;align-items:center;position:sticky;bottom:0}.tabs span{padding:6px 16px;color:#555}.tabs .on{background:#fff;color:#1d6f42;font-weight:700;border-bottom:3px solid #1d6f42}.st{margin-left:auto;font-style:normal;color:#555;white-space:nowrap}
.js .rw{animation:rw .5s both}@keyframes rw{from{opacity:0;transform:translateX(-12px)}}.rw:nth-child(1){animation-delay:40ms}.rw:nth-child(2){animation-delay:80ms}.rw:nth-child(3){animation-delay:120ms}.rw:nth-child(4){animation-delay:160ms}.rw:nth-child(5){animation-delay:200ms}.rw:nth-child(6){animation-delay:240ms}.rw:nth-child(7){animation-delay:280ms}.rw:nth-child(8){animation-delay:320ms}.rw:nth-child(9){animation-delay:360ms}.rw:nth-child(10){animation-delay:400ms}.rw:nth-child(11){animation-delay:440ms}.rw:nth-child(12){animation-delay:480ms}.rw:nth-child(13){animation-delay:520ms}.rw:nth-child(14){animation-delay:560ms}.rw:nth-child(15){animation-delay:600ms}.rw:nth-child(16){animation-delay:640ms}.rw:nth-child(17){animation-delay:680ms}.rw:nth-child(18){animation-delay:720ms}.rw:nth-child(19){animation-delay:760ms}.rw:nth-child(20){animation-delay:800ms}.rw:nth-child(21){animation-delay:840ms}.rw:nth-child(22){animation-delay:880ms}.rw:nth-child(23){animation-delay:920ms}.rw:nth-child(24){animation-delay:960ms}.rw:nth-child(25){animation-delay:1000ms}.rw:nth-child(26){animation-delay:1040ms}.rw:nth-child(27){animation-delay:1080ms}.rw:nth-child(28){animation-delay:1120ms}.rw:nth-child(29){animation-delay:1160ms}.rw:nth-child(30){animation-delay:1200ms}.rw:nth-child(31){animation-delay:1240ms}.rw:nth-child(32){animation-delay:1280ms}.rw:nth-child(33){animation-delay:1320ms}.rw:nth-child(34){animation-delay:1360ms}.rw:nth-child(35){animation-delay:1400ms}.rw:nth-child(36){animation-delay:1440ms}.rw:nth-child(37){animation-delay:1480ms}.rw:nth-child(38){animation-delay:1520ms}.rw:nth-child(39){animation-delay:1560ms}.rw:nth-child(40){animation-delay:1600ms}.rw:nth-child(41){animation-delay:1640ms}.rw:nth-child(42){animation-delay:1680ms}.rw:nth-child(43){animation-delay:1720ms}.rw:nth-child(44){animation-delay:1760ms}.rw:nth-child(45){animation-delay:1800ms}.rw:nth-child(46){animation-delay:1840ms}.rw:nth-child(47){animation-delay:1880ms}.rw:nth-child(48){animation-delay:1920ms}.rw:nth-child(49){animation-delay:1960ms}
@media(max-width:700px){.menu span:nth-child(n+4){display:none}.st{display:none}}
"""
    js = r"""
var sel=null;function pick(td){if(sel)sel.classList.remove('sel');sel=td;td.classList.add('sel');$('#nb').textContent=td.dataset.a||'';$('#fv').textContent=td.dataset.f||td.textContent}
$$('td[data-a]').forEach(function(td){td.addEventListener('click',function(){pick(td)})});var first=$('td[data-a]');if(first)pick(first);
if(!CALM){var all=$$('td[data-a]'),i=0;var iv=setInterval(function(){i=(i+1)%Math.min(all.length,40);pick(all[i])},900);$('.gridw').addEventListener('pointerdown',function(){clearInterval(iv)})}
"""
    return dict(title="Spreadsheet", fonts=["Arimo:wght@400;700", "Inconsolata:wght@400;600"], vars={}, css=css, body=body, js=js)


# 76 ─────────────────────────────────────────── Kanban board
def c76(p):
    X = ex(p)
    cols = [("📥 Backlog", "#e2e8f0", [("Interests", " · ".join(e(i) for i in p["interests"]), "fun"), ("Languages", " · ".join(f"{e(n)} {'●'*l}" for n, l in p["languages"]), "lang")]),
            ("🛠 In progress", "#fef3c7", [(f"{e(X[0]['role'])} @ {e(X[0]['co'])}", "<ul>" + "".join(f"<li>{e(q)}</li>" for q in X[0]["pts"]) + "</ul>", "now")] + [(f"Learning: {e(p['skills'][-1][0])}", "Always levelling up", "skill")]),
            ("👀 Review", "#e0e7ff", [(e(a), e(b), "proj") for a, b in p["projects"]]),
            ("✅ Done", "#dcfce7", [(f"{e(x['role'])} @ {e(x['co'])}", f"<small>{e(x['dates'])} · {e(x['loc'])}</small><ul>" + "".join(f"<li>{e(q)}</li>" for q in x["pts"]) + "</ul>", "job") for x in X[1:]] +
             [(f"🎓 {e(x['deg'])}", f"{e(x['sch'])} · {e(x['dates'])} · {e(x['note'])}", "edu") for x in ed(p)] + [(f"🏅 {e(a)}", str(b), "cert") for a, b in p["certs"]])]
    tg = {"fun": ("#f472b6", "Personal"), "lang": ("#38bdf8", "Languages"), "now": ("#f59e0b", "Current role"), "skill": ("#a78bfa", "Growth"), "proj": ("#6366f1", "Project"), "job": ("#22c55e", "Experience"), "edu": ("#0ea5e9", "Education"), "cert": ("#eab308", "Certified")}
    def card(t, d, kind, k):
        c, l = tg[kind]
        return f'<div class="kc" draggable="true" style="--t:{c}" data-r="{k*60}"><span class="tag">{l}</span><h4>{t}</h4><div class="kd">{d}</div><footer><span class="av">{e(ini(p))}</span><span>💬 {k%3+1}</span><span>📎 {k%2+1}</span></footer></div>'
    board = "".join(f'<section class="col" style="--b:{b}"><h3>{t} <em>{len(cs)}</em></h3><div class="drop">{"".join(card(a,b2,kd,k) for k,(a,b2,kd) in enumerate(cs))}</div><button class="add">+ Add a card</button></section>' for t, b, cs in cols)
    sk = "".join(f'<div class="sp"><span>{e(n)}</span><div class="pt">{"".join("<i class=on></i>" if j < v//20 else "<i></i>" for j in range(5))}</div><b>{v}</b></div>' for n, v in p["skills"])
    body = f"""<header class="top"><div class="ws"><b>{e(ini(p))}</b><div><h1>{e(p['name'])} — Career Board</h1><p>{e(p['title'])} · {e(p['location'])} · {yrs(p)} yrs</p></div></div><div class="ppl"><span class="av">{e(ini(p))}</span><span class="av b">HR</span><span class="av c">+</span><a href="mailto:{e(p['email'])}">Invite to team</a></div></header>
<div class="sprint"><div class="goal"><small>SPRINT GOAL</small><p>{e(p['summary'])}</p></div><div class="burn"><small>SKILL POINTS</small>{sk}</div></div>
<main class="board" id="bd">{board}<section class="col ct" style="--b:#fde2e4"><h3>📞 Contact <em>5</em></h3><div class="drop">{''.join(f'<a class="kc" href="{h}" style="--t:#ef4444">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></section></main>
<p class="hint">Tip: drag cards between columns ✋</p>"""
    css = r"""
body{background:linear-gradient(135deg,#6d28d9,#db2777);color:#1f2937;font:14px/1.5 'Schibsted Grotesk',sans-serif;overflow-x:clip;min-height:100vh}
.top{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:18px 24px;color:#fff;flex-wrap:wrap;background:#0002}
.ws{display:flex;gap:14px;align-items:center}.ws>b{width:48px;height:48px;border-radius:12px;background:#fff;color:#6d28d9;display:grid;place-items:center;font-size:1.2rem}h1{font:700 1.4rem 'Schibsted Grotesk';margin:0}.ws p{margin:0;opacity:.85}
.ppl{display:flex;align-items:center}.av{width:30px;height:30px;border-radius:50%;background:#f59e0b;color:#fff;display:inline-grid;place-items:center;font-size:11px;font-weight:700;border:2px solid #fff;margin-left:-6px}.av.b{background:#0ea5e9}.av.c{background:#fff3;color:#fff}
.ppl a{margin-left:12px;background:#fff;color:#6d28d9;padding:8px 14px;border-radius:8px;text-decoration:none;font-weight:700}
.sprint{display:grid;grid-template-columns:1.2fr 1fr;gap:16px;padding:16px 24px}.goal,.burn{background:#ffffffee;border-radius:14px;padding:16px}small{font-size:11px;letter-spacing:.1em;color:#6b7280;font-weight:700}.goal p{font:400 1.3rem/1.4 'Caveat Brush',cursive;margin:6px 0 0;color:#4c1d95}
.sp{display:grid;grid-template-columns:1fr auto 30px;gap:10px;align-items:center;padding:3px 0}.pt{display:flex;gap:3px}.pt i{width:16px;height:16px;border-radius:4px;background:#e5e7eb;transition:background .3s,transform .3s}.pt i.on{background:#8b5cf6}.js .burn:not(.lit) .pt i.on{background:#e5e7eb;transform:scale(.6)}
.sp b{text-align:right;color:#6b7280}
.board{display:flex;gap:16px;padding:8px 24px 30px;overflow-x:auto;align-items:flex-start}
.col{background:#f1f2f6;border-radius:14px;padding:12px;width:300px;flex:none;border-top:5px solid var(--b)}.col h3{margin:4px 6px 12px;font-size:15px;display:flex;justify-content:space-between}.col h3 em{font-style:normal;background:var(--b);border-radius:10px;padding:0 8px;font-size:12px}
.drop{display:grid;gap:10px;min-height:60px;border-radius:10px;transition:background .2s}.drop.ov{background:#ddd6fe}
.kc{background:#fff;border-radius:10px;padding:12px;box-shadow:0 1px 3px #0000001f;cursor:grab;border-left:4px solid var(--t);transition:transform .2s,box-shadow .2s;text-decoration:none;display:block;overflow-wrap:anywhere}.kc:hover{transform:translateY(-2px) rotate(-.5deg);box-shadow:0 8px 16px #0002}.kc.dg{opacity:.4}
a.kc{display:flex;gap:8px;align-items:center}
.tag{display:inline-block;background:var(--t);color:#fff;font-size:10px;font-weight:700;padding:1px 8px;border-radius:10px;margin-bottom:6px}.kc h4{margin:0 0 4px;font-size:14px}.kd{color:#4b5563;font-size:13px}.kd ul{margin:4px 0 0;padding-left:16px}
.kc footer{display:flex;gap:10px;align-items:center;margin-top:8px;font-size:11px;color:#9ca3af}.kc footer .av{width:22px;height:22px;font-size:9px;margin:0}
.add{background:none;border:0;color:#6b7280;padding:10px 6px 2px;cursor:pointer;font:600 13px 'Schibsted Grotesk'}
.hint{color:#fffc;text-align:center;font:1.2rem 'Caveat Brush'}
.js [data-r]{transition:opacity .5s,transform .5s cubic-bezier(.3,1.4,.5,1)}.js [data-r]:not(.in){opacity:0;transform:translateY(-16px) rotate(-3deg)}
@media(max-width:760px){.sprint{grid-template-columns:1fr;padding:12px}.board{flex-direction:column;align-items:stretch;padding:8px 12px 30px}.col{width:auto}}
"""
    js = r"""
var dg=null;$$('.kc').forEach(function(c){c.addEventListener('dragstart',function(){dg=c;c.classList.add('dg')});c.addEventListener('dragend',function(){c.classList.remove('dg');$$('.drop').forEach(function(d){d.classList.remove('ov')});upd()})});
$$('.drop').forEach(function(d){d.addEventListener('dragover',function(ev){ev.preventDefault();d.classList.add('ov')});d.addEventListener('dragleave',function(){d.classList.remove('ov')});d.addEventListener('drop',function(ev){ev.preventDefault();if(dg)d.appendChild(dg)})});
function upd(){$$('.col').forEach(function(c){$('h3 em',c).textContent=$$('.kc',c).length})}
onView($('.burn'),function(){$('.burn').classList.add('lit')});
$$('.add').forEach(function(b){b.onclick=function(){var d=document.createElement('div');d.className='kc';d.style.setProperty('--t','#8b5cf6');d.innerHTML='<span class="tag">You</span><h4>Interview '+window.CV.name.split(' ')[0]+' 🎉</h4>';b.previousElementSibling.appendChild(d);upd()}});
"""
    return dict(title="Kanban Board", fonts=["Schibsted Grotesk:wght@400;600;700", "Caveat Brush"], vars={}, css=css, body=body, js=js)


# 77 ─────────────────────────────────────────── Calendar
def c77(p):
    X = ex(p)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    ev = []
    for k, x in enumerate(X):
        ev.append((k % 5, 9 + k * 2, 2, f"{e(x['role'])}", f"{e(x['co'])} · {e(x['dates'])}", "<ul>" + "".join(f"<li>{e(q)}</li>" for q in x["pts"]) + "</ul>", ["#7c3aed", "#0891b2", "#ea580c", "#16a34a"][k % 4]))
    for k, x in enumerate(ed(p)):
        ev.append((3 + k % 2, 14 + k * 2, 2, f"🎓 {e(x['deg'])}", f"{e(x['sch'])} · {e(x['dates'])}", e(x["note"]), "#db2777"))
    for k, (a, b) in enumerate(p["projects"]):
        ev.append((1 + k * 2, 15, 1, f"🚀 {e(a)}", "Side project", e(b), "#ca8a04"))
    ev.append((5, 10, 2, "🌿 " + " / ".join(e(i) for i in p["interests"][:2]), "Weekend", " · ".join(e(i) for i in p["interests"]), "#65a30d"))
    ev.append((6, 11, 2, "🌍 Languages", "Practice", " · ".join(e(n) for n, _ in p["languages"]), "#0284c7"))
    ev.append((4, 17, 1, "☎️ Call with you?", "Let's talk!", f"<a href='mailto:{e(p['email'])}'>{e(p['email'])}</a>", "#dc2626"))
    evs = "".join(f'<button class="ev" style="--d:{d};--h:{h};--l:{l};--c:{c}" data-k="{k}" style="animation-delay:{k*90}ms"><b>{t}</b><small>{s}</small></button>' for k, (d, h, l, t, s, _, c) in enumerate(ev))
    det = json.dumps([[t, s, d2, c] for (_, _, _, t, s, d2, c) in ev]).replace("</", "<\\/")
    mini = "".join(f'<span class="{"t" if i==11 else ""}">{i if i>0 else ""}</span>' for i in range(-2, 31))
    body = f"""<div class="cal"><aside class="sd"><button class="new">＋ Create</button><div class="mini"><b>{e(first(p))}'s Career</b><div class="mg">{''.join(f'<em>{d[0]}</em>' for d in days)}{mini}</div></div>
<div class="me"><span>{e(ini(p))}</span><h2>{e(p['name'])}</h2><p>{e(p['title'])}<br>{e(p['location'])}</p><p class="sum">{e(p['summary'])}</p></div>
<h3>My calendars</h3>{''.join(f'<label><i style="background:{c}"></i>{t}</label>' for t,c in [('Work','#7c3aed'),('Education','#db2777'),('Projects','#ca8a04'),('Personal','#65a30d')])}
<h3>Skills availability</h3>{''.join(f'<div class="av"><span>{e(n)}</span><i style="--v:{v}%"></i></div>' for n,v in p['skills'])}</aside>
<main class="wk"><header class="wh"><button>Today</button><button>‹</button><button>›</button><h1>Week of Opportunity</h1><div class="vw"><span>Day</span><span class="on">Week</span><span>Month</span></div></header>
<div class="grid"><div class="dh"><span></span>{''.join(f'<span class="{"td" if i==3 else ""}">{d}<b>{i+8}</b></span>' for i,d in enumerate(days))}</div>
<div class="body"><div class="hrs">{''.join(f'<span>{h%12 or 12}{"am" if h<12 else "pm"}</span>' for h in range(8,20))}</div><div class="cols">{''.join('<div class="c"></div>' for _ in days)}<div class="now" id="now"></div>{evs}</div></div></div>
<div class="ctc">{_cl(p)}</div></main></div><div class="pop" id="pop"><div class="pc"><button id="px">✕</button><i id="pcl"></i><h3 id="pt"></h3><small id="ps"></small><div id="pd"></div></div></div>
<script>window.EVD={det};</script>"""
    css = r"""
body{background:#fff;color:#1f1f1f;font:14px/1.5 'Epilogue',sans-serif;overflow-x:clip}
.cal{display:grid;grid-template-columns:280px minmax(0,1fr);min-height:100vh}
.sd{padding:16px;border-right:1px solid #eee}.new{background:#fff;border:0;box-shadow:0 1px 3px #0003,0 4px 8px #0001;border-radius:16px;padding:14px 22px;font:600 14px 'Epilogue';cursor:pointer;margin-bottom:16px}
.mini b{display:block;margin:6px 4px}.mg{display:grid;grid-template-columns:repeat(7,1fr);text-align:center;font-size:11px;gap:2px}.mg em{font-style:normal;color:#888}.mg span{padding:4px 0;border-radius:50%}.mg .t{background:#1a73e8;color:#fff}
.me{margin:16px 0;padding:14px;background:#f3f0ff;border-radius:14px}.me span{width:46px;height:46px;border-radius:50%;background:#7c3aed;color:#fff;display:grid;place-items:center;font-weight:700}.me h2{margin:8px 0 2px;font:700 1.3rem 'Young Serif',serif}.me p{margin:0;color:#555;font-size:13px}.me .sum{margin-top:8px}
.sd h3{font-size:13px;margin:16px 4px 6px}.sd label{display:flex;gap:8px;align-items:center;padding:3px 4px}.sd label i{width:14px;height:14px;border-radius:3px}
.av{display:grid;grid-template-columns:1fr 80px;gap:8px;align-items:center;font-size:12px;padding:2px 4px}.av i{height:8px;border-radius:4px;background:linear-gradient(90deg,#1a73e8 var(--v),#eee var(--v))}
.wh{display:flex;gap:8px;align-items:center;padding:12px 16px;border-bottom:1px solid #eee;flex-wrap:wrap}.wh button{background:#fff;border:1px solid #ddd;border-radius:6px;padding:6px 12px;cursor:pointer;font:500 13px 'Epilogue'}
.wh h1{font:400 1.4rem 'Young Serif';margin:0 0 0 8px;flex:1}.vw{display:flex;border:1px solid #ddd;border-radius:6px;overflow:hidden}.vw span{padding:6px 12px}.vw .on{background:#e8f0fe;color:#1a73e8}
.grid{overflow-x:auto}.dh,.body{min-width:760px}.dh{display:grid;grid-template-columns:60px repeat(7,1fr);border-bottom:1px solid #eee}.dh span{text-align:center;padding:8px;font-size:11px;color:#666;text-transform:uppercase}.dh b{display:block;font:400 1.6rem 'Epilogue';color:#1f1f1f}.dh .td{color:#1a73e8}.dh .td b{background:#1a73e8;color:#fff;border-radius:50%;width:44px;height:44px;margin:auto;line-height:44px}
.body{display:grid;grid-template-columns:60px 1fr}.hrs span{display:block;height:64px;font-size:10px;color:#888;text-align:right;padding-right:8px;transform:translateY(-6px)}
.cols{display:grid;grid-template-columns:repeat(7,1fr);position:relative;background:repeating-linear-gradient(#eee 0 1px,transparent 1px 64px)}.c{border-left:1px solid #eee;height:calc(12 * 64px)}
.ev{position:absolute;left:calc(var(--d) * 100% / 7 + 3px);width:calc(100% / 7 - 6px);top:calc((var(--h) - 8) * 64px + 2px);height:calc(var(--l) * 64px - 4px);background:var(--c);color:#fff;border:0;border-radius:8px;padding:6px 8px;text-align:left;cursor:pointer;overflow:hidden;font:12px/1.3 'Epilogue';box-shadow:0 2px 6px #0002;transition:transform .2s,box-shadow .2s}
.ev:hover{transform:scale(1.04);box-shadow:0 8px 20px #0003;z-index:3}.ev b{display:block;font-size:12px}.ev small{opacity:.9}
.now{position:absolute;left:calc(3 * 100% / 7);width:calc(100% / 7);height:2px;background:#ea4335;top:calc(var(--n,4.5) * 64px);z-index:2}.now::before{content:"";position:absolute;left:-6px;top:-5px;width:12px;height:12px;border-radius:50%;background:#ea4335}
.ctc{display:flex;flex-wrap:wrap;gap:8px;padding:16px}.ctc a{display:flex;gap:6px;align-items:center;padding:8px 14px;border:1px solid #ddd;border-radius:20px;text-decoration:none;overflow-wrap:anywhere}.ctc a:hover{background:#e8f0fe;border-color:#1a73e8}
.pop{position:fixed;inset:0;background:#0004;display:none;place-items:center;z-index:9;padding:20px}.pop.on{display:grid}.pc{background:#fff;border-radius:16px;padding:24px;max-width:440px;width:100%;position:relative;box-shadow:0 20px 50px #0004;animation:pi .3s cubic-bezier(.3,1.4,.5,1)}@keyframes pi{from{transform:scale(.8);opacity:0}}
#px{position:absolute;right:12px;top:12px;border:0;background:none;font-size:1.2rem;cursor:pointer}#pcl{display:inline-block;width:16px;height:16px;border-radius:4px}.pc h3{font:400 1.4rem 'Young Serif';margin:6px 0}.pc small{color:#666}#pd ul{padding-left:18px}
.js .ev{animation:evi .6s cubic-bezier(.3,1.4,.5,1) backwards}@keyframes evi{from{opacity:0;transform:scaleY(.3)}}
@media(max-width:860px){.cal{grid-template-columns:1fr}.sd{border:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}.mini,.new,.sd h3,.sd label{display:none}.me{grid-column:1/-1;margin:0}.av{grid-column:span 1}}
"""
    js = r"""
var pop=$('#pop');$$('.ev').forEach(function(b){b.onclick=function(){var d=window.EVD[+b.dataset.k];$('#pt').innerHTML=d[0];$('#ps').innerHTML=d[1];$('#pd').innerHTML=d[2];$('#pcl').style.background=d[3];pop.classList.add('on')}});
$('#px').onclick=function(){pop.classList.remove('on')};pop.onclick=function(ev){if(ev.target===pop)pop.classList.remove('on')};
var n=$('#now');loop(function(t){n.style.setProperty('--n',4+(t*.05)%6)});
"""
    return dict(title="Career Calendar", fonts=["Epilogue:wght@400;500;600;700", "Young Serif"], vars={}, css=css, body=body, js=js)


# 78 ─────────────────────────────────────────── Map with pins
def c78(p):
    X = ex(p)
    stops = [(x["loc"], x["role"], x["co"], x["dates"], x["pts"]) for x in reversed(X)]
    pos = [(18, 62), (38, 34), (60, 58), (80, 30), (70, 78)]
    pins = "".join(f'<button class="pin" style="--x:{pos[k][0]}%;--y:{pos[k][1]}%" data-k="{k}"><span>{k+1}</span></button>' for k in range(len(stops)))
    path = " ".join(f"{'M' if k==0 else 'L'}{pos[k][0]*10} {pos[k][1]*6}" for k in range(len(stops)))
    cards = "".join(f'<article class="st" data-k="{k}"><small>STOP {k+1} · {e(d)}</small><h3>📍 {e(l)}</h3><b>{e(r)} — {e(c)}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in pts)}</ul></article>' for k, (l, r, c, d, pts) in enumerate(stops))
    body = f"""<div class="mapapp"><aside class="pnl"><div class="srch">🔍 <span>{e(p['name'])}</span></div><div class="pr"><div class="ph">{e(ini(p))}</div><h1>{e(p['name'])}</h1><p class="ttl">{e(p['title'])}</p><p class="rate">★★★★★ <span>{yrs(p)}.0 · {yrs(p)*14} reviews</span></p>
<div class="acts"><a href="mailto:{e(p['email'])}">✉<span>Email</span></a><a href="tel:{e(p['phone'])}">✆<span>Call</span></a><a href="#route">➤<span>Route</span></a><a href="#ct">⇪<span>Share</span></a></div><p>{e(p['summary'])}</p></div>
<h2 id="route">Career route</h2><div class="stops">{cards}</div>
<h2>Skills nearby</h2>{''.join(f'<div class="sk"><span>{e(n)}</span><i style="--v:{v}%"></i><b>{v/20:.1f} ★</b></div>' for n,v in p['skills'])}
<h2>Education</h2>{''.join(f'<p>🏫 <b>{e(x["deg"])}</b><br><small>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</small></p>' for x in ed(p))}{''.join(f'<p>🏅 {e(a)} <small>({b})</small></p>' for a,b in p['certs'])}
<h2>Popular with</h2><p>{' · '.join(e(i) for i in p['interests'])}<br><small>Speaks {', '.join(e(n) for n,_ in p['languages'])}</small></p>
<h2 id="ct">Contact</h2><div class="cl">{_cl(p)}</div></aside>
<div class="map" id="map"><div class="land"></div><svg viewBox="0 0 1000 600" preserveAspectRatio="none"><path class="rt" d="{path}"/><path class="rt2" id="rt2" d="{path}"/></svg>{pins}<div class="car" id="car">🚗</div><div class="zm"><button>＋</button><button>－</button></div><div class="lbl" id="lbl"></div></div></div>"""
    css = r"""
body{background:#e8eaed;color:#202124;font:14px/1.5 'Archivo',sans-serif;overflow-x:clip;margin:0}
.mapapp{display:grid;grid-template-columns:400px 1fr;height:100vh}
.pnl{background:#fff;overflow:auto;padding:0 0 30px;box-shadow:2px 0 10px #0002;z-index:2}
.srch{margin:14px;padding:12px 18px;border-radius:30px;box-shadow:0 1px 4px #0003;color:#555}
.pr{padding:0 20px}.ph{height:160px;border-radius:14px;background:linear-gradient(135deg,#34a853,#4285f4 60%,#fbbc05);display:grid;place-items:center;font:400 4rem 'Yeseva One',serif;color:#fff}
h1{font:400 1.9rem 'Yeseva One';margin:14px 0 2px}.ttl{color:#5f6368;margin:0}.rate{color:#fbbc05;margin:4px 0}.rate span{color:#5f6368}
.acts{display:flex;justify-content:space-around;padding:12px 0;border-bottom:1px solid #eee;margin-bottom:10px}.acts a{display:flex;flex-direction:column;align-items:center;gap:4px;color:#1a73e8;text-decoration:none;font-size:1.2rem}.acts a span{font-size:12px}.acts a:hover{transform:translateY(-2px)}
.pnl h2{font:600 1.05rem 'Archivo';margin:22px 20px 10px;padding-top:14px;border-top:1px solid #eee}.pnl>p{padding:0 20px}.pnl small{color:#5f6368}
.stops{padding:0 20px;display:grid;gap:10px}.st{border:1px solid #e0e0e0;border-radius:12px;padding:12px 14px;cursor:pointer;transition:.3s}.st.on{border-color:#1a73e8;background:#e8f0fe;box-shadow:0 4px 14px #1a73e833}.st h3{margin:2px 0;font-size:1.05rem}.st small{color:#1a73e8;font-weight:700}.st ul{margin:6px 0 0;padding-left:18px;color:#444}
.sk{display:grid;grid-template-columns:1fr 90px 50px;gap:8px;align-items:center;padding:3px 20px}.sk i{height:8px;border-radius:4px;background:linear-gradient(90deg,#fbbc05 var(--v),#eee var(--v))}.sk b{font-size:12px;color:#5f6368}
.pnl>p,.cl{padding:0 20px}.cl a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #f1f1f1;text-decoration:none;overflow-wrap:anywhere}.cl a:hover{color:#1a73e8}
.map{position:relative;overflow:hidden;background:#aadaff}
.land{position:absolute;inset:-10%;background:radial-gradient(ellipse 30% 22% at 25% 55%,#c8e6c9 98%,transparent),radial-gradient(ellipse 26% 30% at 60% 45%,#dcedc8 98%,transparent),radial-gradient(ellipse 20% 18% at 82% 32%,#c8e6c9 98%,transparent),radial-gradient(ellipse 18% 14% at 72% 80%,#e6ee9c 98%,transparent),radial-gradient(ellipse 22% 16% at 38% 30%,#f1f8e9 98%,transparent);
background-color:#aadaff}.land::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,#ffffff55 0 2px,transparent 2px 120px),repeating-linear-gradient(#ffffff55 0 2px,transparent 2px 120px),repeating-linear-gradient(35deg,#ffffff77 0 4px,transparent 4px 260px)}
.map svg{position:absolute;inset:0;width:100%;height:100%}.rt{fill:none;stroke:#fff;stroke-width:10;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke}.rt2{fill:none;stroke:#1a73e8;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke;stroke-dasharray:var(--L,3000);stroke-dashoffset:calc(var(--L,3000) * (1 - var(--k,0)))}
.pin{position:absolute;left:var(--x);top:var(--y);transform:translate(-50%,-100%);background:none;border:0;cursor:pointer;width:40px;height:52px;padding:0;animation:dp .7s cubic-bezier(.3,1.6,.5,1) backwards}.pin:nth-of-type(2){animation-delay:.2s}.pin:nth-of-type(3){animation-delay:.4s}.pin:nth-of-type(4){animation-delay:.6s}.pin:nth-of-type(5){animation-delay:.8s}
@keyframes dp{from{transform:translate(-50%,-300%);opacity:0}}
.pin span{display:grid;place-items:center;width:40px;height:40px;background:#ea4335;color:#fff;font-weight:700;border-radius:50% 50% 50% 0;transform:rotate(-45deg);box-shadow:0 4px 8px #0004}.pin span{font-size:0}.pin span::after{content:attr(data-n);font-size:14px;transform:rotate(45deg)}
.pin.on span{background:#1a73e8;transform:rotate(-45deg) scale(1.2)}
.car{position:absolute;font-size:28px;transform:translate(-50%,-50%);left:var(--cx,18%);top:var(--cy,62%);filter:drop-shadow(0 3px 4px #0005);z-index:3}
.zm{position:absolute;right:16px;bottom:16px;display:grid;background:#fff;border-radius:8px;box-shadow:0 1px 4px #0003}.zm button{border:0;background:none;width:40px;height:40px;font-size:1.2rem;cursor:pointer}
.lbl{position:absolute;left:var(--lx,0);top:var(--ly,0);transform:translate(-50%,-150%);background:#fff;padding:6px 12px;border-radius:8px;box-shadow:0 2px 8px #0003;font-weight:600;white-space:nowrap;opacity:0;transition:opacity .3s;pointer-events:none}.lbl.on{opacity:1}
@media(max-width:860px){.mapapp{grid-template-columns:1fr;grid-template-rows:55vh auto;height:auto}.map{grid-row:1;position:sticky;top:0;height:55vh;z-index:1}.pnl{grid-row:2;box-shadow:0 -6px 16px #0003;border-radius:18px 18px 0 0;margin-top:-16px}}
"""
    js = r"""
$$('.pin span').forEach(function(s,i){s.dataset.n=i+1});
var rt=$('#rt2'),L=rt.getTotalLength();rt.style.setProperty('--L',L);var map=$('#map'),car=$('#car'),pins=$$('.pin'),sts=$$('.st'),lbl=$('#lbl'),cur=-1,prog=0,target=0;
function sel(k){if(k===cur)return;cur=k;pins.forEach(function(p,i){p.classList.toggle('on',i===k)});sts.forEach(function(s,i){s.classList.toggle('on',i===k)});var p=pins[k];lbl.textContent=$('h3',sts[k]).textContent;lbl.style.setProperty('--lx',p.style.getPropertyValue('--x'));lbl.style.setProperty('--ly',p.style.getPropertyValue('--y'));lbl.classList.add('on');target=k/(pins.length-1)}
pins.forEach(function(p,i){p.onclick=function(){sel(i);sts[i].scrollIntoView({behavior:'smooth',block:'center'})}});sts.forEach(function(s,i){s.onclick=function(){sel(i)}});
var pn=$('.pnl'),scr=innerWidth>860?pn:window;function onS(){var mid=innerHeight*.55,best=0,bd=1e9;sts.forEach(function(s,i){var r=s.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-mid);if(d<bd){bd=d;best=i}});sel(best)}scr.addEventListener('scroll',onS);
sel(0);loop(function(){prog+=(target-prog)*(CALM?1:.05);rt.style.setProperty('--k',prog);var pt=rt.getPointAtLength(prog*L),W=map.clientWidth,H=map.clientHeight;car.style.setProperty('--cx',pt.x/1000*100+'%');car.style.setProperty('--cy',pt.y/600*100+'%')});
if(!CALM){var demo=0,iv=setInterval(function(){demo++;if(demo>=pins.length){clearInterval(iv);return}sel(demo)},2200);scr.addEventListener('scroll',function(){clearInterval(iv)},{once:true})}
"""
    return dict(title="Career Map", fonts=["Archivo:wght@400;600", "Yeseva One"], vars={}, css=css, body=body, js=js)


# 79 ─────────────────────────────────────────── Periodic table of skills
def c79(p):
    X = ex(p)
    els = []
    cat = {"sk": ("#ff6b6b", "Skills"), "ex": ("#4ecdc4", "Experience"), "ed": ("#ffe66d", "Education"), "ce": ("#a78bfa", "Certifications"), "pr": ("#f8a5c2", "Projects"), "la": ("#74b9ff", "Languages"), "in": ("#55efc4", "Interests"), "ct": ("#fdcb6e", "Contact")}
    def sym(s):
        w = [c for c in s if c.isalpha()]
        return (w[0].upper() + (w[1].lower() if len(w) > 1 else "")) if w else "?"
    for n, v in p["skills"]:
        els.append(("sk", sym(n), n, v, f"Proficiency {v}/100"))
    for x in X:
        els.append(("ex", sym(x["co"]), x["co"], x["y1"] - x["y0"] or 1, f"{x['role']} · {x['dates']} · " + " ".join(x["pts"])))
    for x in ed(p):
        els.append(("ed", sym(x["deg"].split()[-1]), x["deg"], 4, f"{x['sch']} · {x['dates']} · {x['note']}"))
    for a, b in p["certs"]:
        els.append(("ce", sym(a), a, b, "Certified"))
    for a, b in p["projects"]:
        els.append(("pr", sym(a), a, "★", b))
    for n, l in p["languages"]:
        els.append(("la", sym(n), n, l, "Fluency " + "●" * l))
    for i in p["interests"]:
        els.append(("in", sym(i), i, "♥", "Personal interest"))
    tiles = "".join(f'<button class="el" style="--c:{cat[k][0]};--i:{j}" data-j="{j}" data-cat="{k}"><small>{j+1}</small><b>{e(s)}</b><span>{e(n)}</span><em>{e(str(v))}</em></button>' for j, (k, s, n, v, d) in enumerate(els))
    data = json.dumps([[s, n, str(v), d, cat[k][0], cat[k][1]] for (k, s, n, v, d) in els]).replace("</", "<\\/")
    leg = "".join(f'<button data-f="{k}" style="--c:{c}"><i></i>{t}</button>' for k, (c, t) in cat.items() if k != "ct")
    body = f"""<header class="hd"><div class="big el0"><small>{yrs(p)}</small><b>{e(ini(p))}</b><span>{e(p['name'])}</span><em>{e(p['title'])}</em></div><div><h1>The Periodic Table of <i>{e(first(p))}</i></h1><p>{e(p['summary'])}</p><div class="leg"><button data-f="all" class="on">All</button>{leg}</div></div></header>
<main class="tbl" id="tbl">{tiles}</main>
<section class="info" id="info"><div class="ib" id="ib"><small id="ia">1</small><b id="is">—</b></div><div><h2 id="in">Tap any element</h2><p id="id">Each element is a piece of the career. Colour = category.</p><span id="ic"></span></div></section>
<footer class="ft"><h2>Reaction: You + {e(first(p))} → 🚀</h2><div class="cl">{_cl(p)}</div></footer>
<script>window.PT={data};</script>"""
    css = r"""
body{background:#0f1020;color:#f1f2f6;font:15px/1.5 'Saira',sans-serif;overflow-x:clip}
.hd{display:grid;grid-template-columns:220px 1fr;gap:40px;align-items:center;max-width:1200px;margin:auto;padding:50px 24px 30px}
.big{aspect-ratio:1;border:3px solid #ff6b6b;border-radius:18px;padding:16px;display:flex;flex-direction:column;background:#ff6b6b14;box-shadow:0 0 50px #ff6b6b44;animation:gw 3s ease-in-out infinite}@keyframes gw{50%{box-shadow:0 0 80px #ff6b6b88}}
.big small{font-size:1.2rem}.big b{font:700 6rem/1 'Saira Condensed',sans-serif;flex:1;display:grid;place-items:center}.big span{font-weight:700}.big em{font-style:normal;font-size:12px;opacity:.7}
h1{font:700 clamp(2rem,5vw,3.8rem)/1 'Saira Condensed';margin:0 0 12px;text-transform:uppercase}h1 i{font-style:normal;color:#ff6b6b}.hd p{color:#b2b6cf;max-width:700px}
.leg{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.leg button{background:none;border:1px solid #ffffff33;color:#f1f2f6;border-radius:20px;padding:4px 12px;cursor:pointer;font:500 13px 'Saira';display:flex;gap:6px;align-items:center}.leg i{width:10px;height:10px;border-radius:50%;background:var(--c)}.leg button.on{background:#fff;color:#0f1020}
.tbl{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px;max-width:1200px;margin:auto;padding:0 24px}
.el{aspect-ratio:1;background:color-mix(in srgb,var(--c) 14%,#0f1020);border:2px solid var(--c);border-radius:10px;color:#f1f2f6;padding:6px 8px;display:flex;flex-direction:column;text-align:left;cursor:pointer;font-family:'Saira';transition:transform .25s,box-shadow .25s,opacity .3s,filter .3s;overflow:hidden;min-width:0}
.el small{font-size:11px;opacity:.7}.el b{font:700 2.2rem/1 'Saira Condensed';color:var(--c);flex:1;display:grid;place-items:center}.el span{font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.el em{font-style:normal;font-size:10px;opacity:.7}
.el:hover,.el.on{transform:scale(1.15) translateY(-4px);box-shadow:0 10px 30px color-mix(in srgb,var(--c) 60%,transparent);z-index:2;position:relative}.el.dim{opacity:.15;filter:grayscale(1)}
.js .tbl:not(.go) .el{opacity:0;transform:translateY(-40px) rotate(-10deg)}.tbl.go .el{transition-delay:calc(var(--i) * 30ms)}.tbl.go.settled .el{transition-delay:0s}
.info{position:sticky;bottom:0;max-width:1200px;margin:30px auto 0;display:grid;grid-template-columns:110px 1fr;gap:20px;align-items:center;background:#1a1c35ee;backdrop-filter:blur(10px);border:1px solid #ffffff1a;border-radius:18px 18px 0 0;padding:16px 24px;z-index:5}
.ib{aspect-ratio:1;border:3px solid var(--c,#ff6b6b);border-radius:12px;display:flex;flex-direction:column;padding:6px 10px;transition:border-color .3s}.ib b{font:700 3rem/1 'Saira Condensed';flex:1;display:grid;place-items:center;color:var(--c,#ff6b6b)}
.info h2{margin:0;font:700 1.5rem 'Saira Condensed';text-transform:uppercase}.info p{margin:4px 0;color:#b2b6cf}#ic{font-size:12px;padding:2px 10px;border-radius:10px;background:var(--c,#ff6b6b);color:#0f1020;font-weight:700}
.ft{max-width:1200px;margin:auto;padding:50px 24px 80px}.ft h2{font:700 2rem 'Saira Condensed';text-transform:uppercase}.cl{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px}.cl a{display:flex;gap:8px;align-items:center;border:2px solid #fdcb6e;border-radius:10px;padding:12px;text-decoration:none;overflow-wrap:anywhere;min-width:0}.cl a:hover{background:#fdcb6e;color:#0f1020}
@media(max-width:700px){.hd{grid-template-columns:1fr}.big{width:180px}.tbl{grid-template-columns:repeat(auto-fill,minmax(78px,1fr));padding:0 12px}.el b{font-size:1.7rem}.info{grid-template-columns:80px 1fr;padding:12px}.ib b{font-size:2rem}}
"""
    js = r"""
var T=window.PT,E=$$('.el'),tb=$('#tbl');onView(tb,function(){tb.classList.add('go');setTimeout(function(){tb.classList.add('settled')},T.length*30+800)});
function show(j){var d=T[j];E.forEach(function(x,i){x.classList.toggle('on',i===j)});var inf=$('#info');inf.style.setProperty('--c',d[4]);$('#ia').textContent=j+1;$('#is').textContent=d[0];$('#in').textContent=d[1]+' · '+d[2];$('#id').textContent=d[3];$('#ic').textContent=d[5]}
E.forEach(function(x){x.addEventListener('click',function(){show(+x.dataset.j)});x.addEventListener('mouseenter',function(){show(+x.dataset.j)})});
$$('.leg button').forEach(function(b){b.onclick=function(){$$('.leg button').forEach(function(q){q.classList.toggle('on',q===b)});var f=b.dataset.f;E.forEach(function(x){x.classList.toggle('dim',f!=='all'&&x.dataset.cat!==f)})}});
if(!CALM){var k=0,iv=setInterval(function(){show(k++%T.length)},1600);tb.addEventListener('pointerenter',function(){clearInterval(iv)})}else show(0);
"""
    return dict(title="Periodic Table", fonts=["Saira:wght@400;500;700", "Saira Condensed:wght@700"], vars={}, css=css, body=body, js=js)


# 80 ─────────────────────────────────────────── Mixing console
def c80(p):
    X = ex(p)
    ch = "".join(f'<div class="ch" style="--d:{k*80}ms"><div class="vu"><i style="--v:{v}"></i></div><div class="knob" style="--a:{v*2.7-135}deg"><i></i></div><div class="fd"><input type="range" min="0" max="100" value="{v}" aria-label="{e(n)}"><span class="cap"></span></div><b class="val">{v}</b><span class="nm">{e(n)}</span><div class="btns"><button class="m">M</button><button class="s">S</button></div></div>' for k, (n, v) in enumerate(p["skills"]))
    tracks = "".join(f'<div class="trk" data-r="{k*80}"><div class="th"><b>{e(x["co"])}</b><small>{e(x["role"])}</small></div><div class="lane"><div class="clip" style="--s:{(x["y0"]-X[-1]["y0"])/(2025-X[-1]["y0"])*100:.1f}%;--w:{max(8,(x["y1"]-x["y0"])/(2025-X[-1]["y0"])*100):.1f}%;--h:{k*70+180}"><span>{e(x["dates"])}</span><svg viewBox="0 0 100 20" preserveAspectRatio="none"><path d="{"".join(f"M{i} {10-((i*7+k*3)%9)} V{10+((i*5+k)%9)} " for i in range(0,100,2))}"/></svg></div></div><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for k, x in enumerate(X))
    body = f"""<header class="hd"><div class="brand">{e(first(p).upper())}<span>·</span>MIX-{yrs(p)*100}</div><div class="lcd"><span id="tc">00:00:00</span><span>{e(p['name'].upper())}</span><span>{e(p['title'].upper())}</span></div><button id="play" class="pl">▶ PLAY</button></header>
<section class="desk" data-r><h2>CHANNEL STRIP · SKILLS</h2><div class="chs">{ch}<div class="ch mst"><div class="vu"><i id="mvu" style="--v:80"></i></div><div class="knob" style="--a:120deg"><i></i></div><div class="fd"><input type="range" min="0" max="100" value="90" aria-label="master"><span class="cap"></span></div><b class="val">MST</b><span class="nm">MASTER</span></div></div></section>
<section class="arr"><h2>ARRANGEMENT · EXPERIENCE <small>{X[-1]['y0']} → NOW</small></h2><div class="ruler">{''.join(f'<span>{y}</span>' for y in range(X[-1]['y0'],2026,max(1,(2025-X[-1]['y0'])//6)))}</div>{tracks}<div class="ph" id="ph"></div></section>
<section class="rack"><div class="unit" data-r><h3>◉ PROFILE / LINER NOTES</h3><p>{e(p['summary'])}</p><p class="mu">{e(p['location'])} · {' · '.join(e(n) for n,_ in p['languages'])}</p></div>
<div class="unit" data-r><h3>◉ EDUCATION / FX RACK</h3>{''.join(f'<p><b>{e(x["deg"])}</b><br><small>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</small></p>' for x in ed(p))}{''.join(f'<p>◆ {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}</div>
<div class="unit" data-r><h3>◉ SIDE PROJECTS / B-SIDES</h3>{''.join(f'<p><b>{e(a)}</b><br><small>{e(b)}</small></p>' for a,b in p['projects'])}<p class="mu">{' · '.join(e(i) for i in p['interests'])}</p></div>
<div class="unit ct" data-r><h3>◉ OUTPUT / CONTACT</h3>{_cl(p)}</div></section>"""
    css = r"""
body{background:#1c1c1e;color:#d9d9d9;font:14px/1.5 'B612',sans-serif;overflow-x:clip;background-image:linear-gradient(#ffffff05 1px,transparent 1px);background-size:100% 4px}
.hd{display:flex;align-items:center;gap:20px;padding:16px 24px;background:linear-gradient(#3a3a3e,#26262a);border-bottom:2px solid #000;flex-wrap:wrap}
.brand{font:400 2rem 'Teko',sans-serif;letter-spacing:.1em;color:#ff9f1c}.brand span{color:#555;margin:0 4px}
.lcd{flex:1;min-width:240px;background:#0c1a10;border:2px solid #000;border-radius:6px;padding:6px 14px;font:400 1.3rem 'Teko';color:#4cff7a;text-shadow:0 0 8px #4cff7a99;display:flex;gap:24px;overflow:hidden;white-space:nowrap}
.pl{background:#ff9f1c;border:0;border-radius:6px;padding:10px 18px;font:400 1.3rem 'Teko';cursor:pointer;box-shadow:0 4px 0 #a45f00}.pl.on{background:#4cff7a;box-shadow:0 4px 0 #1f8f40}
h2{font:400 1.2rem 'Teko';letter-spacing:.2em;color:#888;margin:0 0 12px;display:flex;justify-content:space-between}
.desk{padding:20px 24px;background:linear-gradient(#2e2e32,#202024)}.chs{display:flex;gap:8px;overflow-x:auto;padding-bottom:10px}
.ch{flex:none;width:96px;background:linear-gradient(90deg,#2a2a2e,#38383d,#2a2a2e);border:1px solid #000;border-radius:8px;padding:10px 8px;display:flex;flex-direction:column;align-items:center;gap:10px}
.mst{background:linear-gradient(90deg,#3a2a14,#4a3618,#3a2a14)}
.vu{width:14px;height:90px;background:#0a0a0a;border-radius:3px;position:relative;overflow:hidden}.vu i{position:absolute;left:0;right:0;bottom:0;height:calc(var(--v) * 1% * var(--lv,1));background:linear-gradient(0deg,#4cff7a 0 60%,#ffe14c 60% 85%,#ff4c4c 85%);background-size:100% 90px;background-position:bottom;transition:height .08s}
.knob{width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#666,#222);box-shadow:0 3px 6px #000,inset 0 1px 1px #fff3;position:relative;transform:rotate(var(--a));transition:transform .6s cubic-bezier(.3,1.5,.5,1)}.knob i{position:absolute;left:50%;top:4px;width:3px;height:12px;background:#ff9f1c;transform:translateX(-50%);border-radius:2px}
.knob{transition-delay:var(--d,0s)}.js .desk:not(.in) .knob{transform:rotate(-135deg)}
.fd{position:relative;height:150px;width:40px;display:grid;place-items:center}.fd::before{content:"";position:absolute;top:0;bottom:0;width:4px;background:#0a0a0a;border-radius:2px;left:50%;transform:translateX(-50%)}
.fd input{writing-mode:vertical-lr;direction:rtl;width:40px;height:150px;appearance:none;-webkit-appearance:none;background:none;cursor:ns-resize;position:relative;z-index:1}
.fd input::-webkit-slider-thumb{-webkit-appearance:none;width:36px;height:22px;border-radius:3px;background:linear-gradient(#ddd,#888 45%,#222 50%,#888 55%,#ccc);box-shadow:0 3px 6px #000}.fd input::-moz-range-thumb{width:36px;height:22px;border-radius:3px;background:linear-gradient(#ddd,#888 45%,#222 50%,#888 55%,#ccc);border:0}
.val{font:400 1.4rem 'Teko';color:#ff9f1c}.nm{font-size:10px;text-align:center;line-height:1.2;height:2.4em;overflow:hidden;color:#bbb}
.btns{display:flex;gap:4px}.btns button{width:30px;height:22px;border:1px solid #000;border-radius:3px;background:#333;color:#999;font:700 11px 'B612';cursor:pointer}.btns .m.on{background:#ff4c4c;color:#fff}.btns .s.on{background:#ffe14c;color:#000}
.ch.mute .vu i{height:0}
.arr{padding:20px 24px;position:relative;background:#18181a}.ruler{display:flex;justify-content:space-between;margin-left:200px;font:400 1rem 'Teko';color:#666;border-bottom:1px solid #333}
.trk{display:grid;grid-template-columns:190px 1fr;gap:10px;padding:8px 0;border-bottom:1px solid #2a2a2a;align-items:center}.th b{display:block;color:#fff}.th small{color:#888}
.lane{height:46px;background:repeating-linear-gradient(90deg,#222 0 1px,transparent 1px 10%);position:relative;border-radius:4px}
.clip{position:absolute;left:var(--s);width:var(--w);top:3px;bottom:3px;border-radius:5px;background:hsl(var(--h) 70% 45% / .35);border:1px solid hsl(var(--h) 70% 60%);overflow:hidden;transform-origin:left;transition:transform 1s cubic-bezier(.3,1,.4,1)}.js .trk:not(.in) .clip{transform:scaleX(0)}
.clip span{position:absolute;left:6px;top:2px;font-size:10px;color:#fff}.clip svg{position:absolute;inset:14px 0 2px;width:100%;height:calc(100% - 16px)}.clip path{stroke:hsl(var(--h) 80% 70%);stroke-width:.8;fill:none;vector-effect:non-scaling-stroke}
.trk ul{grid-column:2;margin:4px 0;padding-left:18px;color:#aaa;font-size:13px}
.ph{position:absolute;top:50px;bottom:20px;left:calc(224px + (100% - 248px) * var(--ph,0));width:2px;background:#ff9f1c;box-shadow:0 0 10px #ff9f1c;pointer-events:none}
.rack{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;padding:24px}
.unit{background:linear-gradient(#2c2c30,#232326);border:1px solid #000;border-radius:6px;padding:16px 20px;position:relative}.unit::before,.unit::after{content:"";position:absolute;top:10px;width:8px;height:8px;border-radius:50%;background:radial-gradient(#777,#222)}.unit::before{left:6px}.unit::after{right:6px}
.unit h3{font:400 1.2rem 'Teko';letter-spacing:.15em;color:#ff9f1c;margin:0 0 8px}.unit small{color:#888}.mu{color:#999}
.ct a{display:flex;gap:8px;align-items:center;padding:8px 10px;margin:6px 0;background:#0c1a10;border-radius:4px;color:#4cff7a;text-decoration:none;font-size:13px;overflow-wrap:anywhere}.ct a:hover{background:#4cff7a;color:#0c1a10}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateY(20px)}
@media(max-width:700px){.ruler{margin-left:0}.trk{grid-template-columns:1fr}.trk ul{grid-column:1}.ph{display:none}}
"""
    js = r"""
var play=!CALM,t0=performance.now(),pb=$('#play');function setP(v){play=v;pb.classList.toggle('on',v);pb.textContent=v?'❚❚ PAUSE':'▶ PLAY'}setP(play);pb.onclick=function(){setP(!play)};
$$('.ch').forEach(function(c){var inp=$('input',c),k=$('.knob',c),val=$('.val',c),vu=$('.vu i',c);inp.addEventListener('input',function(){if(!c.classList.contains('mst'))val.textContent=inp.value;vu.style.setProperty('--v',inp.value);k.style.setProperty('--a',(inp.value*2.7-135)+'deg')});
var m=$('.m',c),s=$('.s',c);if(m)m.onclick=function(){m.classList.toggle('on');c.classList.toggle('mute')};if(s)s.onclick=function(){s.classList.toggle('on')}});
var VU=$$('.vu i'),tc=$('#tc'),el=0,last=performance.now();
loop(function(t){var now=performance.now(),dt=now-last;last=now;if(play)el+=dt;var s=el/1000;tc.textContent=[Math.floor(s/3600),Math.floor(s/60)%60,Math.floor(s)%60].map(function(n){return('0'+n).slice(-2)}).join(':');
VU.forEach(function(v,i){v.style.setProperty('--lv',play?(.55+.45*Math.abs(Math.sin(t*(3+i*.7)+i)*Math.sin(t*1.3+i*2))):0.0)});$('.arr').style.setProperty('--ph',play?(s/20)%1:(s/20)%1)});
"""
    return dict(title="Mixing Console", fonts=["Teko:wght@400", "B612:wght@400;700"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c71, c72, c73, c74, c75, c76, c77, c78, c79, c80]
