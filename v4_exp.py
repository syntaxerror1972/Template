"""20 different ways to present work experience. Each returns (html, css, js)."""
import zlib
from v4_core import e, ic, start_year, end_year


def jb(job, h="h3"):
    role, co, dt, loc, bl = job
    return (f'<{h} class="jr">{e(role)}</{h}><div class="jc">{e(co)}</div><div class="jd">{e(dt)} · {e(loc)}</div>'
            f'<ul class="jl">{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul>')


def sha(s):
    return "%07x" % (zlib.crc32(s.encode()) & 0xfffffff)


# 0 — timeline with a glowing orb that follows the scroll
def e0(p, c):
    lis = "".join(f'<li class="cd rv" style="--j:{k}">{jb(j)}</li>' for k, j in enumerate(p["experience"]))
    css = """.x0{position:relative;list-style:none;margin:0;padding:0 0 0 40px}
.x0::before{content:"";position:absolute;left:12px;top:8px;bottom:8px;width:3px;border-radius:3px;background:linear-gradient(var(--a1),var(--a2))}
.x0>li{position:relative;padding:22px 24px;margin-bottom:22px}
.x0>li::before{content:"";position:absolute;left:-36px;top:28px;width:17px;height:17px;border-radius:50%;background:var(--bg);border:4px solid var(--a2);transition:.3s}
.x0>li.lit::before{background:var(--a2);box-shadow:0 0 0 6px color-mix(in srgb,var(--a2) 25%,transparent)}
.x0-orb{position:absolute;left:5px;top:0;width:17px;height:17px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px var(--a1),0 0 26px 8px var(--a1);z-index:2;pointer-events:none}"""
    js = """(function(){var tl=$('.x0'),orb=$('.x0-orb');if(!tl)return;var jobs=$$('.x0>li');
function u(){var r=tl.getBoundingClientRect(),y=Math.max(0,Math.min(r.height-17,innerHeight*.55-r.top));orb.style.transform='translateY('+y+'px)';
jobs.forEach(function(j){j.classList.toggle('lit',j.offsetTop+30<=y+10)})}
addEventListener('scroll',u,{passive:true});u();if(THUMB)jobs.forEach(function(j){j.classList.add('lit')})})();"""
    return f'<ol class="x0"><i class="x0-orb" aria-hidden="true"></i>{lis}</ol>', css, js


# 1 — metro / subway map
def e1(p, c):
    jobs = list(reversed(p["experience"]))
    st = "".join(f'<button class="x1-st{" on" if k == len(jobs) - 1 else ""}" data-k="{k}" style="--x:{k / (len(jobs) - 1) * 100:.2f}%"><i></i><b>{start_year(j)}</b><span>{e(j[1])}</span></button>' for k, j in enumerate(jobs))
    panels = "".join(f'<div class="x1-p cd" data-k="{k}"{"" if k == len(jobs) - 1 else " hidden"}><div class="x1-line">Line {k + 1} · {e(j[2])}</div>{jb(j)}</div>' for k, j in enumerate(jobs))
    css = """.x1-map{position:relative;height:130px;margin:10px 30px 30px}
.x1-map::before{content:"";position:absolute;left:0;right:0;top:40px;height:10px;border-radius:10px;background:var(--a1);transform-origin:left;transition:transform 1.4s cubic-bezier(.6,0,.2,1)}
.js .x1-map:not(.in)::before{transform:scaleX(0)}
.x1-st{position:absolute;left:var(--x);top:22px;translate:-50% 0;display:flex;flex-direction:column;align-items:center;gap:6px;background:none;border:0;color:var(--ink);cursor:pointer;font:inherit}
.x1-st i{width:46px;height:46px;border-radius:50%;background:var(--bg);border:8px solid var(--ink);transition:.3s;display:block}
.x1-st b{font-family:var(--hd);font-size:1.1rem}.x1-st span{font-size:.8rem;color:var(--mu);white-space:nowrap}
.x1-st.on i{border-color:var(--a2);scale:1.2;box-shadow:0 0 0 8px color-mix(in srgb,var(--a2) 30%,transparent)}
.x1-tr{position:absolute;top:31px;width:34px;height:28px;margin-left:-17px;border-radius:8px 8px 4px 4px;background:var(--a2);transition:left 1s cubic-bezier(.6,0,.2,1);z-index:2;pointer-events:none;box-shadow:0 0 0 3px var(--bg)}
.x1-tr::after{content:"";position:absolute;inset:5px 6px 12px;background:var(--bg);border-radius:3px}
.x1-p{padding:24px 26px;animation:x1in .5s both}.x1-line{font:700 .75rem var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--a1);margin-bottom:6px}
@keyframes x1in{from{opacity:0;transform:translateY(14px)}}"""
    js = """(function(){var m=$('.x1-map');if(!m)return;var tr=$('.x1-tr'),st=$$('.x1-st'),ps=$$('.x1-p');
function go(k){st.forEach(function(s){s.classList.toggle('on',s.dataset.k==k)});ps.forEach(function(p){p.hidden=p.dataset.k!=k});tr.style.left=st[k].style.getPropertyValue('--x')}
st.forEach(function(s){s.onclick=function(){go(+s.dataset.k)}});go(st.length-1);onView(m,function(){m.classList.add('in')})})();"""
    return f'<div class="x1-map">{st}<i class="x1-tr"></i></div>{panels}', css, js


