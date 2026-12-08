"""v5 batch C (21-30): print & editorial worlds."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 21 ─────────────────────────────────────────── Newspaper front page
def c21(p):
    X = ex(p)
    x0 = X[0]
    body = f"""<div class="press noprint"><div class="roll"></div></div><article class="paper" id="paper">
<header class="mast"><div class="ears"><div class="ear">WEATHER<br><b>☀ Bright prospects</b></div><h1>The {e(last(p))} Times</h1><div class="ear">PRICE<br><b>One interview</b></div></div>
<div class="dl"><span>VOL. {yrs(p)} · No. {abs(hash(p['name']))%900+100}</span><span>{e(p['location'].upper())} EDITION</span><span id="date"></span></div></header>
<div class="tick noprint"><div class="tk">EXTRA! EXTRA! {e(p['name'].upper())} AVAILABLE FOR HIRE ✦ {' ✦ '.join(e(n.upper()) for n,_ in p['skills'])} ✦ CALL {e(p['phone'])} ✦ </div></div>
<h2 class="head ink">{e(p['title'].upper())} {e(first(p).upper())} TAKES INDUSTRY BY STORM</h2>
<p class="deck ink">{e(p['summary'])}</p>
<div class="front"><div class="lead ink"><div class="photo"><span>{ini(p)}</span><em>Fig. 1 — {e(p['name'])}, pictured at work in {e(p['location'])}.</em></div>
<p class="byl">By Our Careers Correspondent</p><p class="dc">{e(p['name'])} has spent {yrs(p)} years building an impressive record. Most recently as {e(x0['role'])} at {e(x0['co'])}, they {e(x0['pts'][0][0].lower() + x0['pts'][0][1:])}</p>
{''.join(f'<p>{e(b)}</p>' for b in x0['pts'][1:])}<p>Colleagues describe the work as “meticulous”, and sources close to {e(first(p))} say they are open to new opportunities.</p></div>
<aside class="side ink"><h3>MARKET REPORT</h3><table>{''.join(f'<tr><td>{e(n)}</td><td class="up">▲ {v}</td></tr>' for n,v in p['skills'])}</table>
<h3>LANGUAGES</h3><p>{' · '.join(f'{e(n)} ({v}/5)' for n,v in p['languages'])}</p><h3>LEISURE</h3><p>{', '.join(e(x) for x in p['interests'])}</p></aside></div>
<div class="cols">{''.join(f'<section class="story ink"><h4>{e(x["co"].upper())}: {e(x["role"])}</h4><p class="kick">{e(x["dates"])} · {e(x["loc"])}</p>{"".join(f"<p>{e(b)}</p>" for b in x["pts"])}</section>' for x in X[1:])}
<section class="story ink"><h4>EDUCATION DESK</h4>{''.join(f'<p><b>{e(x["deg"])}</b>, {e(x["sch"])} ({e(x["dates"])}). {e(x["note"])}.</p>' for x in ed(p))}{''.join(f'<p>Also certified: <b>{e(a)}</b> ({b}).</p>' for a,b in p['certs'])}</section></div>
<div class="classi ink"><h3>CLASSIFIEDS</h3><div class="ads">{''.join(f'<a class="ad" href="{h}"><b>{["WRITE","CALL","VISIT","BROWSE","CONNECT"][k]}</b>{ic(i,16)}<span>{e(l)}</span></a>' for k,(i,l,h) in enumerate(contacts(p)))}
{''.join(f'<div class="ad"><b>PROJECT</b><span><i>{e(a)}</i> — {e(b)}</span></div>' for a,b in p['projects'])}</div></div>
<footer class="ft">Printed on recycled pixels · All the news that's fit to hire</footer></article>"""
    css = r"""
body{background:#3a3631;color:#1d1a16;font:16px/1.55 'Libre Caslon Text',serif;overflow-x:clip}
.press{height:60px;background:linear-gradient(#1d1a16,#3a3631);position:sticky;top:0;z-index:5}.roll{height:40px;margin:0 3%;background:linear-gradient(#777,#ddd 40%,#999);border-radius:20px;box-shadow:0 8px 20px #000a}
.paper{max-width:1100px;margin:-30px auto 60px;background:#f3eee2;padding:30px 44px 50px;box-shadow:0 30px 80px #000c;position:relative;background-image:radial-gradient(#0000000a 1px,transparent 1px);background-size:4px 4px}
.js .paper{animation:feed 1.8s cubic-bezier(.2,.8,.2,1)}@keyframes feed{from{transform:translateY(-70vh) scaleY(.3);transform-origin:top}}
.ears{display:grid;grid-template-columns:140px 1fr 140px;align-items:center;gap:20px}.ear{border:1px solid #1d1a16;padding:8px;font-size:11px;text-align:center;line-height:1.3}
h1{font:400 clamp(2.4rem,8vw,6.4rem)/1 'UnifrakturMaguntia',serif;text-align:center;margin:0}
.dl{display:flex;justify-content:space-between;border-top:3px double #1d1a16;border-bottom:3px double #1d1a16;padding:4px 0;font-size:12px;letter-spacing:.1em;margin-top:8px;flex-wrap:wrap;gap:6px}
.tick{background:#1d1a16;color:#f3eee2;overflow:hidden;white-space:nowrap;margin:10px 0;font:700 13px 'Old Standard TT',serif;letter-spacing:.15em}.tk{display:inline-block;padding:6px 0;animation:mq 40s linear infinite}@keyframes mq{from{transform:translateX(30%)}to{transform:translateX(-100%)}}
.head{font:700 clamp(2rem,5.6vw,4.4rem)/1 'Old Standard TT',serif;text-align:center;margin:18px 0 8px;letter-spacing:-.01em}
.deck{text-align:center;font-style:italic;font-size:1.2rem;max-width:800px;margin:0 auto 20px;border-bottom:1px solid #1d1a16;padding-bottom:16px}
.front{display:grid;grid-template-columns:2.2fr 1fr;gap:30px}
.lead{columns:2 220px;column-gap:28px;column-rule:1px solid #1d1a1644;text-align:justify;hyphens:auto}
.photo{break-inside:avoid;margin-bottom:12px;filter:grayscale(1) contrast(1.2)}.photo span{display:grid;place-items:center;aspect-ratio:4/3;background:radial-gradient(circle at 40% 35%,#aaa,#333);font:700 5rem 'Old Standard TT';color:#f3eee2;background-image:radial-gradient(circle at 40% 35%,#bbb,#222),radial-gradient(#0003 1px,transparent 1.2px);background-blend-mode:multiply;background-size:100%,5px 5px}
.photo em{display:block;font-size:12px;margin-top:4px}
.byl{font:700 12px 'Old Standard TT';letter-spacing:.15em;text-transform:uppercase}
.dc::first-letter{float:left;font:700 4.4rem/.8 'Old Standard TT';padding:6px 8px 0 0}
.side{border-left:1px solid #1d1a16;padding-left:24px}.side h3,.classi h3{font:700 14px 'Old Standard TT';letter-spacing:.2em;border-bottom:2px solid #1d1a16;margin:0 0 8px}
.side table{width:100%;font-size:14px;margin-bottom:18px}.side td{border-bottom:1px dotted #1d1a1666;padding:3px 0}.up{color:#16683a;text-align:right;font-weight:700}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px;border-top:3px double #1d1a16;margin-top:26px;padding-top:16px}
.story h4{font:700 1.3rem/1.15 'Old Standard TT';margin:0}.kick{font-style:italic;font-size:13px;margin:4px 0}.story p{text-align:justify;margin:.5em 0}
.classi{margin-top:30px;border-top:3px double #1d1a16;padding-top:12px}.ads{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}
.ad{border:1px solid #1d1a16;padding:10px;font-size:13px;text-decoration:none;display:flex;flex-direction:column;gap:4px;overflow-wrap:anywhere}.ad b{font:700 15px 'Old Standard TT';letter-spacing:.1em}.ad:hover{background:#1d1a16;color:#f3eee2}
.ft{text-align:center;font-size:12px;font-style:italic;margin-top:30px}
.ink{transition:opacity 1.2s,filter 1.2s}.js .ink:not(.in){opacity:0;filter:blur(6px) contrast(3)}
@media(max-width:760px){.paper{padding:20px}.ears{grid-template-columns:1fr}.ear{display:none}.front{grid-template-columns:1fr}.side{border:0;padding:0}}
"""
    js = r"""
$('#date').textContent=new Date().toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric'}).toUpperCase();
$$('.ink').forEach(function(x,i){onView(x,function(){setTimeout(function(){x.classList.add('in')},CALM?0:200)},.1)});
"""
    return dict(title="Newspaper", fonts=["UnifrakturMaguntia", "Old Standard TT:wght@400;700", "Libre Caslon Text:ital@0;1"], vars={}, css=css, body=body, js=js)


