"""Profile (10), education (8), extras (6) and contact (15) presentations."""
from v4_core import e, ic, avatar, robot_svg, initials, years


def stats(p):
    return [(years(p), "+", "years experience"), (len(p["experience"]), "", "companies"),
            (len(p["skills"]), "", "core skills"), (len(p["certs"]) + len(p["education"]), "", "credentials")]


# ======================================================================= PROFILE
def p0(p, c):  # whoami terminal
    lines = [("c", "$ whoami"), ("o", p["name"]), ("c", "$ cat role.txt"), ("o", p["title"]),
             ("c", "$ cat about.md"), ("o", p["summary"]), ("c", "$ echo $LOCATION"), ("o", p["location"])]
    h = "".join(f'<div class="p0-{t}" data-t="{e(s)}">{e(s)}</div>' for t, s in lines)
    css = """.p0{background:#0a0c10!important;color:#e7ecf5;font:500 .95rem/1.7 var(--mono);padding:22px 24px!important}
.p0-c{color:var(--a1)}.p0-o{color:#c9d4e6;margin-bottom:6px;white-space:pre-wrap}.p0 .cur::after{content:"▋";color:var(--a1);animation:p0 1s steps(1) infinite}@keyframes p0{50%{opacity:0}}"""
    js = """(function(){var b=$('.p0');if(!b||THUMB)return;var ls=$$('div',b);ls.forEach(function(l){l.textContent=''});
onView(b,function(){typeSeq(ls,14)})})();"""
    return f'<div class="p0 cd">{h}</div>', css, js


def p1(p, c):  # stats counters + summary words
    st = "".join(f'<div class="p1-s"><b data-n="{n}" data-s="{s}">{n}{s}</b><span>{lab}</span></div>' for n, s, lab in stats(p))
    words = " ".join(f'<span style="--w:{k}">{e(w)}</span>' for k, w in enumerate(p["summary"].split()))
    css = """.p1-sum{font:600 clamp(1.3rem,2.6vw,2rem)/1.4 var(--hd);margin:0 0 34px}.p1-sum span{display:inline-block;transition:opacity .5s calc(var(--w)*.03s),transform .5s calc(var(--w)*.03s)}
.js .p1:not(.in) .p1-sum span{opacity:.08;transform:translateY(8px)}
.p1-g{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.p1-s{padding:20px;border-top:4px solid var(--a1)}.p1-s:nth-child(2){border-color:var(--a2)}.p1-s:nth-child(3){border-color:var(--a3)}
.p1-s b{display:block;font:800 clamp(2.2rem,5vw,3.4rem)/1 var(--hd)}.p1-s span{color:var(--mu);font-size:.9rem}@media(max-width:640px){.p1-g{grid-template-columns:1fr 1fr}}"""
    js = """(function(){var b=$('.p1');if(!b)return;onView(b,function(){b.classList.add('in');$$('.p1-s b',b).forEach(count)})})();"""
    return f'<div class="p1"><p class="p1-sum">{words}</p><div class="p1-g">{st}</div></div>', css, js


def p2(p, c):  # passport / ID card
    last, first = p["name"].split()[-1].upper(), p["name"].split()[0].upper()
    mrz = f"P&lt;CV&lt;{last}&lt;&lt;{first}".ljust(44, "<").replace("<", "&lt;")
    langs = ", ".join(l for l, _ in p["languages"])
    css = """.p2{display:grid;grid-template-columns:200px 1fr;gap:26px;padding:26px 28px 18px!important;position:relative;overflow:hidden;max-width:820px;margin:0 auto}
.p2::before{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,color-mix(in srgb,var(--a2) 30%,transparent) 45%,color-mix(in srgb,var(--a3) 30%,transparent) 55%,transparent 70%);background-size:250% 100%;animation:p2h 6s linear infinite;pointer-events:none}
@keyframes p2h{from{background-position:120% 0}to{background-position:-120% 0}}
.p2-ph{border-radius:12px;overflow:hidden;border:3px solid var(--a1);aspect-ratio:5/6}.p2-ph svg{width:100%;height:100%;display:block}
.p2-hd{grid-column:1/-1;display:flex;justify-content:space-between;font:700 .75rem var(--mono);letter-spacing:.2em;color:var(--a1);border-bottom:2px solid var(--ln);padding-bottom:10px}
.p2-f{display:grid;grid-template-columns:1fr 1fr;gap:10px 20px;align-content:start}.p2-f small{display:block;font:600 .65rem var(--mono);letter-spacing:.16em;color:var(--mu);text-transform:uppercase}
.p2-f b{font-weight:700}.p2-f .w{grid-column:1/-1}.p2-f p{margin:0;color:var(--ink);font-size:.95rem}
.p2-mrz{grid-column:1/-1;font:600 .95rem var(--mono);letter-spacing:.12em;word-break:break-all;color:var(--mu);border-top:2px solid var(--ln);padding-top:10px}
@media(max-width:640px){.p2{grid-template-columns:1fr}.p2-ph{max-width:180px}}"""
    return (f'<div class="p2 cd"><div class="p2-hd"><span>CAREER PASSPORT</span><span>№ {abs(hash(p["name"])) % 10 ** 8:08d}</span></div><div class="p2-ph">{avatar(c["pi"], "pav")}</div>'
            f'<div class="p2-f"><div><small>Surname</small><b>{e(p["name"].split()[-1])}</b></div><div><small>Given name</small><b>{e(p["name"].split()[0])}</b></div>'
            f'<div><small>Occupation</small><b>{e(p["title"])}</b></div><div><small>Based in</small><b>{e(p["location"])}</b></div>'
            f'<div><small>Languages</small><b>{e(langs)}</b></div><div><small>Experience</small><b>{years(p)}+ years</b></div>'
            f'<div class="w"><small>Statement</small><p>{e(p["summary"])}</p></div></div><div class="p2-mrz">{mrz}<br>{"&lt;" * 12}{years(p):02d}CV2026&lt;&lt;&lt;</div></div>'), css, ""


def p3(p, c):  # huge quote with highlighter sweep
    words = p["summary"].split()
    hl = {3, 4, 5} if len(words) > 8 else set()
    out = []
    for k, w in enumerate(words):
        out.append(f'<mark>{e(w)}</mark>' if k in hl or (len(words) > 14 and k in (len(words) - 3, len(words) - 2)) else e(w))
    css = """.p3{position:relative;padding:20px 0 0 70px}.p3::before{content:"“";position:absolute;left:-6px;top:-40px;font:800 11rem/1 var(--hd);color:var(--a1);opacity:.9}
.p3 q{display:block;quotes:none;font:700 clamp(1.5rem,3.4vw,2.6rem)/1.3 var(--hd)}
.p3 mark{color:inherit;background:linear-gradient(var(--a2),var(--a2)) 0 88%/0% 38% no-repeat;transition:background-size 1s cubic-bezier(.6,0,.2,1) .4s;padding:0 2px}
.p3.in mark,.thumb .p3 mark{background-size:100% 38%}.p3 cite{display:block;margin-top:20px;font-style:normal;color:var(--mu)}.p3 cite b{color:var(--ink)}"""
    js = """(function(){var b=$('.p3');if(b)onView(b,function(){b.classList.add('in')})})();"""
    return f'<blockquote class="p3"><q>{" ".join(out)}</q><cite>— <b>{e(p["name"])}</b>, {e(p["title"])} · {e(p["location"])}</cite></blockquote>', css, js


def p4(p, c):  # robot speech bubble
    css = """.p4{display:flex;gap:22px;align-items:flex-start}.p4 .bot{flex:none;width:110px;height:122px;animation:p4b 3s ease-in-out infinite}
.p4-b{position:relative;flex:1;padding:22px 26px!important}.p4-b::before{content:"";position:absolute;left:-12px;top:30px;border:12px solid transparent;border-left:0;border-right-color:var(--a1)}
.p4-b{border-left:4px solid var(--a1)!important}.p4-tag{display:inline-block;padding:3px 10px;border-radius:99px;background:var(--a2);color:var(--on);font:700 .7rem var(--mono);letter-spacing:.14em;margin-bottom:8px}
.p4-t{font-size:1.15rem;line-height:1.6;margin:0;min-height:5em}.p4-t.ty::after{content:"";display:inline-block;width:2px;height:1em;background:var(--a1);margin-left:2px;vertical-align:-.15em;animation:p0 1s steps(1) infinite}
@keyframes p0{50%{opacity:0}}@keyframes p4b{50%{transform:translateY(-8px)}}@media(max-width:560px){.p4{flex-direction:column}}"""
    js = """(function(){var t=$('.p4-t');if(!t||THUMB)return;var s=t.textContent;t.textContent='';onView(t,function(){t.classList.add('ty');typeText(t,s,16,function(){t.classList.remove('ty')})})})();"""
    return (f'<div class="p4">{robot_svg()}<div class="p4-b cd"><span class="p4-tag">BOT INTRO · {e(p["name"].split()[0].upper())}</span>'
            f'<p class="p4-t">Hi! I\'m the guide bot. {e(p["name"])} is a {e(p["title"])} based in {e(p["location"])}. {e(p["summary"])}</p></div></div>'), css, js


