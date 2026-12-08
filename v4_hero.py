"""15 hero intros and 16 animated backgrounds. Heroes: fn(p, c) -> (html, css, js); backgrounds: fn(c) -> (html, css, js)."""
import random
from v4_core import e, ic, avatar, robot_svg, initials, years

NAME = "calc(clamp(2.6rem,8.5vw,8rem)*var(--sc))"


def ctas(p, extra=""):
    return (f'<div class="ctas {extra}"><a class="btn pri mag" href="#contact">Hire me</a><a class="btn mag" href="#experience">See my work</a>'
            f'<button class="btn" onclick="print()">Save as PDF</button></div>')


def chips(p):
    return (f'<div class="hchips"><span>{ic("pin")}{e(p["location"])}</span><a href="mailto:{e(p["email"])}">{ic("mail")}{e(p["email"])}</a>'
            f'<span class="ok"><i></i>Open to work</span></div>')


def letters(s, cls="", rnd=None):
    out = ['<em class="wd" style="display:inline-block;white-space:nowrap;font-style:normal">']
    for k, ch in enumerate(s):
        if ch == " ":
            out.append('</em><span class="sp"> </span><em class="wd" style="display:inline-block;white-space:nowrap;font-style:normal">')
            continue
        extra = ""
        if rnd:
            extra = f';--x:{rnd.randint(-300, 300)}px;--y:{rnd.randint(-200, 200)}px;--r:{rnd.randint(-180, 180)}deg'
        out.append(f'<span class="{cls}" style="--k:{k}{extra}">{e(ch)}</span>')
    return "".join(out) + "</em>"


# 0 — a robot walks under the name and "prints" each letter
def h0(p, c):
    n = len(p["name"])
    css = """.h0{text-align:center;width:100%}.h0-n{font:800 NAME/1 var(--hd);margin:0;position:relative;display:inline-block}
.h0-n span{display:inline-block;animation:h0l .5s cubic-bezier(.3,1.6,.5,1) both;animation-delay:calc(.3s + var(--k)*DURs)}.h0-n .sp{width:.3em}
@keyframes h0l{from{opacity:0;transform:translateY(40px) scale(.3);color:var(--a1)}}
.h0-rail{position:relative;height:96px;margin:6px auto 0;max-width:900px}.h0-rail::before{content:"";position:absolute;left:0;right:0;bottom:4px;height:4px;border-radius:4px;background:repeating-linear-gradient(90deg,var(--a1) 0 18px,transparent 18px 28px);opacity:.5}
.h0-rail .bot{position:absolute;bottom:6px;left:calc(100% - 80px);width:80px;height:88px;animation:h0r TOTs cubic-bezier(.5,0,.5,1) .3s both}
.h0-rail .bot-arm{transform-origin:58px 68px;animation:h0a .5s ease-in-out infinite alternate}@keyframes h0a{to{rotate:-25deg}}
.h0-rail .bot::after{content:""}@keyframes h0r{from{left:0}}
.h0-beam{position:absolute;bottom:80px;left:calc(100% - 44px);width:3px;height:110px;background:linear-gradient(transparent,var(--a2));animation:h0r TOTs cubic-bezier(.5,0,.5,1) .3s both,h0b TOTs steps(1) .3s both;filter:drop-shadow(0 0 6px var(--a2))}
@keyframes h0b{to{opacity:0}}.h0-k{font:700 .85rem var(--mono);letter-spacing:.3em;color:var(--a1);text-transform:uppercase;margin-bottom:16px}
.h0 .t{font-size:clamp(1.1rem,2.4vw,1.6rem);margin:10px 0 24px}""".replace("NAME", NAME).replace("DUR", f"{2.2 / n:.3f}").replace("TOT", "2.6")
    return (f'<div class="h0"><div class="h0-k">// robot printing identity…</div><h1 class="h0-n">{letters(p["name"])}</h1>'
            f'<div class="h0-rail"><i class="h0-beam"></i>{robot_svg()}</div><p class="t">{e(p["title"])} · {years(p)}+ years</p>{ctas(p)}{chips(p)}</div>'), css, ""


# 1 — terminal boot sequence
def h1(p, c):
    lines = ["[ OK ] Mounting /career …", f"[ OK ] Loaded {len(p['experience'])} experience modules", f"[ OK ] Linked {len(p['skills'])} skill drivers",
             f"[ OK ] Location set: {p['location']}", "[ OK ] Coffee level: sufficient", f"&gt; launching {p['name'].split()[0].lower()}.exe"]
    ls = "".join(f'<div class="h1-l" data-t="{l}">{l}</div>' for l in lines)
    css = """.h1{width:min(100%,1000px)}.h1-w{background:#0b0d12;color:#cfe3d6;border-radius:14px;overflow:hidden;box-shadow:0 40px 80px -30px #000c,0 0 0 1px #ffffff14}
.h1-bar{display:flex;gap:7px;padding:12px 14px;background:#1a1d25}.h1-bar i{width:12px;height:12px;border-radius:50%;background:#ff5f57}.h1-bar i:nth-child(2){background:#febc2e}.h1-bar i:nth-child(3){background:#28c840}
.h1-bar span{margin-left:10px;font:500 .78rem var(--mono);color:#8892a6}.h1-b{padding:22px 26px 30px;font:500 .92rem/1.7 var(--mono)}
.h1-l{white-space:pre}.h1-l::first-letter{color:var(--a1)}.h1-l.cur::after{content:"▋";color:var(--a1);animation:p0 1s steps(1) infinite}
.h1-n{font:800 NAME/1 var(--hd);color:#fff;margin:22px 0 6px;text-shadow:0 0 30px color-mix(in srgb,var(--a1) 60%,transparent);transition:opacity .6s,transform .6s}
.h1-t{color:var(--a1);font:600 1.1rem var(--mono);margin:0 0 24px}.h1-t::before{content:"$ role → "}.h1.wait .h1-n,.h1.wait .h1-t,.h1.wait .ctas{opacity:0;transform:translateY(16px)}
.h1 .ctas{transition:opacity .6s .2s}@keyframes p0{50%{opacity:0}}""".replace("NAME", NAME)
    js = """(function(){var h=$('.h1');if(!h||THUMB)return;var ls=$$('.h1-l',h);ls.forEach(function(l){l.textContent=''});h.classList.add('wait');
typeSeq(ls,10,function(){h.classList.remove('wait')})})();"""
    return (f'<div class="h1"><div class="h1-w"><div class="h1-bar"><i></i><i></i><i></i><span>{e(p["name"].split()[0].lower())}@cv: ~ boot</span></div>'
            f'<div class="h1-b">{ls}<h1 class="h1-n">{e(p["name"])}</h1><p class="h1-t">{e(p["title"])}</p>{ctas(p)}</div></div>{chips(p)}</div>'), css, js


