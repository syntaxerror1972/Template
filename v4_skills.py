"""20 different ways to present skills. Each returns (html, css, js)."""
import math
from v4_core import e, initials


def sym(n):
    w = [x for x in n.replace("/", " ").split() if x[0].isalnum()]
    return (w[0][0].upper() + (w[1][0].lower() if len(w) > 1 else w[0][1].lower())) if w else n[:2]


# 0 — 3D globe you can drag
def s0(p, c):
    tags = "".join(f'<span style="--l:{lv}">{e(n)}</span>' for n, lv in p["skills"])
    extra = "".join(f'<span class="sm">{e(x)}</span>' for x in p["interests"]) + "".join(f'<span class="sm">{e(l)}</span>' for l, _ in p["languages"])
    css = """.s0w{display:grid;grid-template-columns:1fr 1.2fr;gap:30px;align-items:center}
.s0-txt p{color:var(--mu)}.s0-txt .hint{font-size:.85rem;color:var(--a2)}
.s0{position:relative;width:min(100%,480px);aspect-ratio:1;justify-self:center;touch-action:pan-y;user-select:none;cursor:grab}
.s0::before{content:"";position:absolute;inset:16%;border-radius:50%;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--a1) 40%,transparent),transparent 70%)}
.s0::after{content:"";position:absolute;inset:5%;border-radius:50%;border:2px dashed var(--ln)}
.s0 span{position:absolute;left:50%;top:50%;padding:6px 14px;border-radius:999px;border:2px solid var(--a1);background:var(--sf);color:var(--ink);font:700 .9rem var(--hd);white-space:nowrap;will-change:transform}
.s0 span.sm{border-color:var(--a2);font-size:.78rem;font-family:var(--bd)}
@media(max-width:760px){.s0w{grid-template-columns:1fr}}"""
    js = """(function(){var sp=$('.s0');if(!sp)return;var it=$$('span',sp),n=it.length,P=[],R=150,rx=-.3,ry=0,vx=0,vy=.004,dn=0,lx=0,ly=0;
for(var i=0;i<n;i++){var y=1-i/(n-1)*2,r=Math.sqrt(1-y*y),t=i*2.399963;P.push([Math.cos(t)*r,y,Math.sin(t)*r])}
function draw(){R=sp.clientWidth*.4;var cy=Math.cos(ry),sy=Math.sin(ry),cx=Math.cos(rx),sx=Math.sin(rx);for(var i=0;i<n;i++){var p=P[i],x1=p[0]*cy+p[2]*sy,z1=-p[0]*sy+p[2]*cy,y2=p[1]*cx-z1*sx,z2=p[1]*sx+z1*cx,d=(z2+1)/2;
it[i].style.transform='translate(-50%,-50%) translate('+(x1*R).toFixed(1)+'px,'+(y2*R).toFixed(1)+'px) scale('+(.6+.5*d).toFixed(3)+')';it[i].style.opacity=(.25+.75*d).toFixed(2);it[i].style.zIndex=Math.round(z2*100)+100}}
loop(function(){if(!dn){ry+=vy;rx+=vx;vx*=.95;vy+=(.004-vy)*.03}draw()});
sp.onpointerdown=function(e){dn=1;lx=e.clientX;ly=e.clientY;try{sp.setPointerCapture(e.pointerId)}catch(_){}};
sp.onpointermove=function(e){if(!dn)return;var dx=e.clientX-lx,dy=e.clientY-ly;lx=e.clientX;ly=e.clientY;ry+=dx*.008;rx=Math.max(-1.2,Math.min(1.2,rx+dy*.008));vy=dx*.008;vx=dy*.008;if(CALM)draw()};
sp.onpointerup=sp.onpointercancel=function(){dn=0}})();"""
    return (f'<div class="s0w"><div class="s0-txt"><p>{len(p["skills"])} core skills plus the languages and interests around them, all on one globe.</p><p class="hint">↔ Drag the globe to spin it</p></div>'
            f'<div class="s0" aria-label="Skills globe">{tags}{extra}</div></div>'), css, js