# 2 — chat conversation with a recruiter
def e2(p, c):
    first = p["name"].split()[0]
    msgs = []
    for k, j in enumerate(p["experience"]):
        q = ["So what are you doing right now?", "And before that?", "Where did it all start?"][min(k, 2)]
        msgs.append(f'<div class="x2-m them">{q}</div>')
        msgs.append(f'<div class="x2-m me"><b>{e(j[0])}</b> at <b>{e(j[1])}</b><small>{e(j[2])} · {e(j[3])}</small></div>')
        for b in j[4]:
            msgs.append(f'<div class="x2-m me">{e(b)}</div>')
    css = """.x2{max-width:720px;margin:0 auto;padding:18px 18px 8px}
.x2-top{display:flex;align-items:center;gap:12px;padding:6px 6px 16px;border-bottom:1px solid var(--ln);margin-bottom:14px}
.x2-top i{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,var(--a1),var(--a2));display:grid;place-items:center;color:var(--on);font:700 .9rem var(--hd);font-style:normal}
.x2-top small{display:block;color:var(--a2);font-size:.75rem}
.x2-m{max-width:78%;padding:11px 15px;margin:6px 0;border-radius:18px;line-height:1.45;width:fit-content;transition:.35s}
.x2-m.them{background:color-mix(in srgb,var(--ink) 9%,transparent);border-bottom-left-radius:4px}
.x2-m.me{margin-left:auto;background:var(--a1);color:var(--on);border-bottom-right-radius:4px}
.x2-m small{display:block;opacity:.8;font-size:.78rem;margin-top:2px}
.js .x2-m.hid{opacity:0;transform:translateY(12px) scale(.96);height:0;padding:0;margin:0;overflow:hidden}
.x2-typing{display:inline-flex;gap:4px;padding:12px 16px;border-radius:18px;background:color-mix(in srgb,var(--ink) 9%,transparent)}
.x2-typing i{width:7px;height:7px;border-radius:50%;background:var(--mu);animation:x2b 1s infinite}
.x2-typing i:nth-child(2){animation-delay:.15s}.x2-typing i:nth-child(3){animation-delay:.3s}
@keyframes x2b{50%{transform:translateY(-5px);opacity:.4}}"""
    js = """(function(){var b=$('.x2');if(!b)return;var ms=$$('.x2-m',b),t=$('.x2-typing',b);if(THUMB){t.remove();return}
ms.forEach(function(m){m.classList.add('hid')});
onView(b,function(){var k=0;(function nx(){if(k>=ms.length){t.remove();return}b.insertBefore(t,ms[k]);t.style.marginLeft=ms[k].classList.contains('me')?'auto':'0';
setTimeout(function(){ms[k].classList.remove('hid');k++;nx()},CALM?0:(ms[k].classList.contains('them')?650:420))})()})})();"""
    return (f'<div class="x2 cd"><div class="x2-top"><i>R</i><div><b>Recruiter</b><small>online · asking {e(first)} about work</small></div></div>'
            f'{"".join(msgs)}<div class="x2-typing"><i></i><i></i><i></i></div></div>'), css, js


# 3 — git log graph
def e3(p, c):
    rows = []
    for k, j in enumerate(p["experience"]):
        head = ' <span class="x3-h">(HEAD -&gt; main)</span>' if k == 0 else ""
        body = "".join(f'<div class="x3-b">    {e(b)}</div>' for b in j[4])
        rows.append(f'<div class="x3-c rv" style="--j:{k}"><span class="x3-g"><i></i></span><div><div><span class="x3-sha">{sha(j[1])}</span>{head} '
                    f'<b>feat:</b> {e(j[0])} @ {e(j[1])}</div><div class="x3-m">Date: {e(j[2])} · {e(j[3])}</div>{body}</div></div>')
    css = """.x3{font:500 .92rem/1.6 var(--mono);padding:22px 24px;overflow-x:auto}
.x3-cmd{color:var(--mu);margin-bottom:14px}.x3-cmd b{color:var(--a1)}
.x3-c{display:grid;grid-template-columns:34px 1fr;gap:6px;position:relative;padding-bottom:18px}
.x3-g{position:relative}.x3-g::before{content:"";position:absolute;left:9px;top:0;bottom:-18px;width:2px;background:var(--a2)}
.x3-c:last-child .x3-g::before{bottom:auto;height:12px}
.x3-g i{position:absolute;left:3px;top:5px;width:14px;height:14px;border-radius:50%;background:var(--bg);border:3px solid var(--a1)}
.x3-sha{color:var(--a3);margin-right:6px}.x3-h{color:var(--a2);font-weight:700}.x3-m{color:var(--mu)}
.x3-b{white-space:pre-wrap;color:var(--ink);opacity:.9}"""
    return f'<div class="x3 cd"><div class="x3-cmd">$ <b>git</b> log --graph --career</div>{"".join(rows)}</div>', css, ""


# 4 — pop cards that tilt in 3D
def e4(p, c):
    cards = "".join(f'<article class="x4 cd hov rv" style="--j:{k};--t:var(--{["a1", "a2", "a3"][k % 3]})"><span class="x4-n">0{k + 1}</span>{jb(j)}</article>' for k, j in enumerate(p["experience"]))
    css = """.x4w{display:grid;gap:26px;perspective:1100px}
.x4{position:relative;padding:26px 28px;transform-style:preserve-3d;transition:transform .2s ease-out;background:color-mix(in srgb,var(--t) 16%,var(--sf))}
.x4-n{position:absolute;right:18px;top:6px;font:800 3.4rem/1 var(--hd);color:transparent;-webkit-text-stroke:2px var(--t);opacity:.7;transform:translateZ(30px)}
.x4 .jr{transform:translateZ(24px)}"""
    js = """(function(){if(CALM)return;$$('.x4').forEach(function(el){el.addEventListener('pointermove',function(e){var r=el.getBoundingClientRect();
el.style.transform='rotateX('+(-((e.clientY-r.top)/r.height-.5)*10)+'deg) rotateY('+(((e.clientX-r.left)/r.width-.5)*10)+'deg)'});
el.addEventListener('pointerleave',function(){el.style.transform=''})})})();"""
    return f'<div class="x4w">{cards}</div>', css, js