# 2 — matrix decode
def h2(p, c):
    css = """.h2{text-align:left;width:min(100%,1100px)}.h2-k{font:700 .85rem var(--mono);color:var(--a1);letter-spacing:.2em}
.h2-n{font:800 NAME/1 var(--hd);margin:14px 0;word-break:break-word}.h2-n span{display:inline-block;min-width:.25em}.h2-n span.sc{color:var(--a1);text-shadow:0 0 14px var(--a1)}
.h2-bar{height:6px;border-radius:6px;background:color-mix(in srgb,var(--a1) 20%,transparent);max-width:520px;overflow:hidden}.h2-bar i{display:block;height:100%;background:var(--a1);box-shadow:0 0 14px var(--a1);animation:h2 2.2s cubic-bezier(.6,0,.2,1) both}
@keyframes h2{from{width:0}to{width:100%}}.h2-t{font:600 1.2rem var(--mono);margin:16px 0 26px}.h2-t b{color:var(--a1)}""".replace("NAME", NAME)
    js = """(function(){var n=$('.h2-n');if(!n||CALM)return;var A='アカサタナハマヤラ01<>/{}#$%ABCDEFXYZ',sp=$$('span',n),f=0;
var iv=setInterval(function(){sp.forEach(function(s,k){var t=s.dataset.c;if(t==' ')return;if(k<f/3){s.textContent=t;s.classList.remove('sc')}else{s.textContent=A[Math.random()*A.length|0];s.classList.add('sc')}});if(++f>sp.length*3+2)clearInterval(iv)},45)})();"""
    sp = "".join(f'<span data-c="{e(ch)}">{e(ch) if ch != " " else "&nbsp;"}</span>' for ch in p["name"])
    return (f'<div class="h2"><div class="h2-k">&gt; DECRYPTING IDENTITY … ACCESS GRANTED</div><h1 class="h2-n" aria-label="{e(p["name"])}">{sp}</h1><div class="h2-bar"><i></i></div>'
            f'<p class="h2-t">role = <b>"{e(p["title"])}"</b>; years = <b>{years(p)}</b>;</p>{ctas(p)}{chips(p)}</div>'), css, js


# 3 — 3D letters fly in from space
def h3(p, c):
    rnd = random.Random(c["i"])
    css = """.h3{text-align:center;perspective:900px;width:100%}.h3-n{font:800 NAME/1 var(--hd);margin:0;transform-style:preserve-3d}
.h3-n span{display:inline-block;animation:h3 1.3s cubic-bezier(.2,.9,.3,1.1) both;animation-delay:calc(var(--k)*.06s)}.h3-n .sp{width:.3em}
@keyframes h3{from{opacity:0;transform:translate3d(var(--x),var(--y),-900px) rotateX(var(--r)) rotateY(var(--r))}}
.h3-t{font-size:clamp(1.1rem,2.4vw,1.7rem);margin:16px 0 26px;animation:h3t 1s 1.3s both}.h3-t b{background:linear-gradient(90deg,var(--a1),var(--a2));-webkit-background-clip:text;background-clip:text;color:transparent}
@keyframes h3t{from{opacity:0;letter-spacing:.6em}}.h3 .ctas,.h3 .hchips{animation:h3t .8s 1.6s both;justify-content:center}""".replace("NAME", NAME)
    js = """(function(){var n=$('.h3-n');if(!n||CALM)return;addEventListener('pointermove',function(ev){var x=ev.clientX/innerWidth-.5,y=ev.clientY/innerHeight-.5;n.style.transform='rotateY('+x*16+'deg) rotateX('+(-y*12)+'deg)'})})();"""
    return (f'<div class="h3"><h1 class="h3-n">{letters(p["name"], "", rnd)}</h1><p class="h3-t"><b>{e(p["title"])}</b> from {e(p["location"])}</p>{ctas(p)}{chips(p)}</div>'), css, js


# 4 — talking avatar with lip-sync and word highlighting
def h4(p, c):
    first = p["name"].split()[0]
    text = f"Hi, I'm {first}! I'm a {p['title']} with {years(p)} years of experience. {p['summary']}"
    ws = " ".join(f'<span>{e(w)}</span>' for w in text.split())
    css = """.h4{display:grid;grid-template-columns:minmax(200px,380px) 1fr;gap:clamp(20px,5vw,60px);align-items:center;width:min(100%,1150px)}
.h4-av{position:relative;border-radius:46% 54% 40% 60%/55% 45% 55% 45%;overflow:hidden;box-shadow:0 0 0 10px color-mix(in srgb,var(--a1) 25%,transparent),0 30px 60px -20px #0008;animation:h4b 8s ease-in-out infinite}
.h4-av svg{display:block;width:100%}@keyframes h4b{50%{border-radius:58% 42% 52% 48%/45% 58% 42% 55%}}
.h4 .av-head{transform-origin:100px 170px;animation:h4h 4s ease-in-out infinite}@keyframes h4h{50%{rotate:3deg}}
.h4-n{font:800 calc(clamp(2.2rem,6vw,5.2rem)*var(--sc))/1 var(--hd);margin:0}.h4-r{color:var(--a1);font-weight:700;font-size:1.2rem;margin:8px 0 16px}
.h4-sb{position:relative;padding:20px 22px!important;font-size:1.08rem;line-height:1.65;margin-bottom:20px}
.h4-sb span{transition:color .2s,background .2s;border-radius:4px;padding:0 1px}.h4-sb span.said{color:var(--ink)}.h4-sb.go span:not(.said):not(.on){color:var(--mu)}
.h4-sb span.on{background:var(--a1);color:var(--on)}.h4-play{display:inline-flex;align-items:center;gap:8px}
@media(max-width:760px){.h4{grid-template-columns:1fr}.h4-av{max-width:240px}}"""
    js = """(function(){var sb=$('.h4-sb');if(!sb)return;var ws=$$('span',sb),m=$('#havm'),O='M86 134 Q100 156 114 134 Q100 140 86 134Z',C=m?m.getAttribute('d'):'',k=-1,iv;
function hl(i){k=i;ws.forEach(function(w,j){w.classList.toggle('on',j==i);w.classList.toggle('said',j<i)})}
function mouth(o){if(m)m.setAttribute('d',o?O:C)}
function silent(){sb.classList.add('go');clearInterval(iv);var i=0;iv=setInterval(function(){hl(i);mouth(i%2==0);if(++i>ws.length){clearInterval(iv);hl(-1);mouth(0);sb.classList.remove('go')}},230)}
if(!THUMB)setTimeout(silent,900);
var b=$('.h4-play');b&&b.addEventListener('click',function(){clearInterval(iv);if(!('speechSynthesis' in window)){silent();return}
speechSynthesis.cancel();var t=ws.map(function(w){return w.textContent}).join(' '),u=new SpeechSynthesisUtterance(t),idx=[],p=0;ws.forEach(function(w){idx.push(p);p+=w.textContent.length+1});
u.rate=1.02;sb.classList.add('go');var flap=setInterval(function(){mouth(Math.random()>.4)},110);
u.onboundary=function(ev){for(var i=idx.length-1;i>=0;i--)if(idx[i]<=ev.charIndex){hl(i);break}};
u.onend=u.onerror=function(){clearInterval(flap);mouth(0);hl(-1);sb.classList.remove('go')};speechSynthesis.speak(u)})})();"""
    return (f'<div class="h4"><div class="h4-av">{avatar(c["pi"], "hav", True)}</div><div><h1 class="h4-n">{e(p["name"])}</h1><div class="h4-r">{e(p["title"])}</div>'
            f'<div class="h4-sb cd">{ws}</div><button class="btn pri h4-play">🔊 Hear my intro</button> <a class="btn mag" href="#contact">Contact</a>{chips(p)}</div></div>'), css, js


