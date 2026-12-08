"""v5 batch F (51-60): design movements."""
import json
from v5_core import e, ex, ed, first, last, ini, yrs, ic, contacts


# 51 ─────────────────────────────────────────── Brutalist
def c51(p):
    X = ex(p)
    body = f"""<div class="cur" id="cur"></div><div class="mq"><div>{(f"{e(p['name'].upper())} ✱ {e(p['title'].upper())} ✱ HIRE ME ✱ ")*6}</div></div>
<header class="h"><h1 id="nm">{e(p['name'].upper())}</h1><div class="meta"><span>[{e(p['title'])}]</span><span>[{e(p['location'])}]</span><span>[{yrs(p)} YRS]</span><span>[STATUS: <b class="bl">AVAILABLE</b>]</span></div></header>
<section class="b sum"><h2>/ABOUT</h2><p>{e(p['summary'])}</p></section>
<section class="b"><h2>/WORK</h2><table><thead><tr><th>YEARS</th><th>COMPANY</th><th>ROLE</th><th>WHAT</th></tr></thead><tbody>{''.join(f'<tr class="rw"><td>{e(x["dates"])}</td><td><b>{e(x["co"].upper())}</b></td><td>{e(x["role"])}</td><td>{"<br>".join("→ "+e(q) for q in x["pts"])}</td></tr>' for x in X)}</tbody></table></section>
<section class="b"><h2>/SKILLS</h2><div class="sk">{''.join(f'<div class="s" style="--v:{v}"><span>{e(n.upper())}</span><b>{v}</b></div>' for n,v in p['skills'])}</div></section>
<section class="b two"><div><h2>/EDU</h2>{''.join(f'<p>■ {e(x["deg"])}<br>{e(x["sch"])} // {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>■ {e(a)} // {b}</p>' for a,b in p['certs'])}</div><div><h2>/ELSE</h2><p>LANG: {' / '.join(e(n) for n,_ in p['languages'])}</p><p>LIKES: {' / '.join(e(x) for x in p['interests'])}</p>{''.join(f'<p>PROJECT: <u>{e(a)}</u> — {e(b)}</p>' for a,b in p['projects'])}</div></section>
<section class="b ct"><h2>/CONTACT</h2>{''.join(f'<a href="{h}">{e(l)} ↗</a>' for i,l,h in contacts(p))}</section>
<footer class="ft">© {e(p['name'].upper())} — NO TEMPLATES WERE HARMED — <span id="tm"></span></footer>"""
    css = r"""
body{background:#e8e8e3;color:#000;font:16px/1.4 'JetBrains Mono',monospace;overflow-x:clip;cursor:crosshair}
.cur{position:fixed;width:80px;height:80px;border:3px solid #000;pointer-events:none;z-index:99;mix-blend-mode:difference;background:#fff;transform:translate(-50%,-50%);transition:width .2s,height .2s;left:-100px}
.cur.big{width:160px;height:160px;border-radius:50%}
.mq{background:#000;color:#ff0;overflow:hidden;white-space:nowrap;font:400 1.4rem 'Anton',sans-serif;border-bottom:4px solid #000}.mq div{display:inline-block;padding:6px 0;animation:m 20s linear infinite}@keyframes m{to{transform:translateX(-50%)}}
.h{border-bottom:4px solid #000;padding:2vw}
h1{font:400 clamp(4rem,18vw,17rem)/.82 'Anton',sans-serif;margin:0;letter-spacing:-.02em;word-break:break-word}
.meta{display:flex;flex-wrap:wrap;gap:20px;margin-top:20px;font-weight:700}.bl{background:#0f0;padding:0 6px;animation:b 1s steps(1) infinite}@keyframes b{50%{background:#000;color:#0f0}}
.b{border-bottom:4px solid #000;padding:3vw 2vw}h2{font:400 clamp(2rem,6vw,5rem)/1 'Anton';margin:0 0 20px;background:#000;color:#e8e8e3;display:inline-block;padding:0 12px;transform:rotate(-1deg)}
.sum p{font:700 clamp(1.2rem,3vw,2.4rem)/1.2 'JetBrains Mono';margin:0;max-width:1300px}
table{width:100%;border-collapse:collapse;border:4px solid #000}th,td{border:2px solid #000;padding:12px;text-align:left;vertical-align:top}th{background:#000;color:#e8e8e3}
.rw:hover{background:#ff0}.rw:hover td{transform:none}.rw td b{font:400 1.6rem 'Anton'}
.sk{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));border:4px solid #000}.s{border:2px solid #000;padding:16px;display:flex;justify-content:space-between;align-items:end;min-height:120px;position:relative;overflow:hidden;font-weight:700}
.s::before{content:"";position:absolute;left:0;bottom:0;width:100%;height:calc(var(--v)*1%);background:repeating-linear-gradient(45deg,#000 0 2px,transparent 2px 10px);z-index:-1}.s b{font:400 3rem 'Anton'}.s:hover{background:#00f;color:#fff}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3vw}
.ct a{display:block;font:400 clamp(1.6rem,5vw,4.4rem)/1.1 'Anton';text-decoration:none;border-bottom:2px solid #000;padding:6px 0;overflow-wrap:anywhere;transition:padding .2s}.ct a:hover{background:#000;color:#ff0;padding-left:30px}
.ft{padding:2vw;font-weight:700;background:#000;color:#e8e8e3}
@media(max-width:700px){.two{grid-template-columns:1fr}th:nth-child(4),td:nth-child(4){display:none}.cur{display:none}}
"""
    js = r"""
var c=$('#cur');addEventListener('pointermove',function(ev){c.style.left=ev.clientX+'px';c.style.top=ev.clientY+'px'});
$$('a,.s,.rw').forEach(function(a){a.addEventListener('pointerenter',function(){c.classList.add('big')});a.addEventListener('pointerleave',function(){c.classList.remove('big')})});
var nm=$('#nm'),t=nm.textContent;if(!CALM)setInterval(function(){var a=t.split(''),i=Math.random()*a.length|0;if(a[i]!==' '){a[i]=['#','@','%','&','■'][Math.random()*5|0];nm.textContent=a.join('');setTimeout(function(){nm.textContent=t},90)}},1400);
setInterval(function(){$('#tm').textContent=new Date().toISOString().replace('T',' ').slice(0,19)},1000);
$$('.s').forEach(function(s){s.addEventListener('pointerenter',function(){s.style.transform='rotate('+(Math.random()*6-3)+'deg)'});s.addEventListener('pointerleave',function(){s.style.transform=''})});
"""
    return dict(title="Brutalist", fonts=["Anton", "JetBrains Mono:wght@400;700"], vars={}, css=css, body=body, js=js)