# 5 — file explorer
def e5(p, c):
    items = []
    for k, j in enumerate(p["experience"]):
        slug = j[1].lower().replace(" ", "-").replace("&", "and")
        files = "".join(f'<li><span class="x5-f">{["impact", "built", "team", "notes"][m % 4]}_{m + 1}.md</span><span class="x5-t">{e(b)}</span></li>' for m, b in enumerate(j[4]))
        items.append(f'<details class="x5-d"{" open" if k == 0 else ""}><summary><span class="x5-car"></span><svg viewBox="0 0 24 24" class="x5-ic"><path d="M3 6h7l2 2h9v11H3z"/></svg>'
                     f'<b>{slug}/</b><em>{e(j[0])}</em><small>{e(j[2])}</small></summary><ul>{files}</ul></details>')
    css = """.x5{padding:10px 0;overflow:hidden}.x5-bar{display:flex;gap:8px;align-items:center;padding:8px 18px 14px;border-bottom:1px solid var(--ln);font:600 .85rem var(--mono);color:var(--mu)}
.x5-bar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.x5-bar i:nth-child(2){background:#febc2e}.x5-bar i:nth-child(3){background:#28c840;margin-right:8px}
.x5-d summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;padding:12px 18px;font-family:var(--mono);flex-wrap:wrap}
.x5-d summary::-webkit-details-marker{display:none}.x5-d summary:hover{background:color-mix(in srgb,var(--a1) 10%,transparent)}
.x5-car{width:0;height:0;border:6px solid transparent;border-left-color:var(--a1);transition:.25s;margin-right:-4px}
.x5-d[open] .x5-car{transform:rotate(90deg) translateX(3px)}
.x5-ic{width:20px;fill:var(--a2);flex:none}.x5-d em{font-style:normal;color:var(--a1);font-family:var(--bd);font-weight:600}.x5-d small{margin-left:auto;color:var(--mu)}
.x5-d ul{list-style:none;margin:0;padding:0 18px 12px 64px}.x5-d li{display:grid;grid-template-columns:130px 1fr;gap:14px;padding:7px 0;border-left:1px dashed var(--ln);padding-left:14px;animation:x5i .4s both}
.x5-d li:nth-child(2){animation-delay:.07s}.x5-d li:nth-child(3){animation-delay:.14s}
.x5-f{font:500 .8rem var(--mono);color:var(--a3)}@keyframes x5i{from{opacity:0;transform:translateX(-10px)}}
@media(max-width:640px){.x5-d li{grid-template-columns:1fr;gap:2px}.x5-d ul{padding-left:30px}}"""
    return f'<div class="x5 cd"><div class="x5-bar"><i></i><i></i><i></i>~/career</div>{"".join(items)}</div>', css, ""


# 6 — horizontal swipe deck with progress
def e6(p, c):
    cards = "".join(f'<article class="x6-c cd"><div class="x6-y">{start_year(j)}<span>→ {e(j[2].split("–")[-1].strip())}</span></div>{jb(j)}</article>' for j in p["experience"])
    css = """.x6-row{display:flex;gap:24px;overflow-x:auto;scroll-snap-type:x mandatory;padding:10px 4px 24px;scrollbar-width:none;cursor:grab}
.x6-row::-webkit-scrollbar{display:none}.x6-c{flex:0 0 min(84%,520px);scroll-snap-align:start;padding:28px}
.x6-y{font:800 3.2rem/1 var(--hd);color:var(--a1);margin-bottom:16px}.x6-y span{font-size:1rem;color:var(--mu);margin-left:10px;font-family:var(--bd)}
.x6-ctl{display:flex;align-items:center;gap:14px}.x6-ctl button{width:46px;height:46px;border-radius:50%;border:2px solid var(--ink);background:none;color:var(--ink);font-size:1.2rem;cursor:pointer}
.x6-ctl button:hover{background:var(--a1);color:var(--on);border-color:var(--a1)}
.x6-pr{flex:1;height:4px;background:var(--ln);border-radius:4px;overflow:hidden}.x6-pr i{display:block;height:100%;width:30%;background:var(--a1);transition:width .2s}"""
    js = """(function(){var r=$('.x6-row');if(!r)return;var pr=$('.x6-pr i');function u(){pr.style.width=(Math.max(.15,(r.scrollLeft+r.clientWidth)/r.scrollWidth)*100)+'%'}
r.addEventListener('scroll',u,{passive:true});u();$$('.x6-ctl button').forEach(function(b,k){b.onclick=function(){r.scrollBy({left:(k?1:-1)*r.clientWidth*.8,behavior:'smooth'})}});
var dn=false,x0=0,s0=0;r.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;dn=true;x0=e.clientX;s0=r.scrollLeft;r.style.scrollSnapType='none'});
addEventListener('pointerup',function(){if(dn){dn=false;r.style.scrollSnapType=''}});addEventListener('pointermove',function(e){if(dn)r.scrollLeft=s0-(e.clientX-x0)})})();"""
    return f'<div class="x6-row">{cards}</div><div class="x6-ctl"><button aria-label="Previous">←</button><div class="x6-pr"><i></i></div><button aria-label="Next">→</button></div>', css, js