# 5 — skills orbit around the avatar (3D ellipse with depth)
def h5(p, c):
    ch = "".join(f'<span class="h5-c">{e(n)}</span>' for n, _ in p["skills"])
    css = """.h5{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;width:min(100%,1200px)}
.h5-n{font:800 calc(clamp(2.4rem,6.5vw,6rem)*var(--sc))/1 var(--hd);margin:0}.h5-t{font-size:1.3rem;color:var(--a1);font-weight:700;margin:12px 0 18px}.h5 p.s{color:var(--mu);max-width:520px;margin:0 0 24px}
.h5-o{position:relative;aspect-ratio:1;width:min(100%,520px);justify-self:center}.h5-av{position:absolute;inset:27%;border-radius:50%;overflow:hidden;box-shadow:0 0 0 6px var(--sf),0 0 60px -10px var(--a1);z-index:50}.h5-av svg{width:100%;height:100%;display:block}
.h5-o::before,.h5-o::after{content:"";position:absolute;inset:6% 0;border-radius:50%;border:2px dashed color-mix(in srgb,var(--a1) 40%,transparent);transform:rotateX(70deg) rotate(-14deg)}
.h5-o::after{inset:20% 10%;border-color:color-mix(in srgb,var(--a2) 40%,transparent);transform:rotateX(70deg) rotate(20deg)}
.h5-c{position:absolute;left:50%;top:50%;padding:7px 14px;border-radius:999px;background:var(--a1);color:var(--on);font:700 .85rem var(--bd);white-space:nowrap;box-shadow:0 8px 20px -8px #0009;will-change:transform}
.h5-c:nth-child(even){background:var(--a2)}@media(max-width:820px){.h5{grid-template-columns:1fr}}"""
    js = """(function(){var o=$('.h5-o');if(!o)return;var cs=$$('.h5-c',o),n=cs.length,a=0;
loop(function(){a+=.004;var w=o.clientWidth;cs.forEach(function(c,k){var t=a+k/n*Math.PI*2,x=Math.cos(t)*w*.44,y=Math.sin(t)*w*.15-(k%2?w*.05:-w*.05),z=Math.sin(t),s=.75+.3*(z+1)/2;
c.style.transform='translate(-50%,-50%) translate('+x+'px,'+y+'px) scale('+s+')';c.style.zIndex=z>0?60:10;c.style.opacity=.55+.45*(z+1)/2})})})();"""
    return (f'<div class="h5"><div><h1 class="h5-n">{e(p["name"])}</h1><div class="h5-t">{e(p["title"])}</div><p class="s">{e(p["summary"])}</p>{ctas(p)}{chips(p)}</div>'
            f'<div class="h5-o"><div class="h5-av">{avatar(c["pi"], "hav")}</div>{ch}</div></div>'), css, js


# 6 — glitch name + rotating typed roles
def h6(p, c):
    roles = [p["title"]] + [n for n, _ in p["skills"][:4]]
    css = """.h6{width:min(100%,1150px)}.h6-k{font:700 .8rem var(--mono);letter-spacing:.3em;color:var(--mu)}
.h6-n{position:relative;font:800 NAME/1 var(--hd);margin:14px 0;display:inline-block}
.h6-n::before,.h6-n::after{content:attr(data-t);position:absolute;inset:0;pointer-events:none}
.h6-n::before{color:var(--a1);clip-path:inset(0 0 55% 0);transform:translate(-4px,0);mix-blend-mode:screen;animation:h6a 2.6s infinite steps(2)}
.h6-n::after{color:var(--a2);clip-path:inset(55% 0 0 0);transform:translate(4px,0);mix-blend-mode:screen;animation:h6b 3.1s infinite steps(2)}
.h6-n.burst{animation:h6s .3s steps(3)}@keyframes h6s{33%{transform:skewX(14deg)}66%{transform:skewX(-10deg) translateX(6px)}}
@keyframes h6a{0%,90%,100%{clip-path:inset(0 0 55% 0)}92%{clip-path:inset(10% 0 70% 0);transform:translate(-12px,2px)}96%{clip-path:inset(40% 0 20% 0);transform:translate(8px,-2px)}}
@keyframes h6b{0%,88%,100%{clip-path:inset(55% 0 0 0)}91%{clip-path:inset(70% 0 5% 0);transform:translate(12px,0)}95%{clip-path:inset(30% 0 50% 0);transform:translate(-8px,1px)}}
.h6-r{font:600 clamp(1.2rem,2.6vw,2rem) var(--mono);margin:0 0 26px;min-height:1.4em}.h6-r b{color:var(--a1)}.h6-r b::after{content:"_";animation:p0 1s steps(1) infinite}@keyframes p0{50%{opacity:0}}""".replace("NAME", NAME)
    js = """(function(){var n=$('.h6-n'),b=$('.h6-r b');if(!n)return;if(!CALM)setInterval(function(){n.classList.add('burst');setTimeout(function(){n.classList.remove('burst')},320)},3200);
if(!b||CALM)return;var R=JSON.parse(b.dataset.r),i=0,j=R[0].length,del=1;setTimeout(function t(){var s=R[i];if(del){j--;if(j<0){del=0;i=(i+1)%R.length;j=0}}else{j++;if(j>R[i].length){del=1;setTimeout(t,1400);return}}
b.textContent=R[i].slice(0,Math.max(0,j));setTimeout(t,del?35:70)},1800)})();"""
    import json
    return (f'<div class="h6"><div class="h6-k">SIGNAL_LOCKED · {e(p["location"].upper())}</div><h1 class="h6-n" data-t="{e(p["name"])}">{e(p["name"])}</h1>'
            f'<p class="h6-r">I do <b data-r="{e(json.dumps(roles))}">{e(roles[0])}</b></p>{ctas(p)}{chips(p)}</div>'), css, js