def p5(p, c):  # JSON object
    def kv(k, v, cls="s"):
        return f'  <span class="p5-k">"{k}"</span>: <span class="p5-{cls}">{v}</span>,'
    rows = [kv("name", f'"{e(p["name"])}"'), kv("role", f'"{e(p["title"])}"'), kv("location", f'"{e(p["location"])}"'),
            kv("yearsExperience", str(years(p)), "n"), kv("openToWork", "true", "b"),
            kv("languages", "[" + ", ".join(f'"{e(l)}"' for l, _ in p["languages"]) + "]"),
            kv("about", f'"{e(p["summary"])}"')]
    body = "\n".join(rows).rstrip(",")
    css = """.p5{font:500 .95rem/1.75 var(--mono);padding:22px 24px!important;white-space:pre-wrap;overflow-x:auto}
.p5-k{color:var(--a1)}.p5-s{color:var(--a2)}.p5-n,.p5-b{color:var(--a3);font-weight:700}.p5-c{color:var(--mu);font-style:italic}.p5 .kw{color:var(--a1);font-weight:700}
.p5 .ln{display:inline-block;width:2.4em;color:var(--mu);opacity:.5;user-select:none}"""
    return f'<pre class="p5 cd"><span class="p5-c">// profile.json — the short version</span>\n<span class="kw">const</span> me = {{\n{body}\n}};</pre>', css, ""


def p6(p, c):  # polaroid + note
    css = """.p6{display:grid;grid-template-columns:300px 1fr;gap:40px;align-items:center}
.p6-pol{background:#fff;padding:14px 14px 50px;box-shadow:0 20px 34px -14px #0008;rotate:-4deg;transition:rotate .4s;position:relative}
.p6-pol:hover{rotate:1deg}.p6-pol svg{display:block;width:100%;aspect-ratio:5/6}.p6-pol figcaption{position:absolute;bottom:12px;left:0;right:0;text-align:center;color:#333;font:700 1.2rem var(--hd)}
.p6-pol::before{content:"";position:absolute;top:-14px;left:50%;width:110px;height:30px;translate:-50% 0;background:color-mix(in srgb,var(--a2) 55%,#fff8);rotate:3deg}
.p6-n{padding:28px 30px!important;font-size:1.15rem;line-height:1.7}.p6-n h3{font:800 2rem var(--hd);margin:0 0 6px}.p6-n .rl{color:var(--a1);font-weight:700;margin-bottom:12px}
@media(max-width:700px){.p6{grid-template-columns:1fr}.p6-pol{max-width:280px;margin:auto}}"""
    return (f'<div class="p6"><figure class="p6-pol">{avatar(c["pi"], "pav")}<figcaption>hi, I\'m {e(p["name"].split()[0])}!</figcaption></figure>'
            f'<div class="p6-n cd"><h3>{e(p["name"])}</h3><div class="rl">{e(p["title"])} · {e(p["location"])}</div><p>{e(p["summary"])}</p></div></div>'), css, ""


def p7(p, c):  # spec sheet
    rows = [("Model", p["name"]), ("Class", p["title"]), ("Location", p["location"]), ("Uptime", f"{years(p)}+ years in production"),
            ("Languages", ", ".join(f"{l} ({'●' * v}{'○' * (5 - v)})" for l, v in p["languages"])),
            ("Top modules", ", ".join(n for n, _ in p["skills"][:4])), ("Firmware notes", p["summary"])]
    tr = "".join(f'<tr class="rv" style="--j:{k}"><th>{e(a)}</th><td>{e(b)}</td></tr>' for k, (a, b) in enumerate(rows))
    css = """.p7{padding:0!important;overflow:hidden}.p7-h{display:flex;justify-content:space-between;padding:14px 20px;background:var(--a1);color:var(--on);font:700 .8rem var(--mono);letter-spacing:.16em}
.p7 table{width:100%;border-collapse:collapse}.p7 th,.p7 td{padding:13px 20px;border-bottom:1px solid var(--ln);text-align:left;vertical-align:top}
.p7 th{width:180px;font:700 .75rem var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}.p7 tr:hover td{background:color-mix(in srgb,var(--a1) 8%,transparent)}"""
    return f'<div class="p7 cd"><div class="p7-h"><span>TECHNICAL SPECIFICATIONS</span><span>REV. {years(p)}.0</span></div><table>{tr}</table></div>', css, ""


def p8(p, c):  # magazine drop cap
    s = p["summary"]
    css = """.p8{columns:2 280px;column-gap:40px;font-size:1.12rem;line-height:1.75}.p8 p{margin:0 0 14px}
.p8 p:first-child::first-letter{float:left;font:800 5.4rem/.8 var(--hd);color:var(--a1);margin:6px 12px 0 0}
.p8 aside{break-inside:avoid;margin:10px 0;padding:16px 0;border-block:3px solid var(--ink);font:700 1.5rem/1.3 var(--hd);color:var(--a2)}
.p8-k{font:700 .75rem var(--mono);letter-spacing:.2em;color:var(--mu);margin-bottom:10px}"""
    return (f'<div class="p8-k">THE PROFILE · ISSUE {years(p):02d}</div><div class="p8"><p>{e(s)}</p><aside>“{e(p["title"])}, {years(p)}+ years, based in {e(p["location"])}.”</aside>'
            f'<p>Away from work: {e(", ".join(p["interests"]).lower())}. Speaks {e(", ".join(l for l, _ in p["languages"]))}.</p></div>'), css, ""


def p9(p, c):  # profile card with ring
    y = years(p)
    langs = "".join(f'<li>{e(l)}<span>{"".join("<i class=on></i>" if k < v else "<i></i>" for k in range(5))}</span></li>' for l, v in p["languages"])
    css = """.p9{display:grid;grid-template-columns:auto 1fr auto;gap:30px;align-items:center;padding:28px!important}
.p9-r{position:relative;width:170px;aspect-ratio:1;border-radius:50%;background:conic-gradient(var(--a1) calc(var(--p9v)*1%),color-mix(in srgb,var(--ink) 10%,transparent) 0);display:grid;place-items:center;animation:p9 1.6s cubic-bezier(.3,1.2,.5,1) both}
.p9-r::before{content:"";position:absolute;inset:12px;border-radius:50%;background:var(--sf)}.p9-r div{position:relative;text-align:center}.p9-r b{font:800 3rem/1 var(--hd);display:block}.p9-r span{font-size:.8rem;color:var(--mu)}
@property --p9v{syntax:"<number>";inherits:true;initial-value:0}@keyframes p9{from{--p9v:0}}
.p9 h3{font:800 1.8rem var(--hd);margin:0}.p9 .t{color:var(--a1);font-weight:700;margin:2px 0 10px}.p9 p{margin:0;color:var(--mu)}
.p9 ul{list-style:none;margin:0;padding:0;min-width:180px}.p9 li{display:flex;justify-content:space-between;gap:10px;padding:5px 0;font-weight:600}
.p9 li i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-left:3px;background:color-mix(in srgb,var(--ink) 15%,transparent)}.p9 li i.on{background:var(--a2)}
@media(max-width:760px){.p9{grid-template-columns:1fr;justify-items:start}}"""
    return (f'<div class="p9 cd"><div class="p9-r" style="--p9v:{min(100, y * 10)}"><div><b>{y}+</b><span>years</span></div></div>'
            f'<div><h3>{e(p["name"])}</h3><div class="t">{e(p["title"])}</div><p>{e(p["summary"])}</p></div><ul>{langs}</ul></div>'), css, ""


PROFILE = [p0, p1, p2, p3, p4, p5, p6, p7, p8, p9]
PROFILE_NAMES = ["whoami terminal", "Word reveal + counters", "Career passport", "Highlighted quote", "Robot intro",
                 "JSON object", "Polaroid", "Spec sheet", "Magazine drop cap", "Experience ring"]