# 7 — sticky stacking cards
def e7(p, c):
    cards = "".join(f'<article class="x7-c cd" style="--k:{k};--t:var(--{["a1", "a2", "a3"][k % 3]})"><div class="x7-tag">{e(j[2])}</div>{jb(j)}</article>' for k, j in enumerate(p["experience"]))
    css = """.x7{display:grid;gap:40px;padding-bottom:40px}
.x7-c{position:sticky;top:calc(90px + var(--k)*22px);padding:30px 32px;min-height:240px;border-top:8px solid var(--t)!important;transform-origin:top center}
.x7-tag{display:inline-block;padding:4px 12px;border-radius:99px;background:var(--t);color:var(--on);font-size:.78rem;font-weight:700;margin-bottom:12px}"""
    js = """(function(){var cs=$$('.x7-c');if(!cs.length||CALM)return;function u(){cs.forEach(function(c,k){var n=cs[k+1];if(!n){c.style.transform='';return}
var d=Math.max(0,Math.min(1,(c.getBoundingClientRect().bottom-n.getBoundingClientRect().top)/c.offsetHeight));c.style.transform='scale('+(1-d*.06)+')';c.style.filter='brightness('+(1-d*.25)+')'})}
addEventListener('scroll',u,{passive:true});u()})();"""
    return f'<div class="x7">{cards}</div>', css, js


# 8 — game level map
def e8(p, c):
    jobs = list(reversed(p["experience"]))
    rows = []
    for k, j in enumerate(jobs):
        stars = "".join(f'<i class="{"on" if m < k + 1 else ""}">★</i>' for m in range(3))
        rows.append(f'<div class="x8-r rv {"r" if k % 2 else ""}" style="--j:{k}"><div class="x8-node"><span>LVL</span><b>{k + 1}</b><div class="x8-st">{stars}</div></div>'
                    f'<div class="x8-card cd hov">{jb(j)}{"<div class=x8-boss>CURRENT LEVEL</div>" if k == len(jobs) - 1 else ""}</div></div>')
    css = """.x8{position:relative;display:grid;gap:30px}
.x8::before{content:"";position:absolute;left:50%;top:40px;bottom:40px;border-left:6px dotted var(--a2);translate:-3px 0}
.x8-r{position:relative;display:grid;grid-template-columns:1fr 120px 1fr;align-items:center;gap:20px}
.x8-node{grid-column:2;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--a1) 55%,#fff),var(--a1));color:var(--on);display:grid;place-items:center;align-content:center;box-shadow:0 8px 0 color-mix(in srgb,var(--a1) 60%,#000),0 14px 30px -10px var(--a1);z-index:1;animation:x8b 3s ease-in-out infinite}
.x8-node span{font:700 .7rem var(--mono);letter-spacing:.2em}.x8-node b{font:800 2.4rem/1 var(--hd)}
.x8-st i{font-style:normal;opacity:.35}.x8-st i.on{opacity:1;color:#ffd23f;text-shadow:0 0 8px #ffd23f}
.x8-card{grid-column:3;padding:20px 22px}.x8-r.r .x8-card{grid-column:1;grid-row:1}
.x8-boss{margin-top:10px;display:inline-block;padding:4px 12px;border-radius:6px;background:var(--a2);color:var(--on);font:700 .72rem var(--mono);letter-spacing:.14em;animation:x8p 1.2s steps(2) infinite}
@keyframes x8b{50%{transform:translateY(-6px)}}@keyframes x8p{50%{opacity:.4}}
@media(max-width:720px){.x8::before{left:55px}.x8-r,.x8-r.r{grid-template-columns:110px 1fr}.x8-node{grid-column:1}.x8-card,.x8-r.r .x8-card{grid-column:2;grid-row:1}}"""
    return f'<div class="x8">{"".join(rows)}</div>', css, ""


# 9 — boarding passes
def e9(p, c):
    cards = []
    for k, j in enumerate(p["experience"]):
        code = "".join(w[0] for w in j[1].split()[:3]).upper().ljust(3, "X")[:3]
        cards.append(f'''<article class="x9 rv" style="--j:{k}"><div class="x9-main"><div class="x9-air">{ic("send")} CAREER AIRWAYS · FLIGHT {code}{k + 1:02d}</div>
<div class="x9-route"><div><small>FROM</small><b>{start_year(j)}</b></div><div class="x9-pl">✈</div><div><small>TO</small><b>{e(j[2].split("–")[-1].strip()[:7])}</b></div></div>
<div class="x9-g"><div><small>PASSENGER ROLE</small>{e(j[0])}</div><div><small>CARRIER</small>{e(j[1])}</div><div><small>GATE</small>{e(j[3])}</div></div>
<ul class="jl">{"".join(f"<li>{e(b)}</li>" for b in j[4])}</ul></div>
<div class="x9-stub"><small>SEAT</small><b>{k + 1}A</b><small>CLASS</small><b>{["FIRST", "BUSINESS", "ECONOMY"][min(k, 2)]}</b><div class="x9-bc"></div></div></article>''')
    css = """.x9w{display:grid;gap:26px}
.x9{display:grid;grid-template-columns:1fr 150px;background:var(--sf);color:var(--ink);border-radius:18px;filter:drop-shadow(0 16px 24px rgba(0,0,0,.18));
--m:radial-gradient(circle 14px at calc(100% - 150px) 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 14px at calc(100% - 150px) 100%,#0000 98%,#000) bottom/100% 51% no-repeat;-webkit-mask:var(--m);mask:var(--m)}
.x9-main{padding:22px 26px}.x9-air{display:flex;align-items:center;gap:8px;font:700 .72rem var(--mono);letter-spacing:.16em;color:var(--a1)}.x9-air .ic{width:16px}
.x9-route{display:flex;align-items:center;gap:16px;margin:12px 0}.x9-route b{font:800 2.2rem/1 var(--hd)}.x9-route small,.x9-g small,.x9-stub small{display:block;font:600 .62rem var(--mono);letter-spacing:.18em;color:var(--mu)}
.x9-pl{flex:1;text-align:center;color:var(--a2);font-size:1.4rem;background:linear-gradient(var(--ln),var(--ln)) center/100% 2px no-repeat}
.x9-g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;font-weight:600;padding:10px 0;border-block:1px dashed var(--ln)}
.x9-stub{border-left:2px dashed var(--ln);padding:22px 18px;display:flex;flex-direction:column;gap:2px;background:color-mix(in srgb,var(--a1) 12%,var(--sf));transition:transform .4s}
.x9-stub b{font:800 1.4rem var(--hd);margin-bottom:8px}
.x9-bc{margin-top:auto;height:44px;background:repeating-linear-gradient(90deg,var(--ink) 0 2px,transparent 2px 4px,var(--ink) 4px 7px,transparent 7px 9px)}
.x9:hover .x9-stub{transform:rotate(4deg) translate(6px,4px)}
@media(max-width:640px){.x9{grid-template-columns:1fr;-webkit-mask:none;mask:none}.x9-stub{border-left:0;border-top:2px dashed var(--ln);flex-direction:row;flex-wrap:wrap;gap:8px}.x9-g{grid-template-columns:1fr}}"""
    return f'<div class="x9w">{"".join(cards)}</div>', css, ""