# 7 — outlined name that fills in as you scroll
def h7(p, c):
    css = """#top.hero{min-height:160vh;align-items:start;padding-top:0;padding-bottom:0}.h7{position:sticky;top:0;min-height:100vh;display:grid;place-content:center;width:100%;text-align:center}
.h7-n{font:800 calc(clamp(3rem,12vw,11rem)*var(--sc))/.95 var(--hd);margin:0;color:transparent;-webkit-text-stroke:2px var(--ink);
background:linear-gradient(90deg,var(--a1),var(--a2)) 0 0/calc(var(--p,1)*100%) 100% no-repeat;-webkit-background-clip:text;background-clip:text}
.h7-t{font-size:clamp(1.1rem,2.4vw,1.6rem);margin:20px 0 24px;opacity:calc(.3 + var(--p,1)*.7)}.h7-s{font:600 .8rem var(--mono);letter-spacing:.3em;color:var(--mu);margin-top:20px}
.h7 .ctas{justify-content:center}"""
    js = """(function(){var h=$('.h7'),s=$('#top');if(!h||THUMB)return;function u(){var r=s.getBoundingClientRect(),p=Math.min(1,Math.max(.06,-r.top/(r.height-innerHeight)*1.1+.06));h.style.setProperty('--p',p.toFixed(3))}
addEventListener('scroll',u,{passive:true});u()})();"""
    return (f'<div class="h7"><h1 class="h7-n">{e(p["name"])}</h1><p class="h7-t">{e(p["title"])} · {e(p["location"])}</p>{ctas(p)}<div class="h7-s">↓ SCROLL TO FILL ↓</div></div>'), css, js


# 8 — blueprint drawing
def h8(p, c):
    css = """.h8{position:relative;width:min(100%,1100px);padding:50px clamp(20px,5vw,60px);border:2px solid var(--a1);background:linear-gradient(color-mix(in srgb,var(--a1) 12%,transparent) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,color-mix(in srgb,var(--a1) 12%,transparent) 1px,transparent 1px) 0 0/24px 24px}
.h8 svg.fr{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}.h8 svg.fr *{fill:none;stroke:var(--a1);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:0;animation:h8 2.4s ease both}
.h8 svg.fr .d{stroke-dasharray:6 6;animation:none;opacity:.6}@keyframes h8{from{stroke-dashoffset:1}}
.h8-k{font:700 .75rem var(--mono);letter-spacing:.25em;color:var(--a1)}.h8-n{font:800 NAME/1 var(--hd);margin:16px 0 8px}
.h8-dim{display:flex;align-items:center;gap:10px;font:600 .75rem var(--mono);color:var(--a1);margin-bottom:16px}.h8-dim::before,.h8-dim::after{content:"";flex:1;height:1px;background:var(--a1)}
.h8-t{font:600 1.2rem var(--mono);margin:0 0 24px}.h8-tb{position:absolute;right:-2px;bottom:-2px;border:2px solid var(--a1);font:600 .7rem/1.6 var(--mono);background:var(--bg)}
.h8-tb div{display:flex;border-top:1px solid var(--a1)}.h8-tb div:first-child{border:0}.h8-tb span{padding:4px 10px;border-left:1px solid var(--a1)}.h8-tb span:first-child{border:0;color:var(--mu)}
@media(max-width:700px){.h8-tb{position:static;margin-top:20px}}""".replace("NAME", NAME)
    return (f'<div class="h8"><svg class="fr" viewBox="0 0 100 100" preserveAspectRatio="none"><rect x="2" y="4" width="96" height="92" pathLength="1"/><line x1="0" y1="50" x2="100" y2="50" class="d"/><circle cx="92" cy="12" r="4" pathLength="1"/></svg>'
            f'<div class="h8-k">FIG. 01 — SPECIFICATION OF A {e(p["title"].upper())}</div><h1 class="h8-n">{e(p["name"])}</h1><div class="h8-dim">{years(p)} YEARS ⟷ {len(p["experience"])} ROLES</div>'
            f'<p class="h8-t">{e(p["title"])}</p>{ctas(p)}{chips(p)}<div class="h8-tb"><div><span>DRAWN</span><span>{initials(p["name"])}</span></div><div><span>SCALE</span><span>1:1</span></div><div><span>REV</span><span>2026</span></div></div></div>'), css, ""


# 9 — 3D card that tilts with the pointer, chips floating in depth
def h9(p, c):
    chp = "".join(f'<span class="h9-c" style="--z:{60 + k * 25}px;--x:{[-12, 88, -6, 84, 40][k]}%;--y:{[-10, 6, 84, 78, -16][k]}%">{e(n)}</span>' for k, (n, _) in enumerate(p["skills"][:5]))
    css = """.h9{display:grid;justify-items:center;gap:30px;width:100%;perspective:1200px}
.h9-cd{position:relative;width:min(92vw,560px);aspect-ratio:1.6;border-radius:24px;padding:clamp(20px,4vw,40px);color:var(--on);background:linear-gradient(135deg,var(--a1),var(--a2));transform-style:preserve-3d;transition:transform .2s ease-out;box-shadow:0 40px 80px -30px #000b;animation:h9i 1.4s cubic-bezier(.2,.9,.3,1.1) both}
@keyframes h9i{from{transform:rotateY(-200deg) scale(.6);opacity:0}}
.h9-cd::after{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(circle at var(--mx,30%) var(--my,20%),#ffffff66,transparent 50%);pointer-events:none}
.h9-cd small{font:700 .75rem var(--mono);letter-spacing:.25em;opacity:.8}.h9-n{font:800 calc(clamp(1.8rem,5vw,3.4rem)*var(--sc))/1 var(--hd);margin:10px 0 6px;transform:translateZ(50px)}
.h9-cd p{margin:0;font-weight:600;transform:translateZ(30px)}.h9-chip{position:absolute;right:clamp(20px,4vw,40px);bottom:clamp(20px,4vw,40px);width:54px;height:40px;border-radius:8px;background:linear-gradient(135deg,#f6d77b,#c9952c);transform:translateZ(40px)}
.h9-c{position:absolute;left:var(--x);top:var(--y);padding:8px 14px;border-radius:12px;background:var(--sf);color:var(--ink);font:700 .85rem var(--bd);transform:translateZ(var(--z));box-shadow:0 16px 30px -12px #000a;white-space:nowrap}
.h9 .ctas{justify-content:center}@media(max-width:700px){.h9-c{left:clamp(0%,var(--x),62%);font-size:.72rem;padding:6px 10px}}"""
    js = """(function(){var c=$('.h9-cd');if(!c||CALM)return;addEventListener('pointermove',function(ev){var x=ev.clientX/innerWidth-.5,y=ev.clientY/innerHeight-.5;c.style.transform='rotateY('+x*30+'deg) rotateX('+(-y*24)+'deg)';
c.style.setProperty('--mx',(x+.5)*100+'%');c.style.setProperty('--my',(y+.5)*100+'%')})})();"""
    return (f'<div class="h9"><div class="h9-cd"><small>{e(p["location"].upper())}</small><h1 class="h9-n">{e(p["name"])}</h1><p>{e(p["title"])}</p><i class="h9-chip"></i>{chp}</div>{ctas(p)}{chips(p)}</div>'), css, js