# 52 ─────────────────────────────────────────── Aurora glass
def c52(p):
    X = ex(p)
    body = f"""<div class="aur"><i></i><i></i><i></i><i></i></div><div class="noise"></div><main>
<section class="hero"><div class="g tilt badge"><div class="av">{ini(p)}</div><div><h1>{e(p['name'])}</h1><p>{e(p['title'])}</p><span class="loc">◎ {e(p['location'])}</span></div></div><p class="sum">{e(p['summary'])}</p></section>
<section class="bento">
<div class="g tilt w2" data-r><h2>Experience</h2>{''.join(f'<div class="xp"><div class="dt">{e(x["dates"])}</div><div><b>{e(x["role"])}</b><span>{e(x["co"])} · {e(x["loc"])}</span><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div></div>' for x in X)}</div>
<div class="g tilt" data-r><h2>Skills</h2>{''.join(f'<div class="sk"><span>{e(n)}</span><div class="tr"><i style="--v:{v}%"></i></div></div>' for n,v in p['skills'])}</div>
<div class="g tilt" data-r><h2>Education</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br><span>{e(x["sch"])} · {e(x["dates"])}</span></p>' for x in ed(p))}</div>
<div class="g tilt" data-r><h2>Certified</h2>{''.join(f'<p>✦ {e(a)} <span>{b}</span></p>' for a,b in p['certs'])}</div>
<div class="g tilt" data-r><h2>Languages</h2>{''.join(f'<p>{e(n)} <span class="dots">{"●"*v}{"○"*(5-v)}</span></p>' for n,v in p['languages'])}<p class="int">{' · '.join(e(x) for x in p['interests'])}</p></div>
<div class="g tilt w2" data-r><h2>Let's create something</h2><div class="cts">{''.join(f'<a href="{h}">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></div></section></main>"""
    css = r"""
body{background:#0b0820;color:#f4f2ff;font:15px/1.55 'Albert Sans',sans-serif;overflow-x:clip}
.aur{position:fixed;inset:0;z-index:-2;filter:blur(80px) saturate(1.4)}.aur i{position:absolute;border-radius:50%;opacity:.7;animation:a 18s ease-in-out infinite alternate}
.aur i:nth-child(1){width:60vw;height:60vw;background:#00f5d4;left:-10vw;top:-20vw}.aur i:nth-child(2){width:50vw;height:50vw;background:#9b5de5;right:-10vw;top:10vh;animation-delay:-6s}.aur i:nth-child(3){width:45vw;height:45vw;background:#f15bb5;left:20vw;bottom:-20vw;animation-delay:-12s}.aur i:nth-child(4){width:30vw;height:30vw;background:#fee440;right:10vw;bottom:0;opacity:.35;animation-delay:-3s}
@keyframes a{33%{transform:translate(10vw,8vh) scale(1.2)}66%{transform:translate(-8vw,4vh) scale(.9)}100%{transform:translate(4vw,-10vh) scale(1.1)}}
.noise{position:fixed;inset:0;z-index:-1;opacity:.08;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.8'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
main{max-width:1150px;margin:auto;padding:40px 20px 80px}
.hero{min-height:88vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:30px}
.g{background:linear-gradient(135deg,#ffffff26,#ffffff0a);border:1px solid #ffffff38;border-radius:28px;backdrop-filter:blur(22px) saturate(1.6);-webkit-backdrop-filter:blur(22px) saturate(1.6);padding:26px;box-shadow:0 20px 50px -20px #0008,inset 0 1px 0 #ffffff55;transform:perspective(900px) rotateX(var(--rx,0)) rotateY(var(--ry,0));transition:transform .2s;position:relative;overflow:hidden}
.g::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at var(--mx,50%) var(--my,0%),#ffffff33,transparent 40%);pointer-events:none}
.badge{display:flex;gap:22px;align-items:center;text-align:left;padding:22px 32px}.av{width:96px;height:96px;border-radius:30px;background:conic-gradient(#00f5d4,#9b5de5,#f15bb5,#fee440,#00f5d4);display:grid;place-items:center;font:800 2.2rem 'Albert Sans';color:#0b0820;animation:sp 10s linear infinite}@keyframes sp{50%{border-radius:50%;filter:hue-rotate(90deg)}}
h1{font:800 clamp(2.4rem,6vw,4.6rem)/1 'Albert Sans';margin:0;letter-spacing:-.03em}.badge p{margin:4px 0;font-size:1.2rem;opacity:.9}.loc{font-size:13px;opacity:.75}
.sum{max-width:680px;font-size:1.2rem;opacity:.92}
.bento{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.w2{grid-column:span 2}
h2{font:700 13px 'Albert Sans';letter-spacing:.2em;text-transform:uppercase;opacity:.75;margin:0 0 14px}
.xp{display:grid;grid-template-columns:130px 1fr;gap:16px;padding:12px 0;border-top:1px solid #ffffff22}.dt{font-size:13px;opacity:.75}.xp b{display:block;font-size:1.1rem}.xp span{opacity:.75}.xp ul{margin:6px 0 0;padding-left:18px}
.sk{margin:10px 0}.sk span{font-size:14px}.tr{height:8px;border-radius:6px;background:#ffffff1a;margin-top:4px;overflow:hidden}.tr i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,#00f5d4,#9b5de5,#f15bb5);border-radius:6px;transition:width 1.4s cubic-bezier(.2,.9,.2,1)}
.js .g:not(.in) .tr i{width:0}.g p span{opacity:.7;font-size:14px}.dots{color:#00f5d4;letter-spacing:2px;opacity:1!important}.int{opacity:.8}
.cts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}.cts a{display:flex;gap:10px;align-items:center;padding:14px;border-radius:16px;background:#ffffff14;border:1px solid #ffffff22;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.cts a:hover{background:#ffffff33;transform:translateY(-3px)}
.js [data-r]{transition:opacity .9s,transform .9s,filter .9s}.js [data-r]:not(.in){opacity:0;filter:blur(12px);transform:translateY(40px) scale(.96)}
@media(max-width:820px){.bento{grid-template-columns:1fr}.w2{grid-column:auto}.xp{grid-template-columns:1fr}.badge{flex-direction:column;text-align:center}}
"""
    js = r"""
$$('.tilt').forEach(function(g){g.addEventListener('pointermove',function(ev){var r=g.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width,y=(ev.clientY-r.top)/r.height;g.style.setProperty('--ry',(x-.5)*8+'deg');g.style.setProperty('--rx',(.5-y)*8+'deg');g.style.setProperty('--mx',x*100+'%');g.style.setProperty('--my',y*100+'%')});
g.addEventListener('pointerleave',function(){g.style.setProperty('--ry','0deg');g.style.setProperty('--rx','0deg')})});
"""
    return dict(title="Aurora Glass", fonts=["Albert Sans:wght@400;700;800"], vars={}, css=css, body=body, js=js)