# 10 — film strip that slides with the scroll
def e10(p, c):
    fr = "".join(f'<div class="x10-f"><div class="x10-sc">SCENE {k + 1} · {e(j[2])}</div>{jb(j)}</div>' for k, j in enumerate(p["experience"]))
    css = """.x10{overflow:hidden;padding:8px 0}
.x10-s{display:flex;gap:0;width:max-content;background:#0c0c0e;padding:34px 0;position:relative;transition:transform .1s linear}
.x10-s::before,.x10-s::after{content:"";position:absolute;left:0;right:0;height:16px;background:repeating-linear-gradient(90deg,transparent 0 12px,#f4f1e8 12px 30px,transparent 30px 42px)}
.x10-s::before{top:9px}.x10-s::after{bottom:9px}
.x10-f{width:min(78vw,460px);margin:0 10px;padding:24px;background:#f4f1e8;color:#16130f;border-radius:4px;filter:sepia(.15)}
.x10-f .jc{color:#a5402d}.x10-f .jd,.x10-f .jl{color:#4a443b}
.x10-sc{font:700 .72rem var(--mono);letter-spacing:.2em;color:#a5402d;margin-bottom:8px}"""
    js = """(function(){var w=$('.x10'),s=$('.x10-s');if(!w||CALM)return;function u(){var r=w.getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight-r.top)/(innerHeight+r.height)));
s.style.transform='translateX('+(-p*Math.max(0,s.scrollWidth-w.clientWidth+40)+20)+'px)'}addEventListener('scroll',u,{passive:true});u()})();"""
    return f'<div class="x10"><div class="x10-s">{fr}</div></div>', css, js


# 11 — cork board with pinned notes
def e11(p, c):
    cols = ["#fff59d", "#ffccbc", "#c8e6c9", "#bbdefb"]
    notes = "".join(f'<div class="x11-n rv" style="--j:{k};--c:{cols[k % 4]};--r:{[-3, 2.5, -1.5, 3][k % 4]}deg"><i class="x11-pin"></i>{jb(j)}</div>' for k, j in enumerate(p["experience"]))
    css = """.x11{padding:34px;border-radius:12px;background:#b98a5a radial-gradient(#0000002a 1px,transparent 1.5px) 0 0/7px 7px;border:14px solid #6d4a2b;box-shadow:inset 0 0 30px #0006;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:30px}
.x11-n{position:relative;padding:28px 20px 20px;background:var(--c);color:#2b2620;rotate:var(--r);box-shadow:0 14px 22px -8px #0008;transition:rotate .3s,transform .3s}
.x11-n:hover{rotate:0deg;transform:scale(1.05);z-index:2}.x11-n .jc{color:#7b2f1d}.x11-n .jd{color:#5a5047}.x11-n .jl{color:#2b2620}
.x11-pin{position:absolute;top:-8px;left:50%;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff8,var(--a1) 45%,#0008);box-shadow:0 4px 4px #0007}"""
    return f'<div class="x11">{notes}</div>', css, ""