# 1 — radar / spider chart
def s1(p, c):
    sk = p["skills"]
    n = len(sk)
    cx = cy = 160
    R = 120
    def pt(k, r):
        a = -math.pi / 2 + k * 2 * math.pi / n
        return cx + math.cos(a) * r, cy + math.sin(a) * r
    rings = "".join(f'<polygon points="{" ".join("%.1f,%.1f" % pt(k, R * f) for k in range(n))}" class="s1-g"/>' for f in (.25, .5, .75, 1))
    axes = "".join('<line x1="160" y1="160" x2="%.1f" y2="%.1f" class="s1-g"/>' % pt(k, R) for k in range(n))
    poly = " ".join("%.1f,%.1f" % pt(k, R * lv / 100) for k, (nm, lv) in enumerate(sk))
    dots = "".join('<circle cx="%.1f" cy="%.1f" r="5" class="s1-d"><title>%s %d%%</title></circle>' % (*pt(k, R * lv / 100), e(nm), lv) for k, (nm, lv) in enumerate(sk))
    labels = ""
    for k, (nm, lv) in enumerate(sk):
        x, y = pt(k, R + 22)
        anc = "middle" if abs(x - cx) < 10 else ("start" if x > cx else "end")
        labels += f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="{anc}" class="s1-t">{e(nm)}</text>'
    lst = "".join(f'<li><span>{e(nm)}</span><b>{lv}</b></li>' for nm, lv in sk)
    css = """.s1w{display:grid;grid-template-columns:1.2fr 1fr;gap:30px;align-items:center}.s1{width:100%;max-width:520px;overflow:visible}
.s1-g{fill:none;stroke:var(--ln);stroke-width:1}.s1-p{fill:color-mix(in srgb,var(--a1) 35%,transparent);stroke:var(--a1);stroke-width:3;transform-origin:160px 160px;transition:transform 1.4s cubic-bezier(.3,1.4,.5,1)}
.js .s1w:not(.in) .s1-p,.js .s1w:not(.in) .s1-d{transform:scale(0)}.s1-d{fill:var(--a2);stroke:var(--bg);stroke-width:2;transform-origin:160px 160px;transition:transform 1.4s cubic-bezier(.3,1.4,.5,1)}
.s1-t{fill:var(--ink);font:600 10.5px var(--bd)}.s1-l{list-style:none;margin:0;padding:0;columns:2;column-gap:24px}
.s1-l li{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px dashed var(--ln);break-inside:avoid}.s1-l b{color:var(--a1);font-family:var(--hd)}
@media(max-width:760px){.s1w{grid-template-columns:1fr}}"""
    js = """(function(){var w=$('.s1w');if(w)onView(w,function(){w.classList.add('in')})})();"""
    return (f'<div class="s1w"><svg class="s1" viewBox="-40 0 400 320">{rings}{axes}<polygon class="s1-p" points="{poly}"/>{dots}{labels}</svg>'
            f'<ul class="s1-l">{lst}</ul></div>'), css, js


# 2 — orbit rings around the initials
def s2(p, c):
    sk = p["skills"]
    inner, outer = sk[:3], sk[3:]
    o1 = "".join(f'<div class="s2-o" style="--a:{k * 360 / len(outer):.1f}deg"><span>{e(n)}</span></div>' for k, (n, _) in enumerate(outer))
    o2 = "".join(f'<div class="s2-o" style="--a:{k * 360 / len(inner):.1f}deg"><span>{e(n)}</span></div>' for k, (n, _) in enumerate(inner))
    css = """.s2{position:relative;width:min(100%,560px);aspect-ratio:1;margin:0 auto;--r:min(40vw,230px)}
.s2-ring{position:absolute;inset:6%;border:2px dashed var(--ln);border-radius:50%}.s2-ring.b{inset:27%}
.s2-c{position:absolute;inset:50% auto auto 50%;translate:-50% -50%;width:26%;aspect-ratio:1;border-radius:50%;display:grid;place-items:center;font:800 2.6rem var(--hd);color:var(--on);background:conic-gradient(from 0deg,var(--a1),var(--a2),var(--a3),var(--a1));box-shadow:0 0 0 10px color-mix(in srgb,var(--a1) 22%,transparent),0 0 60px var(--a1);animation:s2p 4s ease-in-out infinite}
.s2-orb{position:absolute;inset:0;animation:s2s 34s linear infinite}.s2-orb.b{--r:min(24vw,128px);animation-duration:22s;animation-direction:reverse}
.s2:hover .s2-orb,.s2:hover .s2-o span{animation-play-state:paused}
.s2-o{position:absolute;inset:0;transform:rotate(var(--a))}
.s2-o span{position:absolute;top:50%;left:50%;padding:7px 14px;border-radius:999px;background:var(--sf);border:2px solid var(--a1);font-weight:700;font-size:.88rem;white-space:nowrap;transform:translate(-50%,-50%) translateX(var(--r)) rotate(calc(0deg - var(--a)));animation:s2k 34s linear infinite;box-shadow:0 6px 18px -8px var(--a1)}
.s2-orb.b .s2-o span{border-color:var(--a2);animation-duration:22s;animation-direction:reverse}
@keyframes s2s{to{transform:rotate(360deg)}}@keyframes s2k{from{transform:translate(-50%,-50%) translateX(var(--r)) rotate(calc(0deg - var(--a)))}to{transform:translate(-50%,-50%) translateX(var(--r)) rotate(calc(-360deg - var(--a)))}}
@keyframes s2p{50%{scale:1.06}}"""
    return (f'<div class="s2"><div class="s2-ring"></div><div class="s2-ring b"></div><div class="s2-c">{initials(p["name"])}</div>'
            f'<div class="s2-orb">{o1}</div><div class="s2-orb b">{o2}</div></div>'), css, ""