# 10 — giant marquee rows + rotating badge
def h10(p, c):
    nm = e(p["name"].upper())
    row = lambda cls: f'<div class="h10-r {cls}"><div>{(" ✦ " + nm) * 6}</div></div>'
    css = """#top.hero{padding-left:0;padding-right:0}.h10{width:100%;overflow:hidden;text-align:center;position:relative}
.h10-r{white-space:nowrap;font:800 calc(clamp(3rem,10vw,9rem)*var(--sc))/1.05 var(--hd);transform:skewY(var(--sk,0deg))}.h10-r div{display:inline-block;animation:h10 40s linear infinite}
.h10-r.b div{animation-direction:reverse;animation-duration:50s}.h10-r.b{color:transparent;-webkit-text-stroke:2px var(--a1)}.h10-r.c{color:var(--a2)}
@keyframes h10{to{transform:translateX(-50%)}}.h10 h1{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.h10-bd{position:absolute;left:50%;top:50%;width:170px;height:170px;margin:-85px;border-radius:50%;background:var(--a1);color:var(--on);display:grid;place-items:center;z-index:2;box-shadow:0 20px 40px -10px #0008}
.h10-bd svg{position:absolute;inset:0;animation:h10s 14s linear infinite}.h10-bd text{font:700 11px var(--mono);letter-spacing:3px;fill:var(--on)}.h10-bd b{font:800 2.2rem var(--hd)}@keyframes h10s{to{rotate:360deg}}
.h10-t{font-size:clamp(1.1rem,2.4vw,1.6rem);margin:26px 20px 22px}.h10 .ctas,.h10 .hchips{justify-content:center}"""
    js = """(function(){var rs=$$('.h10-r');if(!rs.length||CALM)return;var ly=scrollY,v=0;loop(function(){var d=scrollY-ly;ly=scrollY;v+=(d-v)*.1;var s=Math.max(-8,Math.min(8,v*.3));rs.forEach(function(r){r.style.setProperty('--sk',s+'deg')})})})();"""
    return (f'<div class="h10"><h1>{e(p["name"])}</h1>{row("a")}{row("b")}{row("c")}<div class="h10-bd"><svg viewBox="0 0 170 170"><defs><path id="h10p" d="M85 85m-66 0a66 66 0 1 1 132 0a66 66 0 1 1-132 0"/></defs>'
            f'<text><textPath href="#h10p">AVAILABLE FOR WORK • {e(p["title"].upper()[:22])} • </textPath></text></svg><b>{initials(p["name"])}</b></div>'
            f'<p class="h10-t">{e(p["title"])} based in {e(p["location"])} — {years(p)}+ years shipping.</p>{ctas(p)}{chips(p)}</div>'), css, js


# 11 — neon sign in a dark room
def h11(p, c):
    css = """.h11{width:min(100%,1150px);padding:clamp(40px,8vw,90px) 20px;text-align:center;border-radius:30px;color:#fff;
background:radial-gradient(ellipse at 50% 30%,#ffffff12,transparent 60%),repeating-linear-gradient(0deg,#0000 0 38px,#ffffff08 38px 40px),repeating-linear-gradient(90deg,#0000 0 78px,#ffffff06 78px 80px),#0a0a10;box-shadow:inset 0 0 120px #000}
.h11-n{font:400 NAME/1.05 var(--hd);margin:0;color:#fff;text-shadow:0 0 5px #fff,0 0 18px var(--a1),0 0 40px var(--a1),0 0 90px var(--a1);animation:h11 5s infinite}
.h11-n span{animation:h11 3.3s infinite .8s}@keyframes h11{0%,19%,21%,23%,55%,57%,100%{opacity:1}20%,22%,56%{opacity:.25;text-shadow:none}}
.h11-t{display:inline-block;margin:26px 0;padding:10px 26px;border:3px solid var(--a2);border-radius:16px;font:700 clamp(1rem,2.2vw,1.5rem) var(--bd);color:#fff;box-shadow:0 0 14px var(--a2),inset 0 0 14px var(--a2);text-shadow:0 0 10px var(--a2)}
.h11-o{position:absolute;right:26px;top:22px;font:800 1rem var(--mono);color:#ff4d6d;text-shadow:0 0 12px #ff4d6d;border:2px solid #ff4d6d;padding:4px 10px;border-radius:8px;animation:p1o 1.6s steps(1) infinite}@keyframes p1o{50%{opacity:.3}}
.h11{position:relative}.h11 .ctas,.h11 .hchips{justify-content:center}.h11 .hchips{color:#ccd}.h11 .btn:not(.pri){color:#fff;background:transparent;border-color:#fff8}""".replace("NAME", NAME)
    nm = p["name"].split()
    return (f'<div class="h11"><span class="h11-o">OPEN</span><h1 class="h11-n">{e(nm[0])} <span>{e(" ".join(nm[1:]))}</span></h1>'
            f'<div class="h11-t">{e(p["title"])}</div>{ctas(p)}{chips(p)}</div>'), css, ""


# 12 — particles assemble the name on a canvas (mouse scatters them)
def h12(p, c):
    css = """.h12{position:relative;width:100%;text-align:center}.h12 canvas{display:block;width:100%;height:clamp(200px,34vw,420px);cursor:crosshair}
.h12 h1{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.h12-t{font-size:clamp(1.1rem,2.4vw,1.6rem);margin:6px 0 24px}.h12-h{font:600 .75rem var(--mono);letter-spacing:.2em;color:var(--mu)}
.h12 .ctas,.h12 .hchips{justify-content:center}"""
    js = """(function(){var cv=$('.h12 canvas');if(!cv)return;var x=cv.getContext('2d'),P=[],m={x:-1e4,y:-1e4},W,H;
function cols(){var s=getComputedStyle(D.documentElement);return[s.getPropertyValue('--a1').trim(),s.getPropertyValue('--a2').trim(),s.getPropertyValue('--ink').trim()]}
function init(){W=cv.width=cv.clientWidth;H=cv.height=cv.clientHeight;var o=D.createElement('canvas'),ox=o.getContext('2d');o.width=W;o.height=H;
var fs=Math.min(H*.42,W/(cv.dataset.t.length*.55));ox.font='800 '+fs+'px '+getComputedStyle(D.documentElement).getPropertyValue('--hd');ox.textAlign='center';ox.textBaseline='middle';
var t=cv.dataset.t.split(' ');if(t.length>1&&W<700){ox.font='800 '+fs*1.4+'px '+getComputedStyle(D.documentElement).getPropertyValue('--hd');ox.fillText(t[0],W/2,H*.3);ox.fillText(t.slice(1).join(' '),W/2,H*.72)}else ox.fillText(cv.dataset.t,W/2,H/2);
var d=ox.getImageData(0,0,W,H).data,g=Math.max(4,Math.round(W/170)),C=cols();P=[];
for(var yy=0;yy<H;yy+=g)for(var xx=0;xx<W;xx+=g)if(d[(yy*W+xx)*4+3]>128)P.push({tx:xx,ty:yy,x:CALM?xx:Math.random()*W,y:CALM?yy:Math.random()*H,vx:0,vy:0,c:C[Math.random()*3|0],r:g*.42})}
cv.addEventListener('pointermove',function(ev){var r=cv.getBoundingClientRect();m.x=ev.clientX-r.left;m.y=ev.clientY-r.top});cv.addEventListener('pointerleave',function(){m.x=m.y=-1e4});
(D.fonts?D.fonts.ready:Promise.resolve()).then(function(){init();addEventListener('resize',function(){init();if(CALM)dr()});loop(dr);function dr(){x.clearRect(0,0,W,H);P.forEach(function(q){var dx=q.x-m.x,dy=q.y-m.y,dd=dx*dx+dy*dy;
if(dd<6400){var f=(6400-dd)/6400*4;q.vx+=dx/Math.sqrt(dd+1)*f;q.vy+=dy/Math.sqrt(dd+1)*f}q.vx+=(q.tx-q.x)*.05;q.vy+=(q.ty-q.y)*.05;q.vx*=.82;q.vy*=.82;q.x+=q.vx;q.y+=q.vy;
x.fillStyle=q.c;x.beginPath();x.arc(q.x,q.y,q.r,0,7);x.fill()})}})})();"""
    return (f'<div class="h12"><h1>{e(p["name"])}</h1><canvas data-t="{e(p["name"])}"></canvas><div class="h12-h">MOVE YOUR CURSOR THROUGH THE NAME</div>'
            f'<p class="h12-t">{e(p["title"])} · {e(p["location"])}</p>{ctas(p)}{chips(p)}</div>'), css, js