# ======================================================================= EDUCATION + CERTS
def d0(p, c):
    ed = "".join(f'<div class="d0 cd hov rv" style="--j:{k}">{ic("cap", "d0-i")}<b>{e(a)}</b><span>{e(b)}</span><small>{e(cc)} · {e(d)}</small></div>' for k, (a, b, cc, d) in enumerate(p["education"]))
    ce = "".join(f'<div class="d0 cd hov rv" style="--j:{k + 2}">{ic("award", "d0-i")}<b>{e(a)}</b><small>Certified {e(b)}</small></div>' for k, (a, b) in enumerate(p["certs"]))
    css = """.d0w{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}.d0{padding:22px;display:flex;flex-direction:column;gap:4px}
.d0-i{width:42px;height:42px;padding:8px;border-radius:12px;background:var(--a1);stroke:var(--on);fill:none;stroke-width:1.8;margin-bottom:8px;animation:d0 2.4s ease-in-out infinite}
.d0 b{font:700 1.05rem/1.25 var(--hd)}.d0 span{color:var(--a1);font-weight:600}.d0 small{color:var(--mu)}@keyframes d0{50%{rotate:-8deg}}"""
    return f'<div class="d0w">{ed}{ce}</div>', css, ""


def d1(p, c):  # achievements unlocked
    items = [(a, f"{b} · {cc}", "cap") for a, b, cc, d in p["education"]] + [(a, f"Unlocked {b}", "award") for a, b in p["certs"]]
    rows = "".join(f'<div class="d1 rv" style="--j:{k}"><div class="d1-i">{ic(icn)}</div><div><small>ACHIEVEMENT UNLOCKED</small><b>{e(a)}</b><span>{e(b)}</span></div><em>+{(k + 2) * 250} XP</em></div>' for k, (a, b, icn) in enumerate(items))
    css = """.d1w{display:grid;gap:12px;max-width:760px}.d1{display:flex;align-items:center;gap:16px;padding:14px 18px;border-radius:60px;background:linear-gradient(90deg,#15161e,#262838);color:#fff;box-shadow:0 10px 24px -12px #000a;transition:transform .6s cubic-bezier(.3,1.4,.5,1) calc(var(--j)*.12s),opacity .5s calc(var(--j)*.12s)}
.js .d1:not(.in){transform:translateX(-60px);opacity:0}.d1-i{flex:none;width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,#ffd86b,#e09a1d);box-shadow:0 0 18px #ffbf3a}
.d1-i .ic{width:28px;fill:none;stroke:#3a2400;stroke-width:2}.d1 small{display:block;font:700 .65rem var(--mono);letter-spacing:.2em;color:#ffcf5a}.d1 b{display:block}.d1 span{font-size:.85rem;color:#bbc}
.d1 em{margin-left:auto;font:700 .85rem var(--mono);font-style:normal;color:#8ef0d0;white-space:nowrap}"""
    return f'<div class="d1w">{rows}</div>', css, ""


def d2(p, c):  # diploma scroll
    ed = "".join(f'<div class="d2-e"><b>{e(a)}</b><span>{e(b)} · {e(cc)}</span><em>{e(d)}</em></div>' for a, b, cc, d in p["education"])
    ce = "".join(f'<li>{e(a)} <span>({e(b)})</span></li>' for a, b in p["certs"])
    css = """.d2{position:relative;max-width:760px;margin:0 auto;padding:44px 50px;background:linear-gradient(#f6edd6,#efe0bb);color:#3b2b14;border:2px solid #c9a96a;outline:8px double #c9a96a;outline-offset:-18px;text-align:center;box-shadow:0 20px 40px -20px #000a}
.d2 h3{font:400 2.2rem var(--hd);margin:0 0 4px;color:#6b4a14}.d2 .sub{font:600 .75rem var(--mono);letter-spacing:.3em;color:#8a6a2d}
.d2-e{margin:18px 0}.d2-e b{display:block;font:700 1.3rem var(--hd)}.d2-e span{display:block}.d2-e em{font-size:.9rem;color:#7a5f30}
.d2 ul{list-style:none;padding:0;margin:14px 0 0;border-top:1px solid #c9a96a;padding-top:14px}.d2 li span{color:#7a5f30}
.d2-seal{position:absolute;right:34px;bottom:26px;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle,#d4413a,#9e1e1a);display:grid;place-items:center;color:#ffe4b0;font:800 .8rem var(--hd);box-shadow:0 0 0 5px #b8302a55;rotate:-12deg;animation:d2 6s ease-in-out infinite}
@keyframes d2{50%{rotate:8deg}}@media(max-width:600px){.d2{padding:36px 22px}.d2-seal{width:60px;height:60px;right:14px;bottom:14px}}"""
    return f'<div class="d2"><div class="sub">THIS CERTIFIES THAT</div><h3>{e(p["name"])}</h3><div class="sub">HAS EARNED</div>{ed}<ul>{ce}</ul><div class="d2-seal">SEAL</div></div>', css, ""


def d3(p, c):  # horizontal mini timeline
    items = [(d if d[:4].isdigit() else cc, a, b) for a, b, cc, d in p["education"]] + [(b, a, "Certification") for a, b in p["certs"]]
    items = [(cc, a, b) for a, b, cc, d in p["education"]] + [(b, a, "Certification") for a, b in p["certs"]]
    items.sort(key=lambda t: t[0][:4])
    li = "".join(f'<li class="rv" style="--j:{k}"><b>{e(y[:4])}</b><strong>{e(a)}</strong><span>{e(b)}</span></li>' for k, (y, a, b) in enumerate(items))
    css = """.d3{list-style:none;margin:0;padding:30px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:20px;position:relative}
.d3::before{content:"";position:absolute;left:0;right:0;top:12px;height:3px;background:linear-gradient(90deg,var(--a1),var(--a2))}
.d3 li{position:relative;padding-top:20px}.d3 li::before{content:"";position:absolute;top:-26px;left:0;width:18px;height:18px;border-radius:50%;background:var(--bg);border:4px solid var(--a1)}
.d3 b{display:block;font:800 1.8rem/1 var(--hd);color:var(--a1)}.d3 strong{display:block;margin:6px 0 2px}.d3 span{color:var(--mu);font-size:.9rem}"""
    return f'<ol class="d3">{li}</ol>', css, ""


def d4(p, c):  # trophy shelf
    tro = "".join(f'<div class="d4-t" style="--j:{k}"><svg viewBox="0 0 60 70"><path d="M15 6h30v14c0 12-7 20-15 20S15 32 15 20z" class="g"/><path d="M15 10H6c0 10 4 15 10 15M45 10h9c0 10-4 15-10 15" class="s"/><rect x="25" y="40" width="10" height="12" class="g"/><rect x="16" y="52" width="28" height="10" rx="2" class="b"/></svg><b>{e(a)}</b><small>{e(b)}</small></div>' for k, (a, b) in enumerate(p["certs"]))
    books = "".join(f'<div class="d4-b" style="--h:{150 - k * 14}px;--c:var(--{["a1", "a2"][k % 2]})"><span>{e(a)}</span><em>{e(b)}</em></div>' for k, (a, b, cc, d) in enumerate(p["education"]))
    css = """.d4{display:flex;align-items:flex-end;gap:16px;flex-wrap:wrap;padding:20px 20px 0;border-bottom:16px solid color-mix(in srgb,var(--ink) 70%,#8b5a2b);box-shadow:0 22px 20px -16px #0008;min-height:200px}
.d4-t{width:170px;text-align:center;animation:d4 4s ease-in-out infinite;animation-delay:calc(var(--j)*-1.2s)}.d4-t svg{width:80px}
.d4-t .g{fill:#f2c230;stroke:#a77b0a;stroke-width:2}.d4-t .s{fill:none;stroke:#a77b0a;stroke-width:3}.d4-t .b{fill:var(--ink)}
.d4-t b{display:block;font-size:.85rem;line-height:1.2}.d4-t small{color:var(--mu)}@keyframes d4{50%{transform:translateY(-6px)}}
.d4-b{width:62px;height:var(--h);background:var(--c);color:var(--on);border-radius:4px 4px 0 0;padding:10px 0;writing-mode:vertical-rl;rotate:180deg;display:flex;align-items:center;gap:8px;font:700 .8rem var(--hd);transition:transform .3s;box-shadow:inset -6px 0 0 #0002}
.d4-b em{font:500 .7rem var(--bd);opacity:.85}.d4-b:hover{transform:translateY(-14px)}"""
    return f'<div class="d4">{books}{tro}</div>', css, ""