# 22 ─────────────────────────────────────────── Fashion magazine cover + spreads
def c22(p):
    X = ex(p)
    body = f"""<section class="cover"><div class="mast" data-text="{e(first(p).upper())}">{e(first(p).upper())}</div><div class="model"><div class="blob"></div><span>{ini(p)}</span></div>
<div class="lines l1"><b>{yrs(p)} YEARS</b> of quiet genius</div><div class="lines l2"><b>THE {e(p['title'].upper())}</b><br>everyone wants to hire</div>
<div class="lines l3">Inside: <b>{len(X)} career looks</b> that defined an era</div><div class="lines l4"><b>{e(p['skills'][0][0])}</b><br>& {len(p['skills'])-1} more obsessions</div>
<div class="issue">ISSUE {yrs(p):02d} · {e(p['location'].upper())}</div><div class="bar">▮▮▯▮▯▯▮▮▮▯▮▯▮▮</div></section>
<section class="spread"><div class="pq"><span>“</span>{e(p['summary'])}<em>— {e(p['name'])}</em></div><div class="letter"><h2>Editor's Letter</h2><p class="dropcap">{e(p['name'])} is a {e(p['title'].lower())} based in {e(p['location'])}. This issue is a portrait of their career: the roles, the craft and the details that set them apart. Turn the page.</p></div></section>
{''.join(f'<section class="look" data-r><div class="no">LOOK<br><b>{k+1:02d}</b></div><div class="lt"><small>{e(x["dates"])} · {e(x["loc"])}</small><h3>{e(x["co"])}</h3><p class="rl">{e(x["role"])}</p>{"".join(f"<p class=bp>— {e(b)}</p>" for b in x["pts"])}</div><div class="sw" style="--h:{(k*70+330)%360}"></div></section>' for k,x in enumerate(X))}
<section class="beauty"><h2 data-r>The Beauty Edit <i>· skills</i></h2><div class="pal">{''.join(f'<div class="pan" data-r="{k*70}" style="--h:{(k*31+330)%360};--v:{v}"><div class="pot"></div><b>{e(n)}</b><span>Shade {v}</span></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="credits"><div data-r><h2>Education</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])}, {e(x["dates"])}<br><i>{e(x["note"])}</i></p>' for x in ed(p))}</div>
<div data-r><h2>Accolades</h2>{''.join(f'<p><b>{e(a)}</b><br><i>{b}</i></p>' for a,b in p['certs'])}<h2>Speaks</h2><p>{' · '.join(e(n) for n,_ in p['languages'])}</p></div>
<div data-r><h2>Where to find</h2>{''.join(f'<a href="{h}">{e(l)} ↗</a>' for i,l,h in contacts(p))}<h2>Off duty</h2><p>{' · '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#f6e8e3;color:#141012;font:17px/1.6 'Jost',sans-serif;overflow-x:clip}
.cover{position:relative;height:100vh;min-height:640px;overflow:hidden;background:linear-gradient(160deg,#f2b8c6,#f6e8e3 60%)}
.mast{position:absolute;top:-2vw;left:0;right:0;text-align:center;font:900 clamp(6rem,24vw,22rem)/1 'Bodoni Moda',serif;letter-spacing:-.04em;color:#141012;z-index:1}
.js .mast{animation:ms 1.6s cubic-bezier(.2,.8,.2,1)}@keyframes ms{from{letter-spacing:.4em;opacity:0}}
.model{position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:min(56vw,520px);height:78%;z-index:2}
.blob{position:absolute;inset:0;background:linear-gradient(#c2185b,#880e4f);border-radius:50% 50% 0 0/40% 40% 0 0;animation:mb 8s ease-in-out infinite alternate}@keyframes mb{to{border-radius:42% 58% 0 0/50% 36% 0 0}}
.model span{position:absolute;inset:0;display:grid;place-items:center;font:italic 900 clamp(5rem,16vw,12rem) 'Bodoni Moda';color:#f6e8e3}
.lines{position:absolute;z-index:3;font:400 clamp(.9rem,1.5vw,1.2rem)/1.25 'Jost';max-width:230px;text-transform:uppercase;letter-spacing:.05em}.lines b{font:italic 700 1.7em/1 'Bodoni Moda';text-transform:none;display:block;color:#c2185b}
.l1{left:5vw;top:42%}.l2{right:5vw;top:38%;text-align:right}.l3{left:5vw;bottom:12%}.l4{right:5vw;bottom:16%;text-align:right}
.js .lines{animation:li 1s both}.l1{animation-delay:.6s!important}.l2{animation-delay:.8s!important}.l3{animation-delay:1s!important}.l4{animation-delay:1.2s!important}@keyframes li{from{opacity:0;transform:translateY(30px)}}
.issue{position:absolute;left:5vw;top:30%;font-size:12px;letter-spacing:.3em;z-index:3;writing-mode:vertical-rl}.bar{position:absolute;right:5vw;bottom:4%;z-index:3;font-size:22px;letter-spacing:-2px;background:#fff;padding:4px 8px}
.spread{display:grid;grid-template-columns:1.3fr 1fr;gap:60px;max-width:1200px;margin:auto;padding:120px 6vw;align-items:center}
.pq{font:italic 400 clamp(1.6rem,3.2vw,2.8rem)/1.25 'Bodoni Moda'}.pq span{font-size:5em;line-height:.5;display:block;color:#c2185b}.pq em{display:block;font:400 14px 'Jost';letter-spacing:.3em;margin-top:20px;text-transform:uppercase}
.letter h2{font:400 13px 'Jost';letter-spacing:.4em;text-transform:uppercase;border-bottom:1px solid;padding-bottom:6px}.dropcap::first-letter{float:left;font:900 5rem/.8 'Bodoni Moda';padding:6px 10px 0 0;color:#c2185b}
.look{display:grid;grid-template-columns:120px 1fr 32%;gap:40px;max-width:1200px;margin:0 auto 40px;padding:60px 6vw;border-top:1px solid #14101233;align-items:center;min-height:70vh}
.no{font-size:12px;letter-spacing:.3em}.no b{font:900 5rem/1 'Bodoni Moda';letter-spacing:0}
.lt small{letter-spacing:.3em;text-transform:uppercase;font-size:12px}.lt h3{font:900 clamp(2.4rem,5vw,4.4rem)/1 'Bodoni Moda';margin:.1em 0}.rl{font:italic 400 1.4rem 'Bodoni Moda';color:#c2185b;margin:0 0 16px}.bp{margin:6px 0}
.sw{aspect-ratio:3/4;background:linear-gradient(160deg,hsl(var(--h),70%,75%),hsl(var(--h),60%,35%));border-radius:200px 200px 0 0;position:relative;overflow:hidden}
.sw::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,transparent 0 14px,#ffffff22 14px 15px);animation:sh 6s linear infinite}@keyframes sh{to{background-position:200px 0}}
.js .look[data-r] .sw{transition:clip-path 1.4s cubic-bezier(.7,0,.2,1)}.js .look:not(.in) .sw{clip-path:inset(100% 0 0 0)}
.js .look[data-r] .lt>*{transition:opacity .8s,transform .8s}.js .look:not(.in) .lt>*{opacity:0;transform:translateY(30px)}
.beauty{max-width:1200px;margin:auto;padding:80px 6vw}.beauty h2,.credits h2{font:900 clamp(2rem,4vw,3.4rem) 'Bodoni Moda';margin:0 0 30px}.beauty h2 i{font-weight:400;color:#c2185b}
.pal{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;background:#141012;padding:30px;border-radius:20px}
.pan{text-align:center;color:#f6e8e3}.pot{aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff8,transparent 30%),hsl(var(--h),calc(var(--v) * 1%),55%);box-shadow:inset 0 -10px 20px #0005,0 0 0 6px #2a2226;transition:transform .6s cubic-bezier(.3,1.6,.5,1)}
.pan:hover .pot{transform:scale(1.08) rotate(20deg)}.pan b{display:block;margin-top:10px;font-weight:500}.pan span{font-size:12px;letter-spacing:.2em;color:#b9a9ae}
.credits{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;max-width:1200px;margin:auto;padding:80px 6vw 120px}.credits h2{font-size:1.6rem;margin:20px 0 10px}.credits a{display:block;text-decoration:none;border-bottom:1px solid #14101233;padding:6px 0;overflow-wrap:anywhere}.credits a:hover{color:#c2185b;padding-left:8px;transition:.3s}
.js [data-r]:not(.look){transition:opacity .8s,transform .8s}.js [data-r]:not(.look):not(.in){opacity:0;transform:translateY(40px)}
@media(max-width:800px){.spread,.look,.credits{grid-template-columns:1fr}.pal{grid-template-columns:repeat(2,1fr)}.lines{max-width:40vw;font-size:.75rem}.model{width:70vw;height:60%}.look{min-height:auto}}
"""
    js = r"""
addEventListener('scroll',function(){var y=scrollY;$('.mast').style.transform='translateY('+y*.4+'px)';$('.model').style.transform='translateX(-50%) translateY('+y*.15+'px)'});
"""
    return dict(title="Fashion Magazine", fonts=["Bodoni Moda:ital,opsz,wght@0,6..96,400;0,6..96,900;1,6..96,400;1,6..96,700;1,6..96,900", "Jost:wght@400;500"], vars={}, css=css, body=body, js=js)