# 3 — striped bars with counters
def s3(p, c):
    rows = "".join(f'<div class="s3 rv" style="--j:{k};--v:{lv}%"><div class="s3-h"><span>{e(n)}</span><b data-n="{lv}">{lv}</b></div><div class="s3-t"><i></i></div></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s3w{display:grid;grid-template-columns:1fr 1fr;gap:22px 40px}.s3-h{display:flex;justify-content:space-between;font-weight:700;margin-bottom:8px}.s3-h b{font-family:var(--hd);color:var(--a1)}.s3-h b::after{content:"%"}
.s3-t{height:14px;border-radius:14px;background:color-mix(in srgb,var(--ink) 10%,transparent);overflow:hidden}
.s3-t i{display:block;height:100%;width:var(--v);border-radius:inherit;background:repeating-linear-gradient(-45deg,var(--a1) 0 10px,color-mix(in srgb,var(--a1) 70%,var(--a2)) 10px 20px);background-size:28px 100%;animation:s3m 1s linear infinite;transition:width 1.4s cubic-bezier(.6,0,.2,1) calc(var(--j)*.1s)}
.js .s3:not(.in) .s3-t i{width:0}@keyframes s3m{to{background-position:28px 0}}@media(max-width:640px){.s3w{grid-template-columns:1fr}}"""
    js = """$$('.s3').forEach(function(s){onView(s,function(){count($('b',s))})});"""
    return f'<div class="s3w">{rows}</div>', css, js


# 4 — circular progress rings
def s4(p, c):
    rows = "".join(f'<div class="s4 rv" style="--j:{k};--v:{lv}"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" class="s4-b"/><circle cx="60" cy="60" r="50" class="s4-f" pathLength="100"/></svg><b data-n="{lv}">{lv}</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s4w{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:26px}.s4{position:relative;text-align:center}
.s4 svg{width:130px;transform:rotate(-90deg)}.s4-b{fill:none;stroke:color-mix(in srgb,var(--ink) 10%,transparent);stroke-width:10}
.s4-f{fill:none;stroke:var(--a1);stroke-width:10;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:calc(100 - var(--v));transition:stroke-dashoffset 1.6s cubic-bezier(.6,0,.2,1) calc(var(--j)*.1s)}
.s4:nth-child(even) .s4-f{stroke:var(--a2)}.js .s4:not(.in) .s4-f{stroke-dashoffset:100}
.s4 b{position:absolute;top:44px;left:0;right:0;font:800 1.7rem var(--hd)}.s4 span{display:block;margin-top:6px;font-weight:600;font-size:.92rem}"""
    js = """$$('.s4').forEach(function(s){onView(s,function(){count($('b',s))})});"""
    return f'<div class="s4w">{rows}</div>', css, js


# 5 — periodic table of skills
def s5(p, c):
    tiles = "".join(f'<div class="s5 rv" style="--j:{k}" tabindex="0"><small>{k + 1}</small><em>{lv}.0</em><b>{e(sym(n))}</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s5w{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}
.s5{position:relative;aspect-ratio:1;padding:10px 12px;border:2px solid var(--a1);background:color-mix(in srgb,var(--a1) 10%,var(--sf));display:flex;flex-direction:column;justify-content:flex-end;transition:transform .3s,background .3s,color .3s;cursor:default}
.s5:nth-child(3n+2){border-color:var(--a2);background:color-mix(in srgb,var(--a2) 10%,var(--sf))}.s5:nth-child(3n){border-color:var(--a3);background:color-mix(in srgb,var(--a3) 12%,var(--sf))}
.s5 small{position:absolute;top:8px;left:10px;font:700 .8rem var(--mono)}.s5 em{position:absolute;top:8px;right:10px;font:500 .72rem var(--mono);font-style:normal;color:var(--mu)}
.s5 b{font:800 2.6rem/1 var(--hd)}.s5 span{font-size:.78rem;font-weight:600;line-height:1.2}
.s5:hover,.s5:focus{transform:scale(1.08) rotate(-2deg);background:var(--a1);color:var(--on);z-index:2}.s5:hover em{color:inherit}"""
    return f'<div class="s5w">{tiles}</div>', css, ""


# 6 — equalizer
def s6(p, c):
    bars = "".join(f'<div class="s6" style="--v:{lv};--d:{-k * .37:.2f}s"><div class="s6-c"><i></i></div><b>{lv}</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s6w{display:flex;gap:14px;align-items:flex-end;justify-content:space-between;padding:26px;overflow-x:auto}
.s6{flex:1;min-width:70px;text-align:center}.s6-c{height:240px;display:flex;align-items:flex-end;justify-content:center;background:repeating-linear-gradient(0deg,transparent 0 10px,var(--bg) 10px 13px)}
.s6-c i{width:100%;height:calc(var(--v)*1%);background:linear-gradient(0deg,var(--a1),var(--a2) 70%,var(--a3));-webkit-mask:repeating-linear-gradient(0deg,#000 0 10px,#0000 10px 13px);mask:repeating-linear-gradient(0deg,#000 0 10px,#0000 10px 13px);animation:s6 1.6s ease-in-out infinite alternate var(--d);transform-origin:bottom}
@keyframes s6{from{transform:scaleY(.82)}to{transform:scaleY(1)}}.s6 b{display:block;font:800 1.2rem var(--hd);margin-top:8px;color:var(--a1)}.s6 span{font-size:.78rem;font-weight:600}"""
    return f'<div class="s6w cd">{bars}</div>', css, ""


# 7 — game inventory
def s7(p, c):
    def rar(lv):
        return ("legendary", "#ffb020") if lv >= 90 else ("epic", "#b04dff") if lv >= 85 else ("rare", "#2e8bff") if lv >= 80 else ("common", "#8a94a6")
    slots = "".join(f'<div class="s7" tabindex="0" style="--r:{rar(lv)[1]}"><b>{e(sym(n))}</b><i>{lv}</i><div class="s7-tip"><strong>{e(n)}</strong><em>{rar(lv)[0].upper()}</em>+{lv} power</div></div>' for n, lv in p["skills"])
    empty = '<div class="s7 x"></div>' * (12 - len(p["skills"]) % 12 if len(p["skills"]) % 12 else 0)
    css = """.s7w{padding:20px;background:#1b1b24!important;color:#eee}.s7-h{display:flex;justify-content:space-between;font:700 .8rem var(--mono);letter-spacing:.14em;color:#aab;margin-bottom:14px}
.s7g{display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:8px}
.s7{position:relative;aspect-ratio:1;border-radius:8px;background:radial-gradient(circle at 50% 40%,color-mix(in srgb,var(--r) 45%,#1b1b24),#262633 70%);border:2px solid var(--r);box-shadow:inset 0 0 18px -4px var(--r),0 0 12px -4px var(--r);display:grid;place-items:center;cursor:pointer;transition:transform .2s}
.s7.x{border-color:#333;background:#22222c;box-shadow:none}.s7 b{font:800 1.8rem var(--hd);color:#fff;text-shadow:0 0 10px var(--r)}
.s7 i{position:absolute;right:5px;bottom:2px;font:700 .72rem var(--mono);font-style:normal;color:#fff}
.s7:not(.x):hover,.s7:focus{transform:translateY(-4px) scale(1.05);z-index:5}
.s7-tip{position:absolute;bottom:calc(100% + 10px);left:50%;translate:-50% 6px;width:190px;padding:10px 12px;border-radius:8px;background:#0e0e14;border:1px solid var(--r);font-size:.8rem;opacity:0;pointer-events:none;transition:.2s;z-index:9}
.s7-tip strong{display:block;font-size:.95rem}.s7-tip em{display:block;font-style:normal;color:var(--r);font:700 .7rem var(--mono);letter-spacing:.15em}
.s7:hover .s7-tip,.s7:focus .s7-tip{opacity:1;translate:-50% 0}"""
    return f'<div class="s7w cd"><div class="s7-h"><span>INVENTORY</span><span>{len(p["skills"])}/12 SLOTS</span></div><div class="s7g">{slots}{empty}</div></div>', css, ""


# 8 — RPG character sheet
def s8(p, c):
    rows = "".join(f'<div class="s8 rv" style="--j:{k}"><span class="s8-n">{e(n)}</span><span class="s8-lv">LV {lv // 10}</span><div class="s8-xp">{"".join(f"<i class={chr(34)}on{chr(34)}></i>" if m < lv // 10 else "<i></i>" for m in range(10))}</div><b>{lv * 10} XP</b></div>' for k, (n, lv) in enumerate(p["skills"]))
    total = sum(lv for _, lv in p["skills"]) // len(p["skills"])
    css = """.s8w{padding:24px 26px}.s8-top{display:flex;gap:18px;align-items:center;margin-bottom:18px;padding-bottom:16px;border-bottom:2px solid var(--ln)}
.s8-top .s8-big{width:74px;height:74px;display:grid;place-items:center;border-radius:14px;background:var(--a1);color:var(--on);font:800 2rem var(--hd)}
.s8-top b{font:800 1.4rem var(--hd);display:block}.s8-top small{color:var(--mu);font:600 .8rem var(--mono)}
.s8{display:grid;grid-template-columns:1.3fr 60px 2fr 80px;gap:12px;align-items:center;padding:9px 0;font-weight:600}
.s8-lv{font:700 .8rem var(--mono);color:var(--a2)}.s8 b{font:700 .78rem var(--mono);color:var(--mu);text-align:right}
.s8-xp{display:grid;grid-template-columns:repeat(10,1fr);gap:3px}.s8-xp i{height:12px;background:color-mix(in srgb,var(--ink) 12%,transparent);transform:skewX(-20deg)}
.s8-xp i.on{background:var(--a1);box-shadow:0 0 8px var(--a1)}.js .s8:not(.in) .s8-xp i.on{background:color-mix(in srgb,var(--ink) 12%,transparent);box-shadow:none}
.s8-xp i{transition:background .2s}.s8-xp i:nth-child(n){transition-delay:calc(var(--j)*.08s + .06s*var(--q,0))}
@media(max-width:640px){.s8{grid-template-columns:1fr 50px;}.s8-xp{grid-column:1/-1}.s8 b{display:none}}"""
    js = """$$('.s8-xp').forEach(function(x){$$('i',x).forEach(function(i,k){i.style.setProperty('--q',k)})});"""
    return (f'<div class="s8w cd"><div class="s8-top"><div class="s8-big">{total // 10}</div><div><b>{e(p["name"])}</b><small>CLASS: {e(p["title"]).upper()} · OVERALL LV {total // 10}</small></div></div>{rows}</div>'), css, js


# 9 — floating bubble cloud
def s9(p, c):
    bub = "".join(f'<div class="s9" style="--s:{70 + (lv - 60) * 2.6:.0f}px;--d:{-k * 1.3:.1f}s;--t:{5 + k % 4}s;--c:var(--{["a1", "a2", "a3"][k % 3]})"><b>{lv}</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s9w{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;align-items:center;padding:20px 0}
.s9{width:var(--s);height:var(--s);border-radius:50%;display:grid;place-items:center;align-content:center;text-align:center;padding:10px;background:radial-gradient(circle at 30% 25%,color-mix(in srgb,var(--c) 30%,#fff),var(--c) 65%);color:#fff;box-shadow:inset -8px -10px 20px #0003,0 16px 30px -14px var(--c);animation:s9 var(--t) ease-in-out infinite var(--d);transition:scale .3s;cursor:default}
.s9:hover{scale:1.15;z-index:2}.s9 b{font:800 1.5rem/1 var(--hd);text-shadow:0 2px 6px #0004}.s9 span{font-size:.72rem;font-weight:700;line-height:1.15;text-shadow:0 1px 4px #0005}
@keyframes s9{50%{transform:translateY(-14px) rotate(3deg)}}"""
    return f'<div class="s9w">{bub}</div>', css, ""


# 10 — terminal ascii bars
def s10(p, c):
    w = max(len(n) for n, _ in p["skills"])
    lines = "".join(f'<div data-t="{e(n.ljust(w))}  [{"█" * (lv // 5)}{"░" * (20 - lv // 5)}] {lv}%"></div>' for n, lv in p["skills"])
    css = """.s10{background:#07090d!important;color:#9ef0b8;font:500 .9rem/1.8 var(--mono);padding:20px 22px!important;overflow-x:auto;white-space:pre}
.s10 .p{color:var(--a1)}.s10 div{min-height:1.8em}"""
    js = """(function(){var b=$('.s10');if(!b)return;var ls=$$('div[data-t]',b);if(THUMB||CALM){ls.forEach(function(l){l.textContent=l.dataset.t});return}
onView(b,function(){var i=0;(function nx(){if(i>=ls.length)return;var l=ls[i],t=l.dataset.t,n=0;(function ty(){l.textContent=t.slice(0,n);if(n++<t.length)setTimeout(ty,6);else{i++;nx()}})()})()})})();"""
    return f'<div class="s10 cd"><span class="p">$</span> skills --list --bars\n{lines}</div>', css, js


# 11 — batteries charging
def s11(p, c):
    rows = "".join(f'<div class="s11 rv" style="--j:{k};--v:{lv}%"><div class="s11-b"><i></i><b>{lv}%</b></div><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s11w{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:22px}
.s11-b{position:relative;height:56px;border:4px solid var(--ink);border-radius:10px;padding:4px;margin-right:10px}
.s11-b::after{content:"";position:absolute;right:-12px;top:14px;width:8px;height:20px;border-radius:0 4px 4px 0;background:var(--ink)}
.s11-b i{display:block;height:100%;width:var(--v);border-radius:4px;background:linear-gradient(90deg,var(--a1),var(--a2));transition:width 1.8s cubic-bezier(.6,0,.2,1) calc(var(--j)*.12s);position:relative;overflow:hidden}
.s11-b i::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent,#fff6,transparent);animation:s11 2s infinite;translate:-100% 0}
.js .s11:not(.in) .s11-b i{width:4%}.s11-b b{position:absolute;inset:0;display:grid;place-items:center;font:800 1.1rem var(--hd);color:var(--ink);mix-blend-mode:difference;filter:invert(1)}
.s11 span{display:block;margin-top:8px;font-weight:700}@keyframes s11{to{translate:100% 0}}"""
    return f'<div class="s11w">{rows}</div>', css, ""


# 12 — speedometer gauges
def s12(p, c):
    g = "".join(f'''<div class="s12 rv" style="--j:{k};--v:{lv}"><svg viewBox="0 0 120 70"><path d="M10 64 A50 50 0 0 1 110 64" class="s12-b" pathLength="100"/><path d="M10 64 A50 50 0 0 1 110 64" class="s12-f" pathLength="100"/>
<g class="s12-n"><line x1="60" y1="64" x2="60" y2="22"/><circle cx="60" cy="64" r="5"/></g></svg><b>{lv}</b><span>{e(n)}</span></div>''' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s12w{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:20px}.s12{text-align:center;padding:14px}
.s12 svg{width:100%;max-width:190px;overflow:visible}.s12-b{fill:none;stroke:color-mix(in srgb,var(--ink) 12%,transparent);stroke-width:10;stroke-dasharray:3 1}
.s12-f{fill:none;stroke:var(--a1);stroke-width:10;stroke-dasharray:100;stroke-dashoffset:calc(100 - var(--v));transition:stroke-dashoffset 1.6s cubic-bezier(.3,1.3,.5,1) calc(var(--j)*.1s)}
.s12-n{transform-origin:60px 64px;transform:rotate(calc(var(--v)*1.8deg - 90deg));transition:transform 1.6s cubic-bezier(.3,1.5,.5,1) calc(var(--j)*.1s)}
.s12-n line{stroke:var(--a2);stroke-width:3;stroke-linecap:round}.s12-n circle{fill:var(--ink)}
.js .s12:not(.in) .s12-f{stroke-dashoffset:100}.js .s12:not(.in) .s12-n{transform:rotate(-90deg)}
.s12 b{display:block;font:800 1.5rem var(--hd);margin-top:-4px}.s12 span{font-size:.85rem;font-weight:600}"""
    return f'<div class="s12w">{g}</div>', css, ""


# 13 — sticker chips that pop
def s13(p, c):
    chips = "".join(f'<span class="s13" style="--r:{[-4, 3, -2, 5, -5, 2, -3, 4][k % 8]}deg;--c:var(--{["a1", "a2", "a3"][k % 3]})">{e(n)}<b>{lv}</b></span>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s13w{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;padding:20px 0}
.s13{display:inline-flex;align-items:center;gap:10px;padding:12px 20px;border-radius:999px;font:700 1.05rem var(--hd);background:var(--c);color:var(--on);rotate:var(--r);box-shadow:0 0 0 4px var(--sf),0 0 0 6px var(--c),0 14px 22px -10px #0007;transition:rotate .3s,scale .3s;cursor:default}
.s13 b{font-size:.8rem;padding:2px 8px;border-radius:99px;background:var(--sf);color:var(--ink)}
.s13:hover{rotate:0deg;scale:1.12}"""
    return f'<div class="s13w">{chips}</div>', css, ""


# 14 — dot matrix heat
def s14(p, c):
    rows = "".join(f'<div class="s14 rv" style="--j:{k}"><span>{e(n)}</span><div class="s14-d">{"".join(f"<i class={chr(34)}on{chr(34)} style={chr(34)}--q:{m}{chr(34)}></i>" if m < round(lv / 10) else "<i></i>" for m in range(10))}</div><b>{lv}</b></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s14w{padding:24px}.s14{display:grid;grid-template-columns:180px 1fr 40px;gap:14px;align-items:center;padding:6px 0}
.s14 span{font-weight:700;font-size:.95rem}.s14 b{font:800 1rem var(--mono);color:var(--a1)}.s14-d{display:flex;gap:7px}
.s14-d i{width:18px;height:18px;border-radius:50%;background:color-mix(in srgb,var(--ink) 10%,transparent);transition:.3s calc(var(--q,0)*.06s)}
.s14-d i.on{background:var(--a1);box-shadow:0 0 10px var(--a1)}.s14-d i.on:nth-child(n+7){background:var(--a2);box-shadow:0 0 10px var(--a2)}
.js .s14:not(.in) .s14-d i.on{background:color-mix(in srgb,var(--ink) 10%,transparent);box-shadow:none}
.s14-d i.on:last-of-type{animation:s14 1.4s ease-in-out infinite}@keyframes s14{50%{opacity:.35}}
@media(max-width:560px){.s14{grid-template-columns:1fr 34px}.s14-d{grid-column:1/-1;grid-row:2}.s14-d i{width:14px;height:14px}}"""
    return f'<div class="s14w cd">{rows}</div>', css, ""


# 15 — keyboard keycaps
def s15(p, c):
    keys = "".join(f'<button class="s15" style="--w:{1 + (len(n) > 12)}"><small>{lv}</small>{e(n)}</button>' for n, lv in p["skills"])
    css = """.s15w{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px;padding:22px;border-radius:20px;background:color-mix(in srgb,var(--ink) 85%,var(--a1));box-shadow:0 20px 40px -20px #000a}
.s15{position:relative;grid-column:span var(--w);min-height:84px;padding:12px;border:0;border-radius:12px;font:700 .95rem var(--bd);color:var(--ink);text-align:left;display:flex;align-items:flex-end;cursor:pointer;
background:linear-gradient(var(--sf),color-mix(in srgb,var(--sf) 85%,#000));box-shadow:0 6px 0 color-mix(in srgb,var(--sf) 55%,#000),0 8px 10px #0006;transition:transform .08s,box-shadow .08s}
.s15 small{position:absolute;top:9px;right:11px;font:700 .72rem var(--mono);color:var(--a1)}
.s15:hover{background:linear-gradient(color-mix(in srgb,var(--a1) 30%,var(--sf)),var(--sf))}
.s15:active,.s15.dn{transform:translateY(5px);box-shadow:0 1px 0 color-mix(in srgb,var(--sf) 55%,#000),0 2px 4px #0006}
.s15.dn{background:var(--a1);color:var(--on)}.s15.dn small{color:var(--on)}"""
    js = """(function(){var ks=$$('.s15');if(!ks.length||CALM)return;setInterval(function(){var k=ks[Math.random()*ks.length|0];k.classList.add('dn');setTimeout(function(){k.classList.remove('dn')},180)},900)})();"""
    return f'<div class="s15w">{keys}</div>', css, js


# 16 — vinyl record + tracklist
def s16(p, c):
    tr = "".join(f'<li data-k="{k}"><i>{k + 1:02d}</i><span>{e(n)}</span><b>{lv // 25}:{(lv * 7) % 60:02d}</b></li>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s16w{display:grid;grid-template-columns:minmax(220px,.9fr) 1.2fr;gap:34px;align-items:center;padding:26px}
.s16-rec{position:relative;aspect-ratio:1;border-radius:50%;background:repeating-radial-gradient(circle,#111 0 2px,#1d1d1d 2px 4px);box-shadow:0 20px 40px -12px #000c;animation:s16 4s linear infinite}
.s16-rec::before{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(#fff0 0 20deg,#fff2 40deg,#fff0 60deg 200deg,#fff2 220deg,#fff0 240deg)}
.s16-lab{position:absolute;inset:34%;border-radius:50%;background:linear-gradient(135deg,var(--a1),var(--a2));display:grid;place-items:center;text-align:center;color:var(--on);font:800 .9rem/1.1 var(--hd);padding:6px}
.s16-lab::after{content:"";position:absolute;width:10px;height:10px;border-radius:50%;background:#111}
.s16w:hover .s16-rec{animation-duration:1.4s}@keyframes s16{to{transform:rotate(360deg)}}
.s16-l{list-style:none;margin:0;padding:0}.s16-l li{display:grid;grid-template-columns:36px 1fr auto;gap:12px;padding:10px 12px;border-radius:10px;cursor:pointer;transition:.2s}
.s16-l li:hover,.s16-l li.on{background:color-mix(in srgb,var(--a1) 15%,transparent)}.s16-l li.on span{color:var(--a1)}.s16-l li.on i::before{content:"▶ ";color:var(--a1)}
.s16-l i{font:700 .8rem var(--mono);font-style:normal;color:var(--mu)}.s16-l span{font-weight:700}.s16-l b{font:500 .85rem var(--mono);color:var(--mu)}
.s16-np{font:700 .75rem var(--mono);letter-spacing:.18em;color:var(--a2);margin-bottom:8px}@media(max-width:700px){.s16w{grid-template-columns:1fr}.s16-rec{max-width:260px;margin:auto;width:100%}}"""
    js = """(function(){var ls=$$('.s16-l li');if(!ls.length)return;var np=$('.s16-np');function on(l){ls.forEach(function(x){x.classList.toggle('on',x==l)});np.textContent='NOW PLAYING — '+$('span',l).textContent.toUpperCase()}
ls.forEach(function(l){l.onclick=function(){on(l)}});on(ls[0])})();"""
    return (f'<div class="s16w cd"><div class="s16-rec"><div class="s16-lab">{e(p["name"].split()[0])}<br>Greatest Skills</div></div>'
            f'<div><div class="s16-np"></div><ol class="s16-l">{tr}</ol></div></div>'), css, js


# 17 — honeycomb
def s17(p, c):
    hx = "".join(f'<div class="s17" style="--c:var(--{["a1", "a2", "a3"][k % 3]})"><b>{lv}%</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s17w{display:flex;flex-wrap:wrap;justify-content:center;max-width:720px;margin:0 auto;padding-bottom:30px}
.s17{width:150px;height:170px;margin:4px 3px -38px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:var(--c);color:var(--on);display:grid;place-items:center;align-content:center;text-align:center;padding:20px;transition:transform .4s,filter .3s;cursor:default}
.s17:nth-child(7n+5){margin-left:80px}.s17:hover{transform:scale(1.08) rotate(6deg);filter:brightness(1.15);z-index:2}
.s17 b{font:800 1.6rem var(--hd)}.s17 span{font-size:.8rem;font-weight:700;line-height:1.2}
@media(max-width:600px){.s17{width:120px;height:136px;margin-bottom:-28px}.s17:nth-child(7n+5){margin-left:3px}}"""
    return f'<div class="s17w">{hx}</div>', css, ""


# 18 — liquid test tubes
def s18(p, c):
    t = "".join(f'<div class="s18 rv" style="--j:{k};--v:{lv}%;--c:var(--{["a1", "a2", "a3"][k % 3]})"><div class="s18-t"><i></i></div><b>{lv}%</b><span>{e(n)}</span></div>' for k, (n, lv) in enumerate(p["skills"]))
    css = """.s18w{display:flex;justify-content:space-around;flex-wrap:wrap;gap:20px;padding:10px}.s18{width:90px;text-align:center}
.s18-t{position:relative;height:220px;width:52px;margin:0 auto;border:3px solid var(--ink);border-top:0;border-radius:0 0 30px 30px;overflow:hidden;background:color-mix(in srgb,var(--ink) 5%,transparent)}
.s18-t::before{content:"";position:absolute;top:0;left:-8px;right:-8px;height:6px;border:3px solid var(--ink);border-radius:4px;z-index:2}
.s18-t i{position:absolute;left:0;right:0;bottom:0;height:var(--v);background:var(--c);transition:height 2s cubic-bezier(.6,0,.2,1) calc(var(--j)*.12s)}
.s18-t i::before{content:"";position:absolute;left:-50%;top:-10px;width:200%;height:20px;background:radial-gradient(circle at 25% 100%,var(--c) 10px,transparent 11px),radial-gradient(circle at 75% 0,transparent 10px,var(--c) 11px);background-size:26px 20px;animation:s18 1.5s linear infinite}
.s18-t i::after{content:"";position:absolute;left:30%;bottom:10%;width:8px;height:8px;border-radius:50%;background:#fff8;animation:s18b 2.4s ease-in infinite}
.js .s18:not(.in) .s18-t i{height:0}@keyframes s18{to{transform:translateX(26px)}}@keyframes s18b{to{transform:translateY(-180px);opacity:0}}
.s18 b{display:block;font:800 1.2rem var(--hd);margin-top:8px}.s18 span{font-size:.8rem;font-weight:600}"""
    return f'<div class="s18w">{t}</div>', css, ""


# 19 — donut chart with hover legend
def s19(p, c):
    sk = p["skills"]
    tot = sum(lv for _, lv in sk)
    cols = ["var(--a1)", "var(--a2)", "var(--a3)", "color-mix(in srgb,var(--a1) 55%,var(--ink))",
            "color-mix(in srgb,var(--a2) 60%,var(--bg))", "color-mix(in srgb,var(--a3) 55%,var(--ink))",
            "color-mix(in srgb,var(--a1) 50%,var(--bg))", "color-mix(in srgb,var(--a2) 55%,var(--ink))"]
    acc = 0
    segs = leg = ""
    for k, (n, lv) in enumerate(sk):
        f = lv / tot * 100
        segs += f'<circle class="s19-s" data-k="{k}" cx="21" cy="21" r="15.9" stroke="{cols[k % 8]}" stroke-dasharray="{f - .6:.2f} {100 - f + .6:.2f}" stroke-dashoffset="{25 - acc:.2f}" style="--j:{k}"/>'
        leg += f'<li data-k="{k}"><i style="background:{cols[k % 8]}"></i>{e(n)}<b>{lv}</b></li>'
        acc += f
    css = """.s19w{display:grid;grid-template-columns:minmax(220px,1fr) 1fr;gap:30px;align-items:center}
.s19{position:relative;max-width:380px;width:100%;margin:auto}.s19 svg{width:100%;display:block}
.s19-s{fill:none;stroke-width:7;transition:stroke-width .25s,opacity .25s,stroke-dasharray 1.4s;cursor:pointer}
.s19-s.on{stroke-width:9.5}.s19.hv .s19-s:not(.on){opacity:.35}
.js .s19w:not(.in) .s19-s{stroke-dasharray:0 100}
.s19-c{position:absolute;inset:0;display:grid;place-items:center;align-content:center;text-align:center;pointer-events:none}.s19-c b{font:800 2.6rem/1 var(--hd)}.s19-c span{font-size:.85rem;color:var(--mu);max-width:130px}
.s19-l{list-style:none;margin:0;padding:0}.s19-l li{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:8px;cursor:pointer;font-weight:600}
.s19-l li i{width:14px;height:14px;border-radius:4px}.s19-l li b{margin-left:auto;font-family:var(--hd)}.s19-l li.on{background:color-mix(in srgb,var(--ink) 8%,transparent)}
@media(max-width:700px){.s19w{grid-template-columns:1fr}}"""
    js = """(function(){var w=$('.s19w');if(!w)return;onView(w,function(){w.classList.add('in')});var d=$('.s19',w),ss=$$('.s19-s',w),ls=$$('.s19-l li',w),cb=$('.s19-c b'),cs=$('.s19-c span'),b0=cb.textContent,s0=cs.textContent;
function on(k){d.classList.toggle('hv',k!=null);ss.forEach(function(s){s.classList.toggle('on',s.dataset.k==k)});ls.forEach(function(l){l.classList.toggle('on',l.dataset.k==k)});
if(k==null){cb.textContent=b0;cs.textContent=s0}else{cb.textContent=$('b',ls[k]).textContent;cs.textContent=ls[k].childNodes[1].textContent}}
ss.concat(ls).forEach(function(x){x.onmouseenter=function(){on(x.dataset.k)};x.onmouseleave=function(){on(null)}})})();"""
    avg = tot // len(sk)
    return (f'<div class="s19w"><div class="s19"><svg viewBox="0 0 42 42" style="transform:rotate(0deg)">{segs}</svg><div class="s19-c"><b>{avg}</b><span>average across {len(sk)} skills</span></div></div>'
            f'<ul class="s19-l">{leg}</ul></div>'), css, js


SKILLS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]
SKILL_NAMES = ["Drag globe", "Radar chart", "Orbit rings", "Striped bars", "Progress rings", "Periodic table",
               "Equalizer", "Game inventory", "RPG sheet", "Bubble cloud", "ASCII terminal", "Batteries", "Gauges",
               "Stickers", "Dot matrix", "Keycaps", "Vinyl tracklist", "Honeycomb", "Liquid tubes", "Donut chart"]