def d5(p, c):  # stamps
    st = "".join(f'<div class="d5 rv" style="--j:{k};--r:{[-6, 4, -3, 7][k % 4]}deg;--c:var(--{["a1", "a2", "a3", "a1"][k % 4]})"><b>{e(a)}</b><span>{e(b)}</span><small>{e(cc)}</small></div>' for k, (a, b, cc, d) in enumerate(p["education"]))
    st += "".join(f'<div class="d5 rv round" style="--j:{k + 2};--r:{[5, -7][k % 2]}deg;--c:var(--a2)"><b>{e(a)}</b><small>{e(b)}</small></div>' for k, (a, b) in enumerate(p["certs"]))
    css = """.d5w{display:flex;flex-wrap:wrap;gap:30px;justify-content:center;padding:10px}
.d5{width:240px;padding:20px;border:4px double var(--c);color:var(--c);rotate:var(--r);text-align:center;font-weight:700;text-transform:uppercase;letter-spacing:.04em;transition:transform .5s cubic-bezier(.3,1.6,.5,1) calc(var(--j)*.12s),opacity .2s calc(var(--j)*.12s);
-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.2 1.8'/%3E%3C/filter%3E%3Crect width='60' height='60' filter='url(%23n)'/%3E%3C/svg%3E")}
.d5.round{border-radius:50%;width:190px;height:190px;display:grid;place-items:center;align-content:center}
.js .d5:not(.in){transform:scale(2.2);opacity:0}.d5 b{display:block;font:800 1.05rem/1.2 var(--hd)}.d5 span,.d5 small{display:block;font-size:.75rem;margin-top:4px}
:is(.dark) .d5{mix-blend-mode:normal}"""
    return f'<div class="d5w">{st}</div>', css, ""


def d6(p, c):  # bookshelf with pull-out
    items = [(a, f"{b} · {cc}", d) for a, b, cc, d in p["education"]] + [(a, "Certification", b) for a, b in p["certs"]]
    bk = "".join(f'<button class="d6-b" style="--c:var(--{["a1", "a2", "a3"][k % 3]});--h:{210 - (k % 3) * 18}px"><span>{e(a)}</span><div class="d6-x cd"><b>{e(a)}</b><em>{e(b)}</em><small>{e(d)}</small></div></button>' for k, (a, b, d) in enumerate(items))
    css = """.d6{display:flex;align-items:flex-end;gap:6px;padding:20px 20px 0;border-bottom:14px solid color-mix(in srgb,var(--ink) 60%,#7a4b1f);min-height:260px;flex-wrap:wrap}
.d6-b{position:relative;width:58px;height:var(--h);border:0;border-radius:4px 4px 0 0;background:var(--c);color:var(--on);cursor:pointer;padding:12px 0;box-shadow:inset -8px 0 0 #0002,inset 0 10px 0 #fff2;transition:transform .35s cubic-bezier(.3,1.4,.5,1)}
.d6-b span{writing-mode:vertical-rl;rotate:180deg;font:700 .82rem var(--hd);display:block;margin:auto;max-height:100%;overflow:hidden}
.d6-b:hover,.d6-b:focus{transform:translateY(-20px) rotate(-4deg)}
.d6-x{position:absolute;bottom:calc(100% + 30px);left:0;width:230px;padding:14px;text-align:left;color:var(--ink);opacity:0;pointer-events:none;transition:.25s;z-index:5}
.d6-b:hover .d6-x,.d6-b:focus .d6-x{opacity:1}.d6-x b{display:block}.d6-x em{display:block;font-style:normal;color:var(--a1)}.d6-x small{color:var(--mu)}
.d6-hint{color:var(--mu);font-size:.85rem;margin-top:10px}"""
    return f'<div class="d6">{bk}</div><p class="d6-hint">Hover a book to pull it from the shelf.</p>', css, ""


def d7(p, c):  # index cards
    items = [("cap", a, f"{b} — {cc}", d) for a, b, cc, d in p["education"]] + [("award", a, "Certification", b) for a, b in p["certs"]]
    rows = "".join(f'<div class="d7 rv" style="--j:{k}">{ic(i, "d7-i")}<div><b>{e(a)}</b><span>{e(b)}</span></div><em>{e(d)}</em></div>' for k, (i, a, b, d) in enumerate(items))
    css = """.d7{display:flex;align-items:center;gap:18px;padding:18px 4px;border-bottom:1px solid var(--ln);transition:padding .3s}
.d7:hover{padding-left:16px}.d7-i{width:30px;fill:none;stroke:var(--a1);stroke-width:1.8;flex:none}.d7 b{display:block;font:700 1.15rem var(--hd)}.d7 span{color:var(--mu)}
.d7 em{margin-left:auto;font:600 .85rem var(--mono);font-style:normal;color:var(--a2);white-space:nowrap}"""
    return f'<div>{rows}</div>', css, ""


EDU = [d0, d1, d2, d3, d4, d5, d6, d7]
EDU_NAMES = ["Badge cards", "Achievements", "Diploma", "Mini timeline", "Trophy shelf", "Ink stamps", "Bookshelf", "Index list"]


# ======================================================================= EXTRAS (projects, languages, interests)
def lang_dots(p):
    return "".join(f'<li><span>{e(l)}</span><i>{"".join("<u class=on></u>" if k < v else "<u></u>" for k in range(5))}</i></li>' for l, v in p["languages"])


LANG_CSS = """.lg{list-style:none;margin:0;padding:0}.lg li{display:flex;justify-content:space-between;align-items:center;padding:7px 0;font-weight:600}
.lg u{display:inline-block;width:10px;height:10px;border-radius:3px;margin-left:4px;background:color-mix(in srgb,var(--ink) 14%,transparent)}.lg u.on{background:var(--a1)}"""