# 23 ─────────────────────────────────────────── Comic book
def c23(p):
    X = ex(p)
    fx = ["POW!", "BAM!", "ZAP!", "WHAM!", "KAPOW!"]
    panels = "".join(f"""<div class="pn" data-r style="--c:{['#ffde59','#ff5757','#5ce1e6','#7ed957'][k%4]}"><div class="cap">{e(x['dates'])} — Meanwhile, at {e(x['co'])}…</div>
<div class="hero2"><div class="fig">{ini(p)}</div><div class="bub"><b>{e(x['role'])}!</b> {e(x['pts'][0])}</div></div><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'][1:])}</ul><div class="fx">{fx[k%5]}</div></div>""" for k, x in enumerate(X))
    pw = "".join(f'<div class="pw" data-r="{k*60}"><span>{e(n)}</span><div class="mt"><i style="--v:{v}%"></i></div><b>{v}</b></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="page"><header class="cov"><div class="burst">#{yrs(p)}</div><p class="pub">ACTION CAREERS PRESENTS</p><h1><span>THE AMAZING</span>{e(p['name'].upper())}</h1>
<div class="splash"><div class="rays"></div><div class="big">{ini(p)}</div><div class="say">Need a {e(p['title'])}?<br>Never fear!</div></div><p class="tag">{e(p['summary'])}</p></header>
<h2 class="ttl" data-r>Chapter 1: Origin Story</h2><div class="row"><div class="pn wide" data-r style="--c:#5ce1e6"><div class="cap">Long ago, in {e(p['location'])}…</div>{''.join(f'<p class="thought">🎓 {e(x["deg"])} — {e(x["sch"])} ({e(x["dates"])})</p>' for x in ed(p))}<div class="fx">ZING!</div></div></div>
<h2 class="ttl" data-r>Chapter 2: The Missions</h2><div class="grid">{panels}</div>
<h2 class="ttl" data-r>Chapter 3: Super Powers</h2><div class="pn wide pwz" data-r style="--c:#ffde59">{pw}<div class="fx">SHAZZ!</div></div>
<h2 class="ttl" data-r>Chapter 4: The Gadgets</h2><div class="grid two">{''.join(f'<div class="pn" data-r style="--c:#ff5757"><div class="cap">Gadget</div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in p['projects'])}{''.join(f'<div class="pn" data-r style="--c:#7ed957"><div class="cap">Badge of honour · {b}</div><h3>{e(a)}</h3></div>' for a,b in p['certs'])}</div>
<h2 class="ttl" data-r>To Be Continued… with You!</h2><div class="pn wide end" data-r style="--c:#ff5757"><div class="sig">{''.join(f'<a href="{h}">{ic(i,20)} {e(l)}</a>' for i,l,h in contacts(p))}</div><p class="sm">Speaks {', '.join(e(n) for n,_ in p['languages'])} · Off-duty: {', '.join(e(x) for x in p['interests'])}</p><div class="fx">THE END?</div></div></div>"""
    css = r"""
body{background:#2b59c3;color:#111;font:17px/1.45 'Comic Neue',cursive;overflow-x:clip;background-image:radial-gradient(#ffffff22 2px,transparent 2.5px);background-size:14px 14px}
.page{max-width:1100px;margin:30px auto;padding:20px;background:#fffdf4;border:6px solid #111;box-shadow:16px 16px 0 #111}
.cov{position:relative;border:5px solid #111;padding:20px;background:#ffde59;overflow:hidden}
.burst{position:absolute;top:10px;right:10px;width:110px;height:110px;background:#ff5757;color:#fff;font:400 2rem 'Bangers';display:grid;place-items:center;clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%);animation:sp 6s linear infinite;z-index:3}@keyframes sp{to{transform:rotate(1turn)}}
.pub{font:400 1.1rem 'Bangers';letter-spacing:.2em;margin:0}
h1{font:400 clamp(2.8rem,9vw,7rem)/.9 'Bangers',cursive;margin:0;color:#ff5757;-webkit-text-stroke:3px #111;text-shadow:6px 6px 0 #111;letter-spacing:.02em;position:relative;z-index:2}h1 span{display:block;font-size:.4em;color:#2b59c3;-webkit-text-stroke:2px #111;text-shadow:3px 3px 0 #111}
.splash{position:relative;height:340px;margin:10px 0;border:5px solid #111;background:#5ce1e6;overflow:hidden}
.rays{position:absolute;inset:-50%;background:repeating-conic-gradient(#ffffff88 0 8deg,transparent 8deg 16deg);animation:sp 30s linear infinite}
.big{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:200px;height:200px;border-radius:50%;background:#ff5757;border:6px solid #111;display:grid;place-items:center;font:400 5rem 'Bangers';color:#fff;-webkit-text-stroke:2px #111;box-shadow:10px 10px 0 #111}
.js .big{animation:zoom .8s cubic-bezier(.3,1.6,.5,1)}@keyframes zoom{from{transform:translate(-50%,-50%) scale(0) rotate(-40deg)}}
.say{position:absolute;right:6%;top:12%;background:#fff;border:4px solid #111;border-radius:50%;padding:22px 26px;font:700 1.1rem 'Comic Neue';text-align:center;max-width:260px}
.say::after{content:"";position:absolute;left:10%;bottom:-26px;border:16px solid transparent;border-top:26px solid #111;transform:rotate(30deg)}
.tag{background:#fff;border:4px solid #111;padding:12px 16px;margin:0;font-weight:700}
.ttl{font:400 clamp(1.8rem,4vw,2.8rem) 'Bangers';letter-spacing:.04em;background:#111;color:#ffde59;display:inline-block;padding:4px 18px;transform:skew(-8deg);margin:40px 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}.row{display:grid}
.pn{position:relative;border:5px solid #111;background:var(--c);padding:18px;background-image:radial-gradient(#0002 1.5px,transparent 2px);background-size:8px 8px;box-shadow:6px 6px 0 #111}
.pn.wide{grid-column:1/-1}.cap{background:#fffbd0;border:3px solid #111;display:inline-block;padding:2px 10px;font-weight:700;font-style:italic;margin-bottom:10px}
.hero2{display:flex;gap:12px;align-items:flex-start}.fig{flex:none;width:64px;height:64px;border-radius:50%;background:#fff;border:4px solid #111;display:grid;place-items:center;font:400 1.6rem 'Bangers'}
.bub{background:#fff;border:3px solid #111;border-radius:20px;padding:10px 14px;position:relative;font-weight:700}.bub::before{content:"";position:absolute;left:-14px;top:16px;border:8px solid transparent;border-right:14px solid #111}
.pn ul{background:#fff;border:3px solid #111;margin:12px 0 0;padding:10px 10px 10px 30px;font-size:15px}
.fx{position:absolute;right:-10px;bottom:-16px;font:400 2.4rem 'Bangers';color:#ffde59;-webkit-text-stroke:2px #111;text-shadow:4px 4px 0 #ff5757;transform:rotate(-12deg)}
.js .pn .fx{transition:transform .5s .5s cubic-bezier(.3,1.8,.5,1)}.js .pn:not(.in) .fx{transform:rotate(-12deg) scale(0)}
.thought{background:#fff;border:3px dashed #111;border-radius:30px;padding:10px 16px;font-weight:700;display:inline-block;margin:6px 8px 0 0}
.pwz{display:grid;gap:8px}.pw{display:grid;grid-template-columns:200px 1fr 40px;gap:10px;align-items:center;font-weight:700}.mt{height:22px;background:#fff;border:3px solid #111;transform:skew(-12deg)}.mt i{display:block;height:100%;width:var(--v);background:repeating-linear-gradient(-45deg,#ff5757 0 8px,#ff8a8a 8px 16px);transition:width 1s .2s cubic-bezier(.3,1.4,.5,1)}
.js .pw:not(.in) .mt i{width:0}.pw b{font:400 1.4rem 'Bangers'}
.pn h3{font:400 1.8rem 'Bangers';margin:4px 0}.sig{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}.sig a{display:flex;gap:8px;align-items:center;background:#fff;border:3px solid #111;padding:10px;text-decoration:none;font-weight:700;box-shadow:4px 4px 0 #111;overflow-wrap:anywhere}.sig a:hover{transform:rotate(-2deg);background:#ffde59}
.sm{background:#fff;border:3px solid #111;padding:8px 12px;font-weight:700}
.js [data-r]{transition:transform .5s cubic-bezier(.3,1.5,.5,1),opacity .3s}.js [data-r]:not(.in){transform:scale(.7) rotate(-4deg);opacity:0}
@media(max-width:640px){.say{display:none}.pw{grid-template-columns:1fr 40px}.mt{grid-column:1/-1;grid-row:2}}
"""
    return dict(title="Comic Book", fonts=["Bangers", "Comic Neue:wght@400;700"], vars={}, css=css, body=body, js="")


# 24 ─────────────────────────────────────────── Museum gallery with spotlight
def c24(p):
    X = ex(p)
    frames = "".join(f"""<figure class="art" data-r><div class="fr f{k%3}"><div class="cv" style="--h:{(k*83+20)%360}"><span>{x['y0']}</span></div></div>
<figcaption class="plq"><b>{e(x['co'])}</b><i>{e(x['role'])}, {e(x['dates'])}</i><small>{e(x['loc'])} · mixed media</small><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></figcaption></figure>""" for k, x in enumerate(X))
    peds = "".join(f'<div class="ped" data-r="{k*80}"><div class="sc" style="--v:{v}"><i></i></div><div class="bs"><b>{e(n)}</b><span>{v}/100</span></div></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="dark" id="dark"></div><main><header class="lobby"><p class="wing">East Wing · Permanent Collection</p><h1>{e(p['name'])}</h1><p class="sub">A Retrospective, {2026-yrs(p)}–Present</p>
<div class="audio" id="aud">🎧 Audio guide: <span id="ag">“{e(p['summary'])}”</span></div><p class="mv">Move your torch around the gallery</p></header>
<h2 class="rm" data-r>Room I — The Works</h2><div class="gal">{frames}</div>
<h2 class="rm" data-r>Room II — Sculpture Hall</h2><div class="hall">{peds}</div>
<h2 class="rm" data-r>Room III — Archive</h2><div class="arch">{''.join(f'<div class="case" data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))}{''.join(f'<div class="case" data-r><b>{e(a)}</b><em>acquired {b}</em></div>' for a,b in p['certs'])}</div>
<h2 class="rm" data-r>Gift Shop & Information</h2><div class="info" data-r>{''.join(f'<a href="{h}">{ic(i)} <span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div>
<p class="foot">Languages on tour: {' · '.join(e(n) for n,_ in p['languages'])} — Curated with love for {', '.join(e(x) for x in p['interests'])}</p></main>"""
    css = r"""
body{background:#2a2622;color:#e9e2d4;font:16px/1.6 'Karla',sans-serif;overflow-x:clip;background-image:linear-gradient(90deg,#00000018 1px,transparent 1px);background-size:120px 100%}
.dark{position:fixed;inset:0;z-index:20;pointer-events:none;background:radial-gradient(circle 280px at var(--mx,50%) var(--my,40%),transparent 0,#0b0907ee 100%);transition:background .1s}
html.thumb .dark{display:none}
main{max-width:1150px;margin:auto;padding:0 24px 100px}
.lobby{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.wing{letter-spacing:.4em;text-transform:uppercase;font-size:12px;color:#c9a96e}
h1{font:400 clamp(3rem,10vw,8rem)/1 'Gilda Display',serif;margin:.1em 0;color:#fff7e6}.sub{font:italic 1.3rem 'Gilda Display';color:#c9a96e}
.audio{max-width:640px;border:1px solid #c9a96e66;padding:14px 20px;margin-top:20px;font-size:15px;cursor:pointer}.mv{color:#8b8170;font-size:13px;letter-spacing:.2em;text-transform:uppercase}
.rm{font:400 clamp(1.8rem,4vw,2.8rem) 'Gilda Display';text-align:center;margin:130px 0 50px;color:#fff7e6}.rm::after{content:"";display:block;width:60px;height:1px;background:#c9a96e;margin:14px auto 0}
.gal{display:grid;gap:90px}
.art{display:grid;grid-template-columns:1.1fr 1fr;gap:60px;align-items:center;margin:0}.art:nth-child(even) .fr{order:2}
.fr{padding:28px;background:linear-gradient(135deg,#8a6a2c,#e7c77c 30%,#8a6a2c 50%,#d8b45e 70%,#6e5320);box-shadow:0 30px 60px #000a,inset 0 0 0 4px #00000044}
.f1{background:#111;padding:40px;box-shadow:0 30px 60px #000a,inset 0 0 0 14px #f1eadb}.f2{background:linear-gradient(#5a3a22,#3a2414);padding:22px}
.cv{aspect-ratio:4/3;background:radial-gradient(circle at 30% 30%,hsl(var(--h),70%,60%),transparent 50%),radial-gradient(circle at 70% 70%,hsl(calc(var(--h) + 120),60%,50%),transparent 55%),conic-gradient(from 45deg,hsl(var(--h),40%,25%),hsl(calc(var(--h) + 60),50%,40%),hsl(var(--h),40%,25%));display:grid;place-items:center;position:relative;overflow:hidden}
.cv::after{content:"";position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.7'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='.25'/%3E%3C/svg%3E")}
.cv span{font:400 clamp(3rem,7vw,6rem) 'Gilda Display';color:#fff;mix-blend-mode:overlay}
.plq{background:#f1eadb;color:#2a2622;padding:24px 28px;box-shadow:0 10px 30px #0008;position:relative}.plq::before{content:"";position:absolute;top:10px;left:10px;width:6px;height:6px;border-radius:50%;background:#999;box-shadow:calc(100% + 0px) 0 #999}
.plq b{font:400 1.6rem 'Gilda Display';display:block}.plq i{display:block}.plq small{color:#7a705f;letter-spacing:.1em;text-transform:uppercase;font-size:11px}.plq ul{padding-left:18px;margin:10px 0 0;font-size:15px}
.hall{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:30px;align-items:end}
.ped{text-align:center}.sc{height:calc(var(--v) * 2.2px);display:flex;justify-content:center;align-items:flex-end}
.sc i{width:60%;height:100%;background:linear-gradient(90deg,#bdb5a5,#f4efe5 40%,#a39a88);border-radius:40% 40% 6px 6px/30% 30% 6px 6px;box-shadow:0 0 40px #fff3;transform-origin:bottom;transition:transform 1.4s cubic-bezier(.2,.9,.2,1)}
.js .ped:not(.in) .sc i{transform:scaleY(0)}
.bs{background:linear-gradient(#3a342d,#24201c);padding:14px 8px;border-top:4px solid #c9a96e}.bs b{display:block;font-size:14px}.bs span{font-size:12px;color:#c9a96e}
.arch{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:24px}
.case{border:1px solid #fff3;background:linear-gradient(135deg,#ffffff10,#ffffff03);padding:24px;display:flex;flex-direction:column;box-shadow:inset 0 0 30px #fff1;backdrop-filter:blur(2px)}.case b{font:400 1.3rem 'Gilda Display'}.case em{color:#c9a96e;font-size:14px}
.info{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.info a{display:flex;align-items:center;gap:12px;padding:18px;border:1px solid #c9a96e66;text-decoration:none;transition:.3s;overflow-wrap:anywhere}.info a:hover{background:#c9a96e;color:#2a2622}
.foot{text-align:center;color:#8b8170;margin-top:60px;font-style:italic}
.js [data-r]{transition:opacity 1.2s,transform 1.2s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:760px){.art{grid-template-columns:1fr;gap:20px}.art:nth-child(even) .fr{order:0}.dark{background:radial-gradient(circle 200px at var(--mx,50%) var(--my,40%),transparent 0,#0b0907dd 100%)}}
"""
    js = r"""
var d=$('#dark');function mv(x,y){d.style.setProperty('--mx',x+'px');d.style.setProperty('--my',y+'px')}
addEventListener('pointermove',function(ev){mv(ev.clientX,ev.clientY)});
if(!CALM)loop(function(t){if(!mv.u){mv(innerWidth/2+Math.sin(t*.7)*innerWidth*.3,innerHeight*.45+Math.cos(t*.5)*innerHeight*.2)}});
addEventListener('pointermove',function(){mv.u=1},{once:true});addEventListener('touchstart',function(){mv.u=1;d.style.display='none'},{once:true});
$('#aud').onclick=function(){try{var u=new SpeechSynthesisUtterance(CV.summary);speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}};
"""
    return dict(title="Museum Retrospective", fonts=["Gilda Display", "Karla:ital,wght@0,400;0,600;1,400"], vars={}, css=css, body=body, js=js)


# 25 ─────────────────────────────────────────── Film titles & credits
def c25(p):
    X = ex(p)
    seq = [("A", e(p["location"]).upper() + " PRODUCTION"), ("", "A FILM BY"), ("BIG", e(p["name"]).upper()), ("", e(p["title"]).upper())]
    films = "".join(f"""<article class="film" data-r><div class="poster" style="--h:{(k*120+200)%360}"><span class="yr">{x['y0']}</span><b>{e(x['co'].upper())}</b><i>★★★★★</i></div><div class="syn">
<p class="gn">{e(x['dates'])} · {e(x['loc'])} · Runtime {x['n']} yrs</p><h3>{e(x['role'])}</h3>{''.join(f'<p>{e(b)}</p>' for b in x['pts'])}</div></article>""" for k, x in enumerate(X))
    cast = "".join(f'<div class="cr"><span>{e(n)}</span><i></i><b>{v}%</b></div>' for n, v in p["skills"])
    body = f"""<div class="lb t"></div><div class="lb b"></div><div class="grain"></div>
<section class="open"><div class="seq">{''.join(f'<p class="s{c}" style="--i:{k}">{t}</p>' for k,(c,t) in enumerate(seq))}</div><p class="tag">“{e(p['summary'])}”</p></section>
<section class="fl"><h2 data-r>Filmography</h2>{films}</section>
<section class="cast"><h2 data-r>Starring</h2><div class="crs" data-r>{cast}</div></section>
<section class="awards"><h2 data-r>Awards & Festivals</h2><div class="lau">{''.join(f'<div class="lr" data-r><span>❦</span><div><small>OFFICIAL SELECTION</small><b>{e(x["deg"])}</b><em>{e(x["sch"])} · {e(x["dates"])}</em></div><span class="m">❦</span></div>' for x in ed(p))}{''.join(f'<div class="lr" data-r><span>❦</span><div><small>WINNER {b}</small><b>{e(a)}</b></div><span class="m">❦</span></div>' for a,b in p['certs'])}</div></section>
<section class="roll" id="roll"><div class="rc" id="rc"><h4>DIRECTED BY</h4><p>{e(p['name'])}</p><h4>WRITTEN BY</h4><p>{e(p['name'])}</p><h4>LANGUAGES</h4>{''.join(f'<p>{e(n)}</p>' for n,_ in p['languages'])}<h4>SPECIAL THANKS</h4>{''.join(f'<p>{e(x)}</p>' for x in p['interests'])}
<h4>PROJECTS</h4>{''.join(f'<p>{e(a)}</p>' for a,b in p['projects'])}<h4>FOR BOOKINGS</h4>{''.join(f'<p><a href="{h}">{e(l)}</a></p>' for i,l,h in contacts(p))}<h4 class="fin">THE END</h4></div></section>"""
    css = r"""
body{background:#050505;color:#f1ece2;font:17px/1.6 'Crimson Pro',serif;overflow-x:clip}
.lb{position:fixed;left:0;right:0;height:7vh;background:#000;z-index:10}.lb.t{top:0}.lb.b{bottom:0}
.grain{position:fixed;inset:-50%;z-index:9;pointer-events:none;opacity:.08;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E");animation:gr .4s steps(4) infinite}
@keyframes gr{25%{transform:translate(-5%,3%)}50%{transform:translate(4%,-6%)}75%{transform:translate(-2%,5%)}}
.open{height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:radial-gradient(ellipse at center,#1d1913,#050505 70%)}
.seq{position:relative;height:40vh;width:100%;display:grid;place-items:center}
.seq p{position:absolute;margin:0;font:400 clamp(1rem,2vw,1.4rem) 'Six Caps',sans-serif;letter-spacing:.6em;font-size:clamp(1.6rem,3vw,2.4rem)}
.seq .sBIG{font-size:clamp(5rem,20vw,16rem);letter-spacing:.05em;line-height:.9;color:#f4d58d}
.js .seq p{opacity:0;animation:cr 3.2s calc(var(--i) * 2.6s) both}.js .seq p:last-child{animation:cr2 3s calc(var(--i) * 2.6s) both}
@keyframes cr{0%{opacity:0;letter-spacing:1.2em;filter:blur(8px)}20%,75%{opacity:1;filter:none}100%{opacity:0}}
@keyframes cr2{0%{opacity:0;filter:blur(8px)}30%,100%{opacity:1;filter:none}}
.js .sBIG{animation-name:cr3!important}@keyframes cr3{0%{opacity:0;transform:scale(1.3)}20%,75%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.95)}}
.tag{font-style:italic;max-width:640px;color:#b4ab99;padding:0 20px}.js .tag{animation:fd 2s 10s both}@keyframes fd{from{opacity:0}}
section{max-width:1100px;margin:auto;padding:12vh 24px}
h2{font:400 clamp(3rem,10vw,8rem)/1 'Six Caps';letter-spacing:.1em;color:#f4d58d;margin:0 0 50px;text-align:center}
.film{display:grid;grid-template-columns:260px 1fr;gap:40px;margin-bottom:70px;align-items:start}
.poster{aspect-ratio:2/3;background:linear-gradient(170deg,hsl(var(--h),60%,40%),#000 80%);display:flex;flex-direction:column;justify-content:flex-end;padding:20px;box-shadow:0 30px 60px #000;position:relative;overflow:hidden}
.poster::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#fff4,transparent 50%)}
.yr{position:absolute;top:14px;left:20px;font:400 1.4rem 'Six Caps';letter-spacing:.3em}.poster b{font:400 3rem/1 'Six Caps';letter-spacing:.05em;position:relative}.poster i{color:#f4d58d;font-style:normal;letter-spacing:.2em;position:relative}
.gn{text-transform:uppercase;letter-spacing:.2em;font-size:13px;color:#b4ab99}.syn h3{font:600 2.2rem/1.1 'Crimson Pro';margin:.1em 0 .4em}
.js .film[data-r]{transition:opacity 1s,transform 1s}.js .film:not(.in){opacity:0;transform:scale(1.06)}
.crs{max-width:700px;margin:auto}.cr{display:flex;align-items:baseline;gap:12px;font-size:1.3rem;padding:6px 0}.cr i{flex:1;border-bottom:1px dotted #f1ece255}.cr b{font:400 1.8rem 'Six Caps';letter-spacing:.1em;color:#f4d58d}
.lau{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:30px}
.lr{display:flex;align-items:center;justify-content:center;gap:10px;text-align:center}.lr>span{font-size:4rem;color:#f4d58d;line-height:1}.lr .m{transform:scaleX(-1)}
.lr small{display:block;letter-spacing:.3em;font-size:11px;color:#f4d58d}.lr b{display:block;font-size:1.2rem}.lr em{font-size:14px;color:#b4ab99}
.roll{height:100vh;overflow:hidden;position:relative;-webkit-mask:linear-gradient(transparent,#000 20%,#000 80%,transparent);mask:linear-gradient(transparent,#000 20%,#000 80%,transparent)}
.rc{text-align:center;position:absolute;left:0;right:0;top:100%;animation:up 40s linear infinite}@keyframes up{to{transform:translateY(calc(-100% - 100vh))}}
html.thumb .rc,.roll:hover .rc{animation-play-state:paused}html.thumb .rc{position:relative;top:0}html.thumb .roll{height:auto;-webkit-mask:none;mask:none}
.rc h4{letter-spacing:.4em;font:400 1.2rem 'Six Caps';color:#b4ab99;margin:40px 0 4px;font-size:1.6rem}.rc p{margin:0;font-size:1.3rem}.rc a{color:#f4d58d}.fin{font-size:5rem!important;color:#f4d58d!important;margin-top:120px!important}
.js [data-r]:not(.film){transition:opacity 1.2s}.js [data-r]:not(.film):not(.in){opacity:0}
@media(max-width:700px){.film{grid-template-columns:1fr}.poster{max-width:240px}}
"""
    return dict(title="Film Credits", fonts=["Six Caps", "Crimson Pro:ital,wght@0,400;0,600;1,400"], vars={}, css=css, body=body, js="")


# 26 ─────────────────────────────────────────── Vinyl record & sleeve
def c26(p):
    X = ex(p)
    tr = [(x["role"] + " — " + x["co"], x["dates"], x["pts"]) for x in X]
    trk = "".join(f'<li class="tk" data-k="{k}" tabindex="0"><span class="n">A{k+1}</span><div><b>{e(a)}</b><small>{e(d)}</small><p>{" · ".join(e(q) for q in b)}</p></div><span class="t">{3+k}:{(k*17+23)%60:02d}</span></li>' for k, (a, d, b) in enumerate(tr))
    trk_b = "".join(f'<li class="tk" data-k="{k+len(tr)}" tabindex="0"><span class="n">B{k+1}</span><div><b>{e(n)}</b><div class="lv"><i style="--v:{v}%"></i></div></div><span class="t">{v//20}:{v%60:02d}</span></li>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<main class="shop"><section class="hero"><div class="deck"><div class="plat"><div class="rec" id="rec"><div class="grooves"></div><div class="lab"><b>{e(first(p).upper())}</b><span>{e(p['title'])}</span><i>33⅓ RPM</i></div></div></div>
<div class="arm" id="arm"><i></i></div><button class="play" id="play">▶</button></div>
<div class="sleeve"><p class="lbl">LP · {2026-yrs(p)}–2026 · STEREO</p><h1>{e(p['name'])}</h1><h2>Greatest Hits</h2><p>{e(p['summary'])}</p><p class="np">Now playing: <b id="np">—</b></p></div></section>
<section class="sides"><div class="side" data-r><h3>Side A <em>· The Career</em></h3><ol>{trk}</ol></div><div class="side" data-r><h3>Side B <em>· The Skills</em></h3><ol>{trk_b}</ol></div></section>
<section class="liner" data-r><h3>Liner Notes</h3><div class="cols"><div><h4>Recorded at</h4>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}</div><div><h4>Certified</h4>{''.join(f'<p>💿 {e(a)} — {b}</p>' for a,b in p['certs'])}<h4>Featuring</h4><p>{' · '.join(e(n) for n,_ in p['languages'])}</p></div>
<div><h4>Booking & press</h4>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<h4>Influences</h4><p>{' · '.join(e(x) for x in p['interests'])}</p></div></div></section></main>"""
    css = r"""
body{background:#e9dcc7;color:#2b1d14;font:16px/1.6 'Work Sans',sans-serif;overflow-x:clip;background-image:repeating-linear-gradient(90deg,#00000008 0 2px,transparent 2px 9px)}
.shop{max-width:1200px;margin:auto;padding:40px 24px 80px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:center;min-height:92vh}
.deck{position:relative;aspect-ratio:1.15;background:linear-gradient(145deg,#6b4226,#3e2414);border-radius:18px;box-shadow:0 30px 60px #0007,inset 0 2px 0 #fff3;padding:6%}
.plat{width:82%;aspect-ratio:1;border-radius:50%;background:#222;box-shadow:0 0 0 8px #444,0 10px 20px #000a;display:grid;place-items:center}
.rec{width:96%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#111 0 30%,#1a1a1a 31%,#0c0c0c 100%);position:relative;display:grid;place-items:center;animation:sp 1.8s linear infinite;animation-play-state:paused}
.rec.on{animation-play-state:running}@keyframes sp{to{transform:rotate(1turn)}}
.grooves{position:absolute;inset:4%;border-radius:50%;background:repeating-radial-gradient(#0000 0 2px,#ffffff10 2px 3px);}
.grooves::after{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 20deg,transparent,#ffffff30 10deg,transparent 30deg,transparent 180deg,#ffffff20 190deg,transparent 210deg)}
.lab{width:36%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#2b1d14 0 6%,#e85d2a 7%);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff4e0;position:relative;z-index:2}
.lab b{font:400 clamp(.8rem,1.8vw,1.4rem) 'Righteous'}.lab span{font-size:clamp(.45rem,.9vw,.7rem);max-width:80%}.lab i{font-size:.6rem;font-style:normal;opacity:.8}
.arm{position:absolute;right:8%;top:8%;width:12px;height:56%;transform-origin:50% 0;transform:rotate(8deg);transition:transform 1.2s cubic-bezier(.4,1.4,.5,1)}
.arm::before{content:"";position:absolute;top:-14px;left:-14px;width:40px;height:40px;border-radius:50%;background:radial-gradient(#ddd,#888)}
.arm i{position:absolute;inset:0;background:linear-gradient(90deg,#999,#eee,#999);border-radius:6px}.arm i::after{content:"";position:absolute;bottom:-20px;left:-6px;width:24px;height:30px;background:#333;border-radius:4px}
.arm.on{transform:rotate(28deg)}
.play{position:absolute;right:6%;bottom:8%;width:60px;height:60px;border-radius:50%;border:0;background:#e85d2a;color:#fff;font-size:1.4rem;cursor:pointer;box-shadow:0 6px 0 #8a2f0e}
.play:active{transform:translateY(4px);box-shadow:0 2px 0 #8a2f0e}
.lbl{letter-spacing:.3em;font-size:12px;color:#8a5a3a}h1{font:400 clamp(2.6rem,7vw,5.6rem)/.95 'Righteous',cursive;margin:.1em 0;color:#e85d2a}h1+h2{font:italic 300 1.8rem 'Work Sans';margin:0 0 10px}
.np{background:#2b1d14;color:#f6c177;padding:10px 16px;border-radius:30px;display:inline-block}
.sides{display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:40px}
.side{background:#fff8ec;border-radius:16px;padding:28px;box-shadow:0 20px 40px -20px #0005}.side h3{font:400 2rem 'Righteous';margin:0 0 10px}.side h3 em{font:italic 300 1.1rem 'Work Sans'}
ol{list-style:none;padding:0;margin:0}.tk{display:grid;grid-template-columns:40px 1fr 50px;gap:12px;padding:12px 8px;border-bottom:1px dashed #2b1d1433;cursor:pointer;border-radius:8px;transition:.2s}
.tk:hover,.tk.on{background:#e85d2a;color:#fff}.tk .n{font:400 1.1rem 'Righteous';color:#e85d2a}.tk:hover .n,.tk.on .n{color:#fff}.tk small{display:block;opacity:.7}.tk p{margin:4px 0 0;font-size:14px;max-height:0;overflow:hidden;transition:max-height .4s}.tk:hover p,.tk.on p{max-height:240px}
.tk .t{text-align:right;font-variant-numeric:tabular-nums;opacity:.7}.lv{height:6px;background:#2b1d1422;border-radius:4px;margin-top:6px}.lv i{display:block;height:100%;width:var(--v);background:currentColor;border-radius:4px}
.liner{margin-top:40px;background:#2b1d14;color:#f3e4cc;border-radius:16px;padding:34px}.liner h3{font:400 2rem 'Righteous';color:#f6c177;margin:0 0 10px}.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:30px}.liner h4{color:#e85d2a;margin:14px 0 6px;text-transform:uppercase;letter-spacing:.15em;font-size:13px}
.liner a{display:flex;gap:8px;align-items:center;text-decoration:none;padding:3px 0;overflow-wrap:anywhere}.liner a:hover{color:#f6c177}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:translateY(50px) rotate(1deg)}
@media(max-width:820px){.hero,.sides,.cols{grid-template-columns:1fr}}
"""
    js = r"""
var rec=$('#rec'),arm=$('#arm'),on=false,ac,os=[],T=$$('.tk'),cur=-1;
function stop(){os.forEach(function(o){try{o.stop()}catch(e){}});os=[]}
function tone(k){if(!ac)return;stop();var base=[220,247,262,294,330,349,392,440][k%8];[1,1.25,1.5].forEach(function(m,i){var o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=base*m;g.gain.setValueAtTime(0,ac.currentTime);g.gain.linearRampToValueAtTime(.03,ac.currentTime+.05);g.gain.exponentialRampToValueAtTime(.0001,ac.currentTime+1.6);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+1.7);os.push(o)})}
function sel(k){cur=k;T.forEach(function(t,i){t.classList.toggle('on',i===k)});$('#np').textContent=T[k].querySelector('b').textContent;if(on)tone(k)}
function toggle(){on=!on;rec.classList.toggle('on',on);arm.classList.toggle('on',on);$('#play').textContent=on?'❚❚':'▶';if(on){try{ac=ac||new AudioContext()}catch(e){}sel(cur<0?0:cur)}else stop()}
$('#play').onclick=toggle;T.forEach(function(t,i){t.onclick=function(){if(!on)toggle();sel(i)};t.onmouseenter=function(){if(on)sel(i)}});
if(!CALM){rec.classList.add('on');arm.classList.add('on');setTimeout(function(){if(!on){rec.classList.remove('on');arm.classList.remove('on')}},4000)}
"""
    return dict(title="Vinyl Record", fonts=["Righteous", "Work Sans:ital,wght@0,300;0,400;0,600;1,300"], vars={}, css=css, body=body, js=js)


# 27 ─────────────────────────────────────────── 3D book with scroll-driven page flips
def c27(p):
    X = ex(p)
    pages = [("Prologue", f"<p class='ini'>{e(p['summary'])}</p><p class='loc'>— written in {e(p['location'])}</p>"),
             ]
    for k, x in enumerate(X):
        pages.append((f"Chapter {['I','II','III','IV','V'][k]}", f"<h3>{e(x['role'])}</h3><p class='co'>{e(x['co'])} · {e(x['dates'])}</p>" + "".join(f"<p>{e(b)}</p>" for b in x["pts"])))
    pages.append(("Appendix A · Skills", "".join(f"<div class='sk'><span>{e(n)}</span><i style='--v:{v}%'></i></div>" for n, v in p["skills"])))
    pages.append(("Appendix B · Learning", "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])}, {e(x['dates'])}. <i>{e(x['note'])}</i></p>" for x in ed(p)) + "".join(f"<p>✒ {e(a)} ({b})</p>" for a, b in p["certs"])))
    pages.append(("Epilogue · Correspondence", "".join(f"<a href='{h}'>{ic(i,16)} {e(l)}</a>" for i, l, h in contacts(p)) + f"<p class='loc'>{' · '.join(e(n) for n,_ in p['languages'])}<br>{' · '.join(e(x) for x in p['interests'])}</p>"))
    if len(pages) % 2:
        pages.append(("Fin", "<p class='fin'>❧</p>"))
    leaves = []
    for k in range(0, len(pages), 2):
        a, b = pages[k], pages[k + 1]
        leaves.append(f'<div class="leaf" style="--k:{k//2}"><div class="fc"><small>{a[0]}</small>{a[1]}<span class="pg">{k+1}</span></div><div class="bc"><small>{b[0]}</small>{b[1]}<span class="pg">{k+2}</span></div></div>')
    nL = len(leaves) + 1
    body = f"""<div class="scroller" style="height:{nL*100+100}vh"><div class="stage"><div class="book" id="book">
<div class="leaf cover" style="--k:-1"><div class="fc front"><div class="orn">❦</div><h1>{e(p['name'])}</h1><p>{e(p['title'])}</p><p class="ed">A Professional Memoir in {len(X)} Chapters</p><div class="orn">❦</div></div><div class="bc inside"><p class="ex">Ex Libris<br><b>{ini(p)}</b></p></div></div>
{''.join(leaves)}<div class="back"></div></div><p class="hint">Scroll to turn the pages · <span id="pgn">Cover</span></p></div></div>
<section class="plain"><h2>The whole story, on one page</h2>{''.join(f'<div class="pl"><small>{t}</small>{c}</div>' for t,c in pages)}</section>"""
    css = r"""
body{background:#1e2a24;color:#2e2418;font:17px/1.6 'EB Garamond',serif;overflow-x:clip}
.stage{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;perspective:2200px;background:radial-gradient(ellipse at center,#2f4a3c,#121a16 75%)}
.book{position:relative;width:min(44vw,440px);aspect-ratio:3/4.2;transform-style:preserve-3d;transform:translateX(calc(var(--open,0) * 50%)) rotateX(8deg);transition:transform .6s}
.leaf{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:left center;transform:rotateY(calc(var(--r,0) * -180deg));z-index:calc(50 - var(--k));transition:transform .15s linear}
.leaf.turned{z-index:calc(60 + var(--k))}
.fc,.bc{position:absolute;inset:0;backface-visibility:hidden;background:#f4ead5;padding:8% 9%;overflow:hidden;box-shadow:inset 12px 0 30px -12px #0004;border-radius:0 6px 6px 0;font-size:clamp(11px,1.15vw,16px)}
.bc{transform:rotateY(180deg);border-radius:6px 0 0 6px;box-shadow:inset -12px 0 30px -12px #0004}
.fc small,.bc small{display:block;font:400 1.1em 'IM Fell English SC',serif;color:#8a2c1b;border-bottom:1px solid #8a2c1b55;margin-bottom:.8em;padding-bottom:.3em}
.pg{position:absolute;bottom:4%;left:0;right:0;text-align:center;font-size:.85em;color:#8b7a5f}
.front{background:linear-gradient(135deg,#7a1f16,#4a0f0a);color:#f0d9a0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;border:0;box-shadow:inset 0 0 0 10px #4a0f0a,inset 0 0 0 12px #c9a14a,inset 0 0 60px #0008}
.front h1{font:400 clamp(1.6rem,3.6vw,3rem)/1.05 'IM Fell English SC';margin:.2em 0}.front p{margin:0}.ed{font-style:italic;margin-top:1em!important;font-size:.9em}.orn{font-size:2.4em;color:#c9a14a}
.inside{background:#e8dcbf;display:grid;place-items:center;text-align:center}.ex{font:italic 1.2em 'EB Garamond'}.ex b{font:400 3em 'IM Fell English SC';color:#8a2c1b;display:block}
.back{position:absolute;inset:0;background:#4a0f0a;transform:translateZ(-2px);border-radius:0 6px 6px 0;box-shadow:0 30px 60px #000a}
.ini::first-letter{float:left;font:400 3.6em/.8 'IM Fell English SC';color:#8a2c1b;padding:.08em .1em 0 0}.loc{font-style:italic;text-align:right;color:#8b7a5f}
.fc h3,.bc h3{font:400 1.5em/1.15 'IM Fell English SC';margin:0}.co{font-style:italic;color:#8a2c1b;margin-top:0}.fc p,.bc p{margin:.45em 0;text-align:justify;hyphens:auto}
.sk{display:grid;grid-template-columns:1fr 40%;gap:.6em;align-items:center;margin:.35em 0}.sk i{height:.5em;border:1px solid #2e2418;background:linear-gradient(90deg,#8a2c1b var(--v),transparent var(--v))}
.fc a,.bc a{display:flex;gap:.5em;align-items:center;text-decoration:none;padding:.3em 0;border-bottom:1px dotted #2e241855;overflow-wrap:anywhere}.fin{font-size:5em;text-align:center!important;color:#8a2c1b;margin-top:30%!important}
.hint{color:#c8d6cc;font-style:italic;margin-top:40px}
.plain{max-width:800px;margin:auto;padding:100px 24px;color:#e8dcbf}.plain h2{font:400 2.4rem 'IM Fell English SC';text-align:center;color:#f0d9a0}.pl{border-top:1px solid #f0d9a033;padding:20px 0}.pl small{font:400 1.2rem 'IM Fell English SC';color:#c9a14a}.pl a{display:flex;gap:8px;align-items:center;color:#e8dcbf}.pl .sk i{border-color:#e8dcbf;background:linear-gradient(90deg,#c9a14a var(--v),transparent var(--v))}
html.thumb .scroller{height:auto!important}html.thumb .stage{position:relative}
@media(max-width:700px){.book{width:60vw;--sh:1}.fc,.bc{font-size:9px;padding:7%}}
"""
    js = r"""
var L=$$('.leaf'),sc=$('.scroller'),bk=$('#book'),N=L.length;
function up(){var r=sc.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1)*N;if(CALM)k=1;
L.forEach(function(l,i){var v=clamp(k-i,0,1);l.style.setProperty('--r',v);l.classList.toggle('turned',v>.5)});
bk.style.setProperty('--open',k>.02&&k<N-.02?1:(k>=N-.02?2:0));var pg=Math.floor(k);$('#pgn').textContent=pg<1?'Cover':pg>=N?'The End':'Pages '+(pg*2-1)+'–'+(pg*2)}
addEventListener('scroll',up);up();
"""
    return dict(title="Leather-bound Book", fonts=["EB Garamond:ital@0;1", "IM Fell English SC"], vars={}, css=css, body=body, js=js)


# 28 ─────────────────────────────────────────── Typewriter
def c28(p):
    X = ex(p)
    lines = [("h", p["name"].upper()), ("s", p["title"] + " — " + p["location"]), ("b", ""), ("p", p["summary"]), ("b", ""), ("h2", "EMPLOYMENT HISTORY")]
    for x in X:
        lines += [("r", f"{x['dates']}   {x['role']}, {x['co']} ({x['loc']})")] + [("li", b) for b in x["pts"]] + [("b", "")]
    lines += [("h2", "PROFICIENCIES")] + [("li", f"{n} {'.'*(28-len(n[:26]))} {v}/100") for n, v in p["skills"]] + [("b", "")]
    lines += [("h2", "EDUCATION")] + [("li", f"{x['deg']}, {x['sch']}, {x['dates']}. {x['note']}") for x in ed(p)] + [("li", f"{a} ({b})") for a, b in p["certs"]] + [("b", "")]
    lines += [("h2", "CORRESPONDENCE")] + [("ct", f"{l}") for i, l, h in contacts(p)] + [("b", ""), ("sig", p["name"])]
    html_lines = "".join(f'<p class="ln {c}">{e(t) if t else "&nbsp;"}</p>' for c, t in lines)
    keys = "".join(f'<i>{ch}</i>' for ch in "QWERTYUIOPASDFGHJKLZXCVBNM")
    body = f"""<div class="desk"><div class="machine"><div class="roller"><div class="knob l"></div><div class="knob r"></div></div><div class="paper" id="paper"><div class="red" aria-hidden="true">CONFIDENTIAL · CURRICULUM VITAE</div>{html_lines}</div>
<div class="bodym"><button class="skip noprint" id="skip">Skip typing ▸</button><div class="brand">{e(last(p).upper())} DELUXE</div><div class="keys" id="keys">{keys}<i class="sp"></i></div></div></div>
<aside class="note" data-r><b>P.S.</b> {e(first(p))} also speaks {', '.join(e(n) for n,_ in p['languages'])} and enjoys {', '.join(e(x) for x in p['interests'][:3])}.<div class="cts">{''.join(f'<a href="{h}">{ic(i,16)}</a>' for i,l,h in contacts(p))}</div></aside></div>"""
    css = r"""
body{background:#4b3f35;color:#222;font:16px/1.7 'Cutive Mono',monospace;overflow-x:clip;background-image:linear-gradient(90deg,#00000022 1px,transparent 1px),linear-gradient(#5a4b3e,#3a3029);background-size:80px 100%,100%}
.desk{padding:30px 16px 60px;display:flex;flex-direction:column;align-items:center}
.machine{width:min(820px,100%);position:relative}
.roller{position:sticky;top:0;z-index:4;height:46px;background:linear-gradient(#111,#444 40%,#111);border-radius:24px;margin:0 -20px;box-shadow:0 10px 20px #0008}
.knob{position:absolute;top:-6px;width:36px;height:58px;border-radius:10px;background:linear-gradient(90deg,#222,#666,#222)}.knob.l{left:-30px}.knob.r{right:-30px}
.paper{background:#fbf8ef;margin:0 50px;padding:50px 60px 80px;box-shadow:0 10px 30px #0007;position:relative;min-height:80vh;background-image:linear-gradient(90deg,transparent 46px,#e8a0a0 46px 48px,transparent 48px)}
.red{position:absolute;top:16px;right:20px;color:#b3261e;font-size:11px;letter-spacing:.3em;border:1px solid #b3261e;padding:2px 8px;transform:rotate(2deg)}
.ln{margin:0;white-space:pre-wrap;word-break:break-word;position:relative}
.ln.h{font-size:2.4rem;letter-spacing:.15em;line-height:1.2;font-weight:700}.ln.s{color:#b3261e}.ln.h2{margin-top:6px;text-decoration:underline;letter-spacing:.2em}.ln.r{font-weight:700}.ln.li{padding-left:2ch;text-indent:-2ch}.ln.li::before{content:"- "}
.ln.sig{font:400 2.4rem 'Mrs Saint Delafield',cursive;color:#1f3a8a;margin-top:10px}
.ln.ct::before{content:"→ "}
.js .ln:not(.typed){visibility:hidden}.ln .car{display:inline-block;width:.6em;background:#222;animation:bk .6s steps(1) infinite;height:1.1em;vertical-align:text-bottom}@keyframes bk{50%{opacity:0}}
.ln{text-shadow:0 0 1px #2228}.ln:nth-child(3n){opacity:.92}.ln:nth-child(5n){filter:blur(.2px)}
.bodym{position:sticky;bottom:0;z-index:4;background:linear-gradient(#2d4a3e,#1b2e26);border-radius:20px 20px 30px 30px;padding:16px 20px 26px;margin:0 -20px;box-shadow:0 -10px 30px #0008,inset 0 2px 0 #ffffff33}
.skip{position:absolute;right:20px;top:-46px;background:#fff59d;border:2px solid #222;font:700 13px 'Cutive Mono';padding:6px 12px;cursor:pointer;border-radius:4px}.brand{text-align:center;color:#d9c48a;letter-spacing:.4em;font-size:12px;margin-bottom:10px}
.keys{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;max-width:640px;margin:auto}
.keys i{width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff,#ddd 60%,#aaa);border:3px solid #222;display:grid;place-items:center;font:700 13px 'Cutive Mono';font-style:normal;box-shadow:0 4px 0 #111;transition:transform .05s}
.keys i.dn{transform:translateY(4px);box-shadow:0 0 0 #111}.keys .sp{width:260px;border-radius:20px}
.note{margin-top:40px;background:#fff59d;padding:20px 24px;max-width:340px;transform:rotate(-3deg);box-shadow:4px 10px 20px #0006;font:400 1.3rem/1.3 'Caveat',cursive}.note b{font-size:1.6rem}
.cts{display:flex;gap:10px;margin-top:10px}.cts a{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#222;color:#fff59d}
.js [data-r]{transition:opacity .8s,transform .8s}.js [data-r]:not(.in){opacity:0;transform:rotate(-12deg) translateY(30px)}
@media(max-width:640px){.paper{margin:0 8px;padding:30px 16px 50px 30px;background-image:linear-gradient(90deg,transparent 20px,#e8a0a0 20px 22px,transparent 22px);font-size:13px}.ln.h{font-size:1.5rem}.keys i{width:26px;height:26px;font-size:10px}.keys .sp{width:140px}}
"""
    js = r"""
var LN=$$('.ln'),K=$$('#keys i'),idx=0,typing=false;
function press(ch){var k=K.find(function(x){return x.textContent===ch.toUpperCase()})||(ch===' '?K[K.length-1]:null);if(k){k.classList.add('dn');setTimeout(function(){k.classList.remove('dn')},70)}}
function typeLine(){if(idx>=LN.length){typing=false;return}var ln=LN[idx++],t=ln.textContent;ln.classList.add('typed');if(CALM){typeLine();return}
if(!t.trim()){typeLine();return}ln.textContent='';var c=document.createElement('span');c.className='car';var i=0,sp=Math.max(3,Math.min(22,520/t.length));
(function s(){ln.textContent=t.slice(0,++i);ln.appendChild(c);press(t[i-1]);if(i<t.length)setTimeout(s,sp);else{c.remove();var r=ln.getBoundingClientRect();if(r.bottom>innerHeight-180)scrollBy({top:r.bottom-innerHeight+220,behavior:'smooth'});setTimeout(typeLine,120)}})()}
typing=true;typeLine();
addEventListener('keydown',function(ev){if(ev.key.length===1)press(ev.key)});
function skip(){if(idx<LN.length){LN.forEach(function(l){l.classList.add('typed')});idx=LN.length;$$('.car').forEach(function(c){c.remove()})}$('#skip').style.display='none'}
$('#skip').onclick=skip;addEventListener('wheel',skip,{passive:true,once:true});
addEventListener('touchstart',function(){LN.forEach(function(l){l.classList.add('typed')});idx=LN.length},{passive:true,once:true});
"""
    return dict(title="Typewriter", fonts=["Cutive Mono", "Mrs Saint Delafield", "Caveat:wght@500"], vars={}, css=css, body=body, js=js)


# 29 ─────────────────────────────────────────── Recipe card
def c29(p):
    X = ex(p)
    qty = ["1 cup", "2 tbsp", "a pinch of", "3 tsp", "½ cup", "1 handful of", "2 dashes of", "a sprinkle of"]
    ing = "".join(f'<li data-r="{k*70}"><label><input type="checkbox"><span class="q">{qty[k%8]}</span> {e(n)} <em>({v}% pure)</em></label></li>' for k, (n, v) in enumerate(p["skills"]))
    steps = "".join(f'<li data-r><div class="sn">{k+1}</div><div><h4>{e(x["role"])} <small>at {e(x["co"])} · {e(x["dates"])}</small></h4><p>{" ".join(e(b) for b in x["pts"])}</p><span class="tm">⏲ {x["n"]} year{"s" if x["n"]!=1 else ""}</span></div></li>' for k, x in enumerate(X[::-1]))
    body = f"""<div class="kitchen"><div class="steam"><i></i><i></i><i></i></div><article class="card"><div class="pin"></div>
<header><p class="from">From the kitchen of</p><h1>{e(p['name'])}</h1><h2>Recipe for a brilliant {e(p['title'])}</h2>
<div class="meta"><span>🕐 Prep: {yrs(p)} years</span><span>🍽 Serves: your whole team</span><span>📍 {e(p['location'])}</span><span>🔥 Difficulty: ★★★★★</span></div></header>
<p class="intro" data-r>{e(p['summary'])}</p>
<div class="cols"><section><h3>Ingredients</h3><ul class="ing">{ing}</ul><h3>Seasoning</h3><p class="sea">{' · '.join(f'{e(n)}' for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></section>
<section><h3>Method</h3><ol class="steps">{steps}</ol></section></div>
<div class="tips"><div class="tip" data-r><h3>Chef's training</h3>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}</div>
<div class="tip" data-r><h3>Awards</h3>{''.join(f'<p>🥇 {e(a)} ({b})</p>' for a,b in p['certs'])}{''.join(f'<p>🍰 <b>{e(a)}</b> — {e(b)}</p>' for a,b in p['projects'])}</div>
<div class="tip order" data-r><h3>Place your order</h3>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></div>
<p class="sig">Bon appétit! — {e(first(p))} ♥</p></article></div>"""
    css = r"""
body{background:#f2efe9;color:#3b2f2a;font:17px/1.6 'Zilla Slab',serif;overflow-x:clip;background-image:linear-gradient(90deg,#ffffff 2px,transparent 2px),linear-gradient(#ffffff 2px,transparent 2px),linear-gradient(#dfe9ec,#dfe9ec);background-size:64px 64px}
.kitchen{padding:60px 16px 80px;position:relative}
.steam{position:fixed;left:50%;top:-10px;width:100px;z-index:0}.steam i{position:absolute;width:24px;height:120px;border-radius:50%;background:#fff;filter:blur(14px);opacity:.6;animation:st 5s ease-in infinite}.steam i:nth-child(2){left:30px;animation-delay:1.6s}.steam i:nth-child(3){left:60px;animation-delay:3.2s}
@keyframes st{from{transform:translateY(100vh) scaleX(.6);opacity:0}30%{opacity:.6}to{transform:translateY(-20vh) scaleX(1.6);opacity:0}}
.card{position:relative;z-index:1;max-width:980px;margin:auto;background:#fffdf7;padding:50px 56px;box-shadow:0 30px 60px -20px #0005;background-image:repeating-linear-gradient(transparent 0 33px,#a6d0e480 33px 34px);border-top:40px solid #e76f51}
.js .card{animation:drop 1s cubic-bezier(.3,1.4,.5,1)}@keyframes drop{from{transform:translateY(-60px) rotate(-3deg);opacity:0}}
.pin{position:absolute;top:-58px;left:50%;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#2a9d8f 40%,#1b6d63);box-shadow:0 6px 6px #0004}
.from{font:400 1.4rem 'Caveat',cursive;margin:0;color:#e76f51}h1{font:700 clamp(2.4rem,6vw,4.2rem)/1 'Zilla Slab';margin:0}
h2{font:600 1.9rem 'Caveat';margin:.2em 0 .4em;color:#2a9d8f}
.meta{display:flex;flex-wrap:wrap;gap:10px}.meta span{background:#fbe8d6;border-radius:30px;padding:4px 14px;font-size:14px}
.intro{font:500 1.5rem/1.4 'Caveat';margin:24px 0}
.cols{display:grid;grid-template-columns:1fr 1.5fr;gap:40px}
h3{font:700 1.1rem 'Zilla Slab';text-transform:uppercase;letter-spacing:.15em;color:#e76f51;border-bottom:2px dashed #e76f5155;padding-bottom:4px}
.ing{list-style:none;padding:0}.ing li{padding:3px 0}.ing label{cursor:pointer;display:block}.ing input{accent-color:#2a9d8f;transform:scale(1.2);margin-right:6px}.ing input:checked~*{text-decoration:line-through;opacity:.6}
.q{font:600 1.3rem 'Caveat';color:#2a9d8f}.ing em{font-size:13px;color:#999}
.sea{font:500 1.3rem 'Caveat'}
.steps{list-style:none;padding:0;counter-reset:s}.steps li{display:flex;gap:16px;margin-bottom:22px}
.sn{flex:none;width:44px;height:44px;border-radius:50%;background:#e76f51;color:#fff;display:grid;place-items:center;font:700 1.4rem 'Zilla Slab'}
.steps h4{margin:0;font-size:1.15rem}.steps small{font-weight:400;color:#888}.steps p{margin:4px 0}.tm{font:600 1.2rem 'Caveat';color:#2a9d8f}
.tips{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:30px}
.tip{background:#fbe8d6;padding:18px 20px;border-radius:4px;transform:rotate(var(--r,-1deg));box-shadow:0 6px 14px #0002}.tip:nth-child(2){--r:1.2deg;background:#e0f2ef}.tip.order{background:#fff3b0;--r:-.6deg}
.tip h3{margin-top:0}.tip p{margin:6px 0}.tip a{display:flex;gap:8px;align-items:center;text-decoration:none;padding:3px 0;overflow-wrap:anywhere}.tip a:hover{color:#e76f51}
.sig{font:600 2.2rem 'Caveat';text-align:right;color:#e76f51;margin:30px 0 0}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:translateX(-16px)}
@media(max-width:760px){.card{padding:34px 22px}.cols{grid-template-columns:1fr}}
"""
    return dict(title="Recipe Card", fonts=["Zilla Slab:wght@400;600;700", "Caveat:wght@500;600"], vars={}, css=css, body=body, js="")


# 30 ─────────────────────────────────────────── Swiss poster, kinetic type
def c30(p):
    X = ex(p)
    body = f"""<section class="poster"><div class="circ"></div><div class="bar1"></div><h1><span class="w" data-w>{e(first(p))}</span><span class="w o" data-w>{e(last(p))}</span></h1>
<div class="meta"><p>{e(p['title'])}</p><p>{e(p['location'])}</p><p>{2026-yrs(p)}—2026</p></div><div class="rot"><svg viewBox="0 0 200 200"><defs><path id="cp" d="M100 100 m-80 0 a80 80 0 1 1 160 0 a80 80 0 1 1 -160 0"/></defs><text><textPath href="#cp">AVAILABLE FOR WORK · AVAILABLE FOR WORK · </textPath></text></svg></div></section>
<section class="g sum"><div class="num">01</div><p class="big" data-r>{e(p['summary'])}</p></section>
<section class="g"><div class="num">02</div><div class="exp">{''.join(f'<div class="row" data-r><span class="yy">{x["y0"]}<br>{x["y1"] if x["y1"]<2026 else "—"}</span><h3>{e(x["co"])}</h3><div><b>{e(x["role"])}</b><p>{" ".join(e(b) for b in x["pts"])}</p></div></div>' for x in X)}</div></section>
<section class="g"><div class="num">03</div><div class="sk">{''.join(f'<div class="s" data-r="{k*50}" style="--v:{v}"><b>{v}</b><span>{e(n)}</span></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="g"><div class="num">04</div><div class="ed">{''.join(f'<div data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><span>{e(x["dates"])}</span></div>' for x in ed(p))}{''.join(f'<div data-r><b>{e(a)}</b><span>Certificate</span><span>{b}</span></div>' for a,b in p['certs'])}</div></section>
<section class="g red"><div class="num">05</div><div class="ct">{''.join(f'<a href="{h}" data-r><span>{["E","T","L","W","in"][k]}</span>{e(l)}</a>' for k,(i,l,h) in enumerate(contacts(p)))}</div><div class="marq"><div>{(' '.join(e(x).upper() for x in p['interests']+[n for n,_ in p['languages']])+' · ')*4}</div></div></section>"""
    css = r"""
body{background:#f1efe9;color:#111;font:16px/1.45 'Inter Tight',sans-serif;overflow-x:clip}
.poster{height:100vh;min-height:620px;position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(12,1fr);padding:4vw}
.circ{position:absolute;right:-12vw;top:-12vw;width:60vw;height:60vw;border-radius:50%;background:#e2231a;transform:scale(var(--cs,1));transition:transform .2s}
.bar1{position:absolute;left:0;bottom:22%;width:66%;height:3vw;background:#111;transform-origin:left;transform:scaleX(var(--bs,1))}
.js .bar1{animation:bx 1.2s .3s cubic-bezier(.7,0,.2,1) both}@keyframes bx{from{transform:scaleX(0)}}
.js .circ{animation:cx 1.4s cubic-bezier(.2,.8,.2,1) both}@keyframes cx{from{transform:scale(0)}}
h1{grid-column:1/-1;align-self:end;margin:0 0 6vh;font:400 clamp(4rem,17vw,16rem)/.82 'Archivo Black',sans-serif;letter-spacing:-.05em;position:relative;z-index:2;text-transform:uppercase}
.w{display:block;transform:translateX(var(--x,0))}.o{color:transparent;-webkit-text-stroke:3px #111}
.js .w{animation:sl 1.2s cubic-bezier(.7,0,.2,1) both}.js .w.o{animation-delay:.15s}@keyframes sl{from{transform:translateY(110%);clip-path:inset(0 0 100% 0)}}
.meta{position:absolute;top:4vw;left:4vw;display:flex;gap:4vw;font-weight:600;font-size:14px;text-transform:uppercase;letter-spacing:.05em}.meta p{margin:0;border-top:3px solid #111;padding-top:6px}
.rot{position:absolute;right:6vw;bottom:8vh;width:160px;z-index:3;animation:rt 14s linear infinite}@keyframes rt{to{transform:rotate(1turn)}}.rot text{font:700 15px 'Inter Tight';letter-spacing:.12em;fill:#111}
.g{display:grid;grid-template-columns:repeat(12,1fr);gap:0 2vw;padding:12vh 4vw;border-top:3px solid #111;position:relative}
.num{grid-column:1/3;font:400 clamp(3rem,9vw,8rem)/.8 'Archivo Black';color:#e2231a;position:sticky;top:20px;align-self:start}
.big{grid-column:3/-1;font:600 clamp(1.6rem,3.6vw,3.4rem)/1.12 'Inter Tight';letter-spacing:-.02em;margin:0}
.exp,.sk,.ed,.ct{grid-column:3/-1}
.row{display:grid;grid-template-columns:90px 1fr 1.4fr;gap:2vw;padding:28px 0;border-bottom:1px solid #111;align-items:start}
.yy{font:700 14px 'Inter Tight'}.row h3{font:400 clamp(1.6rem,3vw,2.6rem)/1 'Archivo Black';margin:0;letter-spacing:-.03em}.row b{display:block;color:#e2231a}.row p{margin:6px 0 0}
.row:hover h3{color:#e2231a;transform:translateX(10px);transition:.3s}
.sk{display:grid;grid-template-columns:repeat(4,1fr);gap:2px;background:#111;border:2px solid #111}
.s{background:#f1efe9;padding:20px;aspect-ratio:1;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}
.s::before{content:"";position:absolute;left:0;right:0;bottom:0;height:calc(var(--v) * 1%);background:#e2231a;transform-origin:bottom;transition:transform 1s cubic-bezier(.7,0,.2,1)}.js .s:not(.in)::before{transform:scaleY(0)}
.s b,.s span{position:relative;mix-blend-mode:difference;color:#fff}.s b{font:400 clamp(2rem,4vw,3.6rem)/1 'Archivo Black'}.s span{font-weight:600;font-size:14px}
.ed div{display:grid;grid-template-columns:2fr 1.5fr 1fr;gap:2vw;padding:18px 0;border-bottom:1px solid #111}.ed b{font-weight:700}
.red{background:#e2231a;color:#111;border-color:#111}.red .num{color:#111}
.ct a{display:flex;align-items:baseline;gap:20px;text-decoration:none;font:400 clamp(1.2rem,3.4vw,3rem)/1.1 'Archivo Black';letter-spacing:-.03em;padding:12px 0;border-bottom:3px solid #111;overflow-wrap:anywhere;transition:.3s}.ct a span{font:700 14px 'Inter Tight';width:30px}.ct a:hover{color:#f1efe9;padding-left:20px}
.marq{grid-column:1/-1;overflow:hidden;margin-top:8vh;white-space:nowrap;font:400 clamp(2rem,6vw,5rem) 'Archivo Black'}.marq div{display:inline-block;animation:mq 30s linear infinite}@keyframes mq{to{transform:translateX(-50%)}}
.js [data-r]{transition:opacity .8s,transform .8s cubic-bezier(.7,0,.2,1)}.js [data-r]:not(.in){opacity:0;transform:translateY(60px)}
@media(max-width:760px){.num{grid-column:1/-1;position:relative;margin-bottom:20px}.big,.exp,.sk,.ed,.ct{grid-column:1/-1}.row{grid-template-columns:1fr}.sk{grid-template-columns:repeat(2,1fr)}.ed div{grid-template-columns:1fr}.meta{flex-direction:column;gap:8px}.rot{width:110px}}
"""
    js = r"""
var W=$$('[data-w]');addEventListener('scroll',function(){var y=scrollY;W[0].style.setProperty('--x',-y*.5+'px');W[1].style.setProperty('--x',y*.35+'px');$('.circ').style.setProperty('--cs',1+y/600);$('.bar1').style.setProperty('--bs',1+y/400)});
"""
    return dict(title="Swiss Kinetic Poster", fonts=["Archivo Black", "Inter Tight:wght@400;600;700"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c21, c22, c23, c24, c25, c26, c27, c28, c29, c30]