# 13 — split-flap letters
def h13(p, c):
    fl = "".join('<span class="sp"></span>' if ch == " " else f'<span class="h13-f" data-c="{e(ch.upper())}">{e(ch.upper())}</span>' for ch in p["name"])
    css = """.h13{width:100%;text-align:center}.h13-k{font:700 .8rem var(--mono);letter-spacing:.3em;color:var(--a1);margin-bottom:16px}
.h13-n{display:flex;flex-wrap:wrap;justify-content:center;gap:clamp(3px,.6vw,8px);margin:0;font:800 calc(clamp(1.8rem,6vw,5rem)*var(--sc))/1 var(--hd)}
.h13-f{position:relative;width:1.05em;padding:.16em 0;border-radius:.12em;background:#16171d;color:#f5f3ea;box-shadow:0 10px 20px -8px #000a,inset 0 -2px 0 #0006}
.h13-f::after{content:"";position:absolute;left:0;right:0;top:50%;height:2px;background:#000c}.h13-f.fl{animation:h13 .09s linear}@keyframes h13{50%{transform:scaleY(.2)}}
.h13 .sp{width:.5em}.h13-t{display:inline-block;margin:24px 0;padding:8px 18px;background:var(--a1);color:var(--on);font:700 clamp(.95rem,2vw,1.3rem) var(--mono);letter-spacing:.08em;border-radius:6px}
.h13 .ctas,.h13 .hchips{justify-content:center}"""
    js = """(function(){var fs=$$('.h13-f');if(!fs.length||CALM)return;var A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';fs.forEach(function(f,k){var t=f.dataset.c,n=6+k*2+(Math.random()*4|0),i=0;
var iv=setInterval(function(){f.classList.remove('fl');void f.offsetWidth;f.classList.add('fl');if(++i>=n){f.textContent=t;clearInterval(iv)}else f.textContent=A[Math.random()*26|0]},70)})})();"""
    return (f'<div class="h13"><div class="h13-k">NOW ARRIVING · GATE {years(p)}</div><h1 class="h13-n" aria-label="{e(p["name"])}">{fl}</h1>'
            f'<div class="h13-t">{e(p["title"].upper())} · {e(p["location"].upper())}</div>{ctas(p)}{chips(p)}</div>'), css, js


# 14 — handwritten signature draw with fact cards
def h14(p, c):
    css = """.h14{display:grid;grid-template-columns:1.6fr 1fr;gap:40px;align-items:center;width:min(100%,1200px)}.h14-k{font-size:1.2rem;color:var(--mu)}
.h14 h1 svg{width:100%;height:auto;overflow:visible}.h14 svg text{font:400 120px var(--hd);fill:var(--ink);stroke:var(--a1);stroke-width:2;stroke-dasharray:1600;animation:h14 3.2s ease both}
@keyframes h14{0%{stroke-dashoffset:1600;fill:transparent}70%{fill:transparent}100%{stroke-dashoffset:0}}
.h14 h1 svg path{fill:none;stroke:var(--a2);stroke-width:6;stroke-linecap:round;stroke-dasharray:1;animation:h14u 1s 2.4s ease both}@keyframes h14u{from{stroke-dashoffset:1}}
.h14-t{font-size:clamp(1.1rem,2.4vw,1.5rem);font-weight:600;margin:6px 0 24px}.h14-f{display:grid;gap:14px}.h14-f .cd{padding:18px 20px;animation:h14c .8s cubic-bezier(.3,1.4,.5,1) both}
.h14-f .cd:nth-child(2){animation-delay:.2s}.h14-f .cd:nth-child(3){animation-delay:.4s}@keyframes h14c{from{opacity:0;transform:translateX(40px)}}
.h14-f b{display:block;font:800 2rem/1 var(--hd);color:var(--a1)}.h14-f span{color:var(--mu);font-size:.9rem}@media(max-width:800px){.h14{grid-template-columns:1fr}}"""
    return (f'<div class="h14"><div><div class="h14-k">Hello there, I am</div><h1 style="margin:0"><svg viewBox="0 0 900 190" role="img" aria-label="{e(p["name"])}"><text x="0" y="135">{e(p["name"])}</text>'
            f'<path pathLength="1" d="M10 170 C 200 150, 500 190, 860 156"/></svg></h1><p class="h14-t">{e(p["title"])}</p>{ctas(p)}{chips(p)}</div>'
            f'<div class="h14-f"><div class="cd"><b>{years(p)}+</b><span>years of experience</span></div><div class="cd"><b>{len(p["skills"])}</b><span>core skills</span></div>'
            f'<div class="cd"><b>{e(p["location"].split(",")[0])}</b><span>home base</span></div></div></div>'), css, ""


HEROES = [h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14]
HERO_NAMES = ["Robot printer", "Terminal boot", "Matrix decode", "3D fly-in", "Talking avatar", "Skill orbit", "Glitch + typed roles",
              "Scroll-fill outline", "Blueprint", "3D tilt card", "Marquee + badge", "Neon sign", "Particle name", "Split-flap", "Signature"]


# ======================================================================= BACKGROUNDS
BGBASE = ".bg{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}"


def b0(c):
    return "", "", ""