# 12 — spreadsheet
def e12(p, c):
    rows = ""
    for k, j in enumerate(p["experience"]):
        rows += (f'<tr class="x12-r" data-f="=JOB(&quot;{e(j[1])}&quot;, {start_year(j)})"><th>{k + 2}</th><td>{e(j[2])}</td><td><b>{e(j[0])}</b></td><td>{e(j[1])}</td><td>{e(j[3])}</td></tr>'
                 f'<tr class="x12-x"><th></th><td colspan="4"><ul class="jl">{"".join(f"<li>{e(b)}</li>" for b in j[4])}</ul></td></tr>')
    css = """.x12{overflow:hidden;padding:0!important}.x12-fb{display:flex;gap:10px;align-items:center;padding:8px 12px;border-bottom:1px solid var(--ln);font:500 .85rem var(--mono)}
.x12-fb b{padding:2px 10px;border:1px solid var(--ln);color:var(--mu)}.x12-fb span{color:var(--a1)}
.x12-t{width:100%;border-collapse:collapse;font-size:.92rem}.x12-t th,.x12-t td{border:1px solid var(--ln);padding:9px 12px;text-align:left;vertical-align:top}
.x12-t thead th,.x12-t tbody th{background:color-mix(in srgb,var(--ink) 6%,transparent);font:600 .75rem var(--mono);color:var(--mu);text-align:center;width:36px}
.x12-r{cursor:pointer;transition:background .2s}.x12-r:hover,.x12-r.on{background:color-mix(in srgb,var(--a1) 14%,transparent)}
.x12-r.on td{outline:2px solid var(--a1);outline-offset:-2px}.x12-x td{padding:0 12px}.x12-x .jl{margin:0;max-height:0;overflow:hidden;transition:max-height .4s,margin .4s}
.x12-x.on .jl{max-height:300px;margin:10px 0}.x12-wrap{overflow-x:auto}"""
    js = """(function(){var rs=$$('.x12-r');if(!rs.length)return;var fb=$('.x12-fb span');rs.forEach(function(r){r.onclick=function(){var on=!r.classList.contains('on');
rs.forEach(function(x){x.classList.remove('on');x.nextElementSibling.classList.remove('on')});if(on){r.classList.add('on');r.nextElementSibling.classList.add('on')}};
r.onmouseenter=function(){fb.textContent=r.dataset.f}});rs[0].click()})();"""
    return (f'<div class="x12 cd"><div class="x12-fb"><b>fx</b><span>=CAREER()</span></div><div class="x12-wrap"><table class="x12-t"><thead><tr><th></th><th>A · When</th><th>B · Role</th><th>C · Company</th><th>D · Where</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div>'), css, js


# 13 — road trip with a car driving down as you scroll
def e13(p, c):
    stops = "".join(f'<div class="x13-s rv {"r" if k % 2 else ""}" style="--j:{k}"><div class="x13-sign">{start_year(j)}</div><div class="x13-c cd">{jb(j)}</div></div>' for k, j in enumerate(p["experience"]))
    css = """.x13{position:relative;padding:20px 0}
.x13-road{position:absolute;left:50%;top:0;bottom:0;width:70px;translate:-50% 0;background:#3a3a40;border-inline:4px solid #e8e8e8}
.x13-road::after{content:"";position:absolute;left:50%;top:0;bottom:0;width:4px;translate:-50% 0;background:repeating-linear-gradient(#ffd23f 0 26px,transparent 26px 50px)}
.x13-car{position:absolute;left:50%;top:0;width:34px;height:58px;translate:-50% 0;z-index:3;border-radius:10px 10px 8px 8px;background:var(--a1);box-shadow:0 0 0 3px #0003,0 10px 20px #0007;transition:top .15s linear}
.x13-car::before{content:"";position:absolute;inset:10px 5px 26px;border-radius:5px;background:#bfe3ff}
.x13-car::after{content:"";position:absolute;left:4px;right:4px;top:-4px;height:6px;border-radius:3px;background:radial-gradient(circle at 15% 50%,#fff8b0 30%,transparent 35%),radial-gradient(circle at 85% 50%,#fff8b0 30%,transparent 35%)}
.x13-s{position:relative;display:grid;grid-template-columns:1fr 90px 1fr;gap:30px;align-items:center;margin-bottom:46px}
.x13-c{padding:20px 22px;grid-column:1}.x13-s.r .x13-c{grid-column:3}.x13-sign{grid-column:2;grid-row:1;justify-self:center;z-index:2;padding:8px 12px;background:#1f7a3d;color:#fff;font:800 1.2rem var(--hd);border:3px solid #fff;border-radius:8px;box-shadow:0 6px 14px #0006}
@media(max-width:720px){.x13-road{left:35px}.x13-car{left:35px}.x13-s,.x13-s.r{grid-template-columns:70px 1fr}.x13-c,.x13-s.r .x13-c{grid-column:2}.x13-sign{grid-column:1;font-size:.9rem}}"""
    js = """(function(){var w=$('.x13'),car=$('.x13-car');if(!w)return;function u(){var r=w.getBoundingClientRect(),y=Math.max(0,Math.min(r.height-60,innerHeight*.5-r.top));car.style.top=y+'px'}
addEventListener('scroll',u,{passive:true});u()})();"""
    return f'<div class="x13"><div class="x13-road"></div><i class="x13-car"></i>{stops}</div>', css, js


# 14 — vertical tabs with auto-cycle
def e14(p, c):
    tabs = "".join(f'<button class="x14-t{" on" if k == 0 else ""}" data-k="{k}"><b>{e(j[1])}</b><small>{e(j[2])}</small><i class="x14-bar"></i></button>' for k, j in enumerate(p["experience"]))
    pans = "".join(f'<div class="x14-p" data-k="{k}"{"" if k == 0 else " hidden"}>{jb(j)}</div>' for k, j in enumerate(p["experience"]))
    css = """.x14{display:grid;grid-template-columns:260px 1fr;gap:0;overflow:hidden;padding:0!important}
.x14-tabs{display:flex;flex-direction:column;border-right:1px solid var(--ln)}
.x14-t{position:relative;text-align:left;padding:18px 20px;border:0;border-bottom:1px solid var(--ln);background:none;color:var(--ink);cursor:pointer;font:inherit;overflow:hidden}
.x14-t small{display:block;color:var(--mu);font-size:.78rem}.x14-t.on{background:color-mix(in srgb,var(--a1) 14%,transparent)}.x14-t.on b{color:var(--a1)}
.x14-bar{position:absolute;left:0;bottom:0;height:3px;width:0;background:var(--a1)}.x14-t.on .x14-bar{animation:x14 6s linear forwards}.x14.man .x14-bar{display:none}
@keyframes x14{to{width:100%}}.x14-p{padding:28px 30px;animation:x1in .45s both}
@keyframes x1in{from{opacity:0;transform:translateY(14px)}}
@media(max-width:700px){.x14{grid-template-columns:1fr}.x14-tabs{flex-direction:row;overflow-x:auto;border-right:0}.x14-t{min-width:170px}}"""
    js = """(function(){var w=$('.x14');if(!w)return;var ts=$$('.x14-t',w),ps=$$('.x14-p',w),k=0,tm;function go(i){k=i;ts.forEach(function(t,j){t.classList.toggle('on',j==i)});ps.forEach(function(p,j){p.hidden=j!=i})}
function cyc(){if(CALM||w.classList.contains('man'))return;tm=setTimeout(function(){go((k+1)%ts.length);cyc()},6000)}
ts.forEach(function(t,j){t.onclick=function(){w.classList.add('man');clearTimeout(tm);go(j)}});onView(w,cyc)})();"""
    return f'<div class="x14 cd"><div class="x14-tabs">{tabs}</div><div>{pans}</div></div>', css, js


