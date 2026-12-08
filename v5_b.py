"""v5 batch B (11-20): game worlds."""
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 11 ─────────────────────────────────────────── RPG character sheet
def c11(p):
    X = ex(p)
    stats = ["STR", "INT", "DEX", "WIS", "CHA", "CON", "LCK", "AGI"]
    st = "".join(f'<div class="stat" data-r="{k*60}"><b>{stats[k%8]}</b><span class="v" data-c="{v}">0</span><small>{e(n)}</small><div class="xp"><i style="--v:{v}%"></i></div></div>' for k, (n, v) in enumerate(p["skills"]))
    inv = "".join(f'<div class="slot" tabindex="0" data-tip="{e(a)} — {e(b)}">{["⚔️","🛡️","📜","🔮","🏹","🧪"][k%6]}<em>{e(a.split()[0])}</em></div>' for k, (a, b) in enumerate(p["projects"] + [(c, "Certified " + y) for c, y in p["certs"]]))
    inv += "".join('<div class="slot empty"></div>' for _ in range(8 - len(p["projects"]) - len(p["certs"])))
    q = "".join(f"""<div class="quest" data-r><div class="qh"><span class="qi">{"!" if k==0 else "✔"}</span><div><h3>{e(x['role'])}</h3><p>{e(x['co'])} · {e(x['loc'])} · <i>{e(x['dates'])}</i></p></div><span class="rw">+{x['n']*1250} XP</span></div>
<ul>{''.join(f'<li><input type="checkbox" checked disabled> {e(b)}</li>' for b in x['pts'])}</ul><div class="done">{'QUEST IN PROGRESS' if k==0 else 'QUEST COMPLETE'}</div></div>""" for k, x in enumerate(X))
    body = f"""<div class="emb e1"></div><div class="emb e2"></div><main class="book">
<header class="sheet hero"><div class="port"><div class="ring"></div><span>{ini(p)}</span><div class="lvl">LV {yrs(p)*7}</div></div>
<div><p class="cls">Class: {e(p['title'])} · Realm of {e(p['location'])}</p><h1>{e(p['name'])}</h1><p class="lore">“{e(p['summary'])}”</p>
<div class="bars"><div class="hp"><b>HP</b><i style="--v:100%"></i><span>{yrs(p)*120}/{yrs(p)*120}</span></div><div class="mp"><b>MP</b><i style="--v:86%"></i><span>Creativity</span></div><div class="xpb"><b>XP</b><i style="--v:72%"></i><span>to next level</span></div></div></div></header>
<section class="sheet"><h2><span>❦</span> Attributes <span>❦</span></h2><div class="stats">{st}</div></section>
<section class="sheet"><h2><span>❦</span> Quest Log <span>❦</span></h2>{q}</section>
<section class="sheet two"><div><h2><span>❦</span> Inventory <span>❦</span></h2><div class="inv">{inv}</div><p class="tip" id="tip">Hover an item to inspect it</p></div>
<div><h2><span>❦</span> Training Halls <span>❦</span></h2>{''.join(f'<div class="hall" data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))}
<h2><span>❦</span> Tongues <span>❦</span></h2>{''.join(f'<div class="tg"><span>{e(n)}</span><i>{"★"*v}{"☆"*(5-v)}</i></div>' for n,v in p['languages'])}
<h2><span>❦</span> Side Quests <span>❦</span></h2><p class="sq">{' · '.join(e(x) for x in p['interests'])}</p></div></section>
<section class="sheet guild"><h2><span>❦</span> Recruit to Your Guild <span>❦</span></h2><div class="scrolls">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div>
<button class="lvup" id="lv">⚔ Recruit {e(first(p))}</button></section></main><div class="toast" id="toast">ACHIEVEMENT UNLOCKED<br><b>Read the whole scroll</b></div>"""
    css = r"""
body{background:#1b1410 radial-gradient(ellipse at top,#3d2a1c,#120d0a 70%) fixed;color:#2b1d12;font:17px/1.6 'Alegreya',serif;overflow-x:clip}
.emb{position:fixed;width:6px;height:6px;border-radius:50%;background:#ff9b3d;box-shadow:0 0 10px #ff9b3d;animation:up 6s linear infinite;bottom:-10px;left:10%}.e2{left:85%;animation-delay:-3s}
@keyframes up{to{transform:translate(40px,-110vh);opacity:0}}
.book{max-width:1000px;margin:auto;padding:50px 20px}
.sheet{background:#f1e2bf url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.02' numOctaves='4'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .35 0 0 0 0 .15 0 0 0 .25 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E");
border:3px solid #7a5230;outline:2px solid #c89b5b;outline-offset:-12px;padding:44px;margin-bottom:34px;box-shadow:0 20px 60px #000c,inset 0 0 80px #8a5a2a55;border-radius:6px}
.hero{display:grid;grid-template-columns:200px 1fr;gap:36px;align-items:center}
.port{position:relative;width:190px;height:190px;border-radius:50%;background:radial-gradient(#8b2c1d,#3d0d06);display:grid;place-items:center;border:6px solid #c89b5b;box-shadow:0 0 0 4px #7a5230,0 10px 30px #0008}
.port span{font:700 4rem 'Cinzel Decorative',serif;color:#f1d38a;text-shadow:0 2px 0 #000}
.ring{position:absolute;inset:-18px;border:2px dashed #c89b5b;border-radius:50%;animation:sp 30s linear infinite}@keyframes sp{to{transform:rotate(1turn)}}
.lvl{position:absolute;bottom:-12px;background:#7a1d10;color:#f1d38a;font:700 14px 'Cinzel Decorative';padding:4px 14px;border:2px solid #c89b5b;border-radius:20px}
.cls{font-style:italic;color:#7a1d10;margin:0}h1{font:900 clamp(2.4rem,6vw,4.4rem)/1 'Cinzel Decorative',serif;margin:.1em 0;color:#3b1a0a}
.lore{font-style:italic}.bars{display:grid;gap:8px}
.bars div{display:grid;grid-template-columns:34px 1fr 120px;gap:10px;align-items:center;font:700 13px 'Cinzel Decorative'}
.bars i{height:14px;border:2px solid #3b1a0a;border-radius:8px;background:linear-gradient(90deg,var(--c) var(--v),#0002 var(--v));animation:fillb 2s ease-out}
@keyframes fillb{from{background:linear-gradient(90deg,var(--c) 0%,#0002 0%)}}
.hp{--c:#b3261e}.mp{--c:#1f5fb3}.xpb{--c:#c49a1b}.bars span{font:italic 13px 'Alegreya'}
h2{font:700 1.7rem 'Cinzel Decorative';text-align:center;color:#7a1d10;margin:0 0 24px}h2 span{color:#c89b5b}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.stat{text-align:center;padding:16px 10px;border:2px solid #7a5230;border-radius:12px;background:#fff4;position:relative}
.stat b{font:700 1rem 'Cinzel Decorative';color:#7a1d10}.stat .v{display:block;font:900 2.6rem/1 'Cinzel Decorative'}.stat small{display:block;font-style:italic;min-height:2.6em}
.xp{height:6px;background:#0002;border-radius:4px;overflow:hidden}.xp i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,#c49a1b,#f1d38a);transition:width 1.4s .3s}
.js .stat:not(.in) .xp i{width:0}
.quest{border:2px solid #7a5230;border-radius:10px;padding:18px 22px;margin-bottom:18px;background:#fff3;position:relative;overflow:hidden}
.qh{display:flex;gap:14px;align-items:center}.qi{flex:none;width:42px;height:42px;border-radius:50%;background:#c49a1b;color:#3b1a0a;display:grid;place-items:center;font:900 1.4rem 'Cinzel Decorative';border:2px solid #7a5230}
.qh h3{margin:0;font:700 1.25rem 'Cinzel Decorative'}.qh p{margin:0}.rw{margin-left:auto;font:700 1rem 'Cinzel Decorative';color:#2f7d32;white-space:nowrap}
.quest ul{list-style:none;padding:0;margin:12px 0 0}.quest input{accent-color:#7a1d10}
.done{position:absolute;right:-40px;bottom:18px;transform:rotate(-12deg);font:700 13px 'Cinzel Decorative';color:#2f7d32;border:2px solid #2f7d32;padding:2px 50px;background:#e8f5e9cc}
.quest.in .done{animation:st .5s .6s both}@keyframes st{from{transform:rotate(-12deg) scale(3);opacity:0}}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.inv{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.slot{aspect-ratio:1;border:3px solid #5a3a1e;border-radius:8px;background:radial-gradient(#5a3a1e,#2b1b0e);display:grid;place-items:center;font-size:2rem;cursor:pointer;position:relative;transition:.2s;box-shadow:inset 0 0 12px #000}
.slot em{position:absolute;bottom:2px;font:10px 'Alegreya';color:#f1d38a;font-style:normal}.slot:hover,.slot:focus{transform:scale(1.1);box-shadow:0 0 18px #f1d38a,inset 0 0 12px #000;outline:0}.slot.empty{opacity:.5;cursor:default}
.tip{font-style:italic;min-height:3em;color:#7a1d10}
.hall{padding:10px 0;border-bottom:1px dashed #7a5230;display:flex;flex-direction:column}.hall em{font-size:14px;color:#7a5230}
.tg{display:flex;justify-content:space-between}.tg i{color:#c49a1b;font-style:normal}.sq{font-style:italic}
.scrolls{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.scrolls a{display:flex;gap:10px;align-items:center;padding:14px;background:#3b1a0a;color:#f1d38a;text-decoration:none;border-radius:30px;border:2px solid #c89b5b;transition:.2s;overflow-wrap:anywhere}.scrolls a:hover{background:#7a1d10;transform:scale(1.03)}
.lvup{display:block;margin:30px auto 0;font:900 1.4rem 'Cinzel Decorative';padding:16px 40px;background:linear-gradient(#f1d38a,#c49a1b);border:3px solid #3b1a0a;border-radius:10px;cursor:pointer;box-shadow:0 6px 0 #3b1a0a;transition:.15s}
.lvup:hover{transform:translateY(-3px);box-shadow:0 9px 0 #3b1a0a}.lvup:active{transform:translateY(4px);box-shadow:0 2px 0 #3b1a0a}
.toast{position:fixed;bottom:24px;left:50%;transform:translate(-50%,200%);background:#1b1410ee;color:#f1d38a;border:2px solid #c89b5b;padding:14px 30px;border-radius:40px;text-align:center;font:700 12px 'Cinzel Decorative';letter-spacing:.2em;transition:.6s cubic-bezier(.3,1.5,.5,1);z-index:9}
.toast b{font-size:16px;letter-spacing:0}.toast.on{transform:translate(-50%,0)}
.js [data-r]{transition:opacity .6s,transform .6s}.js [data-r]:not(.in){opacity:0;transform:scale(.9) rotate(-2deg)}
@media(max-width:720px){.hero,.two{grid-template-columns:1fr}.port{margin:auto}.sheet{padding:30px 22px}.bars div{grid-template-columns:34px 1fr}.bars span{display:none}}
"""
    js = r"""
$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1500)})});
$$('.slot[data-tip]').forEach(function(s){function sh(){$('#tip').textContent=s.dataset.tip}s.onmouseenter=sh;s.onfocus=sh;s.onclick=sh});
var shown=0;addEventListener('scroll',function(){if(!shown&&scrollP()>.97){shown=1;$('#toast').classList.add('on');setTimeout(function(){$('#toast').classList.remove('on')},3500)}});
$('#lv').onclick=function(){location.href='mailto:'+CV.email+'?subject=Join our guild'};
"""
    return dict(title="RPG Character Sheet", fonts=["Cinzel Decorative:wght@700;900", "Alegreya:ital@0;1"], vars={}, css=css, body=body, js=js)