# 53 ─────────────────────────────────────────── Neumorphic control panel (knobs & switches)
def c53(p):
    X = ex(p)
    knobs = "".join(f'<div class="kb" data-r="{k*60}"><div class="knob" style="--v:{v}" tabindex="0" data-v="{v}"><i></i></div><b class="kv">{v}</b><span>{e(n)}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<main class="pan"><header class="top"><div class="led on"></div><div class="disp"><h1 id="dn"></h1><p>{e(p['title'])} · {e(p['location'])}</p></div><button class="pwr" id="pwr" aria-label="power">⏻</button></header>
<section class="row"><div class="card in1"><h2>Profile</h2><p>{e(p['summary'])}</p></div><div class="card stat"><div class="ring"><b data-c="{yrs(p)}">0</b><span>years</span></div></div></section>
<section class="card"><h2>Skill levels <small>· drag a knob</small></h2><div class="knobs">{knobs}</div></section>
<section class="card"><h2>Career channels</h2>{''.join(f'<div class="ch" data-r><label class="sw"><input type="checkbox" {"checked" if k==0 else ""}><span></span></label><div class="cx"><b>{e(x["role"])}</b><em>{e(x["co"])} · {e(x["dates"])}</em><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div></div>' for k,x in enumerate(X))}</section>
<section class="row"><div class="card"><h2>Modules installed</h2>{''.join(f'<div class="mod"><span class="led on"></span><div><b>{e(x["deg"])}</b><small>{e(x["sch"])} · {e(x["dates"])}</small></div></div>' for x in ed(p))}{''.join(f'<div class="mod"><span class="led on g"></span><div><b>{e(a)}</b><small>{b}</small></div></div>' for a,b in p['certs'])}</div>
<div class="card"><h2>Language sliders</h2>{''.join(f'<div class="sl"><span>{e(n)}</span><input type="range" min="0" max="5" value="{v}" aria-label="{e(n)}"></div>' for n,v in p['languages'])}<p class="int">{' · '.join(e(x) for x in p['interests'])}</p></div></section>
<section class="card"><h2>Output ports</h2><div class="btns">{''.join(f'<a href="{h}" class="nb">{ic(i)}<span>{e(l)}</span></a>' for i,l,h in contacts(p))}</div></section></main>"""
    css = r"""
body{background:#e4e9f0;color:#3d4a5c;font:15px/1.55 'Nunito Sans',sans-serif;overflow-x:clip}
body.off{filter:grayscale(1) brightness(.85)}
.pan{max-width:1050px;margin:auto;padding:40px 20px 80px;display:grid;gap:26px}
.card{background:#e4e9f0;border-radius:30px;padding:26px;box-shadow:12px 12px 24px #c2c8d0,-12px -12px 24px #ffffff}
.top{display:flex;gap:20px;align-items:center;background:#e4e9f0;border-radius:30px;padding:20px 26px;box-shadow:12px 12px 24px #c2c8d0,-12px -12px 24px #fff}
.disp{flex:1;background:#d9e0e8;border-radius:18px;padding:14px 22px;box-shadow:inset 6px 6px 12px #c2c8d0,inset -6px -6px 12px #fff}
h1{font:800 clamp(1.8rem,5vw,3.4rem)/1.05 'Nunito Sans';margin:0;color:#5b6cff;min-height:1.05em}.disp p{margin:4px 0 0}
.led{width:14px;height:14px;border-radius:50%;background:#c9ced6;box-shadow:inset 2px 2px 4px #0002;flex:none}.led.on{background:#ff5c8a;box-shadow:0 0 10px #ff5c8a}.led.g{background:#3ddc97;box-shadow:0 0 10px #3ddc97}
.pwr{width:64px;height:64px;border-radius:50%;border:0;background:#e4e9f0;font-size:1.6rem;color:#5b6cff;cursor:pointer;box-shadow:8px 8px 16px #c2c8d0,-8px -8px 16px #fff;transition:.2s}.pwr:active,.off .pwr{box-shadow:inset 6px 6px 12px #c2c8d0,inset -6px -6px 12px #fff}
h2{font:800 1.1rem 'Nunito Sans';margin:0 0 18px;color:#2c3746}h2 small{font-weight:400;color:#8a96a8}
.row{display:grid;grid-template-columns:2fr 1fr;gap:26px}
.stat{display:grid;place-items:center}.ring{width:170px;height:170px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:inset 10px 10px 20px #c2c8d0,inset -10px -10px 20px #fff;position:relative}
.ring::before{content:"";position:absolute;inset:16px;border-radius:50%;box-shadow:8px 8px 16px #c2c8d0,-8px -8px 16px #fff}.ring b{font:800 3.6rem/1 'Nunito Sans';color:#5b6cff;position:relative}.ring span{position:relative}
.knobs{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:24px;text-align:center}
.knob{width:100px;height:100px;margin:0 auto 10px;border-radius:50%;background:linear-gradient(145deg,#f0f4fa,#cdd3dc);box-shadow:8px 8px 16px #c2c8d0,-8px -8px 16px #fff;position:relative;cursor:grab;transform:rotate(calc(-135deg + var(--v) * 2.7deg));transition:transform .8s cubic-bezier(.3,1.4,.5,1);touch-action:none}
.knob i{position:absolute;left:50%;top:10px;width:6px;height:18px;margin-left:-3px;border-radius:3px;background:#5b6cff;box-shadow:0 0 8px #5b6cff}
.js .kb:not(.in) .knob{transform:rotate(-135deg)}.knob.drag{transition:none;cursor:grabbing}
.kb b{display:block;font:800 1.4rem 'Nunito Sans';color:#5b6cff}.kb span{font-size:13px}
.ch{display:flex;gap:18px;align-items:flex-start;padding:14px 0;border-top:1px solid #d0d6de}
.sw{position:relative;width:62px;height:34px;flex:none}.sw input{opacity:0;width:0;height:0}.sw span{position:absolute;inset:0;border-radius:20px;background:#e4e9f0;box-shadow:inset 4px 4px 8px #c2c8d0,inset -4px -4px 8px #fff;cursor:pointer}
.sw span::after{content:"";position:absolute;left:4px;top:4px;width:26px;height:26px;border-radius:50%;background:#e4e9f0;box-shadow:3px 3px 6px #b8bfc8,-3px -3px 6px #fff;transition:.3s cubic-bezier(.3,1.4,.5,1)}
.sw input:checked+span::after{left:32px;background:#5b6cff}.cx b{display:block}.cx em{font-style:normal;color:#8a96a8}.cx ul{margin:0;padding-left:18px;max-height:0;overflow:hidden;transition:max-height .5s}
.ch:has(input:checked) ul{max-height:300px;margin-top:6px}
.mod{display:flex;gap:12px;align-items:center;padding:8px 0}.mod small{display:block;color:#8a96a8}
.sl{display:grid;grid-template-columns:90px 1fr;align-items:center;gap:12px;margin:10px 0}.sl input{-webkit-appearance:none;appearance:none;height:12px;border-radius:8px;background:#e4e9f0;box-shadow:inset 3px 3px 6px #c2c8d0,inset -3px -3px 6px #fff}
.sl input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:#5b6cff;box-shadow:3px 3px 6px #b8bfc8,-3px -3px 6px #fff;cursor:pointer}.int{color:#8a96a8}
.btns{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.nb{display:flex;gap:10px;align-items:center;padding:16px;border-radius:18px;text-decoration:none;box-shadow:6px 6px 12px #c2c8d0,-6px -6px 12px #fff;transition:.2s;overflow-wrap:anywhere}.nb:hover{color:#5b6cff}.nb:active{box-shadow:inset 6px 6px 12px #c2c8d0,inset -6px -6px 12px #fff}
.js [data-r]{transition:opacity .6s}.js [data-r]:not(.in){opacity:0}
@media(max-width:720px){.row{grid-template-columns:1fr}}
"""
    js = r"""
typeIt($('#dn'),CV.name,70);$$('[data-c]').forEach(function(b){onView(b,function(){count(b,+b.dataset.c,1500)})});
$('#pwr').onclick=function(){document.body.classList.toggle('off')};
$$('.knob').forEach(function(k){var d=false;function set(ev){var r=k.getBoundingClientRect(),a=Math.atan2(ev.clientY-r.top-r.height/2,ev.clientX-r.left-r.width/2)*180/Math.PI+90;if(a>180)a-=360;a=clamp(a,-135,135);var v=Math.round((a+135)/2.7);k.style.setProperty('--v',v);k.parentNode.querySelector('.kv').textContent=v}
k.addEventListener('pointerdown',function(ev){d=true;k.classList.add('drag');k.setPointerCapture(ev.pointerId);set(ev)});k.addEventListener('pointermove',function(ev){if(d)set(ev)});
k.addEventListener('pointerup',function(){d=false;k.classList.remove('drag');var v0=+k.dataset.v;setTimeout(function(){k.style.setProperty('--v',v0);k.parentNode.querySelector('.kv').textContent=v0},1200)})});
"""
    return dict(title="Neumorphic Control Panel", fonts=["Nunito Sans:wght@400;800"], vars={}, css=css, body=body, js=js)


# 54 ─────────────────────────────────────────── Bauhaus
def c54(p):
    X = ex(p)
    cols = ["#e63322", "#1f4e9c", "#f5c400", "#111"]
    shapes = ["circle", "square", "tri", "half"]
    body = f"""<header class="hero"><div class="grid"><div class="b c1"><span class="sh circle"></span></div><div class="b c2"><span class="sh tri"></span></div><div class="b c3 nm"><h1>{e(first(p))}</h1></div>
<div class="b c4"><span class="sh half"></span></div><div class="b c5 nm2"><h1>{e(last(p))}</h1></div><div class="b c6"><span class="sh square"></span></div><div class="b c7 tt"><p>{e(p['title'])}<br>{e(p['location'])}</p></div><div class="b c8"><span class="sh qc"></span></div></div></header>
<section class="man"><div class="no">I</div><p data-r>{e(p['summary'])}</p></section>
<section class="exp"><div class="no">II</div><div class="xs">{''.join(f'<div class="x" data-r style="--c:{cols[k%4]}"><span class="ico {shapes[k%4]}"></span><small>{e(x["dates"])}</small><h3>{e(x["co"])}</h3><b>{e(x["role"])}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div>' for k,x in enumerate(X))}</div></section>
<section class="sk"><div class="no">III</div><div class="bars" data-r>{''.join(f'<div class="bar" style="--v:{v};--c:{cols[k%4]};--k:{k}"><i></i><span>{e(n)}</span><b>{v}</b></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="ed"><div class="no">IV</div><div class="eds">{''.join(f'<div data-r><span class="dot" style="--c:{cols[k%4]}"></span><b>{e(x["deg"])}</b><p>{e(x["sch"])}<br>{e(x["dates"])}</p></div>' for k,x in enumerate(ed(p)))}{''.join(f'<div data-r><span class="dot" style="--c:{cols[(k+2)%4]}"></span><b>{e(a)}</b><p>{b}</p></div>' for k,(a,b) in enumerate(p['certs']))}</div></section>
<section class="ct"><div class="no">V</div><div class="cts">{''.join(f'<a href="{h}" style="--c:{cols[k%4]}" data-r>{ic(i,22)}<span>{e(l)}</span></a>' for k,(i,l,h) in enumerate(contacts(p)))}</div><p class="lg">{' · '.join(e(n) for n,_ in p['languages'])} — {' · '.join(e(x) for x in p['interests'])}</p></section>"""
    css = r"""
body{background:#f2ece0;color:#111;font:16px/1.55 'Instrument Sans',sans-serif;overflow-x:clip}
.hero{height:100vh;min-height:600px;padding:2vw}
.grid{height:100%;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:2vw}
.b{position:relative;overflow:hidden;display:grid;place-items:center}.c1{background:#f5c400}.c2{background:#1f4e9c}.c3{grid-column:span 2;background:#f2ece0;justify-items:start}.c4{background:#e63322}.c5{grid-column:span 2;justify-items:end;background:#111;color:#f2ece0}.c6{background:#f2ece0;border:4px solid #111}.c7{background:#1f4e9c;color:#f2ece0;grid-column:span 2;justify-items:start;padding:2vw}.c8{background:#f5c400}
h1{font:800 clamp(3rem,10vw,9.6rem)/.85 'Big Shoulders Display',sans-serif;margin:0;text-transform:uppercase;padding:0 2vw}
.tt p{font:700 clamp(1.1rem,2.4vw,2rem)/1.15 'Instrument Sans';margin:0}
.sh{display:block;width:60%;aspect-ratio:1}.circle{border-radius:50%;background:#e63322;animation:r1 6s ease-in-out infinite}.tri{background:#f5c400;clip-path:polygon(50% 0,100% 100%,0 100%);animation:r2 8s linear infinite}.half{background:#111;border-radius:200px 200px 0 0;aspect-ratio:2/1;animation:r3 5s ease-in-out infinite alternate}.square{background:#1f4e9c;animation:r2 10s linear infinite reverse}.qc{background:#111;border-radius:0 0 0 100%;animation:r1 7s ease-in-out infinite}
@keyframes r1{50%{transform:scale(.6) translateX(30%)}}@keyframes r2{to{transform:rotate(1turn)}}@keyframes r3{to{transform:translateY(40%) rotate(180deg)}}
.js .b{animation:bi .8s cubic-bezier(.7,0,.2,1) both}.js .b:nth-child(2){animation-delay:.1s}.js .b:nth-child(3){animation-delay:.2s}.js .b:nth-child(4){animation-delay:.3s}.js .b:nth-child(5){animation-delay:.4s}.js .b:nth-child(6){animation-delay:.5s}.js .b:nth-child(7){animation-delay:.6s}.js .b:nth-child(8){animation-delay:.7s}
@keyframes bi{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
section{display:grid;grid-template-columns:140px 1fr;gap:3vw;padding:10vh 4vw;border-top:6px solid #111}
.no{font:800 5rem/1 'Big Shoulders Display';color:#e63322}
.man p{font:700 clamp(1.4rem,3vw,2.6rem)/1.2 'Instrument Sans';margin:0}
.xs{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:2vw}.x{border:4px solid #111;padding:24px;position:relative;background:#fff}
.ico{position:absolute;top:-24px;right:20px;width:48px;height:48px;background:var(--c)}.ico.circle{border-radius:50%;animation:none}.ico.tri{clip-path:polygon(50% 0,100% 100%,0 100%);animation:none}.ico.half{border-radius:48px 48px 0 0;height:24px;top:0;animation:none}.ico.square{animation:none}
.x small{font-weight:700}.x h3{font:800 2.2rem/1 'Big Shoulders Display';text-transform:uppercase;margin:.2em 0}.x b{color:var(--c)}.x ul{padding-left:18px}
.bars{display:flex;align-items:flex-end;gap:14px;height:360px}
.bar{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;min-width:0}
.bar i{width:100%;height:calc(var(--v) * 1%);background:var(--c);transform-origin:bottom;transition:transform 1s cubic-bezier(.7,0,.2,1)}.bar:nth-child(odd) i{border-radius:100px 100px 0 0}.bar i{transition-delay:calc(var(--k) * 80ms)}.js .bars:not(.in) i{transform:scaleY(0)}
.bar span{font-size:12px;font-weight:700;text-align:center;height:3em;overflow:hidden}.bar b{font:800 1.6rem 'Big Shoulders Display'}
.eds{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:2vw}.eds div{border-left:6px solid #111;padding-left:16px}.dot{display:block;width:40px;height:40px;border-radius:50%;background:var(--c);margin-bottom:10px}.eds p{margin:4px 0}
.cts{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:2vw}.cts a{display:flex;flex-direction:column;gap:10px;padding:22px;background:var(--c);color:#fff;text-decoration:none;font-weight:700;overflow-wrap:anywhere;transition:transform .3s}.cts a:nth-child(3){color:#111}.cts a:hover{transform:rotate(-3deg) scale(1.03)}
.lg{grid-column:2;font-weight:700}
.js [data-r]{transition:opacity .7s,transform .7s cubic-bezier(.7,0,.2,1)}.js [data-r]:not(.in):not(.bars){opacity:0;transform:translateX(-40px)}
@media(max-width:760px){section{grid-template-columns:1fr}.lg{grid-column:1}.grid{grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(5,1fr)}.c3,.c5,.c7{grid-column:span 2}.bars{height:260px;gap:6px}}
"""
    return dict(title="Bauhaus", fonts=["Big Shoulders Display:wght@800", "Instrument Sans:wght@400;700"], vars={}, css=css, body=body, js="")


# 55 ─────────────────────────────────────────── Memphis
def c55(p):
    X = ex(p)
    cols = ["#ff6fb5", "#29c7ac", "#ffd23f", "#6a4cff", "#ff8a3d"]
    deco = "".join(f'<i class="d d{k%6}" style="left:{(k*37)%95}%;top:{(k*53)%95}%;--c:{cols[k%5]};--t:{6+k%5}s"></i>' for k in range(22))
    body = f"""<div class="deco">{deco}</div><header class="hero"><div class="blob"></div><h1><span>{e(first(p))}</span><span>{e(last(p))}</span></h1><p class="tag">{e(p['title'])} ✺ {e(p['location'])}</p><p class="sum">{e(p['summary'])}</p></header>
<section><h2 data-r>Work stuff!</h2><div class="cards">{''.join(f'<article class="cd" data-r style="--c:{cols[k%5]};--r:{[-3,2,-1.5,3][k%4]}deg"><div class="pt"></div><small>{e(x["dates"])}</small><h3>{e(x["role"])}</h3><b>@ {e(x["co"])}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></article>' for k,x in enumerate(X))}</div></section>
<section><h2 data-r>Super skills</h2><div class="pills">{''.join(f'<span class="pl" data-r="{k*60}" style="--c:{cols[k%5]};--s:{.8+v/200}">{e(n)} <b>{v}</b></span>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="two"><div class="bx" data-r style="--c:#ffd23f"><h2>Brainy bits</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>★ {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div class="bx" data-r style="--c:#29c7ac"><h2>Say hey!</h2>{''.join(f'<a href="{h}">{ic(i,18)} {e(l)}</a>' for i,l,h in contacts(p))}<p>{' · '.join(e(n) for n,_ in p['languages'])} ✿ {' · '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#fff6e9;color:#1d1a2f;font:17px/1.55 'Mali',cursive;overflow-x:clip}
.deco{position:fixed;inset:0;z-index:-1;pointer-events:none}
.d{position:absolute;display:block;animation:fl var(--t) ease-in-out infinite alternate}@keyframes fl{to{transform:translate(20px,-30px) rotate(40deg)}}
.d0{width:40px;height:40px;border-radius:50%;border:6px solid var(--c)}.d1{width:60px;height:14px;background:repeating-linear-gradient(90deg,var(--c) 0 8px,transparent 8px 14px)}.d2{width:0;height:0;border:22px solid transparent;border-bottom:38px solid var(--c);border-top:0}
.d3{width:70px;height:24px;border:5px solid var(--c);border-top:0;border-radius:0 0 40px 40px}.d4{width:30px;height:30px;background:radial-gradient(var(--c) 3px,transparent 3.5px) 0 0/10px 10px}.d5{width:50px;height:50px;background:var(--c);clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;position:relative;padding:20px}
.blob{position:absolute;width:min(70vw,620px);aspect-ratio:1;background:#ffd23f;border-radius:42% 58% 63% 37%/45% 39% 61% 55%;animation:bl 10s ease-in-out infinite;z-index:-1;border:6px solid #1d1a2f;box-shadow:16px 16px 0 #ff6fb5}
@keyframes bl{50%{border-radius:61% 39% 35% 65%/57% 62% 38% 43%;transform:rotate(30deg)}}
h1{font:400 clamp(3.4rem,11vw,8.6rem)/.88 'Rammetto One',cursive;margin:0}h1 span{display:block}h1 span:first-child{color:#6a4cff;text-shadow:6px 6px 0 #1d1a2f}h1 span:last-child{color:#ff6fb5;text-shadow:6px 6px 0 #1d1a2f;transform:rotate(-4deg)}
.js h1 span{animation:bo 1s cubic-bezier(.3,1.8,.5,1) both}.js h1 span:last-child{animation-delay:.2s}@keyframes bo{from{transform:scale(0) rotate(-30deg)}}
.tag{background:#1d1a2f;color:#fff6e9;padding:6px 18px;border-radius:30px;font-weight:700}.sum{max-width:560px;font-weight:500}
section{max-width:1150px;margin:auto;padding:70px 20px}h2{font:400 clamp(2.2rem,5vw,3.4rem) 'Rammetto One';text-align:center;margin:0 0 30px;color:#1d1a2f}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:30px}
.cd{background:#fff;border:4px solid #1d1a2f;border-radius:24px;padding:24px;box-shadow:10px 10px 0 var(--c);transform:rotate(var(--r));transition:.3s;position:relative;overflow:hidden}.cd:hover{transform:rotate(0) translateY(-8px);box-shadow:14px 14px 0 var(--c)}
.pt{position:absolute;right:-30px;top:-30px;width:100px;height:100px;border-radius:50%;background:repeating-radial-gradient(var(--c) 0 6px,transparent 6px 12px)}
.cd small{font-weight:700;background:var(--c);padding:2px 10px;border-radius:20px}.cd h3{font:400 1.5rem/1.15 'Rammetto One';margin:.4em 0 .2em}.cd ul{padding-left:20px}
.pills{display:flex;flex-wrap:wrap;justify-content:center;gap:14px}.pl{background:var(--c);border:4px solid #1d1a2f;border-radius:50px;padding:10px 22px;font-size:calc(17px * var(--s));font-weight:700;box-shadow:5px 5px 0 #1d1a2f;transition:transform .3s cubic-bezier(.3,1.8,.5,1)}.pl:hover{transform:rotate(-8deg) scale(1.1)}.pl b{background:#fff;border-radius:20px;padding:0 8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.bx{background:var(--c);border:4px solid #1d1a2f;border-radius:30px;padding:26px;box-shadow:10px 10px 0 #1d1a2f}.bx h2{text-align:left;font-size:2rem;margin-bottom:12px}
.bx a{display:flex;gap:10px;align-items:center;font-weight:700;text-decoration:none;background:#fff;border:3px solid #1d1a2f;border-radius:20px;padding:8px 14px;margin:8px 0;overflow-wrap:anywhere;transition:.2s}.bx a:hover{transform:translateX(8px);background:#ff6fb5}
.js [data-r]{transition:opacity .5s,transform .6s cubic-bezier(.3,1.8,.5,1)}.js [data-r]:not(.in){opacity:0;transform:scale(.5) rotate(-20deg)}
@media(max-width:720px){.two{grid-template-columns:1fr}}
"""
    return dict(title="Memphis Pop", fonts=["Rammetto One", "Mali:wght@500;700"], vars={}, css=css, body=body, js="")


# 56 ─────────────────────────────────────────── Art Deco
def c56(p):
    X = ex(p)
    body = f"""<div class="frame"></div><header class="hero"><svg class="sun" viewBox="0 0 400 220"><g class="rays">{''.join(f'<line x1="200" y1="210" x2="{200+190*__import__("math").cos(__import__("math").radians(180+a))}" y2="{210+190*__import__("math").sin(__import__("math").radians(180+a))}"/>' for a in range(5,180,10))}</g><path d="M60 210 A140 140 0 0 1 340 210" class="arc"/><path d="M100 210 A100 100 0 0 1 300 210" class="arc"/></svg>
<p class="pre">— {e(p['location'].upper())} · MCMXX{yrs(p)} —</p><h1>{e(p['name'].upper())}</h1><div class="orn"><i></i><span>◆</span><i></i></div><p class="t">{e(p['title'].upper())}</p></header>
<section class="intro" data-r><p>{e(p['summary'])}</p></section>
<section><h2 data-r><i></i>THE ENGAGEMENTS<i></i></h2>{''.join(f'<div class="en" data-r><div class="fan"></div><div><small>{e(x["dates"])}</small><h3>{e(x["co"].upper())}</h3><b>{e(x["role"])}</b>{"".join(f"<p>◇ {e(q)}</p>" for q in x["pts"])}</div></div>' for x in X)}</section>
<section><h2 data-r><i></i>ACCOMPLISHMENTS<i></i></h2><div class="sk">{''.join(f'<div class="col" data-r="{k*70}" style="--v:{v}"><div class="pil"><i></i></div><b>{v}</b><span>{e(n)}</span></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="two"><div data-r><h2><i></i>ACADEMY<i></i></h2>{''.join(f'<p class="ac"><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p class="ac">◆ {e(a)} · {b}</p>' for a,b in p['certs'])}</div>
<div data-r><h2><i></i>CORRESPONDENCE<i></i></h2>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<p class="ac">{' · '.join(e(n) for n,_ in p['languages'])}<br>{' · '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#0e1a1a;color:#e9dcc0;font:17px/1.6 'Raleway',sans-serif;overflow-x:clip;background-image:repeating-linear-gradient(45deg,#d4af3708 0 2px,transparent 2px 22px),repeating-linear-gradient(-45deg,#d4af3708 0 2px,transparent 2px 22px)}
.frame{position:fixed;inset:12px;border:2px solid #d4af37;pointer-events:none;z-index:5;outline:1px solid #d4af3755;outline-offset:6px}
.frame::before,.frame::after{content:"";position:absolute;width:60px;height:60px;border:2px solid #d4af37}.frame::before{top:10px;left:10px;border-right:0;border-bottom:0}.frame::after{bottom:10px;right:10px;border-left:0;border-top:0}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:40px 20px}
.sun{width:min(520px,90vw)}.rays line{stroke:#d4af37;stroke-width:2;stroke-dasharray:200;stroke-dashoffset:200;animation:ry 2s ease forwards}.rays line:nth-child(odd){stroke-width:1;opacity:.6}
.rays line:nth-child(n){animation-delay:calc(var(--i,0) * 1s)}@keyframes ry{to{stroke-dashoffset:0}}.arc{fill:none;stroke:#d4af37;stroke-width:3}
.rays{transform-origin:200px 210px;animation:sw 12s ease-in-out infinite alternate}@keyframes sw{to{transform:rotate(4deg)}}
.pre{letter-spacing:.5em;font-size:13px;color:#d4af37;margin:20px 0 0}
h1{font:400 clamp(2.6rem,8vw,6.4rem)/1 'Poiret One',cursive;letter-spacing:.12em;margin:.1em 0;background:linear-gradient(180deg,#fff3c4,#d4af37 50%,#8a6a1c);-webkit-background-clip:text;color:transparent}
.orn{display:flex;align-items:center;gap:14px;width:min(400px,80vw);color:#d4af37}.orn i{flex:1;height:2px;background:linear-gradient(90deg,transparent,#d4af37)}.orn i:last-child{background:linear-gradient(90deg,#d4af37,transparent)}
.t{letter-spacing:.4em;font-weight:600}
section{max-width:1000px;margin:auto;padding:70px 24px}
.intro p{font:400 clamp(1.3rem,2.6vw,1.9rem)/1.5 'Poiret One';text-align:center;border-top:1px solid #d4af37;border-bottom:1px solid #d4af37;padding:30px 0;margin:0}
h2{display:flex;align-items:center;gap:20px;font:400 clamp(1.6rem,3.6vw,2.6rem) 'Poiret One';letter-spacing:.2em;color:#d4af37;justify-content:center;margin:0 0 40px;text-align:center}h2 i{flex:1;max-width:160px;height:6px;border-top:1px solid #d4af37;border-bottom:1px solid #d4af37}
.en{display:grid;grid-template-columns:120px 1fr;gap:30px;margin-bottom:40px;align-items:start}
.fan{width:120px;height:60px;border-radius:120px 120px 0 0;background:repeating-conic-gradient(from -90deg at 50% 100%,#d4af37 0 6deg,transparent 6deg 15deg);-webkit-mask:radial-gradient(circle at 50% 100%,transparent 18px,#000 19px);mask:radial-gradient(circle at 50% 100%,transparent 18px,#000 19px);transform-origin:bottom;transition:transform 1s cubic-bezier(.3,1.3,.5,1)}
.js .en:not(.in) .fan{transform:scaleY(0)}.en small{color:#d4af37;letter-spacing:.2em}.en h3{font:400 1.8rem 'Poiret One';letter-spacing:.1em;margin:.1em 0}.en b{color:#d4af37;font-weight:600}.en p{margin:4px 0}
.sk{display:flex;justify-content:center;align-items:flex-end;gap:18px;height:340px;flex-wrap:nowrap}
.col{display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;flex:1;min-width:0;text-align:center}
.pil{width:70%;height:calc(var(--v) * 2.2px);background:linear-gradient(90deg,#8a6a1c,#fff3c4 45%,#d4af37 55%,#8a6a1c);clip-path:polygon(0 12px,50% 0,100% 12px,100% 100%,0 100%);position:relative;transform-origin:bottom;transition:transform 1.2s cubic-bezier(.7,0,.2,1)}
.pil i{position:absolute;inset:16px 30% 6px;background:repeating-linear-gradient(90deg,#0e1a1a55 0 2px,transparent 2px 6px)}.js .col:not(.in) .pil{transform:scaleY(0)}
.col b{font:400 1.6rem 'Poiret One';color:#fff3c4;margin-top:8px}.col span{font-size:12px;letter-spacing:.1em;height:3em}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}.two h2{justify-content:flex-start;font-size:1.6rem}.ac{margin:10px 0}
.two a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #d4af3744;text-decoration:none;overflow-wrap:anywhere;transition:.3s}.two a:hover{color:#d4af37;letter-spacing:.05em}
.js [data-r]{transition:opacity 1s,transform 1s}.js [data-r]:not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:720px){.two{grid-template-columns:1fr}.en{grid-template-columns:1fr}.sk{gap:6px;height:260px}.col span{font-size:9px}}
"""
    css = css.replace(".rays line:nth-child(n){animation-delay:calc(var(--i,0) * 1s)}", "".join(f".rays line:nth-child({k+1}){{animation-delay:{k*0.06:.2f}s}}" for k in range(18)))
    return dict(title="Art Deco", fonts=["Poiret One", "Raleway:wght@400;600"], vars={}, css=css, body=body, js="")


# 57 ─────────────────────────────────────────── Japanese zen ink
def c57(p):
    X = ex(p)
    body = f"""<canvas id="sk"></canvas><header class="hero"><svg class="enso" viewBox="0 0 200 200"><path d="M100 20 A80 80 0 1 1 46 41" /></svg><div class="vt"><h1>{e(p['name'])}</h1></div><div class="seal">{ini(p)}</div><p class="t">{e(p['title'])} · {e(p['location'])}</p></header>
<section class="haiku" data-r><p>{e(p['summary'])}</p></section>
<section><h2 data-r><span>道</span> The path</h2>{''.join(f'<div class="st" data-r><div class="brush"></div><div class="yr">{x["y0"]}</div><div><h3>{e(x["role"])}</h3><b>{e(x["co"])} · {e(x["loc"])}</b>{"".join(f"<p>{e(q)}</p>" for q in x["pts"])}</div></div>' for x in X)}</section>
<section><h2 data-r><span>技</span> The craft</h2><div class="sk">{''.join(f'<div class="s" data-r="{k*80}"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" style="--v:{v}"/></svg><b>{e(n)}</b><small>{v}</small></div>' for k,(n,v) in enumerate(p['skills']))}</div></section>
<section class="two"><div data-r><h2><span>学</span> Study</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} — {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>〇 {e(a)} · {b}</p>' for a,b in p['certs'])}</div>
<div data-r><h2><span>縁</span> Connect</h2>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<p class="int">{' · '.join(e(n) for n,_ in p['languages'])}<br>{' · '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#f5f0e6;color:#1a1a1a;font:17px/1.8 'Zen Kaku Gothic New',sans-serif;overflow-x:clip}
#sk{position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.hero{min-height:100vh;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:40px 6vw;position:relative}
.enso{width:min(48vw,460px);grid-column:1;justify-self:end}.enso path{fill:none;stroke:#1a1a1a;stroke-width:14;stroke-linecap:round;stroke-dasharray:520;stroke-dashoffset:520}
.js .enso path{animation:en 2.6s .3s cubic-bezier(.6,0,.3,1) forwards}@keyframes en{to{stroke-dashoffset:0}}html.thumb .enso path,html:not(.js) .enso path{stroke-dashoffset:0}
.vt{grid-column:2;writing-mode:vertical-rl;padding:0 4vw}h1{font:600 clamp(2.6rem,7vw,5.2rem)/1.1 'Shippori Mincho',serif;margin:0;letter-spacing:.2em}
.seal{grid-column:3;justify-self:start;align-self:end;width:72px;height:72px;background:#b7282e;color:#f5f0e6;display:grid;place-items:center;font:600 1.6rem 'Shippori Mincho';border-radius:6px;transform:rotate(-6deg)}
.js .seal{animation:se .5s 2.8s both cubic-bezier(.3,1.8,.5,1)}@keyframes se{from{transform:scale(3) rotate(-6deg);opacity:0}}
.t{position:absolute;bottom:8vh;left:0;right:0;text-align:center;letter-spacing:.3em;color:#555;font-size:14px}
section{max-width:960px;margin:auto;padding:80px 24px}
.haiku p{font:500 clamp(1.3rem,2.6vw,1.9rem)/1.8 'Shippori Mincho';text-align:center;margin:0}
h2{font:600 1.6rem 'Shippori Mincho';margin:0 0 40px;display:flex;align-items:center;gap:16px}h2 span{font-size:3rem;color:#b7282e}
.st{display:grid;grid-template-columns:80px 1fr;gap:30px;padding:30px 0;position:relative}
.brush{position:absolute;left:0;right:0;bottom:0;height:10px;background:#1a1a1a;border-radius:50% 10% 40% 20%;transform-origin:left;transition:transform 1.4s cubic-bezier(.6,0,.3,1);opacity:.85;clip-path:polygon(0 30%,4% 0,40% 20%,80% 5%,100% 50%,85% 100%,40% 80%,5% 100%)}
.js .st:not(.in) .brush{transform:scaleX(0)}
.yr{font:600 1.4rem 'Shippori Mincho';writing-mode:vertical-rl;color:#b7282e}.st h3{font:600 1.5rem 'Shippori Mincho';margin:0}.st b{font-weight:400;color:#666}.st p{margin:6px 0}
.sk{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:30px;text-align:center}
.s svg{width:110px;transform:rotate(-90deg)}.s circle{fill:none;stroke:#1a1a1a;stroke-width:6;stroke-linecap:round;stroke-dasharray:251;stroke-dashoffset:calc(251 - 2.51 * var(--v));transition:stroke-dashoffset 2s cubic-bezier(.6,0,.3,1)}
.js .s:not(.in) circle{stroke-dashoffset:251}.s b{display:block;font-weight:500}.s small{color:#b7282e;font:600 1.1rem 'Shippori Mincho'}
.two{display:grid;grid-template-columns:1fr 1fr;gap:50px}.two h2{margin-bottom:20px}
.two a{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #1a1a1a22;text-decoration:none;overflow-wrap:anywhere;transition:.4s}.two a:hover{color:#b7282e;padding-left:12px}.int{color:#666}
.js [data-r]{transition:opacity 1.4s,filter 1.4s}.js [data-r]:not(.in){opacity:0;filter:blur(6px)}
@media(max-width:760px){.hero{grid-template-columns:1fr;justify-items:center;gap:20px}.enso,.vt,.seal{grid-column:1;justify-self:center}.vt{writing-mode:horizontal-tb;text-align:center}.seal{align-self:center}.two{grid-template-columns:1fr}.t{position:static}}
"""
    js = r"""
var c=$('#sk'),x=c.getContext('2d'),P=[];function rs(){c.width=innerWidth;c.height=innerHeight}rs();addEventListener('resize',rs);
for(var i=0;i<26;i++)P.push({x:Math.random()*2000,y:Math.random()*1200,r:Math.random()*6,s:5+Math.random()*6,v:.4+Math.random()*.8,w:Math.random()*6});
loop(function(t){x.clearRect(0,0,c.width,c.height);P.forEach(function(p){p.y+=p.v;p.r+=.01;if(p.y>c.height+20){p.y=-20;p.x=Math.random()*c.width}var px=(p.x+Math.sin(t*.6+p.w)*40)%c.width;x.save();x.translate(px,p.y);x.rotate(p.r);x.fillStyle='rgba(232,150,170,.75)';
for(var k=0;k<5;k++){x.rotate(1.2566);x.beginPath();x.ellipse(0,p.s*.7,p.s*.45,p.s*.75,0,0,7);x.fill()}x.restore()})});
"""
    return dict(title="Zen Ink", fonts=["Shippori Mincho:wght@500;600", "Zen Kaku Gothic New:wght@400;500"], vars={}, css=css, body=body, js=js)


# 58 ─────────────────────────────────────────── Engineering blueprint
def c58(p):
    X = ex(p)
    body = f"""<div class="paper"><div class="tb"><div><small>PROJECT</small><b>{e(p['name'].upper())}</b></div><div><small>DRAWING</small><b>CURRICULUM VITAE</b></div><div><small>SCALE</small><b>1:1</b></div><div><small>REV</small><b>{yrs(p)}.0</b></div><div><small>SHEET</small><b>1 OF 1</b></div></div>
<header class="hero"><svg class="dwg" viewBox="0 0 600 340"><g class="ln"><rect x="80" y="60" width="440" height="220" rx="10"/><circle cx="190" cy="170" r="70"/><circle cx="190" cy="170" r="40"/><line x1="290" y1="110" x2="480" y2="110"/><line x1="290" y1="150" x2="440" y2="150"/><line x1="290" y1="190" x2="470" y2="190"/><line x1="290" y1="230" x2="400" y2="230"/>
<line x1="80" y1="310" x2="520" y2="310" class="dim"/><line x1="80" y1="300" x2="80" y2="320" class="dim"/><line x1="520" y1="300" x2="520" y2="320" class="dim"/><line x1="40" y1="60" x2="40" y2="280" class="dim"/></g>
<text x="300" y="330" class="lbl">{yrs(p)} YEARS EXPERIENCE</text><text x="20" y="175" class="lbl" transform="rotate(-90 20 175)">{len(X)} ROLES</text><text x="190" y="180" class="big">{ini(p)}</text></svg>
<div class="ti"><h1>{e(p['name'])}</h1><p>{e(p['title'])} · {e(p['location'])}</p><p class="note">NOTE 1: {e(p['summary'])}</p></div></header>
<section><h2 data-r>§1 — WORK HISTORY</h2>{''.join(f'<div class="part" data-r><div class="pn">PART {k+1:02d}</div><div class="pb"><h3>{e(x["co"])}</h3><b>{e(x["role"])} · {e(x["dates"])}</b>{"".join(f"<p><span>{chr(97+j)})</span> {e(q)}</p>" for j,q in enumerate(x["pts"]))}</div><svg class="cb" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40"/><line x1="10" y1="50" x2="90" y2="50"/><line x1="50" y1="10" x2="50" y2="90"/></svg></div>' for k,x in enumerate(X))}</section>
<section><h2 data-r>§2 — TOLERANCES (SKILLS)</h2><table class="tol">{''.join(f'<tr data-r><td>{e(n)}</td><td><div class="dm"><i style="--v:{v}%"></i></div></td><td>{v} ± {100-v if v<100 else 0}</td></tr>' for n,v in p['skills'])}</table></section>
<section class="two"><div data-r><h2>§3 — MATERIALS (EDUCATION)</h2>{''.join(f'<p>▸ <b>{e(x["deg"])}</b> — {e(x["sch"])} ({e(x["dates"])})</p>' for x in ed(p))}{''.join(f'<p>▸ CERT: {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div data-r><h2>§4 — CONTACT POINTS</h2>{''.join(f'<a href="{h}">⊕ {e(l)}</a>' for i,l,h in contacts(p))}<p class="note">SPECS: {' / '.join(e(n) for n,_ in p['languages'])} · {' / '.join(e(x) for x in p['interests'])}</p></div></section></div>"""
    css = r"""
body{background:#0d3b66;color:#e8f1ff;font:15px/1.6 'Roboto Mono',monospace;overflow-x:clip}
.paper{min-height:100vh;background:#1a4f8b;background-image:linear-gradient(#ffffff14 1px,transparent 1px),linear-gradient(90deg,#ffffff14 1px,transparent 1px),linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:100px 100px,100px 100px,20px 20px,20px 20px;border:2px solid #e8f1ff;margin:16px;padding:0 3vw 60px;position:relative}
.tb{display:grid;grid-template-columns:repeat(5,auto);border:2px solid #e8f1ff;border-top:0;margin:0 0 0 auto;width:max-content;max-width:100%}.tb div{border-right:1px solid #e8f1ff;padding:6px 14px;display:flex;flex-direction:column}.tb div:last-child{border:0}.tb small{font-size:10px;opacity:.7}
.hero{display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:center;min-height:80vh}
.dwg{width:100%}.ln *{fill:none;stroke:#e8f1ff;stroke-width:2;stroke-dasharray:1400;stroke-dashoffset:1400}.js .ln *{animation:dr 3s ease forwards}.ln *:nth-child(n+2){animation-delay:.3s}.ln .dim{stroke-width:1;stroke-dasharray:4 4;animation:none;stroke-dashoffset:0}
@keyframes dr{to{stroke-dashoffset:0}}html.thumb .ln *,html:not(.js) .ln *{stroke-dashoffset:0}
.lbl{fill:#e8f1ff;font:12px 'Roboto Mono';text-anchor:middle}.big{fill:#e8f1ff;font:700 40px 'Architects Daughter';text-anchor:middle}
h1{font:400 clamp(2.4rem,6vw,4.6rem)/1 'Architects Daughter',cursive;margin:0}.ti p{margin:.4em 0}.note{border:1px dashed #e8f1ff88;padding:10px 14px;font-size:14px}
h2{font:700 1.2rem 'Roboto Mono';border-bottom:2px solid #e8f1ff;padding-bottom:6px;margin:60px 0 24px;letter-spacing:.08em}
.part{display:grid;grid-template-columns:90px 1fr 80px;gap:20px;border:1px solid #e8f1ff88;padding:18px;margin-bottom:16px;position:relative;background:#ffffff08}
.part::before{content:"";position:absolute;left:-1px;top:-1px;width:14px;height:14px;border-left:3px solid #ffd166;border-top:3px solid #ffd166}
.pn{font:700 13px 'Roboto Mono';color:#ffd166}.pb h3{font:400 1.8rem 'Architects Daughter';margin:0}.pb b{font-weight:400;opacity:.85}.pb p{margin:4px 0}.pb span{color:#ffd166}
.cb{width:70px;animation:sp 12s linear infinite}.cb *{fill:none;stroke:#e8f1ff88;stroke-width:1.5}@keyframes sp{to{transform:rotate(1turn)}}
.tol{width:100%;border-collapse:collapse}.tol td{border:1px solid #e8f1ff66;padding:8px 12px}.tol td:first-child{width:30%}.tol td:last-child{width:120px;text-align:right;color:#ffd166}
.dm{position:relative;height:14px;border-left:2px solid #e8f1ff;border-right:2px solid #e8f1ff}.dm::before{content:"";position:absolute;left:0;right:0;top:6px;border-top:1px dashed #e8f1ff88}.dm i{position:absolute;left:0;top:2px;height:10px;width:var(--v);background:#ffd16699;border-right:2px solid #ffd166;transition:width 1.4s}
.js tr:not(.in) .dm i{width:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}.two a{display:block;padding:8px 0;border-bottom:1px dashed #e8f1ff66;text-decoration:none;overflow-wrap:anywhere}.two a:hover{color:#ffd166}
.js [data-r]{transition:opacity .8s,clip-path 1s}.js [data-r]:not(.in){opacity:0}
@media(max-width:760px){.hero,.two{grid-template-columns:1fr}.tb{grid-template-columns:repeat(2,1fr);width:100%}.part{grid-template-columns:1fr}.cb{display:none}.paper{margin:6px}}
"""
    return dict(title="Engineering Blueprint", fonts=["Architects Daughter", "Roboto Mono:wght@400;700"], vars={}, css=css, body=body, js="")


# 59 ─────────────────────────────────────────── Isometric city
def c59(p):
    X = ex(p)
    cols = ["#ff6b6b", "#4ecdc4", "#ffe66d", "#a29bfe", "#fd79a8", "#55efc4", "#74b9ff", "#fab1a0"]
    blds = "".join(f'<div class="bd" data-r="{k*90}" style="--h:{v*2}px;--c:{cols[k%8]};--x:{k%4};--y:{k//4}"><div class="tp"></div><div class="lf"></div><div class="rt"></div><span class="lb">{e(n)} · {v}</span></div>' for k, (n, v) in enumerate(p["skills"]))
    body = f"""<header class="hd"><h1>{e(p['name'])}</h1><p>{e(p['title'])} · building since {2026-yrs(p)} · {e(p['location'])}</p><p class="sm">{e(p['summary'])}</p></header>
<section class="cityw"><div class="city" id="city"><div class="ground"></div>{blds}<div class="car"></div></div><p class="cap">Skyline of skills · each tower's height is the proficiency</p></section>
<section class="dist"><h2 data-r>Districts I've built</h2><div class="ds">{''.join(f'<div class="d" data-r style="--c:{cols[(k*3)%8]}"><div class="cube"><i></i><i></i><i></i></div><div><small>{e(x["dates"])}</small><h3>{e(x["co"])}</h3><b>{e(x["role"])} · {e(x["loc"])}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></div></div>' for k,x in enumerate(X))}</div></section>
<section class="two"><div class="pl" data-r><h2>Foundations</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>🏗 {e(a)} ({b})</p>' for a,b in p['certs'])}</div>
<div class="pl" data-r><h2>City hall</h2>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<p>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></div></section>"""
    css = r"""
body{background:#dfe6e9;color:#2d3436;font:16px/1.55 'Chivo',sans-serif;overflow-x:clip}
.hd{text-align:center;padding:70px 20px 0}h1{font:900 clamp(2.6rem,7vw,5.6rem)/1 'Chivo';margin:0;letter-spacing:-.03em}.hd p{margin:.4em 0}.sm{max-width:640px;margin:auto!important;color:#636e72}
.cityw{display:grid;place-items:center;padding:40px 0 20px}
.city{position:relative;width:520px;height:520px;transform:rotateX(55deg) rotateZ(-45deg);transform-style:preserve-3d;margin:40px 0 -60px}
.ground{position:absolute;inset:0;background:#b2bec3;background-image:linear-gradient(#dfe6e955 2px,transparent 2px),linear-gradient(90deg,#dfe6e955 2px,transparent 2px);background-size:130px 130px;box-shadow:20px 20px 0 #95a5a6}
.bd{position:absolute;left:calc(var(--x) * 130px + 25px);top:calc(var(--y) * 130px + 25px + 130px);width:80px;height:80px;transform-style:preserve-3d}
.bd>div{position:absolute;transition:transform 1.2s cubic-bezier(.3,1.3,.5,1)}
.tp{width:80px;height:80px;background:var(--c);transform:translateZ(var(--h));filter:brightness(1.1)}
.lf{width:80px;height:var(--h);background:var(--c);filter:brightness(.8);transform-origin:top;transform:rotateX(-90deg) translateY(calc(-1 * var(--h))) ;top:80px;background-image:repeating-linear-gradient(90deg,transparent 0 10px,#fff5 10px 18px),repeating-linear-gradient(transparent 0 12px,#0001 12px 20px)}
.rt{width:var(--h);height:80px;background:var(--c);filter:brightness(.65);transform-origin:left;transform:rotateY(90deg) translateX(calc(-1 * var(--h)));left:80px;background-image:repeating-linear-gradient(transparent 0 10px,#fff4 10px 18px)}
.js .bd:not(.in) .tp{transform:translateZ(0)}.js .bd:not(.in) .lf{transform:rotateX(-90deg) translateY(0);height:0}.js .bd:not(.in) .rt{transform:rotateY(90deg);width:0}
.lb{position:absolute;left:0;top:0;transform:translateZ(calc(var(--h) + 10px)) rotateZ(45deg) rotateX(-55deg);transform-origin:left bottom;white-space:nowrap;font:700 12px 'Chivo';background:#2d3436;color:#fff;padding:2px 8px;border-radius:10px}
.car{position:absolute;width:20px;height:12px;background:#d63031;left:0;top:118px;animation:dv 8s linear infinite;transform:translateZ(6px)}@keyframes dv{to{left:500px}}
.cap{color:#636e72;font-size:14px;margin-top:80px}
.dist,.two{max-width:1100px;margin:auto;padding:60px 20px}h2{font:900 2rem 'Chivo';margin:0 0 24px}
.ds{display:grid;gap:20px}.d{display:grid;grid-template-columns:100px 1fr;gap:24px;background:#fff;border-radius:18px;padding:22px;box-shadow:0 14px 30px -14px #2d343655}
.cube{position:relative;width:70px;height:70px;transform:rotateX(-30deg) rotateY(45deg);transform-style:preserve-3d;margin:14px;animation:cs 8s linear infinite}@keyframes cs{to{transform:rotateX(-30deg) rotateY(405deg)}}
.cube i{position:absolute;inset:0;background:var(--c)}.cube i:nth-child(1){transform:translateZ(35px)}.cube i:nth-child(2){transform:rotateY(90deg) translateZ(35px);filter:brightness(.8)}.cube i:nth-child(3){transform:rotateX(90deg) translateZ(35px);filter:brightness(1.15)}
.d small{color:#636e72}.d h3{margin:0;font:900 1.5rem 'Chivo'}.d b{font-weight:400;color:#636e72}.d ul{padding-left:18px;margin:6px 0 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}.pl{background:#2d3436;color:#dfe6e9;border-radius:18px;padding:24px}.pl h2{color:#ffe66d}
.pl a{display:flex;gap:10px;align-items:center;padding:8px 0;text-decoration:none;border-bottom:1px solid #ffffff22;overflow-wrap:anywhere}.pl a:hover{color:#4ecdc4}
.js [data-r]:not(.bd){transition:opacity .7s,transform .7s}.js [data-r]:not(.bd):not(.in){opacity:0;transform:translateY(30px)}
@media(max-width:700px){.city{transform:rotateX(55deg) rotateZ(-45deg) scale(.6);margin:-60px 0 -160px}.two{grid-template-columns:1fr}.d{grid-template-columns:1fr}.cap{margin-top:40px}}
"""
    return dict(title="Isometric City", fonts=["Chivo:wght@400;700;900"], vars={}, css=css, body=body, js="")


# 60 ─────────────────────────────────────────── Layered paper-cut parallax
def c60(p):
    X = ex(p)
    layers = "".join(f'<div class="ly l{k}" data-sp="{.08*k+.05}"></div>' for k in range(5))
    body = f"""<header class="scene">{layers}<div class="moon"></div><div class="tt"><h1>{e(p['name'])}</h1><p>{e(p['title'])} · {e(p['location'])}</p></div></header>
<main><section class="cut" data-r><h2>Once upon a career…</h2><p class="lead">{e(p['summary'])}</p></section>
{''.join(f'<section class="cut ch" data-r style="--c:{["#ff9a8b","#8ec5fc","#a1e3b5","#ffd28e"][k%4]}"><div class="tag">Chapter {k+1}</div><h2>{e(x["role"])}</h2><b>{e(x["co"])} · {e(x["loc"])} · {e(x["dates"])}</b><ul>{"".join(f"<li>{e(q)}</li>" for q in x["pts"])}</ul></section>' for k,x in enumerate(X))}
<section class="cut" data-r><h2>Tools in the satchel</h2><div class="tg">{''.join(f'<span style="--v:{v}"><i></i>{e(n)}</span>' for n,v in p['skills'])}</div></section>
<section class="cut two" data-r><div><h2>Lessons</h2>{''.join(f'<p><b>{e(x["deg"])}</b><br>{e(x["sch"])} · {e(x["dates"])}</p>' for x in ed(p))}{''.join(f'<p>✂ {e(a)} ({b})</p>' for a,b in p['certs'])}</div><div><h2>Letters welcome</h2>{''.join(f'<a href="{h}">{ic(i,16)} {e(l)}</a>' for i,l,h in contacts(p))}<p>{' · '.join(e(n) for n,_ in p['languages'])} · {' · '.join(e(x) for x in p['interests'])}</p></div></section></main>"""
    css = r"""
body{background:#2b2d42;color:#2b2d42;font:17px/1.6 'Commissioner',sans-serif;overflow-x:clip}
.scene{position:relative;height:100vh;min-height:600px;overflow:hidden;background:linear-gradient(#ffcdb2,#ffb4a2 40%,#e5989b)}
.moon{position:absolute;left:62%;top:14%;width:120px;height:120px;border-radius:50%;background:#fff5e1;box-shadow:0 0 60px #fff5e1}
.ly{position:absolute;left:-5%;right:-5%;bottom:0;filter:drop-shadow(0 -8px 10px #0003);will-change:transform}
.l0{height:70%;background:#e5989b;clip-path:polygon(0 40%,10% 25%,22% 38%,35% 15%,48% 35%,60% 20%,72% 40%,85% 18%,100% 35%,100% 100%,0 100%)}
.l1{height:55%;background:#b5838d;clip-path:polygon(0 50%,12% 30%,25% 48%,40% 28%,55% 50%,68% 32%,82% 52%,100% 30%,100% 100%,0 100%)}
.l2{height:42%;background:#6d6875;clip-path:polygon(0 40%,8% 55%,20% 30%,33% 52%,46% 36%,58% 58%,70% 38%,84% 56%,100% 40%,100% 100%,0 100%)}
.l3{height:30%;background:#4a4e69;clip-path:polygon(0 50%,15% 35%,30% 55%,45% 40%,60% 60%,75% 42%,90% 58%,100% 45%,100% 100%,0 100%)}
.l4{height:18%;background:#2b2d42;clip-path:polygon(0 60%,5% 40%,7% 60%,20% 50%,35% 70%,50% 45%,52% 25%,54% 45%,70% 60%,85% 40%,100% 55%,100% 100%,0 100%)}
.tt{position:absolute;left:0;right:0;top:22%;text-align:center;color:#2b2d42}
h1{font:700 clamp(3rem,9vw,7rem)/.95 'Fraunces',serif;margin:0;font-style:italic;text-shadow:0 3px 0 #fff8}
.tt p{font-weight:600;letter-spacing:.1em}
main{position:relative;max-width:900px;margin:-6vh auto 0;padding:0 20px 80px;z-index:2}
.cut{background:#fdf6ec;border-radius:8px;padding:34px 38px;margin-bottom:34px;position:relative;box-shadow:0 1px 0 #fff inset,0 6px 0 #d8cbb8,0 14px 30px #0005}
.cut::before{content:"";position:absolute;inset:8px;border:2px dashed #2b2d4222;border-radius:4px;pointer-events:none}
.ch{background:var(--c)}.ch::after{content:"";position:absolute;right:-12px;top:30px;width:40px;height:60px;background:inherit;clip-path:polygon(0 0,100% 50%,0 100%);filter:brightness(.92)}
.tag{display:inline-block;background:#2b2d42;color:#fdf6ec;padding:2px 12px;border-radius:20px;font-size:13px;font-weight:700}
h2{font:700 clamp(1.6rem,3.4vw,2.4rem)/1.1 'Fraunces';margin:.2em 0}.lead{font-size:1.2rem}.ch ul{padding-left:20px}
.tg{display:flex;flex-wrap:wrap;gap:12px}.tg span{position:relative;padding:10px 16px;background:#fff;border-radius:6px;box-shadow:0 4px 0 #d8cbb8;font-weight:600;overflow:hidden}.tg i{position:absolute;left:0;bottom:0;height:4px;width:calc(var(--v)*1%);background:#e5989b}
.two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.two a{display:flex;gap:10px;align-items:center;padding:8px 0;text-decoration:none;font-weight:600;overflow-wrap:anywhere}.two a:hover{color:#b5838d}
.js [data-r]{transition:opacity .8s,transform .8s cubic-bezier(.3,1.3,.5,1)}.js [data-r]:not(.in){opacity:0;transform:translateY(80px) rotate(-3deg)}
@media(max-width:700px){.two{grid-template-columns:1fr}.cut{padding:26px 22px}}
"""
    js = r"""
var L=$$('.ly');function up(){var y=scrollY;L.forEach(function(l){l.style.transform='translateY('+(y*+l.dataset.sp)+'px)'});$('.moon').style.transform='translateY('+y*.5+'px)';$('.tt').style.transform='translateY('+y*.35+'px)'}
addEventListener('scroll',up);if(!CALM){addEventListener('pointermove',function(ev){var dx=(ev.clientX/innerWidth-.5);L.forEach(function(l,i){l.style.marginLeft=(dx*i*-12)+'px'})})}
"""
    return dict(title="Paper Cut Layers", fonts=["Fraunces:ital,wght@0,700;1,700", "Commissioner:wght@400;600;700"], vars={}, css=css, body=body, js=js)


CONCEPTS = [c51, c52, c53, c54, c55, c56, c57, c58, c59, c60]