# 15 — editorial giant years
def e15(p, c):
    rows = "".join(f'<article class="x15 rv" style="--j:{k}"><div class="x15-y">{start_year(j)}</div><div>{jb(j)}</div></article>' for k, j in enumerate(p["experience"]))
    css = """.x15{display:grid;grid-template-columns:auto minmax(0,1fr);gap:34px;padding:30px 0;border-top:2px solid var(--ink)}
.x15:last-child{border-bottom:2px solid var(--ink)}
.x15-y{font:800 calc(clamp(3rem,6.5vw,6.2rem)*var(--sc))/.85 var(--hd);color:transparent;-webkit-text-stroke:2px var(--ink);background:linear-gradient(var(--a1),var(--a1)) 0 100%/100% 0% no-repeat;-webkit-background-clip:text;background-clip:text;transition:background-size 1.2s cubic-bezier(.6,0,.2,1) .3s}
.x15.in .x15-y,.thumb .x15-y{background-size:100% 100%}
.x15 .jr{font-size:1.6rem}@media(max-width:640px){.x15{grid-template-columns:1fr;gap:10px}}"""
    return f'<div>{rows}</div>', css, ""


# 16 — terminal log typed out
def e16(p, c):
    lines = []
    for j in p["experience"]:
        lines.append(("h", f"[{j[2]}] {j[0]} @ {j[1]} ({j[3]})"))
        for b in j[4]:
            lines.append(("o", f"  ✔ {b}"))
        lines.append(("s", ""))
    data = "".join(f'<div class="x16-l {t}" data-t="{e(s)}">{e(s)}</div>' for t, s in lines)
    css = """.x16{background:#0b0d12!important;color:#d6e2ff;font:500 .9rem/1.7 var(--mono);padding:0!important;overflow:hidden}
.x16-bar{display:flex;gap:7px;align-items:center;padding:10px 14px;background:#151924;color:#8892b0;font-size:.8rem}
.x16-bar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.x16-bar i:nth-child(2){background:#febc2e}.x16-bar i:nth-child(3){background:#28c840;margin-right:8px}
.x16-b{padding:16px 20px;min-height:200px}.x16-l{white-space:pre-wrap;min-height:1.7em}.x16-l.h{color:var(--a1);font-weight:700}.x16-l.o{color:#a6f4c5}
.x16-c::after{content:"█";animation:x16 1s steps(1) infinite;color:var(--a1)}@keyframes x16{50%{opacity:0}}"""
    js = """(function(){var b=$('.x16-b');if(!b)return;var ls=$$('.x16-l',b);if(THUMB)return;ls.forEach(function(l){l.textContent=''});
onView(b,function(){var i=0;(function nx(){if(i>=ls.length){b.lastElementChild.classList.add('x16-c');return}var l=ls[i],t=l.dataset.t,n=0;l.classList.add('x16-c');
(function ty(){l.textContent=t.slice(0,n);if(n++<t.length&&!CALM)setTimeout(ty,9);else{l.textContent=t;l.classList.remove('x16-c');i++;setTimeout(nx,CALM?0:120)}})()})()})})();"""
    return f'<div class="x16 cd"><div class="x16-bar"><i></i><i></i><i></i>bash — cat career.log</div><div class="x16-b"><div class="x16-l s">$ cat career.log</div>{data}</div></div>', css, js


# 17 — flip cards
def e17(p, c):
    cards = "".join(f'''<div class="x17 rv" style="--j:{k}" tabindex="0"><div class="x17-in"><div class="x17-f cd"><small>{e(j[2])}</small><b>{e(j[1])}</b><span>{e(j[0])}</span><em>tap to flip ↻</em></div>
<div class="x17-b cd"><ul class="jl">{"".join(f"<li>{e(b)}</li>" for b in j[4])}</ul><div class="jd">{e(j[3])}</div></div></div></div>''' for k, j in enumerate(p["experience"]))
    css = """.x17w{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px}
.x17{perspective:1000px;min-height:320px;cursor:pointer;outline:none}.x17-in{position:relative;height:100%;min-height:320px;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,1.3,.5,1)}
.x17:hover .x17-in,.x17:focus .x17-in,.x17.on .x17-in{transform:rotateY(180deg)}
.x17-f,.x17-b{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;padding:26px;display:flex;flex-direction:column;justify-content:center;rotate:0deg!important}
.x17-f{background:linear-gradient(150deg,var(--a1),var(--a2))!important;color:var(--on)}.x17-f b{font:800 2rem/1.05 var(--hd);margin:8px 0}.x17-f em{margin-top:auto;font-size:.8rem;opacity:.8}
.x17-b{transform:rotateY(180deg)}"""
    js = """$$('.x17').forEach(function(x){x.onclick=function(){x.classList.toggle('on')}});"""
    return f'<div class="x17w">{cards}</div>', css, js