# 12 ─────────────────────────────────────────── Side-scrolling platformer (vertical scroll → horizontal world)
def c12(p):
    X = ex(p)[::-1]
    E = ed(p)
    stops = [("🏫", "START", e(E[0]["deg"]), e(E[0]["sch"]) + " · " + e(E[0]["dates"]), [])] + \
            [("🚩", f"WORLD {k+1}", e(x["role"]), e(x["co"]) + " · " + e(x["dates"]), x["pts"]) for k, x in enumerate(X)]
    cps = "".join(f"""<div class="cp" style="--x:{k}"><div class="flag">{ico}</div><div class="card"><small>{t}</small><h3>{a}</h3><p>{b}</p>{''.join(f'<li>{e(q)}</li>' for q in pts)}</div></div>""" for k, (ico, t, a, b, pts) in enumerate(stops))
    coins = "".join(f'<div class="coin" style="--x:{k}"><i>{v}</i><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<section class="title"><div class="clouds"></div><h1><span>{e(first(p))}</span><span>{e(last(p))}</span></h1><p class="sub">{e(p['title'])}</p><p class="press">▼ SCROLL TO PLAY ▼</p>
<div class="hud2"><span>❤❤❤</span><span>🪙 × {sum(v for _,v in p['skills'])}</span><span>🌍 {e(p['location'])}</span></div></section>
<section class="game" id="game"><div class="sticky"><div class="sky"><div class="sun2"></div><div class="hills"></div></div>
<div class="world" id="world">{cps}<div class="coins">{coins}</div><div class="castle"><div class="tw">🏰</div><div class="card fin"><small>GOAL</small><h3>Hire {e(first(p))}!</h3><p>{e(p['email'])}</p></div></div></div>
<div class="hero2" id="hero"><div class="body"></div></div><div class="ground"></div><div class="score">SCORE <b id="sc">000000</b></div></div></section>
<section class="after"><h2>CREDITS</h2><p class="sum">{e(p['summary'])}</p>
<div class="items">{''.join(f'<span>⭐ {e(a)} ({b})</span>' for a,b in p['certs'])}{''.join(f'<span>🍄 {e(a)}</span>' for a,b in p['projects'])}{''.join(f'<span>💬 {e(n)}</span>' for n,_ in p['languages'])}</div>
<div class="pipes">{''.join(f'<a href="{h}" class="pipe"><div class="lip"></div><div class="tube">{ic(i,22)}<span>{e(l)}</span></div></a>' for i,l,h in contacts(p))}</div><p class="tm">THANK YOU FOR PLAYING</p></section>"""
    n = len(stops)
    css = r"""
body{margin:0;background:#5c94fc;color:#fff;font:12px/1.8 'Press Start 2P',monospace;overflow-x:clip}
.title{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:linear-gradient(#5c94fc,#9cc4ff);position:relative;overflow:hidden}
.clouds{position:absolute;inset:0;background:radial-gradient(ellipse 60px 26px at 20% 20%,#fff 98%,transparent),radial-gradient(ellipse 90px 30px at 70% 30%,#fff 98%,transparent),radial-gradient(ellipse 50px 20px at 45% 12%,#fff 98%,transparent);animation:drift 40s linear infinite}
@keyframes drift{to{transform:translateX(-30%)}}
h1{font-size:clamp(2rem,8vw,5.6rem);line-height:1.2;margin:0;position:relative}h1 span{display:block;color:#ffd84a;text-shadow:6px 6px 0 #c84c0c,10px 10px 0 #000}h1 span+span{color:#fff;text-shadow:6px 6px 0 #2038ec,10px 10px 0 #000}
.sub{font-size:clamp(.7rem,2vw,1rem);background:#000;padding:10px 16px}.press{animation:bk 1s steps(1) infinite}@keyframes bk{50%{opacity:0}}
.hud2{position:absolute;top:20px;left:20px;right:20px;display:flex;justify-content:space-between;text-shadow:2px 2px 0 #000;flex-wrap:wrap;gap:8px}
.game{height:calc(var(--n)*100vh)}
.sticky{position:sticky;top:0;height:100vh;overflow:hidden}
.sky{position:absolute;inset:0;background:linear-gradient(#5c94fc,#a5d0ff)}.sun2{position:absolute;right:10%;top:10%;width:90px;height:90px;background:#ffd84a;box-shadow:0 0 0 10px #ffd84a55}
.hills{position:absolute;bottom:90px;left:0;width:400%;height:220px;background:radial-gradient(ellipse 200px 160px at 200px 220px,#3cb043 99%,transparent) 0 0/600px 220px repeat-x;transform:translateX(calc(var(--p,0) * -25%))}
.ground{position:absolute;left:0;right:0;bottom:0;height:90px;background:linear-gradient(#7cd448 0 14px,#c84c0c 14px) ;background-size:auto;box-shadow:inset 0 14px 0 #7cd448}
.ground::after{content:"";position:absolute;inset:14px 0 0;background:linear-gradient(90deg,#0003 2px,transparent 2px) 0 0/40px 40px,linear-gradient(#0003 2px,transparent 2px) 0 0/40px 40px;transform:translateX(calc(var(--p,0) * -600px))}
.world{position:absolute;left:0;bottom:90px;height:100%;width:calc(var(--n) * 70vw + 100vw);transform:translateX(calc(var(--p,0) * (-1 * (var(--n) * 70vw))));will-change:transform}
.cp{position:absolute;bottom:0;left:calc(60vw + var(--x) * 70vw);display:flex;align-items:flex-end;gap:20px}
.flag{font-size:56px;line-height:1;filter:drop-shadow(4px 4px 0 #000)}
.card{width:min(380px,60vw);background:#000c;border:4px solid #fff;padding:16px;margin-bottom:120px;box-shadow:8px 8px 0 #0006;font-size:10px;line-height:1.9}
.card small{color:#ffd84a}.card h3{font-size:13px;margin:.4em 0;line-height:1.5}.card p{color:#9cc4ff;margin:0 0 6px}.card li{list-style:"▶ ";margin-left:14px;font-size:9px}
.coins{position:absolute;bottom:300px;left:30vw}.coin{position:absolute;left:calc(var(--x) * 38vw);top:calc(sin(var(--x) * 1rad) * 60px);text-align:center;width:90px}
.coin i{display:block;width:44px;height:44px;margin:auto;border-radius:50%;background:#ffd84a;border:4px solid #c88a00;color:#7a4a00;font-style:normal;line-height:36px;font-size:11px;animation:flip 1.2s infinite;box-shadow:4px 4px 0 #0005}
@keyframes flip{50%{transform:scaleX(.3)}}.coin span{font-size:8px;text-shadow:2px 2px 0 #000;display:block;margin-top:6px}
.castle{position:absolute;bottom:0;left:calc(60vw + var(--n) * 70vw - 10vw);display:flex;align-items:flex-end;gap:16px}.tw{font-size:130px;line-height:1}.fin{margin-bottom:40px;border-color:#ffd84a}
.hero2{position:absolute;left:18vw;bottom:90px;width:48px;height:64px}
.body{width:48px;height:64px;background:
linear-gradient(#e52521 0 0) 8px 0/32px 10px no-repeat,linear-gradient(#e52521 0 0) 4px 6px/40px 6px no-repeat,linear-gradient(#ffcc99 0 0) 10px 12px/28px 16px no-repeat,linear-gradient(#000 0 0) 28px 16px/5px 6px no-repeat,
linear-gradient(#2038ec 0 0) 8px 30px/32px 20px no-repeat,linear-gradient(#e52521 0 0) 2px 28px/44px 10px no-repeat,linear-gradient(#6b3a1e 0 0) 6px 52px/14px 10px no-repeat,linear-gradient(#6b3a1e 0 0) 28px 52px/14px 10px no-repeat}
.hero2.run .body{animation:run .25s steps(2) infinite}@keyframes run{50%{transform:translateY(-6px) scaleX(1.05)}}
.hero2.jump{animation:jp .6s cubic-bezier(.3,.8,.4,1)}@keyframes jp{40%{transform:translateY(-140px)}}
.score{position:absolute;top:18px;right:20px;text-shadow:2px 2px 0 #000}
.after{background:#000;padding:100px 24px;text-align:center}.after h2{font-size:clamp(1.4rem,5vw,3rem);color:#ffd84a}.sum{max-width:700px;margin:auto;line-height:2.2}
.items{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin:40px 0;font-size:10px}.items span{border:3px solid #fff;padding:8px 12px}
.pipes{display:flex;flex-wrap:wrap;justify-content:center;gap:24px;align-items:flex-end}
.pipe{text-decoration:none;display:flex;flex-direction:column;align-items:center;transition:transform .2s}.pipe:hover{transform:translateY(-12px)}
.lip{width:190px;height:30px;background:linear-gradient(90deg,#0a5d00,#3cb043 30%,#8be27a 45%,#3cb043 60%,#0a5d00);border:4px solid #000}
.tube{width:166px;padding:16px 8px;min-height:120px;background:linear-gradient(90deg,#0a5d00,#3cb043 30%,#8be27a 45%,#3cb043 60%,#0a5d00);border:4px solid #000;border-top:0;display:flex;flex-direction:column;align-items:center;gap:10px;font-size:8px;line-height:1.6;color:#fff;text-shadow:2px 2px 0 #000;overflow-wrap:anywhere}
.tm{margin-top:60px;color:#ffd84a;animation:bk 1.2s steps(1) infinite}
html.thumb .game{height:auto}html.thumb .sticky{position:relative}
@media(max-width:600px){.card{width:70vw;margin-bottom:160px}.hero2{left:8vw}}
"""
    css = css.replace("var(--n)", str(n))
    js = r"""
var g=$('#game'),w=$('#world'),h=$('#hero'),sc=$('#sc'),last=0,tm;
function up(){var r=g.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight),0,1);g.style.setProperty('--p',k);sc.textContent=String(Math.round(k*999999)).padStart(6,'0');
if(Math.abs(k-last)>.0005){h.classList.add('run');clearTimeout(tm);tm=setTimeout(function(){h.classList.remove('run')},160)}
var seg=Math.floor(k*(CPN));if(seg!==up.s){up.s=seg;h.classList.remove('jump');void h.offsetWidth;h.classList.add('jump')}last=k}
addEventListener('scroll',up);up();
""".replace("CPN", str(n))
    return dict(title="Platformer Journey", fonts=["Press Start 2P"], vars={}, css=css, body=body, js=js)


# 13 ─────────────────────────────────────────── Arcade cabinet high-score
def c13(p):
    X = ex(p)
    rows = "".join(f'<tr data-r="{k*200}"><td class="rk">{["1ST","2ND","3RD","4TH"][k]}</td><td class="pts" data-s="{(x["n"]*137+len(x["pts"])*911)*100}">0</td><td>{e(x["co"].upper())}</td><td class="rl">{e(x["role"])}<br><small>{e(x["dates"])}</small></td></tr>' for k, x in enumerate(X))
    det = "".join(f'<div class="lvl" data-r><h3><span>STAGE {k+1}</span> {e(x["co"])}</h3>{"".join(f"<p>► {e(b)}</p>" for b in x["pts"])}</div>' for k, x in enumerate(X))
    pw = "".join(f'<div class="pw" data-r="{k*80}"><span>{e(n.upper())}</span><div class="seg" style="--v:{v//10}">{"<i></i>"*10}</div></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<div class="cab"><div class="marq"><h1>{e(p['name'].upper())}</h1><div class="bulbs"></div></div>
<div class="screen"><div class="crt">
<section class="att"><p class="coin">INSERT COIN</p><h2 class="glow">{e(p['title'].upper())}</h2><div class="ship">✦</div><p class="cr">© {2026-yrs(p)}–2026 {e(ini(p))} ENTERPRISES · CREDIT 0{yrs(p)%10}</p></section>
<section><h2 class="t">— HIGH SCORES —</h2><table>{rows}</table></section>
<section><h2 class="t">— STAGE SELECT —</h2>{det}</section>
<section><h2 class="t">— PLAYER STATS —</h2><div class="pws">{pw}</div></section>
<section><h2 class="t">— BONUS ROUND —</h2><div class="bon">{''.join(f'<div data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])}</span></div>' for x in ed(p))}{''.join(f'<div data-r><b>★ {e(a)}</b><span>{b}</span></div>' for a,b in p['certs'])}</div>
<p class="lng">2P MODE: {' / '.join(e(n.upper()) for n,_ in p['languages'])}</p></section>
<section><h2 class="t">— CONTINUE? —</h2><div class="cnt" id="cnt">9</div><div class="cts">{''.join(f'<a href="{h}">{ic(i,16)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div><p class="sum">{e(p['summary'])}</p></section>
</div></div><div class="panel"><div class="stick"><i></i></div><button class="btn a" id="ba">A</button><button class="btn b" id="bb">B</button><div class="slot2">25¢</div></div></div>"""
    css = r"""
body{background:#140726;color:#fff;font:14px/1.7 'Space Mono',monospace;background-image:radial-gradient(#ff2fd655 1px,transparent 1px);background-size:30px 30px;overflow-x:clip}
.cab{max-width:900px;margin:30px auto;padding:0 14px}
.marq{background:linear-gradient(#ff2fd6,#7b2dff);border-radius:30px 30px 0 0;padding:26px 20px 34px;text-align:center;position:relative;border:6px solid #1c0b33;box-shadow:0 0 60px #ff2fd688}
.marq h1{font:400 clamp(1.6rem,6vw,3.6rem)/1 'Silkscreen',monospace;margin:0;color:#fff;text-shadow:4px 4px 0 #1c0b33,0 0 30px #fff}
.bulbs{position:absolute;left:20px;right:20px;bottom:8px;height:12px;background:radial-gradient(circle,#ffe14d 4px,transparent 5px) 0 0/24px 12px;animation:ch .5s steps(1) infinite}@keyframes ch{50%{background-position:12px 0;filter:hue-rotate(90deg)}}
.screen{background:#1c0b33;padding:24px;border-left:6px solid #1c0b33;border-right:6px solid #1c0b33}
.crt{background:#000;border-radius:24px/40px;padding:30px 28px;box-shadow:inset 0 0 80px #0ff3,0 0 0 8px #333;position:relative;overflow:hidden}
.crt::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(#0000 0 2px,#0006 3px);pointer-events:none;animation:roll 8s linear infinite}@keyframes roll{to{background-position:0 100px}}
section{padding:50px 0;text-align:center;border-bottom:2px dashed #ffffff22}
.coin{font:400 1.2rem 'Silkscreen';color:#ffe14d;animation:bk 1s steps(1) infinite}@keyframes bk{50%{opacity:0}}
.glow{font:400 clamp(1.4rem,5vw,2.6rem) 'Silkscreen';color:#0ff;text-shadow:0 0 10px #0ff,0 0 30px #0ff}
.ship{font-size:3rem;color:#ff2fd6;animation:zig 3s ease-in-out infinite;text-shadow:0 0 20px #ff2fd6}@keyframes zig{25%{transform:translateX(120px) rotate(20deg)}75%{transform:translateX(-120px) rotate(-20deg)}}
.cr{color:#888;font-size:12px}
.t{font:400 1.6rem 'Silkscreen';color:#ffe14d;margin:0 0 24px}
table{width:100%;border-collapse:collapse;font-size:15px}td{padding:12px 8px;text-align:left}tr:nth-child(1){color:#ff2fd6}tr:nth-child(2){color:#0ff}tr:nth-child(3){color:#7dff6b}
.rk{font-family:'Silkscreen'}.pts{font:400 1.4rem 'Silkscreen';text-align:right}.rl{font-size:12px;color:#ddd}.rl small{color:#888}
tr.in td{animation:fl .3s steps(2) 3}@keyframes fl{50%{opacity:0}}
.lvl{text-align:left;border:2px solid #0ff;padding:16px 20px;margin:16px 0;box-shadow:0 0 20px #0ff4}.lvl h3{margin:0 0 8px;font:400 1.1rem 'Silkscreen'}.lvl h3 span{background:#0ff;color:#000;padding:0 8px;margin-right:8px}.lvl p{margin:4px 0;font-size:13px}
.pws{display:grid;gap:10px;text-align:left}.pw{display:grid;grid-template-columns:200px 1fr;gap:12px;align-items:center;font-size:12px}
.seg{display:grid;grid-template-columns:repeat(10,1fr);gap:4px}.seg i{height:18px;background:#222}
.pw.in .seg i:nth-child(-n+10){background:#333}
.seg i{transition:background .1s}.pw.in .seg i{animation:on .1s forwards}.pw.in .seg i:nth-child(n+1){animation-delay:calc(var(--d,0) * 1s)}
.bon{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}.bon div{border:2px solid #ff2fd6;padding:14px;display:flex;flex-direction:column}.bon span{color:#aaa;font-size:12px}
.lng{color:#7dff6b;margin-top:20px}
.cnt{font:400 6rem/1 'Silkscreen';color:#ff2fd6;text-shadow:0 0 30px #ff2fd6}
.cts{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:20px 0}.cts a{display:flex;gap:8px;align-items:center;border:2px solid #ffe14d;color:#ffe14d;padding:10px 14px;text-decoration:none;font-size:12px}.cts a:hover{background:#ffe14d;color:#000}
.sum{color:#bbb;font-size:13px;max-width:600px;margin:auto}
.panel{background:linear-gradient(#3a1f5c,#1c0b33);border:6px solid #1c0b33;border-top:0;border-radius:0 0 20px 20px;padding:30px;display:flex;align-items:center;gap:30px;justify-content:center;transform:perspective(500px) rotateX(20deg);transform-origin:top}
.stick{width:60px;height:60px;border-radius:50%;background:#111;position:relative}.stick i{position:absolute;left:24px;top:-40px;width:12px;height:60px;background:#888;border-radius:6px;transform-origin:bottom;animation:wg 2s ease-in-out infinite}.stick i::before{content:"";position:absolute;top:-16px;left:-10px;width:32px;height:32px;border-radius:50%;background:#e00}
@keyframes wg{25%{transform:rotate(20deg)}75%{transform:rotate(-20deg)}}
.btn{width:56px;height:56px;border-radius:50%;border:0;font:400 1.2rem 'Silkscreen';color:#fff;cursor:pointer;box-shadow:0 6px 0 #000}.btn:active{transform:translateY(5px);box-shadow:0 1px 0 #000}.a{background:#ff2fd6}.b{background:#0ff;color:#000}
.slot2{background:#111;color:#ffe14d;padding:10px 14px;border:2px solid #555;font-family:'Silkscreen'}
.js [data-r]{transition:opacity .4s steps(4),transform .4s steps(4)}.js [data-r]:not(.in){opacity:0;transform:translateX(-30px)}
@media(max-width:620px){.pw{grid-template-columns:1fr}td{padding:8px 4px}.pts{font-size:1rem}.panel{gap:14px;padding:20px}}
"""
    css += ".pw.in .seg i{background:#222}" + "".join(f".seg[style*='--v:{v}'] i:nth-child(-n+{v}){{background:hsl({120-v*10},100%,55%)!important;box-shadow:0 0 8px hsl({120-v*10},100%,55%)}}" for v in range(1, 11)) + ".js .pw:not(.in) .seg i{background:#222!important;box-shadow:none!important}"
    js = r"""
$$('.pts').forEach(function(t){onView(t,function(){count(t,+t.dataset.s,2000)})});
var n=9,ct=$('#cnt');onView(ct,function(){if(CALM)return;var iv=setInterval(function(){n--;ct.textContent=n;if(n<=0){clearInterval(iv);ct.textContent='GAME ON'}},800)});
$('#ba').onclick=function(){location.href='mailto:'+CV.email};$('#bb').onclick=function(){window.scrollBy({top:innerHeight*.8,behavior:'smooth'})};
"""
    return dict(title="Arcade Cabinet", fonts=["Silkscreen", "Space Mono:wght@400;700"], vars={}, css=css, body=body, js=js)


# 14 ─────────────────────────────────────────── Holographic trading cards
def c14(p):
    X = ex(p)
    els = ["🔥", "💧", "⚡", "🌿", "🌙", "☀️", "❄️", "🌀"]
    deck = "".join(f"""<div class="tc" style="--i:{k};--o:{abs(k-3.5)};--h:{(k*45)%360}" tabindex="0"><div class="in"><div class="fr"><div class="tp"><b>{e(n)}</b><span>{v} PWR</span></div><div class="art">{els[k%8]}</div>
<p class="ty">Skill · {['Common','Uncommon','Rare','Epic','Legendary'][min(4,(v-60)//8 if v>60 else 0)]}</p><div class="pw"><i style="width:{v}%"></i></div></div><div class="bk"><span>{ini(p)}</span></div></div></div>""" for k, (n, v) in enumerate(p["skills"]))
    sets = "".join(f"""<div class="set" data-r><div class="sym">{['◆','●','▲','■'][k%4]}</div><div><small>EXPANSION · {e(x['dates'])}</small><h3>{e(x['co'])}</h3><b>{e(x['role'])}</b>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div><div class="cnt">{k+1}/{len(X)}</div></div>""" for k, x in enumerate(X))
    body = f"""<div class="bgf"></div><main><section class="hero"><div class="hold"><div class="card main" id="main"><div class="shine"></div><div class="glare"></div>
<div class="ctp"><b>{e(p['name'])}</b><span>HP {yrs(p)*30}</span></div><div class="cart"><span>{ini(p)}</span></div><p class="ct">{e(p['title'])} · {e(p['location'])}</p>
<div class="ab"><b>Ability · Ship It</b><p>{e(p['summary'][:120])}…</p></div><div class="cf"><span>#{abs(hash(p['name']))%999:03d}</span><span>★ ULTRA RARE ★</span></div></div></div>
<div class="txt"><p class="k">Collector's Edition · {2026}</p><h1>{e(first(p))}<em>{e(last(p))}</em></h1><p>{e(p['summary'])}</p><p class="hint">↖ Tilt the card · Hover the deck · Click to flip</p></div></section>
<h2 data-r>The Deck <small>· {len(p['skills'])} skill cards</small></h2><div class="deck" id="deck">{deck}</div><button class="shuffle" id="sh">⟲ Shuffle deck</button>
<h2 data-r>Expansion Sets <small>· experience</small></h2><div class="sets">{sets}</div>
<h2 data-r>Promo Cards <small>· education & certs</small></h2><div class="promo">{''.join(f'<div class="pr" data-r><div class="foil"></div><b>{e(x["deg"])}</b><span>{e(x["sch"])}</span><em>{e(x["dates"])} · {e(x["note"])}</em></div>' for x in ed(p))}{''.join(f'<div class="pr" data-r><div class="foil"></div><b>{e(a)}</b><em>{b}</em></div>' for a,b in p['certs'])}</div>
<h2 data-r>Trade With Me <small>· contact</small></h2><div class="trade">{''.join(f'<a href="{h}" data-r>{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div>
<p class="foot">{' · '.join(e(n) for n,_ in p['languages'])} — {' · '.join(e(x) for x in p['interests'])}</p></main>"""
    css = r"""
body{background:#0e0c1d;color:#f5f3ff;font:16px/1.6 'Nunito',sans-serif;overflow-x:clip}
.bgf{position:fixed;inset:-20%;background:conic-gradient(from 0deg at 50% 50%,#ff6ec7,#7873f5,#4ade80,#facc15,#ff6ec7);filter:blur(120px);opacity:.25;animation:sp 30s linear infinite;z-index:-1}@keyframes sp{to{transform:rotate(1turn)}}
main{max-width:1150px;margin:auto;padding:30px 24px 80px}
.hero{min-height:100vh;display:grid;grid-template-columns:minmax(260px,380px) 1fr;gap:60px;align-items:center}
.hold{perspective:1000px}.card{width:100%;aspect-ratio:63/88;border-radius:20px;position:relative;padding:16px;background:linear-gradient(160deg,#ffe27a,#f7a8ff 50%,#7cd8ff);transform-style:preserve-3d;transform:rotateY(var(--ry,0deg)) rotateX(var(--rx,0deg));transition:transform .1s;box-shadow:0 40px 80px -20px #000c;color:#1a1530;border:10px solid #f5d76e;overflow:hidden}
.js .card{animation:intro 1.6s cubic-bezier(.2,.8,.2,1)}@keyframes intro{from{transform:rotateY(540deg) scale(.4);opacity:0}}
.shine{position:absolute;inset:0;background:repeating-linear-gradient(115deg,#ff000055 0,#ffff0055 6%,#00ff0055 12%,#00ffff55 18%,#0000ff55 24%,#ff00ff55 30%,#ff000055 36%);background-size:300% 300%;background-position:var(--gx,50%) var(--gy,50%);mix-blend-mode:color-dodge;opacity:.7;pointer-events:none}
.glare{position:absolute;inset:0;background:radial-gradient(circle at var(--gx,50%) var(--gy,50%),#ffffffcc,transparent 45%);mix-blend-mode:overlay;pointer-events:none}
.ctp{display:flex;justify-content:space-between;font:400 1.1rem 'Bowlby One',sans-serif}.ctp span{color:#c0262d}
.cart{height:44%;margin:10px 0;border:4px solid #c9a227;border-radius:8px;background:radial-gradient(circle at 30% 30%,#fff,#7cd8ff 40%,#4338ca);display:grid;place-items:center}
.cart span{font:400 4.6rem 'Bowlby One';color:#fff;text-shadow:0 6px 0 #4338ca,0 0 40px #fff}
.ct{font-size:12px;font-style:italic;text-align:center;margin:0;background:#c9a22755;border-radius:20px}
.ab{background:#ffffffaa;border-radius:10px;padding:8px 12px;margin-top:8px;font-size:12px}.ab b{font-family:'Bowlby One';font-weight:400}.ab p{margin:2px 0 0}
.cf{display:flex;justify-content:space-between;font-size:11px;font-weight:800;position:absolute;bottom:12px;left:16px;right:16px}
.k{color:#facc15;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:13px}
h1{font:400 clamp(3rem,8vw,6rem)/.9 'Bowlby One';margin:.1em 0}h1 em{display:block;font-style:normal;background:linear-gradient(90deg,#ff6ec7,#7873f5,#4ade80,#facc15);-webkit-background-clip:text;color:transparent;background-size:200%;animation:gs 4s linear infinite}@keyframes gs{to{background-position:200%}}
.hint{color:#a5a0c8;font-size:13px}
h2{font:400 clamp(1.8rem,4vw,2.8rem) 'Bowlby One';margin:110px 0 30px}h2 small{font:600 1rem 'Nunito';color:#a5a0c8}
.deck{position:relative;height:330px;display:flex;justify-content:center}
.tc{position:absolute;width:180px;height:252px;perspective:800px;transform:translateX(calc((var(--i) - 3.5) * 46px)) rotate(calc((var(--i) - 3.5) * 6deg)) translateY(calc(var(--o) * 8px));transform-origin:50% 120%;transition:transform .6s cubic-bezier(.2,1.2,.4,1);cursor:pointer}
.deck:hover .tc,.deck.fan .tc{transform:translateX(calc((var(--i) - 3.5) * 130px)) rotate(calc((var(--i) - 3.5) * 4deg))}
.tc:hover{z-index:5}.tc:hover .in{transform:translateY(-30px) scale(1.08)}
.in{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .6s}.tc.flip .in{transform:rotateY(180deg)}
.fr,.bk{position:absolute;inset:0;border-radius:14px;backface-visibility:hidden;border:6px solid #f5d76e;box-shadow:0 20px 40px -10px #000a}
.fr{background:linear-gradient(160deg,hsl(var(--h),90%,80%),hsl(calc(var(--h) + 60),80%,60%));color:#1a1530;padding:10px;display:flex;flex-direction:column}
.tp{display:flex;justify-content:space-between;font-size:12px}.tp b{font:400 13px/1.2 'Bowlby One'}.tp span{font-weight:800;white-space:nowrap}
.art{flex:1;display:grid;place-items:center;font-size:62px;background:#ffffff66;border-radius:8px;margin:6px 0}.ty{font-size:11px;font-style:italic;margin:0}
.pw{height:8px;background:#0002;border-radius:6px;overflow:hidden}.pw i{display:block;height:100%;background:#1a1530}
.bk{transform:rotateY(180deg);background:repeating-conic-gradient(#4338ca 0 25%,#7873f5 0 50%) 0 0/24px 24px;display:grid;place-items:center}.bk span{font:400 3rem 'Bowlby One';color:#facc15;background:#1a1530;border-radius:50%;width:96px;height:96px;display:grid;place-items:center}
.shuffle{display:block;margin:10px auto 0;background:#facc15;border:0;border-radius:30px;padding:12px 26px;font:800 15px 'Nunito';cursor:pointer}
.sets{display:grid;gap:18px}.set{display:grid;grid-template-columns:70px 1fr auto;gap:20px;background:#ffffff0d;border:1px solid #ffffff22;border-radius:18px;padding:22px}
.sym{width:70px;height:70px;border-radius:50%;display:grid;place-items:center;font-size:2rem;background:linear-gradient(135deg,#ff6ec7,#7873f5)}
.set small{color:#facc15;font-weight:800;letter-spacing:.15em}.set h3{font:400 1.6rem 'Bowlby One';margin:0}.set b{color:#7cd8ff}.set ul{margin:6px 0 0;padding-left:18px;color:#cfcbe8}.cnt{font:400 1.2rem 'Bowlby One';color:#a5a0c8}
.promo{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.pr{position:relative;overflow:hidden;border-radius:14px;padding:22px;background:#1d1a35;border:2px solid #f5d76e;display:flex;flex-direction:column}.pr em{color:#a5a0c8;font-size:13px;font-style:normal}
.foil{position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,#ffffff44 45%,#ff6ec744 50%,#7cd8ff44 55%,transparent 70%);background-size:250% 100%;animation:fo 3s linear infinite;pointer-events:none}@keyframes fo{from{background-position:150% 0}to{background-position:-100% 0}}
.trade{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.trade a{display:flex;gap:10px;align-items:center;padding:16px;border-radius:14px;background:linear-gradient(135deg,#ff6ec722,#7873f522);border:1px solid #ffffff33;text-decoration:none;transition:.3s;overflow-wrap:anywhere}.trade a:hover{transform:rotate(-2deg) scale(1.04);background:linear-gradient(135deg,#ff6ec7,#7873f5)}
.foot{text-align:center;color:#a5a0c8;margin-top:60px}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:rotateY(60deg) translateX(40px)}
@media(max-width:760px){.hero{grid-template-columns:1fr}.hold{max-width:300px;margin:auto}.tc{width:120px;height:168px;transform:translateX(calc((var(--i) - 3.5) * 22px)) rotate(calc((var(--i) - 3.5) * 6deg))}.deck:hover .tc,.deck.fan .tc{transform:translateX(calc((var(--i) - 3.5) * 30px)) rotate(calc((var(--i) - 3.5) * 8deg))}.art{font-size:38px}.deck{height:260px}.set{grid-template-columns:1fr}.cnt{display:none}}
"""
    js = r"""
var c=$('#main');function tilt(x,y){c.style.setProperty('--ry',(x-.5)*30+'deg');c.style.setProperty('--rx',(.5-y)*30+'deg');c.style.setProperty('--gx',x*100+'%');c.style.setProperty('--gy',y*100+'%')}
$('.hero').addEventListener('pointermove',function(ev){var r=c.getBoundingClientRect();tilt(clamp((ev.clientX-r.left)/r.width,0,1),clamp((ev.clientY-r.top)/r.height,0,1))});
$('.hero').addEventListener('pointerleave',function(){tilt(.5,.5)});
if(!CALM)loop(function(t){if(!$('.hero:hover'))tilt(.5+Math.sin(t*.8)*.25,.5+Math.cos(t*.6)*.2)});
$$('.tc').forEach(function(t){t.onclick=function(){t.classList.toggle('flip')}});
onView($('#deck'),function(d){d.classList.add('fan');setTimeout(function(){d.classList.remove('fan')},2200)},.5);
$('#sh').onclick=function(){var t=$$('.tc');var o=t.map(function(_,i){return i}).sort(function(){return Math.random()-.5});t.forEach(function(x,i){x.style.setProperty('--i',o[i]);x.classList.add('flip');setTimeout(function(){x.classList.remove('flip')},500+i*80)})};
"""
    return dict(title="Holo Trading Cards", fonts=["Bowlby One", "Nunito:wght@400;600;800"], vars={}, css=css, body=body, js=js)


# 15 ─────────────────────────────────────────── Chess board
def c15(p):
    X = ex(p)
    pieces = [("♚", "King", "Profile", f"<h3>{e(p['name'])}</h3><p class='r'>{e(p['title'])} · {e(p['location'])}</p><p>{e(p['summary'])}</p>"),
              ("♛", "Queen", "Experience", "".join(f"<div class='mv'><span>{k+1}.</span><div><b>{e(x['role'])}</b> — {e(x['co'])}<br><small>{e(x['dates'])}</small><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul></div></div>" for k, x in enumerate(X))),
              ("♜", "Rook", "Skills", "".join(f"<div class='sk'><span>{e(n)}</span><i style='--v:{v}%'></i><b>{v}</b></div>" for n, v in p["skills"])),
              ("♝", "Bishop", "Education", "".join(f"<div class='mv'><span>♗</span><div><b>{e(x['deg'])}</b><br>{e(x['sch'])} · <small>{e(x['dates'])} · {e(x['note'])}</small></div></div>" for x in ed(p)) + "".join(f"<div class='mv'><span>✓</span><div><b>{e(a)}</b> <small>{b}</small></div></div>" for a, b in p["certs"])),
              ("♞", "Knight", "Projects & Languages", "".join(f"<div class='mv'><span>♘</span><div><b>{e(a)}</b><br><small>{e(b)}</small></div></div>" for a, b in p["projects"]) + "<p>" + " · ".join(f"{e(n)} {'●'*v}" for n, v in p["languages"]) + "</p>"),
              ("♟", "Pawn", "Contact", "".join(f"<a href='{h}' class='ct'>{ic(i)} {e(l)}</a>" for i, l, h in contacts(p)))]
    sq = []
    place = {(0, 4): 0, (0, 3): 1, (0, 0): 2, (0, 2): 3, (0, 6): 4, (1, 4): 5}
    for r in range(8):
        for c in range(8):
            k = place.get((r, c))
            pc = f'<button class="pc" data-k="{k}" title="{pieces[k][1]} · {pieces[k][2]}">{pieces[k][0]}<em>{pieces[k][2]}</em></button>' if k is not None else ""
            dec = "♙" if r == 6 else ("♖♘♗♕♔♗♘♖"[c] if r == 7 else "")
            sq.append(f'<div class="sq {"d" if (r+c)%2 else "l"}" style="--r:{r};--c:{c}">{pc}{f"<span class=op>{dec}</span>" if dec else ""}</div>')
    panels = "".join(f'<article class="pn" id="pn{k}" data-r><div class="ph"><span>{g}</span><div><small>{nm}</small><h2>{t}</h2></div></div>{c}</article>' for k, (g, nm, t, c) in enumerate(pieces))
    body = f"""<header class="top"><p>Grandmaster of {e(p['title'])}</p><h1>{e(p['name'])}</h1><p class="op2">Opening: The {e(last(p))} Gambit · {yrs(p)} years rated play</p></header>
<div class="arena"><div class="board-w"><div class="board" id="bd">{''.join(sq)}</div><div class="files">{''.join(f'<span>{c}</span>' for c in 'abcdefgh')}</div><p class="hint">Click a piece to read its story</p></div>
<div class="panels" id="pns">{panels}</div></div>
<footer class="ft"><span>{' · '.join(e(x) for x in p['interests'])}</span><span>Checkmate? <a href="mailto:{e(p['email'])}">Make your move →</a></span></footer>"""
    css = r"""
body{background:#14110d;color:#efe6d2;font:16px/1.65 'Lora',serif;overflow-x:clip}
.top{text-align:center;padding:70px 20px 30px}.top p{letter-spacing:.3em;text-transform:uppercase;color:#c8a45a;font-size:13px;margin:0}
h1{font:600 clamp(2.8rem,8vw,6rem)/1 'Cormorant SC',serif;margin:.1em 0;background:linear-gradient(#fff4dc,#c8a45a);-webkit-background-clip:text;color:transparent}
.op2{font-style:italic;text-transform:none!important;letter-spacing:.05em!important}
.arena{display:grid;grid-template-columns:minmax(300px,560px) 1fr;gap:50px;max-width:1240px;margin:auto;padding:20px 24px 80px;align-items:start}
.board-w{position:sticky;top:20px}
.board{display:grid;grid-template-columns:repeat(8,1fr);aspect-ratio:1;border:14px solid #3b2a1a;border-radius:6px;box-shadow:0 0 0 2px #c8a45a,0 40px 80px #000;transform:perspective(1200px) rotateX(18deg);transition:transform 1s}
.board:hover{transform:perspective(1200px) rotateX(0)}
.sq{position:relative;display:grid;place-items:center}.l{background:#ecd9b4}.d{background:#9a6b3f}
.js .sq{animation:drop .5s calc((var(--r) + var(--c)) * 40ms) both cubic-bezier(.3,1.4,.5,1)}@keyframes drop{from{transform:translateY(-40px) scale(.6);opacity:0}}
.op{font-size:clamp(1.2rem,4vw,2.6rem);color:#2a1d12;opacity:.35}
.pc{background:none;border:0;font-size:clamp(1.6rem,5vw,3.2rem);color:#fffaf0;text-shadow:0 3px 0 #3b2a1a,0 0 2px #000;cursor:pointer;position:relative;transition:transform .3s;line-height:1;padding:0}
.pc em{position:absolute;bottom:115%;left:50%;transform:translateX(-50%);font:12px 'Lora';white-space:nowrap;background:#14110d;color:#c8a45a;padding:2px 8px;border-radius:4px;opacity:0;transition:.2s;pointer-events:none}
.pc:hover{transform:translateY(-10px) scale(1.15)}.pc:hover em{opacity:1}.pc.on{animation:hop .6s}@keyframes hop{40%{transform:translateY(-28px) rotate(-10deg)}}
.sq:has(.pc.on){box-shadow:inset 0 0 0 4px #e8c25a,inset 0 0 30px #e8c25a}
.files{display:flex;justify-content:space-around;padding:6px 14px;color:#c8a45a;font-style:italic}.hint{text-align:center;color:#8f8370;font-style:italic}
.panels{display:grid;gap:26px}
.pn{background:linear-gradient(#211b14,#18130e);border:1px solid #c8a45a55;border-radius:8px;padding:26px 30px;transition:box-shadow .5s,transform .5s}.pn.hl{box-shadow:0 0 0 2px #e8c25a,0 0 50px #e8c25a44;transform:scale(1.02)}
.ph{display:flex;gap:16px;align-items:center;border-bottom:1px solid #c8a45a44;margin-bottom:16px;padding-bottom:12px}.ph span{font-size:3rem;color:#e8c25a;line-height:1}.ph small{color:#8f8370;font-style:italic}.ph h2{margin:0;font:600 1.8rem 'Cormorant SC'}
.pn h3{font:600 1.6rem 'Cormorant SC';margin:0}.r{color:#c8a45a}
.mv{display:flex;gap:14px;padding:8px 0}.mv>span{color:#c8a45a;font-weight:700;min-width:24px}.mv ul{margin:6px 0 0;padding-left:18px;color:#d2c6ad}.mv small{color:#8f8370}
.sk{display:grid;grid-template-columns:160px 1fr 34px;gap:12px;align-items:center;margin:6px 0}.sk i{height:8px;background:linear-gradient(90deg,#ecd9b4 var(--v),#3b2a1a var(--v));border-radius:4px}.sk b{color:#c8a45a}
.ct{display:flex;align-items:center;gap:10px;padding:10px 0;text-decoration:none;border-bottom:1px dashed #c8a45a33;overflow-wrap:anywhere}.ct:hover{color:#e8c25a;padding-left:8px;transition:.2s}
.ft{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;padding:30px 24px;border-top:1px solid #c8a45a33;max-width:1240px;margin:auto;color:#8f8370}.ft a{color:#e8c25a}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateX(40px)}
@media(max-width:900px){.arena{grid-template-columns:1fr}.board-w{position:relative}.sk{grid-template-columns:1fr 34px}.sk i{grid-column:1/-1;grid-row:2}}
"""
    js = r"""
$$('.pc').forEach(function(b){b.onclick=function(){$$('.pc.on').forEach(function(x){x.classList.remove('on')});b.classList.add('on');var pn=$('#pn'+b.dataset.k);$$('.pn.hl').forEach(function(x){x.classList.remove('hl')});pn.classList.add('hl');pn.classList.add('in');pn.scrollIntoView({behavior:'smooth',block:'center'})}});
if(!CALM){var ord=[0,1,2,3,4,5],k=0;setInterval(function(){var b=$$('.pc')[ord[k++%6]];b.classList.remove('on');void b.offsetWidth;b.classList.add('on')},2600)}
"""
    return dict(title="Chess Board", fonts=["Cormorant SC:wght@600", "Lora:ital@0;1"], vars={}, css=css, body=body, js=js)


# 16 ─────────────────────────────────────────── Casino table (slot reels + dealt cards + chip stacks)
def c16(p):
    X = ex(p)
    suits = ["♠", "♥", "♦", "♣"]
    cards = "".join(f"""<div class="pc" style="--i:{k}"><div class="cn"><b>{['A','K','Q','J'][k%4]}</b><span class="s{k%4}">{suits[k%4]}</span></div><h3>{e(x['co'])}</h3><p class="rl">{e(x['role'])}</p><small>{e(x['dates'])} · {e(x['loc'])}</small>
<ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul><div class="cn b"><b>{['A','K','Q','J'][k%4]}</b><span class="s{k%4}">{suits[k%4]}</span></div></div>""" for k, x in enumerate(X))
    chips = "".join(f'<div class="stk" data-r="{k*90}"><div class="pile" style="--n:{v//10};--c:{["#d62828","#1d4ed8","#15803d","#111","#7c3aed","#ea580c","#0891b2","#be185d"][k%8]}">{"".join(f"<i style=--j:{j}></i>" for j in range(v//10))}</div><b>{v}</b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    reel_words = [[p["name"].split()[0], "★", "7", "♦", "BAR"], [p["title"].split()[0], "♣", "7", "BAR", "★"], [str(yrs(p)) + " YRS", "♥", "★", "7", "BAR"]]
    reels = "".join(f'<div class="reel"><div class="strip" style="--d:{k}">' + "".join(f"<span>{e(w)}</span>" for w in (ws * 3)) + "</div></div>" for k, ws in enumerate(reel_words))
    body = f"""<div class="felt"><header class="hero"><p class="lux">✦ The Grand {e(last(p))} ✦</p><h1>{e(p['name'])}</h1><p class="ttl">{e(p['title'])} · {e(p['location'])}</p>
<div class="slot"><div class="lights"></div><div class="reels">{reels}</div><button class="lever" id="lev" aria-label="Pull lever"><i></i></button><div class="win" id="win">JACKPOT · HIRE {e(first(p).upper())}</div></div>
<p class="sum">{e(p['summary'])}</p></header>
<section><h2 data-r><span>♠</span> The Hand <span>♥</span></h2><p class="sub" data-r>experience · dealt face up</p><div class="hand" data-r>{cards}</div></section>
<section><h2 data-r><span>♦</span> Chip Stacks <span>♣</span></h2><p class="sub" data-r>skills · all in</p><div class="chips">{chips}</div></section>
<section><h2 data-r><span>♠</span> House Rules <span>♦</span></h2><div class="rules">{''.join(f'<div data-r><b>{e(x["deg"])}</b><span>{e(x["sch"])} · {e(x["dates"])} · {e(x["note"])}</span></div>' for x in ed(p))}{''.join(f'<div data-r><b>♛ {e(a)}</b><span>{b}</span></div>' for a,b in p['certs'])}</div>
<p class="sub" data-r>Also plays: {' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></section>
<section><h2 data-r><span>♥</span> Cash Out <span>♣</span></h2><div class="tok">{''.join(f'<a href="{h}" class="token" data-r><span>{ic(i,22)}</span><em>{e(l)}</em></a>' for i,l,h in contacts(p))}</div></section></div>"""
    css = r"""
body{background:#062b1a;color:#f8f1dc;font:16px/1.6 'Josefin Sans',sans-serif;overflow-x:clip}
.felt{background:radial-gradient(ellipse at center,#0f6b3f,#073d24 70%,#04210f);min-height:100vh;padding:0 20px 80px;position:relative}
.felt::before{content:"";position:fixed;inset:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)' opacity='.12'/%3E%3C/svg%3E");pointer-events:none}
.hero{text-align:center;padding:70px 0 40px}.lux{color:#e5c370;letter-spacing:.4em;font-size:14px}
h1{font:400 clamp(3rem,9vw,7rem)/1 'Limelight',serif;margin:.1em 0;color:#f6d77a;text-shadow:0 2px 0 #8a6b1d,0 0 40px #f6d77a55}
.ttl{letter-spacing:.2em;text-transform:uppercase}
.slot{position:relative;max-width:560px;margin:30px auto;background:linear-gradient(#b3261e,#6d0f0a);border-radius:24px 24px 12px 12px;padding:30px 70px 30px 26px;box-shadow:0 30px 60px #000a,inset 0 0 0 6px #e5c370}
.lights{position:absolute;inset:8px;border-radius:20px;background:radial-gradient(circle,#ffe58a 3px,transparent 4px) 0 0/22px 22px;-webkit-mask:linear-gradient(#000 0 0) top/100% 14px no-repeat,linear-gradient(#000 0 0) bottom/100% 14px no-repeat;mask:linear-gradient(#000 0 0) top/100% 14px no-repeat,linear-gradient(#000 0 0) bottom/100% 14px no-repeat;animation:ch .4s steps(1) infinite}@keyframes ch{50%{background-position:11px 0;filter:brightness(.5)}}
.reels{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;background:#111;padding:8px;border-radius:10px}
.reel{height:80px;overflow:hidden;background:linear-gradient(#ddd,#fff 30%,#fff 70%,#ddd);border-radius:6px}
.strip{display:flex;flex-direction:column;transform:translateY(0)}.strip span{height:80px;display:grid;place-items:center;font:400 clamp(.8rem,2.6vw,1.3rem) 'Limelight';color:#6d0f0a;text-align:center;padding:0 4px}
.strip.spin{animation:roll .12s linear infinite}@keyframes roll{to{transform:translateY(-400px)}}
.lever{position:absolute;right:18px;top:20px;width:20px;height:110px;background:linear-gradient(90deg,#999,#eee,#999);border:0;border-radius:10px;cursor:pointer;transform-origin:bottom;transition:transform .3s}
.lever i{position:absolute;top:-22px;left:-10px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff7a7a,#b3261e)}.lever.down{transform:scaleY(-.6)}
.win{margin-top:14px;font:400 1.1rem 'Limelight';color:#ffe58a;opacity:0;transition:.4s;text-shadow:0 0 14px #ffe58a}.win.on{opacity:1;animation:pu .5s 3}@keyframes pu{50%{transform:scale(1.15)}}
.sum{max-width:640px;margin:20px auto}
section{max-width:1150px;margin:auto;padding-top:80px}
h2{font:400 clamp(2rem,5vw,3.4rem) 'Limelight';text-align:center;margin:0;color:#f6d77a}h2 span{color:#f8f1dc;font-size:.7em}.sub{text-align:center;letter-spacing:.3em;text-transform:uppercase;font-size:13px;color:#b8d8c2}
.hand{display:flex;justify-content:center;flex-wrap:wrap;gap:24px;margin-top:40px;perspective:1000px}
.pc{width:300px;background:#fffdf6;color:#1b1b1b;border-radius:16px;padding:20px 24px 50px;position:relative;box-shadow:0 20px 40px #0008;transform:rotate(calc((var(--i) - 1) * 4deg))}
.pc:hover{transform:translateY(-16px) rotate(0) scale(1.03);z-index:3;transition:.3s}
.cn{display:flex;flex-direction:column;align-items:center;width:30px;line-height:1}.cn b{font:400 1.6rem 'Limelight'}.cn span{font-size:1.4rem}.cn.b{position:absolute;right:18px;bottom:14px;transform:rotate(180deg)}
.s1,.s2{color:#c1121f}.pc h3{font:400 1.5rem 'Limelight';margin:10px 0 0}.rl{color:#0f6b3f;font-weight:700;margin:0}.pc small{color:#777}.pc ul{padding-left:18px;font-size:14px}
.js .hand .pc{transition:transform .8s calc(var(--i) * .25s) cubic-bezier(.2,.8,.2,1),opacity .5s calc(var(--i) * .25s)}.js .hand:not(.in) .pc{transform:translate(30vw,-40vh) rotate(200deg);opacity:0}.js .hand[data-r]:not(.in){opacity:1;transform:none}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:30px;margin-top:40px;align-items:flex-end}
.stk{text-align:center;width:100px}.pile{position:relative;height:calc(var(--n) * 12px + 40px);width:84px;margin:auto}
.pile i{position:absolute;left:0;bottom:calc(var(--j) * 12px);width:84px;height:26px;border-radius:50%;background:var(--c);box-shadow:0 4px 0 color-mix(in srgb,var(--c),#000 40%),inset 0 0 0 6px #fff4;border:3px dashed #fff8;transition:transform .4s calc(var(--j) * 60ms) cubic-bezier(.3,1.6,.5,1),opacity .3s calc(var(--j) * 60ms)}
.js .stk:not(.in) .pile i{transform:translateY(-200px);opacity:0}.stk b{font:400 1.4rem 'Limelight';color:#f6d77a;display:block}.stk span{font-size:13px}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin:40px 0 20px}.rules div{border:2px solid #e5c370;border-radius:12px;padding:18px;display:flex;flex-direction:column;background:#04210f88}.rules span{color:#b8d8c2;font-size:14px}
.tok{display:flex;flex-wrap:wrap;justify-content:center;gap:24px;margin-top:40px}
.token{width:160px;height:160px;border-radius:50%;background:repeating-conic-gradient(#b3261e 0 15deg,#fff 0 30deg);display:grid;place-items:center;text-decoration:none;color:#1b1b1b;box-shadow:0 10px 30px #000a;transition:transform .6s}
.token span{display:none}.token em{width:120px;height:120px;border-radius:50%;background:#fffdf6;display:grid;place-items:center;text-align:center;font:600 11px 'Josefin Sans';font-style:normal;padding:12px;overflow-wrap:anywhere;border:3px dashed #b3261e}
.token:hover{transform:rotate(360deg) scale(1.08)}
.js [data-r]{transition:opacity .7s,transform .7s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
"""
    js = r"""
var lev=$('#lev'),st=$$('.strip');function spin(){lev.classList.add('down');setTimeout(function(){lev.classList.remove('down')},300);$('#win').classList.remove('on');
st.forEach(function(s,i){s.classList.add('spin');setTimeout(function(){s.classList.remove('spin');s.style.transform='translateY(0)';s.animate([{transform:'translateY(-30px)'},{transform:'translateY(0)'}],{duration:300,easing:'cubic-bezier(.3,1.8,.5,1)'});if(i===2)$('#win').classList.add('on')},900+i*500)})}
lev.onclick=spin;if(!CALM)setTimeout(spin,600);else $('#win').classList.add('on');
"""
    return dict(title="Casino Royale Table", fonts=["Limelight", "Josefin Sans:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 17 ─────────────────────────────────────────── Jigsaw (sections are puzzle pieces that snap together)
def c17(p):
    X = ex(p)
    cols = ["#ff6b6b", "#feca57", "#48dbfb", "#1dd1a1", "#a29bfe", "#ff9ff3", "#54a0ff", "#ff9f43"]
    pieces = [("Hello!", f"<h1>{e(p['name'])}</h1><p class='t'>{e(p['title'])}</p><p>{e(p['summary'])}</p>", 2)]
    pieces += [(e(x["dates"]), f"<h3>{e(x['role'])}</h3><p class='t'>{e(x['co'])} · {e(x['loc'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul>", 1) for x in X]
    pieces += [("Skills", "<div class='bub'>" + "".join(f"<span style='--s:{.7+v/220}'>{e(n)}</span>" for n, v in p["skills"]) + "</div>", 1)]
    pieces += [("Learning", "".join(f"<p><b>{e(x['deg'])}</b><br>{e(x['sch'])} · {e(x['dates'])}</p>" for x in ed(p)), 1)]
    pieces += [("Badges", "".join(f"<p>🏅 <b>{e(a)}</b> {b}</p>" for a, b in p["certs"]) + "<p>🗣 " + ", ".join(e(n) for n, _ in p["languages"]) + "</p>", 1)]
    pieces += [("Say hi", "".join(f"<a href='{h}'>{ic(i)} {e(l)}</a>" for i, l, h in contacts(p)), 2)]
    pz = "".join(f'<div class="hole" data-r style="grid-column:span {w}"><div class="pz" style="--c:{cols[k%8]};--sx:{(k*37)%80-40}vw;--sy:{(k*53)%60-30}vh;--rot:{(k*67)%360-180}deg"><span class="nub t"></span><span class="nub r"></span><small>{lab}</small>{c}</div></div>' for k, (lab, c, w) in enumerate(pieces))
    body = f"""<header class="intro"><div class="box"><div class="lid">{len(pieces)} PIECES</div><p>Ages 0–99 · {yrs(p)} years of play</p><h2>The {e(first(p))} Puzzle</h2></div><p class="go">scroll to assemble ✦ every piece snaps into place</p><div class="prog"><i id="pb"></i></div></header>
<main class="grid">{pz}</main><p class="ok" id="ok">🎉 Puzzle complete — {e(' · '.join(p['interests']))}</p>"""
    css = r"""
body{background:#fdf6ec;color:#2d2a32;font:16px/1.6 'Fredoka',sans-serif;overflow-x:clip;background-image:radial-gradient(#e8dccb 1.5px,transparent 1.5px);background-size:26px 26px}
.intro{min-height:80vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20px}
.box{width:min(420px,90vw);aspect-ratio:4/3;background:linear-gradient(135deg,#ff6b6b,#feca57 50%,#48dbfb);border-radius:18px;box-shadow:0 30px 0 -10px #0002,0 40px 60px -20px #0005;padding:24px;display:flex;flex-direction:column;justify-content:flex-end;color:#fff;position:relative;transform:rotate(-4deg);animation:wob 4s ease-in-out infinite}
@keyframes wob{50%{transform:rotate(3deg) translateY(-10px)}}
.lid{position:absolute;top:18px;right:18px;background:#fff;color:#ff6b6b;font-weight:700;padding:4px 12px;border-radius:20px}
.box h2{font:700 clamp(1.8rem,5vw,2.8rem)/1 'Fredoka';margin:0;text-shadow:0 3px 0 #0003}.box p{margin:0}
.go{margin-top:30px;color:#8a8090}.prog{width:min(400px,80vw);height:12px;background:#0001;border-radius:10px;overflow:hidden}.prog i{display:block;height:100%;width:0;background:linear-gradient(90deg,#ff6b6b,#feca57,#1dd1a1);border-radius:10px;transition:width .4s}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;max-width:1100px;margin:auto;padding:20px}
.pz{background:var(--c);border-radius:18px;padding:34px 28px 28px;position:relative;box-shadow:inset 0 -6px 0 #0002,0 10px 20px -8px #0004;color:#1d1b20}
.pz::after{content:"";position:absolute;inset:8px;border:2px dashed #ffffff88;border-radius:12px;pointer-events:none}
.nub{position:absolute;width:44px;height:44px;border-radius:50%;background:var(--c)}.nub.t{top:-20px;left:40%}.nub.r{right:-20px;top:40%;z-index:1}
.pz small{position:relative;z-index:2;display:inline-block;background:#fff;padding:2px 12px;border-radius:20px;font-weight:600;font-size:13px}
.pz h1{font:700 clamp(2.4rem,6vw,4.4rem)/1 'Fredoka';margin:.2em 0}.pz h3{font:700 1.4rem/1.2 'Fredoka';margin:.4em 0 0}.t{font-weight:600;opacity:.8;margin:.2em 0}
.pz ul{padding-left:18px;margin:6px 0 0}.pz p{margin:.4em 0}
.bub{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.bub span{background:#fff;border-radius:30px;padding:4px 12px;font-size:calc(14px * var(--s));font-weight:600;transition:.2s}.bub span:hover{transform:scale(1.15) rotate(-4deg)}
.pz a{display:flex;align-items:center;gap:8px;text-decoration:none;font-weight:600;padding:6px 0;overflow-wrap:anywhere}.pz a:hover{transform:translateX(6px);transition:.2s}
.hole{border-radius:18px;background:repeating-linear-gradient(45deg,#0000 0 10px,#0000000a 10px 20px);outline:3px dashed #d8cbb8;outline-offset:-3px}.hole>.pz{height:100%}
.js .hole .pz{transition:transform 1.1s cubic-bezier(.3,1.3,.5,1),opacity .6s}.js .hole:not(.in) .pz{transform:translate(var(--sx),var(--sy)) rotate(var(--rot)) scale(.6);opacity:0}
.hole.in{animation:snap .3s 1.05s}@keyframes snap{50%{transform:scale(1.03)}}
.ok{text-align:center;font-size:1.3rem;font-weight:600;padding:60px 20px;opacity:0;transition:1s}.ok.on{opacity:1}
@media(max-width:760px){.grid{grid-template-columns:1fr}.hole{grid-column:auto!important}.nub.r{display:none}}
"""
    js = r"""
var P=$$('.hole');addEventListener('scroll',function(){var n=P.filter(function(x){return x.classList.contains('in')}).length;$('#pb').style.width=n/P.length*100+'%';if(n===P.length)$('#ok').classList.add('on')});
if(CALM){$('#pb').style.width='100%';$('#ok').classList.add('on')}
"""
    return dict(title="Jigsaw Puzzle", fonts=["Fredoka:wght@400;600;700"], vars={}, css=css, body=body, js=js)


# 18 ─────────────────────────────────────────── Level-select world map (token travels along path)
def c18(p):
    X = ex(p)[::-1]
    nodes = [("🏫", "Academy", f"{e(ed(p)[0]['deg'])}<br><small>{e(ed(p)[0]['sch'])} · {e(ed(p)[0]['dates'])}</small>")] + \
            [(["🌲", "🏜️", "🏔️", "🌋"][k % 4], e(x["co"]), f"<b>{e(x['role'])}</b><br><small>{e(x['dates'])}</small><ul>{''.join(f'<li>{e(b)}</li>' for b in x['pts'])}</ul>") for k, x in enumerate(X)] + \
            [("🏰", "Your Castle", f"Next level: your team.<br><a href='mailto:{e(p['email'])}'>Send a quest →</a>")]
    n = len(nodes)
    pos = [(15 + (70 if k % 2 else 0), 8 + k * (84 / (n - 1))) for k in range(n)]
    d = f"M {pos[0][0]} {pos[0][1]}" + "".join(f" C {pos[k-1][0]} {(pos[k-1][1]+pos[k][1])/2}, {pos[k][0]} {(pos[k-1][1]+pos[k][1])/2}, {pos[k][0]} {pos[k][1]}" for k in range(1, n))
    nd = "".join(f'<div class="nd" style="left:{x}%;top:{y}%" data-k="{k}"><div class="isl">{ic_}</div><div class="lb"><small>LEVEL {k+1}</small><b>{t}</b></div><div class="pop">{c}</div></div>' for k, ((ic_, t, c), (x, y)) in enumerate(zip(nodes, pos)))
    body = f"""<header class="hd"><div class="sc"><h1>{e(first(p))}'s<br><span>Adventure</span></h1><p>{e(p['title'])} · {e(p['location'])}</p></div><p class="pp">{e(p['summary'])}</p></header>
<div class="mapw"><div class="map" id="map"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="{d}" class="road"/><path d="{d}" class="lit" id="lit"/></svg>{nd}<div class="tok" id="tok">🧭</div></div></div>
<section class="extras"><div class="pnl"><h2>Power-ups</h2>{''.join(f'<div class="pu"><span>{e(n)}</span><i style="--v:{v}%"></i></div>' for n,v in p['skills'])}</div>
<div class="pnl"><h2>Treasure</h2>{''.join(f'<p>💎 <b>{e(a)}</b> — {e(b)}</p>' for a,b in p['projects'])}{''.join(f'<p>🏆 {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div class="pnl"><h2>Party</h2><p>{' · '.join(f'{e(n)} {"♥"*v}' for n,v in p['languages'])}</p><p>{' · '.join(e(x) for x in p['interests'])}</p>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></section>"""
    css = r"""
body{background:#4fc3f7;color:#3b2513;font:16px/1.5 'Nunito',sans-serif;overflow-x:clip}
.hd{text-align:center;padding:60px 20px 20px;background:linear-gradient(#81d4fa,#4fc3f7)}
.sc{display:inline-block;background:#fff3d6;padding:24px 50px;border-radius:12px;border:4px solid #8d5524;box-shadow:0 10px 0 #5d3615;position:relative}
.sc::before,.sc::after{content:"";position:absolute;top:10px;bottom:10px;width:24px;background:#d9a066;border:4px solid #8d5524;border-radius:12px}.sc::before{left:-24px}.sc::after{right:-24px}
h1{font:400 clamp(2.4rem,7vw,4.6rem)/.95 'Lilita One',sans-serif;margin:0;color:#e65100;text-shadow:3px 3px 0 #5d3615}h1 span{color:#2e7d32}
.pp{max-width:640px;margin:24px auto 0;color:#0d3c5c;font-weight:600}
.mapw{padding:40px 20px}
.map{position:relative;max-width:900px;height:calc(var(--n) * 340px);margin:auto;background:radial-gradient(ellipse at 30% 20%,#9ccc65 0 20%,transparent 21%),radial-gradient(ellipse at 75% 45%,#aed581 0 22%,transparent 23%),radial-gradient(ellipse at 25% 70%,#c5e1a5 0 20%,transparent 21%),radial-gradient(ellipse at 70% 90%,#9ccc65 0 18%,transparent 19%),#8bc34a;border-radius:60px;border:8px solid #f5deb3;box-shadow:0 0 0 8px #4fc3f7,0 0 0 14px #29b6f6,0 30px 60px #0004}
.map svg{position:absolute;inset:0;width:100%;height:100%}
.road{fill:none;stroke:#f5deb3;stroke-width:3.2;stroke-linecap:round;vector-effect:none}.lit{fill:none;stroke:#ff7043;stroke-width:1.1;stroke-dasharray:2 2;stroke-linecap:round}
.nd{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;z-index:2}
.isl{font-size:3.4rem;width:96px;height:96px;display:grid;place-items:center;background:radial-gradient(#fff9c4,#ffe082);border-radius:50%;border:5px solid #8d5524;box-shadow:0 8px 0 #5d3615;transition:transform .3s;cursor:pointer}
.nd:hover .isl,.nd.on .isl{transform:scale(1.15) rotate(-6deg)}.nd.on .isl{background:radial-gradient(#fff,#ffca28);box-shadow:0 8px 0 #5d3615,0 0 0 10px #fff8}
.lb{text-align:center;background:#fff;padding:4px 12px;border-radius:12px;margin-top:8px;border:3px solid #8d5524;font-size:14px;white-space:nowrap}.lb small{display:block;color:#e65100;font:400 12px 'Lilita One'}
.pop{position:absolute;top:110%;width:min(320px,80vw);background:#fff3d6;border:4px solid #8d5524;border-radius:14px;padding:14px 16px;font-size:14px;margin-top:40px;box-shadow:0 8px 0 #5d3615;transform:scale(.6);opacity:0;transition:.35s cubic-bezier(.3,1.5,.5,1);pointer-events:none}
.nd.on .pop,.nd:hover .pop{transform:none;opacity:1;pointer-events:auto}.pop ul{padding-left:18px;margin:6px 0 0}.pop a{color:#e65100;font-weight:800}
.tok{position:absolute;font-size:44px;transform:translate(-50%,-80%);z-index:3;filter:drop-shadow(0 6px 4px #0005);transition:left .3s linear,top .3s linear;animation:bob .6s ease-in-out infinite alternate}@keyframes bob{to{margin-top:-10px}}
.extras{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;max-width:1100px;margin:auto;padding:40px 20px 80px}
.pnl{background:#fff3d6;border:4px solid #8d5524;border-radius:16px;padding:22px;box-shadow:0 8px 0 #5d3615}.pnl h2{font:400 1.8rem 'Lilita One';color:#2e7d32;margin:0 0 10px}
.pu{display:grid;grid-template-columns:1fr 110px;gap:10px;align-items:center;font-weight:700;font-size:14px;margin:6px 0}.pu i{height:14px;border-radius:8px;border:3px solid #8d5524;background:linear-gradient(90deg,#ffca28 var(--v),#fff var(--v))}
.pnl a{display:flex;gap:8px;align-items:center;font-weight:700;text-decoration:none;padding:4px 0;overflow-wrap:anywhere}.pnl a:hover{color:#e65100}
html.thumb .nd .pop{opacity:1;transform:none}
@media(max-width:640px){.isl{width:70px;height:70px;font-size:2.4rem}.pop{width:60vw}}
"""
    css = css.replace("var(--n)", str(n))
    js = r"""
var lit=$('#lit'),tok=$('#tok'),map=$('#map'),L=lit.getTotalLength(),N=$$('.nd');lit.style.strokeDasharray=L;
function up(){var r=map.getBoundingClientRect(),k=clamp((innerHeight*.55-r.top)/r.height,0,1);if(CALM)k=1;lit.style.strokeDasharray=(L*k)+' '+L;var pt=lit.getPointAtLength(L*k);
tok.style.left=pt.x+'%';tok.style.top=pt.y+'%';var near=Math.round(k*(N.length-1));N.forEach(function(n,i){n.classList.toggle('on',i===near&&k>0.02)})}
lit.style.strokeDasharray='0 '+L;addEventListener('scroll',up);up();
"""
    return dict(title="Level Select Map", fonts=["Lilita One", "Nunito:wght@400;600;800"], vars={}, css=css, body=body, js=js)


# 19 ─────────────────────────────────────────── 8-bit dialogue quest (NPC talks you through the CV)
def c19(p):
    X = ex(p)
    lines = [f"Hi there, traveller! I'm {p['name']}.", f"I work as a {p['title']} in {p['location']}.", p["summary"]]
    for x in X:
        lines.append(f"At {x['co']} ({x['dates']}) I was {x['role']}. " + " ".join(x["pts"][:2]))
    lines.append("My strongest skills: " + ", ".join(f"{n} {v}%" for n, v in p["skills"][:6]) + ".")
    lines.append("I studied " + "; ".join(f"{x['deg']} at {x['sch']}" for x in ed(p)) + ".")
    lines.append(f"Want to team up? Reach me at {p['email']} or {p['phone']}!")
    import json
    body = f"""<div class="scene"><div class="stars"></div><div class="moon"></div><div class="mtns"></div><div class="grass"></div>
<div class="npc"><div class="spr"></div><div class="sh"></div></div><div class="chest" id="chest">🎁</div>
<div class="dlg" id="dlg"><div class="nm">{e(first(p).upper())}</div><p id="txt"></p><span class="arrow">▼</span><div class="pg" id="pg"></div></div>
<div class="menu noprint"><button data-j="0">TALK</button><button data-j="3">JOBS</button><button data-j="{3+len(X)}">SKILLS</button><button data-j="{5+len(X)}">CALL</button></div></div>
<section class="log"><h2>▶ QUEST JOURNAL</h2><div class="grid">
<div class="win"><h3>★ PARTY MEMBER</h3><p><b>{e(p['name'])}</b><br>{e(p['title'])}<br>{e(p['location'])}</p><p>{e(p['summary'])}</p></div>
<div class="win"><h3>★ QUESTS DONE</h3>{''.join(f'<p><b>{e(x["role"])}</b> @ {e(x["co"])}<br><small>{e(x["dates"])}</small></p><ul>{"".join(f"<li>{e(b)}</li>" for b in x["pts"])}</ul>' for x in X)}</div>
<div class="win"><h3>★ STATS</h3>{''.join(f'<div class="st"><span>{e(n)}</span><div class="hb"><i style="width:{v}%"></i></div></div>' for n,v in p['skills'])}</div>
<div class="win"><h3>★ ITEMS</h3>{''.join(f'<p>✚ {e(x["deg"])}<br><small>{e(x["sch"])} · {e(x["dates"])}</small></p>' for x in ed(p))}{''.join(f'<p>✦ {e(a)} <small>{b}</small></p>' for a,b in p['certs'])}<p>♪ {' / '.join(e(n) for n,_ in p['languages'])}</p></div>
<div class="win wide"><h3>★ SAVE POINT</h3><div class="cts">{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></div></div></section>
<script>window.LINES={json.dumps(lines)}</script>"""
    css = r"""
body{background:#0f0a1e;color:#fff;font:20px/1.4 'Pixelify Sans',monospace;overflow-x:clip;image-rendering:pixelated}
.scene{position:relative;height:100vh;min-height:560px;overflow:hidden;background:linear-gradient(#1a0f3a,#45207a 60%,#e2725b 85%)}
.stars{position:absolute;inset:0;background:radial-gradient(#fff 1px,transparent 1.5px) 0 0/40px 37px,radial-gradient(#fff 1px,transparent 1.5px) 13px 20px/63px 51px;animation:tw 3s steps(2) infinite;opacity:.7}@keyframes tw{50%{opacity:.3}}
.moon{position:absolute;right:12%;top:10%;width:80px;height:80px;background:#fff8d6;box-shadow:0 0 0 8px #fff8d633,0 0 0 16px #fff8d61a;clip-path:polygon(25% 0,75% 0,75% 8%,92% 8%,92% 25%,100% 25%,100% 75%,92% 75%,92% 92%,75% 92%,75% 100%,25% 100%,25% 92%,8% 92%,8% 75%,0 75%,0 25%,8% 25%,8% 8%,25% 8%)}
.mtns{position:absolute;left:0;right:0;bottom:22%;height:30%;background:#2b1550;clip-path:polygon(0 100%,0 60%,8% 60%,8% 40%,16% 40%,16% 20%,24% 20%,24% 45%,34% 45%,34% 10%,44% 10%,44% 50%,56% 50%,56% 25%,66% 25%,66% 55%,76% 55%,76% 15%,86% 15%,86% 50%,100% 50%,100% 100%)}
.grass{position:absolute;left:0;right:0;bottom:0;height:24%;background:linear-gradient(#3fa34d 0 12px,#2d7a38 12px 20px,#5c3a1e 20px);}
.grass::before{content:"";position:absolute;top:-8px;left:0;right:0;height:8px;background:linear-gradient(90deg,#3fa34d 50%,transparent 50%) 0 0/16px 8px}
.npc{position:absolute;left:18%;bottom:calc(24% - 4px);width:96px;height:88px}
.spr{width:1px;height:1px;transform:scale(8);transform-origin:0 0;animation:idle .8s steps(1) infinite;
box-shadow:3px 0 #5c3a1e,4px 0 #5c3a1e,5px 0 #5c3a1e,6px 0 #5c3a1e,7px 0 #5c3a1e,8px 0 #5c3a1e,2px 1px #5c3a1e,3px 1px #5c3a1e,4px 1px #5c3a1e,5px 1px #5c3a1e,6px 1px #5c3a1e,7px 1px #5c3a1e,8px 1px #5c3a1e,9px 1px #5c3a1e,
2px 2px #f4c38c,3px 2px #f4c38c,4px 2px #222,5px 2px #f4c38c,6px 2px #f4c38c,7px 2px #222,8px 2px #f4c38c,9px 2px #f4c38c,2px 3px #f4c38c,3px 3px #f4c38c,4px 3px #f4c38c,5px 3px #f4c38c,6px 3px #f4c38c,7px 3px #f4c38c,8px 3px #f4c38c,9px 3px #f4c38c,
3px 4px #f4c38c,4px 4px #f4c38c,5px 4px #c0392b,6px 4px #c0392b,7px 4px #f4c38c,8px 4px #f4c38c,2px 5px #3b82f6,3px 5px #3b82f6,4px 5px #3b82f6,5px 5px #fbbf24,6px 5px #fbbf24,7px 5px #3b82f6,8px 5px #3b82f6,9px 5px #3b82f6,
1px 6px #f4c38c,2px 6px #3b82f6,3px 6px #3b82f6,4px 6px #3b82f6,5px 6px #3b82f6,6px 6px #3b82f6,7px 6px #3b82f6,8px 6px #3b82f6,9px 6px #3b82f6,10px 6px #f4c38c,2px 7px #3b82f6,3px 7px #3b82f6,4px 7px #3b82f6,5px 7px #3b82f6,6px 7px #3b82f6,7px 7px #3b82f6,8px 7px #3b82f6,9px 7px #3b82f6,
3px 8px #1e3a8a,4px 8px #1e3a8a,5px 8px #1e3a8a,6px 8px #1e3a8a,7px 8px #1e3a8a,8px 8px #1e3a8a,3px 9px #1e3a8a,4px 9px #1e3a8a,7px 9px #1e3a8a,8px 9px #1e3a8a,2px 10px #5c3a1e,3px 10px #5c3a1e,4px 10px #5c3a1e,7px 10px #5c3a1e,8px 10px #5c3a1e,9px 10px #5c3a1e}
@keyframes idle{50%{transform:scale(8) translateY(-1px)}}
.talking .spr{animation:talk .2s steps(1) infinite}@keyframes talk{50%{transform:scale(8) translateY(-1px) rotate(-3deg)}}
.sh{position:absolute;bottom:-14px;left:6px;width:84px;height:12px;background:#0004;border-radius:50%}
.chest{position:absolute;left:34%;bottom:23%;font-size:48px;animation:bl 1.4s steps(2) infinite;cursor:pointer}@keyframes bl{50%{transform:translateY(-6px)}}
.dlg{position:absolute;left:50%;bottom:28px;transform:translateX(-50%);width:min(900px,92vw);min-height:150px;background:#1b1442;border:6px solid #fff;box-shadow:0 0 0 6px #1b1442,10px 10px 0 6px #0008;padding:28px 30px 40px;cursor:pointer}
.nm{position:absolute;top:-24px;left:20px;background:#fbbf24;color:#1b1442;padding:2px 14px;border:4px solid #fff;font-size:18px}
#txt{margin:0;min-height:3em;font-size:clamp(16px,2.4vw,22px)}.arrow{position:absolute;right:20px;bottom:10px;animation:bl .6s steps(2) infinite;color:#fbbf24}
.pg{position:absolute;left:30px;bottom:12px;display:flex;gap:6px}.pg i{width:10px;height:10px;background:#fff3}.pg i.on{background:#fbbf24}
.menu{position:absolute;right:24px;top:24px;display:grid;gap:8px;background:#1b1442;border:5px solid #fff;padding:12px}
.menu button{background:none;border:0;color:#fff;font:20px 'Pixelify Sans';text-align:left;cursor:pointer;padding:2px 12px}.menu button:hover,.menu button:focus{color:#fbbf24;outline:0}.menu button:hover::before{content:"▶ "}
.log{max-width:1100px;margin:auto;padding:80px 20px}.log h2{color:#fbbf24;font-size:2rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.win{background:#1b1442;border:5px solid #fff;box-shadow:8px 8px 0 #000;padding:20px;font-size:17px}.win.wide{grid-column:1/-1}.win h3{margin:0 0 10px;color:#7dd3fc;font-weight:400}.win small{color:#a5a0c8}.win ul{padding-left:18px;margin:4px 0 12px;font-size:15px}
.st{display:grid;grid-template-columns:1fr 120px;gap:8px;align-items:center;font-size:15px;margin:4px 0}.hb{height:14px;border:3px solid #fff;background:#000}.hb i{display:block;height:100%;background:repeating-linear-gradient(90deg,#4ade80 0 6px,#22c55e 6px 8px)}
.cts{display:flex;flex-wrap:wrap;gap:12px}.cts a{display:flex;gap:8px;align-items:center;border:3px solid #fff;padding:8px 14px;text-decoration:none;font-size:16px;overflow-wrap:anywhere}.cts a:hover{background:#fbbf24;color:#1b1442}
@media(max-width:640px){.menu{grid-template-columns:repeat(2,1fr);left:12px;right:12px;top:12px}.npc{transform:scale(.7);transform-origin:bottom left}}
"""
    js = r"""
var L=window.LINES,i=0,busy=false,tx=$('#txt'),pg=$('#pg'),sc=$('.scene');pg.innerHTML=L.map(function(){return'<i></i>'}).join('');
function say(k){i=clamp(k,0,L.length-1);$$('#pg i').forEach(function(d,j){d.classList.toggle('on',j<=i)});sc.classList.add('talking');busy=true;
typeIt(tx,L[i],22,function(){busy=false;sc.classList.remove('talking')})}
$('#dlg').onclick=function(){if(busy){tx.textContent=L[i];busy=false;return}say(i+1>=L.length?0:i+1)};
$$('.menu button').forEach(function(b){b.onclick=function(){say(+b.dataset.j)}});
$('#chest').onclick=function(){say(L.length-1)};addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key==='z')$('#dlg').click()});
say(0);if(!CALM){var auto=setInterval(function(){if(!busy&&scrollY<100){if(i<L.length-1)say(i+1);else clearInterval(auto)}},4200)}
"""
    return dict(title="Pixel Dialogue Quest", fonts=["Pixelify Sans:wght@400;600"], vars={}, css=css, body=body, js=js)


# 20 ─────────────────────────────────────────── Career board game with dice
def c20(p):
    X = ex(p)[::-1]
    E = ed(p)
    tiles = [("GO", "🎲", "Start here", "#ffd166")]
    tiles += [("STUDY", "📚", e(x["deg"]) + "<br><small>" + e(x["sch"]) + "</small>", "#06d6a0") for x in E]
    for k, x in enumerate(X):
        tiles.append(("JOB", "💼", e(x["role"]) + "<br><small>" + e(x["co"]) + " · " + e(x["dates"]) + "</small>", "#ef476f"))
        tiles.append(("WIN", "⭐", e(x["pts"][0]), "#118ab2"))
    tiles += [("CERT", "🏅", e(a) + " <small>" + str(b) + "</small>", "#9b5de5") for a, b in p["certs"]]
    tiles += [("SKILL", "⚡", e(n) + f" <small>{v}%</small>", "#f78c6b") for n, v in p["skills"][:4]]
    tiles += [("HIRE!", "🏆", "Finish · " + e(p["email"]), "#ffd166")]
    tl = "".join(f'<div class="tile" style="--c:{c}" data-i="{k}"><span class="tg">{t}</span><span class="em">{ico}</span><p>{x}</p><span class="no">{k}</span></div>' for k, (t, ico, x, c) in enumerate(tiles))
    body = f"""<header class="hd"><div class="logo"><span>THE</span>{e(last(p).upper())}<span>CAREER GAME</span></div><p class="who">{e(p['name'])} · {e(p['title'])} · {e(p['location'])}</p><p class="ab">{e(p['summary'])}</p></header>
<div class="tbl"><div class="ctrl"><div class="die" id="die"><i></i></div><button id="roll">Roll the dice</button><p id="msg">Roll to move {e(first(p))} along their career!</p></div>
<div class="path" id="path">{tl}<div class="pawn" id="pawn">♟</div></div></div>
<section class="cards"><div class="cd ch"><h3>CHANCE</h3>{''.join(f'<p>🎯 <b>{e(x["role"])}</b>, {e(x["co"])}: {"; ".join(e(b) for b in x["pts"])}</p>' for x in X[::-1])}</div>
<div class="cd cc"><h3>COMMUNITY CHEST</h3><p>💬 {' · '.join(f'{e(n)} ({v}/5)' for n,v in p['languages'])}</p><p>🎨 {' · '.join(e(x) for x in p['interests'])}</p>{''.join(f'<p>🧩 <b>{e(a)}</b> — {e(b)}</p>' for a,b in p['projects'])}</div>
<div class="cd go"><h3>GET OUT OF JAIL FREE</h3><p>Just get in touch:</p>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}</div></section>"""
    css = r"""
body{background:#c6e9d8;color:#1e1b2e;font:16px/1.5 'Baloo 2',sans-serif;overflow-x:clip;background-image:linear-gradient(45deg,#b8e0cc 25%,transparent 25%,transparent 75%,#b8e0cc 75%),linear-gradient(45deg,#b8e0cc 25%,transparent 25%,transparent 75%,#b8e0cc 75%);background-size:60px 60px;background-position:0 0,30px 30px}
.hd{text-align:center;padding:50px 20px 20px}
.logo{display:inline-flex;flex-direction:column;background:#e63946;color:#fff;font:400 clamp(2.6rem,9vw,6rem)/.9 'Luckiest Guy',cursive;padding:14px 40px 10px;border:6px solid #fff;box-shadow:0 0 0 6px #1e1b2e,0 16px 0 6px #1e1b2e;transform:rotate(-3deg);letter-spacing:.03em}
.logo span{font-size:.3em;letter-spacing:.3em}.who{font-weight:800;font-size:1.2rem;margin-top:30px}.ab{max-width:640px;margin:auto}
.tbl{display:grid;grid-template-columns:240px 1fr;gap:30px;max-width:1200px;margin:30px auto;padding:0 20px;align-items:start}
.ctrl{position:sticky;top:20px;background:#fff;border:5px solid #1e1b2e;border-radius:20px;padding:24px;text-align:center;box-shadow:8px 8px 0 #1e1b2e}
.die{width:90px;height:90px;margin:0 auto 16px;background:#fff;border:4px solid #1e1b2e;border-radius:18px;position:relative;box-shadow:inset -6px -6px 0 #0001}
.die i{position:absolute;inset:0;background:var(--pips)}.die.r{animation:rl .6s cubic-bezier(.3,1.5,.5,1)}@keyframes rl{30%{transform:rotate(200deg) scale(1.2)}100%{transform:rotate(360deg)}}
#roll{font:400 1.3rem 'Luckiest Guy';background:#ffd166;border:4px solid #1e1b2e;border-radius:14px;padding:10px 18px;cursor:pointer;box-shadow:0 6px 0 #1e1b2e}#roll:active{transform:translateY(5px);box-shadow:0 1px 0 #1e1b2e}
#msg{font-weight:700;min-height:4.5em;margin-bottom:0}
.path{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;position:relative}
.tile{background:#fff;border:4px solid #1e1b2e;border-radius:14px;padding:12px;min-height:150px;position:relative;box-shadow:5px 5px 0 #1e1b2e;transition:transform .3s,box-shadow .3s}
.tile::before{content:"";position:absolute;left:0;right:0;top:0;height:22px;background:var(--c);border-radius:9px 9px 0 0;border-bottom:4px solid #1e1b2e}
.tg{position:relative;font:400 14px 'Luckiest Guy';letter-spacing:.1em;color:#fff;text-shadow:2px 2px 0 #1e1b2e;top:-8px}.em{display:block;font-size:2rem}.tile p{margin:0;font-size:14px;line-height:1.3;font-weight:600}.tile small{color:#666;font-weight:400}
.no{position:absolute;right:10px;bottom:6px;font:400 1.3rem 'Luckiest Guy';color:#1e1b2e33}
.tile.hit{transform:translateY(-8px) rotate(-1deg);box-shadow:8px 12px 0 #1e1b2e;background:#fffbe6}.tile.seen{background:#fffbe6}
.pawn{position:absolute;font-size:52px;color:#e63946;text-shadow:3px 3px 0 #1e1b2e;transition:left .35s cubic-bezier(.3,1.5,.5,1),top .35s cubic-bezier(.3,1.5,.5,1);pointer-events:none;z-index:5;line-height:1}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;max-width:1200px;margin:60px auto;padding:0 20px 60px}
.cd{border:5px solid #1e1b2e;border-radius:16px;padding:22px;box-shadow:8px 8px 0 #1e1b2e;transform:rotate(var(--r))}.cd h3{font:400 1.6rem 'Luckiest Guy';margin:0 0 10px;text-align:center}
.ch{background:#ffd8a8;--r:-2deg}.cc{background:#a5d8ff;--r:1.5deg}.go{background:#ffc9c9;--r:-1deg}.cd p{margin:6px 0;font-size:15px}
.cd a{display:flex;gap:8px;align-items:center;text-decoration:none;font-weight:700;padding:4px 0;overflow-wrap:anywhere}.cd a:hover{color:#e63946}
@media(max-width:800px){.tbl{grid-template-columns:1fr}.ctrl{position:sticky;top:0;z-index:6;padding:12px;display:grid;grid-template-columns:70px 1fr;gap:4px 12px;text-align:left;align-items:center}.die{width:60px;height:60px;margin:0;grid-row:span 2}#msg{min-height:0;font-size:13px;margin:0}.path{grid-template-columns:repeat(2,1fr)}}
"""
    js = r"""
var T=$$('.tile'),pw=$('#pawn'),pos=0,PIPS=['','50% 50%','25% 25%,75% 75%','25% 25%,50% 50%,75% 75%','25% 25%,75% 25%,25% 75%,75% 75%','25% 25%,75% 25%,50% 50%,25% 75%,75% 75%','25% 25%,75% 25%,25% 50%,75% 50%,25% 75%,75% 75%'];
function pips(n){$('#die i').style.background=PIPS[n].split(',').map(function(q){return'radial-gradient(circle at '+q+',#1e1b2e 8px,transparent 9px)'}).join(',')}pips(1);
function place(k){var t=T[k];pw.style.left=t.offsetLeft+t.offsetWidth/2-18+'px';pw.style.top=t.offsetTop+20+'px';T.forEach(function(x,i){x.classList.toggle('hit',i===k);if(i<=k)x.classList.add('seen')})}
place(0);addEventListener('resize',function(){place(pos)});
function roll(){var n=1+Math.floor(Math.random()*6);$('#die').classList.remove('r');void $('#die').offsetWidth;$('#die').classList.add('r');setTimeout(function(){pips(n)},300);
var tgt=Math.min(T.length-1,pos+n),st=setInterval(function(){if(pos>=tgt){clearInterval(st);var t=T[pos];$('#msg').innerHTML='<b>'+t.querySelector('.tg').textContent+'</b>: '+t.querySelector('p').innerHTML;if(pos===T.length-1)$('#msg').innerHTML+='<br>🎉 You win! Time to hire.';
if(innerWidth<800)t.scrollIntoView({behavior:'smooth',block:'center'});return}pos++;place(pos)},CALM?0:320)}
$('#roll').onclick=function(){if(pos>=T.length-1){pos=0;T.forEach(function(x){x.classList.remove('seen')});place(0)}roll()};
if(CALM){pos=T.length-1;place(pos)}else{var ar=setInterval(function(){if(pos>=T.length-1){clearInterval(ar);return}if(scrollY<innerHeight)roll()},2600)}
"""
    return dict(title="Career Board Game", fonts=["Luckiest Guy", "Baloo 2:wght@400;600;800"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c11, c12, c13, c14, c15, c16, c17, c18, c19, c20]