def b1(c):  # aurora
    css = BGBASE + """.bg i{position:absolute;width:60vmax;height:60vmax;border-radius:50%;filter:blur(90px);opacity:.35;animation:b1 22s ease-in-out infinite alternate}
.bg i:nth-child(1){background:var(--a1);left:-20vmax;top:-20vmax}.bg i:nth-child(2){background:var(--a2);right:-25vmax;top:10vh;animation-duration:28s}
.bg i:nth-child(3){background:var(--a3);left:20vw;bottom:-30vmax;animation-duration:34s}@keyframes b1{to{transform:translate(18vw,14vh) scale(1.2)}}"""
    return '<div class="bg"><i></i><i></i><i></i></div>', css, ""


def b2(c):  # floating code
    rnd = random.Random(c["i"] * 3)
    snip = ["const dev = new Human();", "git push --force-with-lease", "npm run ship", "SELECT * FROM ideas;", "while(alive){ learn(); }", "docker compose up -d",
            "fn main() -> Result<()>", "import { craft } from 'care';", "kubectl rollout status", "<Hire me />", "return coffee * code;", "if (bug) fix(bug)"]
    sp = "".join(f'<span style="left:{rnd.randint(0, 90)}%;animation-duration:{rnd.randint(22, 44)}s;animation-delay:-{rnd.randint(0, 40)}s;font-size:{rnd.choice([.8, .9, 1, 1.15])}rem">{e(s)}</span>' for s in snip * 2)
    css = BGBASE + """.bg span{position:absolute;top:100%;font-family:var(--mono);color:var(--a1);opacity:.16;white-space:nowrap;animation:b2 linear infinite}@keyframes b2{to{transform:translateY(-130vh)}}
.thumb .bg span{top:auto;bottom:calc(var(--r,0)*1%)}"""
    return f'<div class="bg">{sp}</div>', css, ""


def b3(c):  # matrix rain
    css = BGBASE + ".bg canvas{width:100%;height:100%;opacity:.22}"
    js = """(function(){var cv=$('.bg canvas');if(!cv)return;var x=cv.getContext('2d'),W,H,dr,F=16,A='アイウエオカキクケコ0123456789ABCDEF<>{}';function rs(){W=cv.width=innerWidth;H=cv.height=innerHeight;dr=[];for(var i=0;i<W/F;i++)dr[i]=Math.random()*H/F}
rs();addEventListener('resize',rs);var col='',f=0;if(CALM){for(var k=0;k<40;k++)step()}loop(step);
function step(){if(f++%30==0)col=getComputedStyle(D.documentElement).getPropertyValue('--a1');x.fillStyle=getComputedStyle(D.documentElement).getPropertyValue('--bg').trim()+'22';x.fillRect(0,0,W,H);
x.fillStyle=col;x.font=F+'px monospace';for(var i=0;i<dr.length;i++){x.fillText(A[Math.random()*A.length|0],i*F,dr[i]*F);if(dr[i]*F>H&&Math.random()>.975)dr[i]=0;dr[i]+=.5}}})();"""
    return '<div class="bg"><canvas></canvas></div>', css, js


def b4(c):  # starfield warp
    css = BGBASE + ".bg canvas{width:100%;height:100%;opacity:.55}"
    js = """(function(){var cv=$('.bg canvas');if(!cv)return;var x=cv.getContext('2d'),W,H,S=[],col;function rs(){W=cv.width=innerWidth;H=cv.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<260;i++)S.push({x:Math.random()*2-1,y:Math.random()*2-1,z:Math.random()});var f=0,sp=.002;addEventListener('scroll',function(){sp=.012},{passive:true});
loop(function(){if(f++%30==0)col=getComputedStyle(D.documentElement).getPropertyValue('--ink');sp+=(.002-sp)*.03;x.clearRect(0,0,W,H);x.fillStyle=col;S.forEach(function(s){s.z-=sp;if(s.z<=.02){s.z=1;s.x=Math.random()*2-1;s.y=Math.random()*2-1}
var px=W/2+s.x/s.z*W*.3,py=H/2+s.y/s.z*H*.3,r=(1-s.z)*2.4;x.globalAlpha=1-s.z;x.beginPath();x.arc(px,py,r,0,7);x.fill()})})})();"""
    return '<div class="bg"><canvas></canvas></div>', css, js


def b5(c):  # particle network
    css = BGBASE + ".bg canvas{width:100%;height:100%;opacity:.5}"
    js = """(function(){var cv=$('.bg canvas');if(!cv)return;var x=cv.getContext('2d'),W,H,P=[],m={x:-999,y:-999},col,f=0;function rs(){W=cv.width=innerWidth;H=cv.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<70;i++)P.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,vx:(Math.random()-.5)*.5,vy:(Math.random()-.5)*.5});addEventListener('pointermove',function(e){m.x=e.clientX;m.y=e.clientY});
loop(function(){if(f++%30==0)col=getComputedStyle(D.documentElement).getPropertyValue('--a1').trim();x.clearRect(0,0,W,H);x.fillStyle=x.strokeStyle=col;var all=P.concat([m]);
P.forEach(function(p){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1;x.globalAlpha=.8;x.beginPath();x.arc(p.x,p.y,2,0,7);x.fill()});
for(var i=0;i<all.length;i++)for(var j=i+1;j<all.length;j++){var dx=all[i].x-all[j].x,dy=all[i].y-all[j].y,d=dx*dx+dy*dy;if(d<17000){x.globalAlpha=(1-d/17000)*.6;x.beginPath();x.moveTo(all[i].x,all[i].y);x.lineTo(all[j].x,all[j].y);x.stroke()}}})})();"""
    return '<div class="bg"><canvas></canvas></div>', css, js


def b6(c):  # synthwave grid + sun
    css = BGBASE + """.bg::before{content:"";position:absolute;left:50%;bottom:34vh;width:44vmin;height:44vmin;margin-left:-22vmin;border-radius:50%;opacity:.35;
background:linear-gradient(var(--a2),var(--a1));-webkit-mask:repeating-linear-gradient(#000 0 14px,transparent 14px 20px) bottom/100% 50% no-repeat,linear-gradient(#000,#000) top/100% 50% no-repeat}
.bg i{position:absolute;left:-50%;right:-50%;bottom:0;height:40vh;transform:perspective(300px) rotateX(70deg);transform-origin:bottom;opacity:.35;
background:linear-gradient(var(--a1) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(90deg,var(--a1) 2px,transparent 2px) 0 0/60px 60px;animation:b6 2s linear infinite}
@keyframes b6{to{background-position:0 60px,0 0}}"""
    return '<div class="bg"><i></i></div>', css, ""


def b7(c):  # film grain + soft corner glow
    css = BGBASE + """.bg{background:radial-gradient(circle at 90% 0,color-mix(in srgb,var(--a1) 22%,transparent),transparent 40%),radial-gradient(circle at 0 100%,color-mix(in srgb,var(--a2) 18%,transparent),transparent 40%)}
.bg::after{content:"";position:absolute;inset:-100px;opacity:.18;animation:b7 .8s steps(4) infinite;
background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.85' numOctaves='3'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")}
@keyframes b7{25%{transform:translate(-30px,20px)}50%{transform:translate(20px,-40px)}75%{transform:translate(-10px,30px)}}"""
    return '<div class="bg"></div>', css, ""