# 18 — printed receipt
def e18(p, c):
    items = ""
    for j in p["experience"]:
        items += f'<div class="x18-it"><b>{e(j[0])}</b><span>{e(j[2])}</span></div><div class="x18-sub">@ {e(j[1])}, {e(j[3])}</div>'
        items += "".join(f'<div class="x18-sub">  + {e(b)}</div>' for b in j[4])
        items += '<div class="x18-dash"></div>'
    yrs = 2026 - min(start_year(j) for j in p["experience"])
    css = """.x18{max-width:560px;margin:0 auto;background:#fbfaf6;color:#222;font:500 .88rem/1.55 var(--mono);padding:30px 28px 40px;position:relative;filter:drop-shadow(0 18px 20px #0003);
-webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%;mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%;
clip-path:inset(0 0 calc(100% - var(--h,100%)) 0);transition:clip-path 2.2s steps(30)}
.js .x18:not(.in){--h:6%}.x18 h4{text-align:center;font:800 1.4rem var(--hd);margin:0}.x18-c{text-align:center;color:#666;margin-bottom:12px}
.x18-it{display:flex;justify-content:space-between;gap:10px}.x18-it span{white-space:nowrap}.x18-sub{color:#555;white-space:pre-wrap}
.x18-dash{border-top:2px dashed #999;margin:10px 0}.x18-tot{display:flex;justify-content:space-between;font-weight:800;font-size:1.1rem}
.x18-bc{height:50px;margin-top:16px;background:repeating-linear-gradient(90deg,#222 0 2px,transparent 2px 5px,#222 5px 6px,transparent 6px 9px,#222 9px 12px,transparent 12px 14px)}"""
    return (f'<div class="x18 rv"><h4>CAREER RECEIPT</h4><div class="x18-c">{e(p["name"])} · {e(p["location"])}<br>==============================</div>{items}'
            f'<div class="x18-tot"><span>YEARS OF EXPERIENCE</span><span>{yrs}</span></div><div class="x18-tot"><span>COMPANIES</span><span>{len(p["experience"])}</span></div>'
            f'<div class="x18-c" style="margin-top:12px">THANK YOU FOR HIRING</div><div class="x18-bc"></div></div>'), css, ""


# 19 — gantt chart
def e19(p, c):
    jobs = p["experience"]
    lo = min(start_year(j) for j in jobs)
    hi = 2026
    span = hi - lo
    ticks = "".join(f'<span style="left:{(y - lo) / span * 100:.2f}%">{y}</span>' for y in range(lo, hi + 1, max(1, span // 6)))
    bars = "".join(f'<div class="x19-row"><div class="x19-lb">{e(j[1])}</div><div class="x19-tr"><button class="x19-bar" data-k="{k}" style="left:{(start_year(j) - lo) / span * 100:.2f}%;width:{max(4, (end_year(j) - start_year(j)) / span * 100):.2f}%;--d:{k * .2}s;--t:var(--{["a1", "a2", "a3"][k % 3]})">{e(j[0])}</button></div></div>' for k, j in enumerate(jobs))
    det = "".join(f'<div class="x19-d cd" data-k="{k}"{"" if k == 0 else " hidden"}>{jb(j)}</div>' for k, j in enumerate(jobs))
    css = """.x19{padding:24px}.x19-ax{position:relative;height:22px;margin-left:170px;border-bottom:1px solid var(--ln);font:600 .75rem var(--mono);color:var(--mu)}
.x19-ax span{position:absolute;translate:-50% 0}.x19-row{display:grid;grid-template-columns:160px 1fr;gap:10px;align-items:center;margin-top:14px}
.x19-lb{font-weight:700;font-size:.9rem;text-align:right}.x19-tr{position:relative;height:40px;background:repeating-linear-gradient(90deg,var(--ln) 0 1px,transparent 1px 10%)}
.x19-bar{position:absolute;top:4px;height:32px;border:0;border-radius:8px;background:var(--t);color:var(--on);font:600 .8rem var(--bd);padding:0 10px;text-align:left;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer;transform-origin:left;transition:transform 1s cubic-bezier(.6,0,.2,1) var(--d),box-shadow .2s}
.js .x19:not(.in) .x19-bar{transform:scaleX(0)}.x19-bar:hover,.x19-bar.on{box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--t)}
.x19-d{margin-top:22px;padding:22px 24px;animation:x1in .4s both}@keyframes x1in{from{opacity:0;transform:translateY(14px)}}
@media(max-width:640px){.x19-ax{margin-left:0}.x19-row{grid-template-columns:1fr}.x19-lb{text-align:left}}"""
    js = """(function(){var w=$('.x19');if(!w)return;onView(w,function(){w.classList.add('in')});var bs=$$('.x19-bar',w),ds=$$('.x19-d');
bs.forEach(function(b){b.onclick=function(){bs.forEach(function(x){x.classList.toggle('on',x==b)});ds.forEach(function(d){d.hidden=d.dataset.k!=b.dataset.k})}});bs[0].classList.add('on')})();"""
    return f'<div class="x19 cd"><div class="x19-ax">{ticks}</div>{bars}</div>{det}', css, js


EXP = [e0, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19]
EXP_NAMES = ["Orb timeline", "Metro map", "Recruiter chat", "Git log", "Tilt cards", "File explorer", "Swipe deck",
             "Stacking cards", "Level map", "Boarding passes", "Film strip", "Cork board", "Spreadsheet", "Road trip",
             "Auto tabs", "Giant years", "Terminal log", "Flip cards", "Receipt", "Gantt chart"]