def x0(p, c):
    pr = "".join(f'<div class="x-p cd hov"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in p["projects"])
    it = "".join(f'<span>{e(x)}</span>' for x in p["interests"])
    css = LANG_CSS + """.xx0{display:grid;grid-template-columns:1.4fr 1fr;gap:26px}.xx0 h4{font:700 .8rem var(--mono);letter-spacing:.18em;text-transform:uppercase;color:var(--mu);margin:0 0 12px}
.x-p{padding:18px 20px;margin-bottom:14px}.x-p b{font:700 1.15rem var(--hd)}.x-p p{margin:4px 0 0;color:var(--mu)}
.xx0-i{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.xx0-i span{padding:6px 14px;border-radius:99px;border:2px solid var(--a2);font-weight:600;font-size:.9rem}
@media(max-width:700px){.xx0{grid-template-columns:1fr}}"""
    return f'<div class="xx0"><div><h4>Side projects</h4>{pr}</div><div><h4>Languages</h4><ul class="lg">{lang_dots(p)}</ul><h4 style="margin-top:20px">Interests</h4><div class="xx0-i">{it}</div></div></div>', css, ""


def x1(p, c):  # browser windows
    pr = "".join(f'''<div class="x1b cd hov"><div class="x1b-bar"><i></i><i></i><i></i><span>{e(a.lower().replace(" ", "-"))}.app</span></div>
<div class="x1b-shot"><div></div><div></div><div></div></div><div class="x1b-t"><b>{e(a)}</b><p>{e(b)}</p></div></div>''' for a, b in p["projects"])
    it = " · ".join(e(x) for x in p["interests"])
    css = LANG_CSS + """.xx1{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px}.x1b{overflow:hidden;padding:0!important}
.x1b-bar{display:flex;align-items:center;gap:6px;padding:9px 12px;background:color-mix(in srgb,var(--ink) 8%,transparent)}.x1b-bar i{width:9px;height:9px;border-radius:50%;background:var(--a1)}
.x1b-bar i:nth-child(2){background:var(--a2)}.x1b-bar i:nth-child(3){background:var(--a3)}.x1b-bar span{margin-left:8px;font:500 .75rem var(--mono);color:var(--mu)}
.x1b-shot{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:26px 70px;gap:8px;padding:14px;background:color-mix(in srgb,var(--a1) 10%,transparent)}
.x1b-shot div{border-radius:6px;background:var(--a1);opacity:.75;animation:x1b 2.6s ease-in-out infinite}.x1b-shot div:first-child{grid-column:1/-1;background:var(--a2)}
.x1b-shot div:nth-child(3){animation-delay:.6s}@keyframes x1b{50%{opacity:.35}}.x1b-t{padding:14px 16px}.x1b-t b{font:700 1.1rem var(--hd)}.x1b-t p{margin:4px 0 0;color:var(--mu)}
.xx1-f{grid-column:1/-1;display:flex;gap:30px;flex-wrap:wrap;align-items:flex-start}.xx1-f .lg{min-width:240px}.xx1-f p{margin:0}"""
    return f'<div class="xx1">{pr}<div class="xx1-f"><ul class="lg">{lang_dots(p)}</ul><p><b>Off the clock:</b> {it}</p></div></div>', css, ""


def x2(p, c):  # repo cards
    pr = "".join(f'''<div class="x2r cd hov">{ic("code", "x2r-i")}<b>{e(p["name"].split()[0].lower())}/{e(a.lower().replace(" ", "-"))}</b><p>{e(b)}</p>
<div class="x2r-m"><span><i></i>{["TypeScript", "Python", "Go", "Rust"][k % 4]}</span><span>★ {(k + 1) * 1237 % 4000 + 300}</span><span>⑂ {(k + 3) * 97 % 400 + 20}</span></div></div>''' for k, (a, b) in enumerate(p["projects"]))
    css = LANG_CSS + """.xx2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}.x2r{padding:20px}.x2r-i{width:20px;fill:none;stroke:var(--mu);stroke-width:2;vertical-align:-4px;margin-right:6px}
.x2r b{color:var(--a1)}.x2r p{color:var(--mu);margin:8px 0 14px}.x2r-m{display:flex;gap:16px;font-size:.82rem;color:var(--mu)}.x2r-m i{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--a2);margin-right:5px}
.xx2-o{padding:20px}.xx2-o h4{margin:0 0 8px;font:700 1rem var(--hd)}.xx2-o p{margin:12px 0 0;color:var(--mu)}"""
    return f'<div class="xx2">{pr}<div class="xx2-o cd"><h4>Spoken languages</h4><ul class="lg">{lang_dots(p)}</ul><p>Interests: {e(", ".join(p["interests"]))}</p></div></div>', css, ""


def x3(p, c):  # interest stickers + project tiles
    st = "".join(f'<div class="x3s" style="--r:{[-8, 6, -4, 9][k % 4]}deg;--c:var(--{["a1", "a2", "a3", "a1"][k % 4]})">{e(x)}</div>' for k, x in enumerate(p["interests"]))
    pr = "".join(f'<div class="x3p cd hov"><small>PROJECT {k + 1:02d}</small><b>{e(a)}</b><p>{e(b)}</p></div>' for k, (a, b) in enumerate(p["projects"]))
    css = LANG_CSS + """.xx3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;align-items:start}.x3p{padding:22px}.x3p small{font:700 .7rem var(--mono);letter-spacing:.2em;color:var(--a2)}.x3p b{display:block;font:800 1.3rem var(--hd);margin:6px 0}.x3p p{margin:0;color:var(--mu)}
.xx3-s{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;align-content:center}.x3s{width:108px;height:108px;border-radius:50%;display:grid;place-items:center;text-align:center;padding:10px;background:var(--c);color:var(--on);font:800 .95rem var(--hd);rotate:var(--r);box-shadow:0 0 0 5px var(--sf),0 10px 18px -6px #0007;transition:rotate .3s,scale .3s}
.x3s:hover{rotate:0deg;scale:1.1}@media(max-width:820px){.xx3{grid-template-columns:1fr}}"""
    return f'<div class="xx3">{pr}<div><div class="xx3-s">{st}</div><ul class="lg" style="margin-top:20px">{lang_dots(p)}</ul></div></div>', css, ""


def x4(p, c):  # numbered editorial list
    items = [(a, b) for a, b in p["projects"]] + [("Languages", ", ".join(l for l, _ in p["languages"])), ("Interests", ", ".join(p["interests"]))]
    li = "".join(f'<li class="rv" style="--j:{k}"><em>{k + 1:02d}</em><b>{e(a)}</b><span>{e(b)}</span></li>' for k, (a, b) in enumerate(items))
    css = """.xx4{list-style:none;margin:0;padding:0}.xx4 li{display:grid;grid-template-columns:70px 1fr 1.4fr;gap:20px;padding:20px 0;border-bottom:1px solid var(--ln);align-items:baseline;transition:background .3s}
.xx4 li:hover{background:color-mix(in srgb,var(--a1) 7%,transparent)}.xx4 em{font:800 2rem var(--hd);font-style:normal;color:var(--a1)}.xx4 b{font:700 1.25rem var(--hd)}.xx4 span{color:var(--mu)}
@media(max-width:640px){.xx4 li{grid-template-columns:50px 1fr}.xx4 span{grid-column:2}}"""
    return f'<ol class="xx4">{li}</ol>', css, ""


def x5(p, c):  # app icons + widgets
    icons = ["heart", "globe", "star", "bolt"]
    ap = "".join(f'<div class="x5a"><i style="--c:var(--{["a1", "a2", "a3", "a1"][k % 4]})">{ic(icons[k % 4])}</i><span>{e(x)}</span></div>' for k, x in enumerate(p["interests"]))
    wd = "".join(f'<div class="x5w cd"><small>{["WIDGET", "PROJECT"][k % 2]}</small><b>{e(a)}</b><p>{e(b)}</p></div>' for k, (a, b) in enumerate(p["projects"]))
    css = LANG_CSS + """.xx5{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;padding:22px;border-radius:34px;background:linear-gradient(140deg,color-mix(in srgb,var(--a1) 30%,var(--bg)),color-mix(in srgb,var(--a2) 30%,var(--bg)))}
.x5w{padding:18px;border-radius:24px!important}.x5w small{font:700 .65rem var(--mono);letter-spacing:.2em;color:var(--a1)}.x5w b{display:block;font:800 1.2rem var(--hd)}.x5w p{margin:4px 0 0;color:var(--mu);font-size:.9rem}
.xx5-a{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;align-content:center}.x5a{text-align:center;font-size:.75rem;font-weight:600}
.x5a i{display:grid;place-items:center;width:58px;height:58px;margin:0 auto 6px;border-radius:16px;background:var(--c);box-shadow:0 8px 16px -8px #0008;transition:transform .3s}
.x5a i .ic{width:28px;fill:none;stroke:#fff;stroke-width:2}.x5a:hover i{transform:translateY(-4px) rotate(-6deg)}"""
    return f'<div class="xx5"><div class="xx5-a">{ap}</div>{wd}<div class="x5w cd"><small>LANGUAGES</small><ul class="lg">{lang_dots(p)}</ul></div></div>', css, ""


EXTRA = [x0, x1, x2, x3, x4, x5]


# ======================================================================= CONTACT
def links(p):
    return [("mail", "Email", p["email"], f"mailto:{p['email']}"), ("phone", "Phone", p["phone"], "tel:" + p["phone"].replace(" ", "")),
            ("in", "LinkedIn", p["linkedin"], "https://" + p["linkedin"]), ("web", "Website", p["web"], "https://" + p["web"])]


def c0(p, c):  # flip business card
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{e(v)}</a>' for _, _, v, h in links(p))
    css = """.c0{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}.c0 h3{font:800 clamp(2rem,4.5vw,3.4rem)/1.05 var(--hd);margin:0 0 14px}
.c0-card{perspective:1000px;width:min(100%,380px);aspect-ratio:1.6;justify-self:center;animation:c0s 7s ease-in-out infinite;cursor:pointer}
.c0-in{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.3,1.3,.5,1)}
.c0-card:hover .c0-in,.c0-card:focus .c0-in{transform:rotateY(180deg)}
.c0-f{position:absolute;inset:0;border-radius:18px;padding:22px 24px;backface-visibility:hidden;-webkit-backface-visibility:hidden;display:flex;flex-direction:column;justify-content:center;box-shadow:0 26px 40px -20px #000b}
.c0-f.a{background:linear-gradient(135deg,var(--a1),var(--a2));color:var(--on)}.c0-f.a b{font:800 1.6rem var(--hd)}.c0-f.a i{position:absolute;right:20px;top:18px;font:800 1.2rem var(--hd);font-style:normal;opacity:.6}
.c0-f.b{background:var(--ink);color:var(--bg);transform:rotateY(180deg);gap:4px}.c0-f.b a{color:inherit;font-size:.9rem;text-decoration:none}.c0-f.b a:hover{color:var(--a1)}
@keyframes c0s{50%{transform:rotate(-2deg) translateY(-6px)}}@media(max-width:720px){.c0{grid-template-columns:1fr}}"""
    return (f'<div class="c0"><div><h3>Let\'s build something together.</h3><p>Based in {e(p["location"])}. Hover the card to flip it.</p>'
            f'<div class="ctas"><a class="btn pri mag" href="mailto:{e(p["email"])}">Email me</a><button class="btn" data-copy="{e(p["email"])}">Copy email</button></div></div>'
            f'<div class="c0-card" tabindex="0"><div class="c0-in"><div class="c0-f a"><i>{initials(p["name"])}</i><b>{e(p["name"])}</b><span>{e(p["title"])}</span><small>{e(p["location"])}</small></div>'
            f'<div class="c0-f b"><b>Say hello</b>{ls}</div></div></div></div>'), css, ""


def c1(p, c):  # copy boxes with tilt
    bx = "".join(f'<div class="c1 cd hov" style="--t:var(--{["a1", "a2", "a3", "a1"][k % 4]})">{ic(i)}<small>{lab}</small><a href="{h}" target="_blank" rel="noopener">{e(v)}</a><button class="btn sm" data-copy="{e(v)}">Copy</button></div>' for k, (i, lab, v, h) in enumerate(links(p)))
    css = """.c1w{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px}.c1{padding:22px;display:flex;flex-direction:column;gap:6px;background:color-mix(in srgb,var(--t) 14%,var(--sf))}
.c1 .ic{width:30px;fill:none;stroke:var(--t);stroke-width:2}.c1 small{font:700 .72rem var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--mu)}.c1 a{font-weight:700;overflow-wrap:anywhere;text-decoration:none}.c1 .btn{align-self:flex-start;margin-top:6px}"""
    return f'<div class="c1w">{bx}</div>', css, ""


def c2(p, c):  # terminal contact
    rows = "".join(f'<div><span class="c2-p">$</span> contact --{lab.lower()}</div><div class="c2-o"><a href="{h}" target="_blank" rel="noopener">{e(v)}</a> <button data-copy="{e(v)}">[copy]</button></div>' for _, lab, v, h in links(p))
    css = """.c2{background:#08090c!important;color:#dfe6f3;font:500 .95rem/1.8 var(--mono);padding:22px 24px!important}.c2-p{color:var(--a1)}.c2-o{color:#9ef0b8;margin-bottom:8px}
.c2 a{color:inherit}.c2 button{background:none;border:0;color:var(--a2);font:inherit;cursor:pointer}.c2 button:hover{text-decoration:underline}
.c2-l::after{content:"▋";color:var(--a1);animation:p0 1s steps(1) infinite}@keyframes p0{50%{opacity:0}}"""
    return f'<div class="c2 cd"><div class="c2-o" style="color:var(--mu)"># Reach out — I usually reply within a day.</div>{rows}<div class="c2-l"><span class="c2-p">$</span> </div></div>', css, ""


def c3(p, c):  # envelope opening
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{ic(i)} {e(v)}</a>' for i, _, v, h in links(p))
    css = """.c3{position:relative;width:min(100%,520px);aspect-ratio:1.5;margin:270px auto 0}
.c3-back{position:absolute;inset:0;background:color-mix(in srgb,var(--a1) 70%,#000);border-radius:8px}
.c3-letter{position:absolute;left:6%;right:6%;top:8%;height:120%;background:#fff;color:#222;border-radius:6px;padding:20px 22px;transition:transform 1s cubic-bezier(.5,0,.2,1) .5s;box-shadow:0 4px 10px #0003;display:flex;flex-direction:column;gap:6px;font-size:.9rem}
.c3-letter b{font:800 1.3rem var(--hd)}.c3-letter a{color:#222;text-decoration:none;display:flex;align-items:center;gap:8px}.c3-letter a:hover{color:var(--a1)}.c3-letter .ic{width:16px;fill:none;stroke:currentColor;stroke-width:2}
.c3-front{position:absolute;inset:0;border-radius:8px;background:linear-gradient(to top right,var(--a1) 50%,transparent 50.5%) left/50.5% 100% no-repeat,linear-gradient(to top left,var(--a1) 50%,transparent 50.5%) right/50.5% 100% no-repeat,linear-gradient(to top,color-mix(in srgb,var(--a1) 85%,#fff) 50%,transparent 50.5%);pointer-events:none;z-index:2}
.c3-flap{position:absolute;left:0;right:0;top:0;height:60%;background:color-mix(in srgb,var(--a1) 80%,#000);clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:top;transition:transform .6s,z-index 0s .3s;z-index:3}
.c3.in .c3-flap,.thumb .c3-flap{transform:rotateX(180deg);z-index:0}.c3.in .c3-letter,.thumb .c3-letter{transform:translateY(-62%)}
.js .c3:not(.in) .c3-letter{transform:translateY(0)}.c3-letter{transform:translateY(-62%)}.c3-cap{text-align:center;color:var(--mu);margin-top:20px}"""
    js = """(function(){var b=$('.c3');if(b)onView(b,function(){b.classList.add('in')})})();"""
    return (f'<div class="c3"><div class="c3-back"></div><div class="c3-letter"><b>Dear hiring team,</b><span>I\'d love to hear from you.</span>{ls}<span>— {e(p["name"].split()[0])}</span></div>'
            f'<div class="c3-front"></div><div class="c3-flap"></div></div><p class="c3-cap">A letter from {e(p["location"])}.</p>'), css, js


def c4(p, c):  # chat composer -> mailto
    css = """.c4{max-width:640px;margin:0 auto;padding:20px!important}.c4-m{padding:11px 15px;border-radius:18px 18px 18px 4px;background:color-mix(in srgb,var(--ink) 8%,transparent);width:fit-content;max-width:85%;margin-bottom:8px}
.c4-f{display:flex;gap:10px;margin-top:16px}.c4-f input{flex:1;min-width:0;padding:14px 18px;border-radius:999px;border:2px solid var(--ln);background:var(--bg);color:var(--ink);font:inherit}
.c4-f input:focus{outline:none;border-color:var(--a1)}.c4-f button{width:52px;height:52px;border-radius:50%;border:0;background:var(--a1);cursor:pointer;display:grid;place-items:center}
.c4-f .ic{width:22px;fill:none;stroke:var(--on);stroke-width:2}.c4-l{display:flex;gap:16px;flex-wrap:wrap;margin-top:14px;font-size:.85rem}.c4-l a{color:var(--mu)}"""
    js = """(function(){var f=$('.c4-f');if(!f)return;f.onsubmit=function(ev){ev.preventDefault();var v=$('input',f).value||'Hello!';confetti(innerWidth/2,innerHeight*.7);location.href='mailto:'+f.dataset.m+'?subject='+encodeURIComponent('Hello from your CV')+'&body='+encodeURIComponent(v)}})();"""
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{e(v)}</a>' for _, _, v, h in links(p))
    return (f'<div class="c4 cd"><div class="c4-m">Hey! 👋 I\'m {e(p["name"].split()[0])}.</div><div class="c4-m">Type a message below and hit send. It opens your email app.</div>'
            f'<form class="c4-f" data-m="{e(p["email"])}"><input placeholder="Write a message…" aria-label="Message"><button aria-label="Send">{ic("send")}</button></form><div class="c4-l">{ls}</div></div>'), css, js


def c5(p, c):  # giant email CTA
    css = """.c5{text-align:center;padding:30px 0}.c5 small{font:700 .8rem var(--mono);letter-spacing:.3em;color:var(--mu)}
.c5 a.big{display:block;font:800 clamp(1.6rem,6.4vw,5.2rem)/1.05 var(--hd);text-decoration:none;margin:14px 0 20px;overflow-wrap:anywhere;background:linear-gradient(90deg,var(--a1),var(--a2),var(--a3),var(--a1));background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:c5 6s linear infinite;transition:letter-spacing .4s}
.c5 a.big:hover{letter-spacing:.02em}@keyframes c5{to{background-position:300% 0}}.c5-l{display:flex;justify-content:center;gap:26px;flex-wrap:wrap}.c5-l a{font-weight:700;text-decoration:none;border-bottom:2px solid var(--a1)}"""
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{lab}</a>' for _, lab, v, h in links(p)[1:])
    return f'<div class="c5"><small>GOT A PROJECT? DROP A LINE</small><a class="big mag" href="mailto:{e(p["email"])}">{e(p["email"])}</a><div class="c5-l">{ls}</div></div>', css, ""


def c6(p, c):  # postcard
    css = """.c6{display:grid;grid-template-columns:1fr 1fr;max-width:820px;margin:0 auto;background:#fdfbf4;color:#2a2a2a;padding:30px;box-shadow:0 22px 40px -22px #000a;rotate:-1deg;position:relative}
.c6::before{content:"";position:absolute;left:50%;top:30px;bottom:30px;border-left:2px solid #ccc}.c6-l{padding-right:30px;font:400 1.3rem/1.5 var(--hd)}.c6-r{padding-left:30px;display:flex;flex-direction:column;gap:12px}
.c6-st{align-self:flex-end;width:90px;height:110px;border:4px dotted #fff;outline:2px solid #ccc;background:linear-gradient(135deg,var(--a1),var(--a2));display:grid;place-items:center;color:#fff;font:800 1.6rem var(--hd);rotate:4deg}
.c6-r a{color:#2a2a2a;padding-bottom:6px;border-bottom:1px solid #bbb;text-decoration:none;font-weight:600}.c6-r a:hover{color:var(--a1)}
.c6-pm{position:absolute;right:120px;top:22px;width:90px;height:90px;border:3px solid #c33a;border-radius:50%;display:grid;place-items:center;text-align:center;color:#c33a;font:700 .65rem var(--mono);rotate:-18deg}
@media(max-width:640px){.c6{grid-template-columns:1fr}.c6::before{display:none}.c6-r{padding:20px 0 0}.c6-pm{display:none}}"""
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{e(v)}</a>' for _, _, v, h in links(p))
    return (f'<div class="c6"><div class="c6-l">Greetings from {e(p["location"])}!<br><br>Looking for a {e(p["title"]).lower()}? Write back anytime.<br><br>— {e(p["name"].split()[0])}</div>'
            f'<div class="c6-r"><div class="c6-st">{initials(p["name"])}</div>{ls}</div><div class="c6-pm">POSTED<br>2026<br>{e(p["location"].split(",")[0].upper())}</div></div>'), css, ""


def c7(p, c):  # phone dial screen
    css = """.c7w{display:flex;justify-content:center}.c7{width:300px;border-radius:44px;padding:16px;background:#111;box-shadow:0 0 0 3px #333,0 30px 60px -20px #000c}
.c7-s{border-radius:32px;background:linear-gradient(180deg,color-mix(in srgb,var(--a1) 45%,#0a0a12),#0a0a12);color:#fff;padding:40px 20px 24px;text-align:center}
.c7-av{width:96px;height:96px;margin:0 auto 12px;border-radius:50%;overflow:hidden;border:3px solid #fff3}.c7-av svg{width:100%;height:100%}
.c7-s b{font:700 1.4rem var(--hd);display:block}.c7-s small{color:#fffa}.c7-calling{margin:8px 0 22px;font-size:.85rem;color:#9ef0b8;animation:c7 1.4s ease-in-out infinite}
@keyframes c7{50%{opacity:.3}}.c7-k{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.c7-k a{display:grid;place-items:center;gap:2px;font-size:.7rem;color:#fffc;text-decoration:none}
.c7-k a i{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:#ffffff22;transition:.2s}.c7-k a:hover i{background:var(--a1)}
.c7-k .ic{width:24px;fill:none;stroke:#fff;stroke-width:2}.c7-k a.call i{background:#2ecc71}"""
    ks = "".join(f'<a href="{h}" target="_blank" rel="noopener" class="{"call" if i == "phone" else ""}"><i>{ic(i)}</i>{lab}</a>' for i, lab, v, h in links(p))
    return (f'<div class="c7w"><div class="c7"><div class="c7-s"><div class="c7-av">{avatar(c["pi"], "cav")}</div><b>{e(p["name"])}</b><small>{e(p["phone"])}</small>'
            f'<div class="c7-calling">● available for calls</div><div class="c7-k">{ks}<a href="#top"><i>{ic("star")}</i>Top</a><button class="c7-cp" data-copy="{e(p["email"])}" style="all:unset;cursor:pointer;display:grid;place-items:center;gap:2px;font-size:.7rem;color:#fffc"><i style="width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:#ffffff22">{ic("copy")}</i>Copy</button></div></div></div></div>'), css, ""


def c8(p, c):  # departures board split-flap
    rows = "".join(f'<div class="c8-r"><span class="c8-t" data-t="{lab.upper()}">{lab.upper()}</span><a class="c8-t" data-t="{e(v.upper())}" href="{h}" target="_blank" rel="noopener">{e(v.upper())}</a><b>{["ON TIME", "BOARDING", "OPEN", "GATE OPEN"][k]}</b></div>' for k, (_, lab, v, h) in enumerate(links(p)))
    css = """.c8{background:#121318!important;color:#ffd23f;font:700 clamp(.75rem,1.6vw,1rem)/1 var(--mono);padding:20px!important;overflow-x:auto}
.c8-h{display:flex;justify-content:space-between;color:#fff;margin-bottom:14px;letter-spacing:.2em}.c8-r{display:grid;grid-template-columns:130px 1fr 120px;gap:12px;align-items:center;padding:10px 0;border-top:1px solid #2a2b33}
.c8-t{letter-spacing:.14em;color:#ffd23f;text-decoration:none;white-space:nowrap}.c8-r b{color:#2ef08a;text-align:right;animation:c8 2s steps(2) infinite}@keyframes c8{50%{opacity:.5}}
@media(max-width:640px){.c8-r{grid-template-columns:1fr}.c8-r b{text-align:left}}"""
    js = """(function(){var b=$('.c8');if(!b||CALM)return;var A='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@.+';onView(b,function(){$$('.c8-t',b).forEach(function(el,q){var t=el.dataset.t,f=0;
var iv=setInterval(function(){var o='';for(var i=0;i<t.length;i++)o+=(i<f||t[i]==' ')?t[i]:A[Math.random()*A.length|0];el.textContent=o;if(++f>t.length){clearInterval(iv);el.textContent=t}},40+q*8)})})})();"""
    return f'<div class="c8 cd"><div class="c8-h"><span>✈ DEPARTURES · CONTACT</span><span>{e(p["location"].upper())}</span></div>{rows}</div>', css, js


def c9(p, c):  # neon sign
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener" class="c9-l" style="--c:var(--{["a1", "a2", "a3", "a1"][k]})">{e(lab)}</a>' for k, (_, lab, v, h) in enumerate(links(p)))
    css = """.c9{text-align:center;padding:40px 20px;border-radius:20px;background:#08080c radial-gradient(circle at 50% 0,#ffffff10,transparent 60%)}
.c9 h3{font:400 clamp(2.2rem,7vw,5rem)/1 var(--hd);margin:0 0 30px;color:#fff;text-shadow:0 0 6px #fff,0 0 20px var(--a1),0 0 40px var(--a1),0 0 80px var(--a1);animation:c9 4s infinite}
@keyframes c9{0%,18%,22%,62%,64%,100%{opacity:1}20%,63%{opacity:.4}}
.c9-ls{display:flex;justify-content:center;gap:18px;flex-wrap:wrap}.c9-l{padding:12px 24px;border:2px solid var(--c);border-radius:12px;color:#fff;text-decoration:none;font-weight:700;box-shadow:0 0 12px var(--c),inset 0 0 12px var(--c);text-shadow:0 0 8px var(--c);transition:.3s}
.c9-l:hover{background:var(--c);color:#000;text-shadow:none}.c9 p{color:#aaa;margin-top:24px}"""
    return f'<div class="c9"><h3>Let\'s talk</h3><div class="c9-ls">{ls}</div><p>{e(p["email"])} · {e(p["phone"])}</p></div>', css, ""


def c10(p, c):  # form
    css = """.c10{display:grid;grid-template-columns:1fr 1.2fr;gap:30px;padding:28px!important}.c10 h3{font:800 2rem var(--hd);margin:0 0 10px}
.c10 ul{list-style:none;padding:0;margin:20px 0 0}.c10 li{display:flex;gap:10px;align-items:center;padding:7px 0}.c10 li .ic{width:20px;fill:none;stroke:var(--a1);stroke-width:2}.c10 li a{text-decoration:none}
.c10 form{display:grid;gap:12px}.c10 label{display:grid;gap:4px;font:700 .75rem var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mu)}
.c10 input,.c10 textarea{padding:13px 14px;border-radius:10px;border:2px solid var(--ln);background:var(--bg);color:var(--ink);font:1rem var(--bd);transition:border-color .2s}
.c10 input:focus,.c10 textarea:focus{outline:none;border-color:var(--a1)}@media(max-width:700px){.c10{grid-template-columns:1fr}}"""
    js = """(function(){var f=$('.c10 form');if(!f)return;f.onsubmit=function(ev){ev.preventDefault();var n=f.n.value,m=f.m.value;confetti(innerWidth/2,innerHeight*.6);location.href='mailto:'+f.dataset.m+'?subject='+encodeURIComponent('Hi from '+(n||'a visitor'))+'&body='+encodeURIComponent(m)}})();"""
    ls = "".join(f'<li>{ic(i)}<a href="{h}" target="_blank" rel="noopener">{e(v)}</a></li>' for i, _, v, h in links(p))
    return (f'<div class="c10 cd"><div><h3>Start a conversation</h3><p>Open to new roles and freelance projects.</p><ul>{ls}</ul></div>'
            f'<form data-m="{e(p["email"])}"><label>Your name<input name="n" autocomplete="name"></label><label>Message<textarea name="m" rows="4"></textarea></label><button class="btn pri">Send message {ic("send")}</button></form></div>'), css, js


def c11(p, c):  # paper plane gradient block
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{e(v)}</a>' for _, _, v, h in links(p))
    css = """.c11{position:relative;overflow:hidden;padding:clamp(30px,6vw,60px);border-radius:30px;background:linear-gradient(135deg,var(--a1),var(--a2));background-size:200% 200%;color:#fff;animation:c11b 9s ease-in-out infinite alternate}
.c11 h3{font:800 clamp(2rem,5vw,3.6rem)/1.05 var(--hd);margin:0 0 12px;position:relative}.c11 p{position:relative;max-width:520px}.c11-l{display:flex;flex-wrap:wrap;gap:12px;position:relative}
.c11-l a{padding:12px 20px;border-radius:99px;background:#fff;color:#111;font-weight:700;text-decoration:none;transition:transform .2s}.c11-l a:hover{transform:translateY(-3px)}
.c11-pl{position:absolute;left:0;top:0;width:40px;fill:#fff;opacity:.9;offset-path:path('M-40 260 C 220 40, 520 300, 1100 60');offset-rotate:auto 25deg;animation:c11 9s linear infinite}
@keyframes c11{from{offset-distance:0%}to{offset-distance:100%}}@keyframes c11b{to{background-position:100% 100%}}"""
    return (f'<div class="c11"><svg class="c11-pl" viewBox="0 0 24 24"><path d="M21 3L3 11l7 2 2 7z"/></svg><h3>Let\'s talk about your next project</h3>'
            f'<p>Based in {e(p["location"])}. Send a message and I\'ll get back to you.</p><div class="c11-l">{ls}<button class="btn" data-copy="{e(p["email"])}" style="background:transparent;color:#fff;border:2px solid #fff">Copy email</button></div></div>'), css, ""


def c12(p, c):  # swinging ID badge on lanyard
    ls = "".join(f'<a href="{h}" target="_blank" rel="noopener">{ic(i)}{e(v)}</a>' for i, _, v, h in links(p))
    css = """.c12w{display:grid;grid-template-columns:auto 1fr;gap:50px;align-items:start}.c12{position:relative;width:250px;transform-origin:50% -120px;animation:c12 3.4s ease-in-out infinite}
.c12::before{content:"";position:absolute;left:50%;top:-120px;width:22px;height:126px;translate:-50% 0;background:repeating-linear-gradient(45deg,var(--a1) 0 8px,var(--a2) 8px 16px)}
.c12-c{position:relative;background:var(--sf);border-radius:16px;padding:30px 20px 20px;text-align:center;box-shadow:0 26px 40px -18px #000b;border:1px solid var(--ln)}
.c12-c::before{content:"";position:absolute;top:10px;left:50%;width:50px;height:8px;translate:-50% 0;border-radius:8px;background:var(--bg);box-shadow:inset 0 2px 3px #0004}
.c12-av{width:110px;height:110px;margin:10px auto;border-radius:50%;overflow:hidden;border:4px solid var(--a1)}.c12-av svg{width:100%;height:100%}
.c12-c b{display:block;font:800 1.3rem var(--hd)}.c12-c span{color:var(--a1);font-weight:700;font-size:.9rem}.c12-bc{height:34px;margin-top:14px;background:repeating-linear-gradient(90deg,var(--ink) 0 2px,transparent 2px 5px,var(--ink) 5px 6px,transparent 6px 9px)}
@keyframes c12{0%,100%{rotate:-5deg}50%{rotate:5deg}}.c12w h3{font:800 clamp(1.8rem,4vw,3rem)/1.1 var(--hd);margin:0 0 18px}
.c12-l{display:grid;gap:10px}.c12-l a{display:flex;align-items:center;gap:12px;padding:14px 16px;text-decoration:none;font-weight:600;border-radius:12px;background:color-mix(in srgb,var(--a1) 10%,transparent);transition:.2s}
.c12-l a:hover{background:var(--a1);color:var(--on)}.c12-l .ic{width:20px;fill:none;stroke:currentColor;stroke-width:2}
@media(max-width:700px){.c12w{grid-template-columns:1fr;justify-items:center;padding-top:120px}}"""
    return (f'<div class="c12w" style="padding-top:120px"><div class="c12"><div class="c12-c"><small>VISITOR PASS · ALL ACCESS</small><div class="c12-av">{avatar(c["pi"], "bav")}</div>'
            f'<b>{e(p["name"])}</b><span>{e(p["title"])}</span><div class="c12-bc"></div></div></div><div><h3>Grant me access to your next project.</h3><div class="c12-l">{ls}</div></div></div>'), css, ""


def c13(p, c):  # social orbit around avatar
    lk = links(p)
    it = "".join(f'<a href="{h}" target="_blank" rel="noopener" class="c13-o" style="--a:{k * 90}deg" title="{e(v)}"><i>{ic(i)}</i></a>' for k, (i, lab, v, h) in enumerate(lk))
    css = """.c13w{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}.c13{position:relative;width:min(100%,360px);aspect-ratio:1;margin:auto}
.c13::before{content:"";position:absolute;inset:8%;border-radius:50%;border:2px dashed var(--ln);animation:c13 30s linear infinite}
.c13-av{position:absolute;inset:26%;border-radius:50%;overflow:hidden;box-shadow:0 0 0 8px color-mix(in srgb,var(--a1) 25%,transparent)}.c13-av svg{width:100%;height:100%}
.c13-r{position:absolute;inset:0;animation:c13 24s linear infinite}.c13:hover .c13-r,.c13:hover .c13-o i{animation-play-state:paused}
.c13-o{position:absolute;left:50%;top:50%;transform:rotate(var(--a)) translateX(min(42vw,150px)) rotate(calc(-1*var(--a)))}
.c13-o i{display:grid;place-items:center;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:var(--a1);box-shadow:0 10px 20px -8px var(--a1);animation:c13 24s linear infinite reverse;transition:scale .2s}
.c13-o:hover i{scale:1.2;background:var(--a2)}.c13-o .ic{width:24px;fill:none;stroke:var(--on);stroke-width:2}@keyframes c13{to{rotate:360deg}}
.c13w ul{list-style:none;padding:0}.c13w li{padding:8px 0;border-bottom:1px solid var(--ln)}.c13w li small{display:block;color:var(--mu);font-size:.75rem;text-transform:uppercase;letter-spacing:.14em}
@media(max-width:700px){.c13w{grid-template-columns:1fr}}"""
    lst = "".join(f'<li><small>{lab}</small><a href="{h}" target="_blank" rel="noopener">{e(v)}</a></li>' for i, lab, v, h in lk)
    return f'<div class="c13w"><div class="c13"><div class="c13-av">{avatar(c["pi"], "oav")}</div><div class="c13-r">{it}</div></div><ul>{lst}</ul></div>', css, ""


def c14(p, c):  # hand-drawn signature + links
    css = """.c14{text-align:center;padding:20px 0}.c14 svg{width:min(100%,620px);height:auto;overflow:visible}
.c14 text{font:400 92px var(--hd);fill:none;stroke:var(--a1);stroke-width:2;stroke-dasharray:1400;stroke-dashoffset:1400;transition:stroke-dashoffset 3s ease,fill 1s 2.6s}
.c14.in text,.thumb .c14 text{stroke-dashoffset:0;fill:var(--a1)}.c14 p{color:var(--mu)}.c14-l{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:20px}"""
    js = """(function(){var b=$('.c14');if(b)onView(b,function(){b.classList.add('in')})})();"""
    ls = "".join(f'<a class="btn{" pri" if k == 0 else ""}" href="{h}" target="_blank" rel="noopener">{lab}</a>' for k, (_, lab, v, h) in enumerate(links(p)))
    return (f'<div class="c14"><p>Signed, sealed, ready to start.</p><svg viewBox="0 0 640 140"><text x="320" y="105" text-anchor="middle">{e(p["name"])}</text></svg>'
            f'<div class="c14-l">{ls}<button class="btn" data-copy="{e(p["email"])}">Copy email</button></div></div>'), css, js


CONTACT = [c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
CONTACT_NAMES = ["Flip card", "Copy tiles", "Terminal", "Envelope", "Chat composer", "Giant email", "Postcard",
                 "Phone dialer", "Departures board", "Neon sign", "Contact form", "Paper plane", "Lanyard badge",
                 "Social orbit", "Signature"]