def b8(c):  # floating IT icons
    rnd = random.Random(c["i"] * 7)
    names = ["code", "bolt", "globe", "star", "brief", "heart", "award", "web"]
    sp = "".join(f'<i style="left:{rnd.randint(0, 92)}%;top:{rnd.randint(0, 90)}%;animation-duration:{rnd.randint(10, 22)}s;animation-delay:-{rnd.randint(0, 20)}s;width:{rnd.randint(28, 64)}px">{ic(names[k % 8])}</i>' for k in range(18))
    css = BGBASE + """.bg i{position:absolute;opacity:.14;animation:b8 ease-in-out infinite alternate}.bg i .ic{width:100%;fill:none;stroke:var(--a1);stroke-width:1.6}.bg i:nth-child(3n) .ic{stroke:var(--a2)}
@keyframes b8{to{transform:translate(40px,-60px) rotate(40deg)}}"""
    return f'<div class="bg">{sp}</div>', css, ""


def b9(c):  # gradient mesh
    css = BGBASE + """.bg{opacity:.4;background:radial-gradient(at 20% 20%,var(--a1),transparent 50%),radial-gradient(at 80% 30%,var(--a2),transparent 50%),radial-gradient(at 50% 90%,var(--a3),transparent 55%);
background-size:180% 180%;animation:b9 18s ease-in-out infinite alternate;filter:saturate(1.2)}@keyframes b9{to{background-position:100% 100%}}"""
    return '<div class="bg"></div>', css, ""


def b10(c):  # bokeh
    rnd = random.Random(c["i"] * 11)
    sp = "".join(f'<i style="left:{rnd.randint(-5, 95)}%;top:{rnd.randint(-5, 95)}%;width:{rnd.randint(40, 180)}px;animation-duration:{rnd.randint(14, 30)}s;animation-delay:-{rnd.randint(0, 20)}s;background:var(--a{k % 3 + 1})"></i>' for k in range(16))
    css = BGBASE + """.bg i{position:absolute;aspect-ratio:1;border-radius:50%;opacity:.16;filter:blur(3px);animation:b10 ease-in-out infinite alternate}@keyframes b10{to{transform:translate(-60px,50px) scale(1.4);opacity:.06}}"""
    return f'<div class="bg">{sp}</div>', css, ""


def b11(c):  # layered waves
    w = lambda o, d, col: f'<svg viewBox="0 0 1440 200" preserveAspectRatio="none" style="opacity:{o};animation-duration:{d}s"><path fill="var(--{col})" d="M0 120 C240 60 480 180 720 120 S1200 60 1440 120 V200 H0Z"/></svg>'
    css = BGBASE + """.bg svg{position:absolute;bottom:0;left:0;width:200%;height:30vh;animation:b11 linear infinite}.bg svg:nth-child(2){height:22vh}.bg svg:nth-child(3){height:14vh}
@keyframes b11{to{transform:translateX(-50%)}}"""
    return f'<div class="bg">{w(.12, 26, "a1")}{w(.12, 18, "a2")}{w(.14, 12, "a3")}</div>', css, ""


def b12(c):  # dot grid with cursor spotlight
    css = BGBASE + """.bg{background:radial-gradient(color-mix(in srgb,var(--ink) 18%,transparent) 1.4px,transparent 1.6px) 0 0/26px 26px}
.bg::after{content:"";position:absolute;inset:0;background:radial-gradient(var(--a1) 1.8px,transparent 2px) 0 0/26px 26px;-webkit-mask:radial-gradient(circle 220px at var(--mx,50%) var(--my,30%),#000,transparent);mask:radial-gradient(circle 220px at var(--mx,50%) var(--my,30%),#000,transparent)}"""
    js = """(function(){var b=$('.bg');if(!b||CALM)return;addEventListener('pointermove',function(e){b.style.setProperty('--mx',e.clientX+'px');b.style.setProperty('--my',e.clientY+'px')})})();"""
    return '<div class="bg"></div>', css, js


def b13(c):  # memphis shapes
    rnd = random.Random(c["i"] * 13)
    shapes = ['<circle cx="20" cy="20" r="16"/>', '<path d="M4 34 L20 4 L36 34Z"/>', '<path d="M2 20 Q10 4 20 20 T38 20"/>', '<rect x="6" y="6" width="28" height="28"/>', '<path d="M20 2v36M2 20h36"/>']
    sp = "".join(f'<svg viewBox="0 0 40 40" style="left:{rnd.randint(0, 94)}%;top:{rnd.randint(0, 92)}%;width:{rnd.randint(30, 70)}px;stroke:var(--a{k % 3 + 1});animation-duration:{rnd.randint(16, 40)}s">{shapes[k % 5]}</svg>' for k in range(20))
    css = BGBASE + """.bg svg{position:absolute;fill:none;stroke-width:3.5;stroke-linecap:round;opacity:.3;animation:b13 linear infinite}@keyframes b13{to{rotate:360deg}}"""
    return f'<div class="bg">{sp}</div>', css, ""


def b14(c):  # blueprint grid
    css = BGBASE + """.bg{background:linear-gradient(color-mix(in srgb,var(--a1) 14%,transparent) 1px,transparent 1px) 0 0/100px 100px,linear-gradient(90deg,color-mix(in srgb,var(--a1) 14%,transparent) 1px,transparent 1px) 0 0/100px 100px,
linear-gradient(color-mix(in srgb,var(--a1) 6%,transparent) 1px,transparent 1px) 0 0/20px 20px,linear-gradient(90deg,color-mix(in srgb,var(--a1) 6%,transparent) 1px,transparent 1px) 0 0/20px 20px}
.bg::after{content:"";position:absolute;left:0;right:0;height:2px;background:var(--a1);opacity:.25;box-shadow:0 0 20px var(--a1);animation:b14 7s linear infinite}@keyframes b14{from{top:0}to{top:100%}}"""
    return '<div class="bg"></div>', css, ""


def b15(c):  # CRT scanlines + vignette
    css = BGBASE + """.bg{z-index:90;background:repeating-linear-gradient(transparent 0 2px,#0000000f 2px 4px),radial-gradient(ellipse at center,transparent 60%,#0000002a)}
.bg::after{content:"";position:absolute;left:0;right:0;height:120px;background:linear-gradient(transparent,color-mix(in srgb,var(--a1) 6%,transparent),transparent);animation:b15 6s linear infinite}@keyframes b15{from{top:-120px}to{top:100%}}"""
    return '<div class="bg"></div>', css, ""


BGS = [b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15]
BG_NAMES = ["Clean", "Aurora", "Floating code", "Matrix rain", "Starfield", "Particle network", "Synthwave grid", "Film grain",
            "Floating icons", "Gradient mesh", "Bokeh", "Waves", "Spotlight dots", "Memphis shapes", "Blueprint grid", "CRT scanlines"]
