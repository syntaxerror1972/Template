#!/usr/bin/env python3
"""Level 1: 100 clean, static HTML CV templates -> v1/template1.html ... v1/template100.html + v1/index.html

Each template = layout (10) x theme (10) + heading style (6) + skill style (4) + photo style (4).
Sample people are shared with generate.py.   Run:  python3 generate_v1.py
"""
import html
import os

from generate import PERSONAS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v1")
e = html.escape

THEMES = [
    dict(key="ocean", accent="#0f4c81", accent2="#3b82c4", text="#1f2937", muted="#6b7280", paper="#ffffff",
         side_bg="#0f4c81", side_text="#eaf2fb", side_accent="#9cc9f5", head="Poppins", body="Open Sans"),
    dict(key="emerald", accent="#047857", accent2="#10b981", text="#1c2b26", muted="#5f6f69", paper="#ffffff",
         side_bg="#064e3b", side_text="#e6f6f0", side_accent="#6ee7b7", head="Montserrat", body="Lato"),
    dict(key="crimson", accent="#9f1239", accent2="#e11d48", text="#2a1a1f", muted="#7a6268", paper="#fffdfb",
         side_bg="#4c0519", side_text="#fde8ee", side_accent="#fb7185", head="Playfair Display", body="Source Sans 3"),
    dict(key="charcoal", accent="#d97706", accent2="#f59e0b", text="#1f2937", muted="#6b7280", paper="#ffffff",
         side_bg="#1f2937", side_text="#f3f4f6", side_accent="#f59e0b", head="Oswald", body="Roboto"),
    dict(key="violet", accent="#6d28d9", accent2="#a78bfa", text="#22193a", muted="#6b6480", paper="#ffffff",
         side_bg="#2e1065", side_text="#efe9ff", side_accent="#c4b5fd", head="Raleway", body="Nunito"),
    dict(key="teal", accent="#0f766e", accent2="#14b8a6", text="#14302d", muted="#5b706d", paper="#fbfefd",
         side_bg="#134e4a", side_text="#e3f7f4", side_accent="#5eead4", head="Fraunces", body="DM Sans"),
    dict(key="coral", accent="#e05a47", accent2="#f4a261", text="#2d2a26", muted="#7d746c", paper="#fffaf6",
         side_bg="#2d2a26", side_text="#fbefe6", side_accent="#f4a261", head="Josefin Sans", body="Work Sans"),
    dict(key="gold", accent="#a16207", accent2="#ca8a04", text="#1e293b", muted="#64748b", paper="#fffef9",
         side_bg="#334155", side_text="#f1f5f9", side_accent="#facc15", head="Cormorant Garamond", body="EB Garamond"),
    dict(key="indigo", accent="#4338ca", accent2="#db2777", text="#1e1b4b", muted="#64648a", paper="#ffffff",
         side_bg="#1e1b4b", side_text="#e0e7ff", side_accent="#f472b6", head="Space Grotesk", body="Inter"),
    dict(key="forest", accent="#3f6212", accent2="#65a30d", text="#1a2e05", muted="#5e6b4e", paper="#fdfdf8",
         side_bg="#365314", side_text="#f1f7e6", side_accent="#bef264", head="Libre Baskerville", body="Karla"),
]

HEADINGS = ["underline", "leftbar", "lineafter", "pill", "boxed", "dotted"]
SKILL_STYLES = ["bars", "tags", "dots", "list"]
PHOTOS = ["circle", "rounded", "square", "none"]

ICONS = {
    "email": '<path d="M2 4h20v16H2z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 4l10 8 10-8" fill="none" stroke="currentColor" stroke-width="2"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 18h2" stroke="currentColor" stroke-width="2"/>',
    "location": '<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.5" fill="currentColor"/>',
    "web": '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 12h20M12 2c3 3 3 17 0 20M12 2c-3 3-3 17 0 20" fill="none" stroke="currentColor" stroke-width="2"/>',
    "linkedin": '<rect x="2" y="2" width="20" height="20" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M7 10v7M7 7v.01M11 17v-7M11 13a3 3 0 0 1 6 0v4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
}


def icon(k):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


def contact(p, cls="contact"):
    items = "".join(f'<li>{icon(k)}<span>{e(p[k])}</span></li>' for k in ("email", "phone", "location", "web", "linkedin"))
    return f'<ul class="{cls}">{items}</ul>'


def photo(p, style):
    if style == "none":
        return ""
    initials = "".join(w[0] for w in p["name"].split()[:2])
    return f'<div class="photo photo-{style}">{initials}</div>'


def sec(title, body, cls=""):
    return f'<section class="sec {cls}"><h2 class="sh"><span>{e(title)}</span></h2><div class="sb">{body}</div></section>'


def summary(p):
    return sec("Profile", f'<p class="summary">{e(p["summary"])}</p>', "s-summary")


def experience(p):
    items = ""
    for role, org, dates, loc, bullets in p["experience"]:
        lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
        items += (f'<div class="item"><div class="ih"><h3>{e(role)}</h3><span class="date">{e(dates)}</span></div>'
                  f'<div class="org">{e(org)} · {e(loc)}</div><ul>{lis}</ul></div>')
    return sec("Experience", f'<div class="items">{items}</div>', "s-exp")


def education(p):
    items = "".join(
        f'<div class="item"><div class="ih"><h3>{e(d)}</h3><span class="date">{e(dt)}</span></div>'
        f'<div class="org">{e(s)}</div><div class="note">{e(n)}</div></div>' for d, s, dt, n in p["education"])
    return sec("Education", f'<div class="items">{items}</div>', "s-edu")


def dots(n):
    return '<span class="dots">' + "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(5)) + "</span>"


def skills(p, style):
    sk = p["skills"]
    if style == "bars":
        body = "".join(f'<div class="bar-row"><span>{e(n)}</span><div class="bar"><i style="width:{v}%"></i></div></div>' for n, v in sk)
    elif style == "tags":
        body = '<div class="tags">' + "".join(f'<span class="tag">{e(n)}</span>' for n, _ in sk) + "</div>"
    elif style == "dots":
        body = "".join(f'<div class="dot-row"><span>{e(n)}</span>{dots(round(v / 20))}</div>' for n, v in sk)
    else:
        lvl = lambda v: "Expert" if v >= 90 else "Advanced" if v >= 80 else "Proficient"
        body = '<ul class="plain">' + "".join(f'<li><b>{e(n)}</b> — {lvl(v)}</li>' for n, v in sk) + "</ul>"
    return sec("Skills", f'<div class="skills sk-{style}">{body}</div>', "s-skills")


def languages(p):
    words = {5: "Native", 4: "Fluent", 3: "Intermediate", 2: "Basic", 1: "Beginner"}
    body = "".join(f'<div class="dot-row"><span>{e(n)} <small>{words[v]}</small></span>{dots(v)}</div>' for n, v in p["languages"])
    return sec("Languages", body, "s-lang")


def certs(p):
    return sec("Certifications", "".join(f'<div class="cert"><b>{e(n)}</b><span class="date">{e(y)}</span></div>' for n, y in p["certs"]), "s-certs")


def projects(p):
    return sec("Projects", "".join(f'<div class="proj"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in p["projects"]), "s-proj")


def interests(p):
    return sec("Interests", '<div class="tags soft">' + "".join(f'<span class="tag">{e(i)}</span>' for i in p["interests"]) + "</div>", "s-int")


def name_block(p, cls="nb"):
    return f'<div class="{cls}"><h1 class="name">{e(p["name"])}</h1><div class="role">{e(p["title"])}</div></div>'


def L_classic(p, o):
    return f'''<header class="c-head">{photo(p, o["photo"])}{name_block(p)}{contact(p, "contact inline center")}</header>
<main class="pad">{summary(p)}{experience(p)}{education(p)}{skills(p, o["skill"])}{projects(p)}
<div class="grid2">{languages(p)}{certs(p)}</div></main>'''


def L_sidebar_left(p, o):
    return f'''<div class="grid-side-l"><aside class="side dark">{photo(p, o["photo"])}{contact(p)}{skills(p, o["skill"])}{languages(p)}{interests(p)}</aside>
<main class="pad">{name_block(p, "nb big")}{summary(p)}{experience(p)}{education(p)}{projects(p)}{certs(p)}</main></div>'''


def L_sidebar_right(p, o):
    return f'''<div class="grid-side-r"><main class="pad">{name_block(p, "nb big")}{summary(p)}{experience(p)}{education(p)}{projects(p)}</main>
<aside class="side light">{photo(p, o["photo"])}{contact(p)}{skills(p, o["skill"])}{languages(p)}{certs(p)}{interests(p)}</aside></div>'''


def L_banner(p, o):
    return f'''<header class="banner"><div class="banner-in">{photo(p, o["photo"])}{name_block(p)}</div>
{contact(p, "contact inline strip")}</header>
<div class="cols-21 pad"><main>{summary(p)}{experience(p)}{projects(p)}</main>
<aside>{skills(p, o["skill"])}{education(p)}{languages(p)}{certs(p)}</aside></div>'''


def L_timeline(p, o):
    return f'''<header class="t-head"><div class="t-mark"></div>{name_block(p, "nb big")}{photo(p, o["photo"])}</header>
<div class="t-contact">{contact(p, "contact inline")}</div>
<main class="pad timeline">{summary(p)}{experience(p)}{education(p)}
<div class="grid2">{skills(p, o["skill"])}<div>{languages(p)}{certs(p)}</div></div>{projects(p)}</main>'''


def L_split(p, o):
    return f'''<header class="split-head"><div class="sh-left">{photo(p, o["photo"])}{name_block(p, "nb big")}</div>{contact(p, "contact right")}</header>
<div class="cols-21 pad"><main>{summary(p)}{experience(p)}{education(p)}</main>
<aside class="rule-left">{skills(p, o["skill"])}{languages(p)}{certs(p)}{projects(p)}{interests(p)}</aside></div>'''


def L_cards(p, o):
    c = lambda s: s.replace('class="sec ', 'class="sec card ', 1)
    return f'''<div class="cards-wrap"><header class="card card-head">{photo(p, o["photo"])}{name_block(p, "nb big")}{contact(p, "contact inline")}</header>
<div class="cards"><div class="col">{c(summary(p))}{c(experience(p))}{c(projects(p))}</div>
<div class="col">{c(skills(p, o["skill"]))}{c(education(p))}{c(languages(p))}{c(certs(p))}</div></div></div>'''


def L_gutter(p, o):
    return f'''<header class="g-head">{name_block(p, "nb huge")}{photo(p, o["photo"])}</header>
<div class="g-contact">{contact(p, "contact inline")}</div>
<main class="pad gutter">{summary(p)}{experience(p)}{education(p)}{skills(p, o["skill"])}{projects(p)}{languages(p)}{certs(p)}{interests(p)}</main>'''


def L_executive(p, o):
    return f'''<div class="topbar"></div><header class="x-head">{photo(p, o["photo"])}{name_block(p, "nb")}{contact(p, "contact inline center")}</header>
<div class="cols-x pad"><main>{summary(p)}{experience(p)}{projects(p)}</main>
<aside>{education(p)}{skills(p, o["skill"])}{certs(p)}{languages(p)}</aside></div>'''


def L_angled(p, o):
    return f'''<header class="a-head"><div class="a-in">{name_block(p, "nb big")}{photo(p, o["photo"])}</div></header>
<div class="grid-side-l thin"><aside class="side tint">{contact(p)}{skills(p, o["skill"])}{languages(p)}{interests(p)}</aside>
<main class="pad">{summary(p)}{experience(p)}{education(p)}{projects(p)}{certs(p)}</main></div>'''


LAYOUTS = [("Classic", L_classic), ("Sidebar Left", L_sidebar_left), ("Sidebar Right", L_sidebar_right),
           ("Banner", L_banner), ("Timeline", L_timeline), ("Split Header", L_split), ("Cards", L_cards),
           ("Minimal Gutter", L_gutter), ("Executive", L_executive), ("Angled", L_angled)]

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#e9ebef;font-family:var(--body),system-ui,sans-serif;color:var(--text);font-size:10pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;min-height:297mm;margin:24px auto;background:var(--paper);box-shadow:0 6px 30px rgba(0,0,0,.12);overflow:hidden;position:relative}
h1,h2,h3{font-family:var(--head),Georgia,serif;line-height:1.2}
.pad{padding:26px 36px}
.name{font-size:26pt;font-weight:700;color:var(--accent);letter-spacing:.3px}
.role{font-size:12pt;color:var(--muted);margin-top:4px;letter-spacing:1px;text-transform:uppercase}
.nb.big .name{font-size:30pt}.nb.huge .name{font-size:40pt;font-weight:400}
.sec{margin-bottom:18px}.sec:last-child{margin-bottom:0}
.sh{font-size:12pt;color:var(--accent);margin-bottom:10px;text-transform:uppercase;letter-spacing:1.5px;position:relative}
.item{margin-bottom:12px}.item:last-child{margin-bottom:0}
.ih{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.ih h3,.proj h3{font-size:11pt;font-weight:700}
.date{font-size:8.5pt;color:var(--muted);white-space:nowrap;font-weight:600}
.org{color:var(--accent2);font-weight:600;font-size:9.5pt}
.note{color:var(--muted);font-size:9pt}
.item ul{margin:4px 0 0 16px}.item li{margin-bottom:2px}
.proj{margin-bottom:8px}.proj p{color:var(--muted)}
.cert{display:flex;justify-content:space-between;gap:8px;margin-bottom:6px}
.contact{list-style:none;display:flex;flex-direction:column;gap:6px;font-size:9pt}
.contact li{display:flex;align-items:center;gap:8px;word-break:break-word}
.contact.inline{flex-direction:row;flex-wrap:wrap;gap:6px 18px}
.contact.center{justify-content:center}
.ic{width:14px;height:14px;flex:none;color:var(--accent)}
.photo{width:96px;height:96px;flex:none;display:flex;align-items:center;justify-content:center;font-family:var(--head);font-size:30pt;font-weight:700;color:#fff;background:linear-gradient(135deg,var(--accent),var(--accent2));border:4px solid var(--paper);box-shadow:0 2px 10px rgba(0,0,0,.15)}
.photo img{width:100%;height:100%;object-fit:cover;border-radius:inherit}
.photo-circle{border-radius:50%}.photo-rounded{border-radius:18px}.photo-square{border-radius:0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.bar-row{margin-bottom:7px;font-size:9pt}.bar{height:6px;border-radius:3px;background:color-mix(in srgb,currentColor 15%,transparent);margin-top:3px}
.bar i{display:block;height:100%;border-radius:3px;background:var(--fill,var(--accent))}
.tags{display:flex;flex-wrap:wrap;gap:6px}
.tag{padding:3px 10px;border-radius:999px;font-size:8.5pt;background:var(--fill,var(--accent));color:#fff}
.tags.soft .tag{background:transparent;border:1px solid currentColor;color:inherit;opacity:.85}
.dot-row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;font-size:9pt}
.dot-row small{opacity:.65;font-size:8pt;margin-left:4px}
.dots{display:inline-flex;gap:4px}.dots i{width:9px;height:9px;border-radius:50%;background:color-mix(in srgb,currentColor 18%,transparent)}
.dots i.on{background:var(--fill,var(--accent))}
.plain{list-style:none}.plain li{padding:3px 0;border-bottom:1px dashed color-mix(in srgb,currentColor 20%,transparent);font-size:9pt}
.h-underline .sh{padding-bottom:5px;border-bottom:2px solid var(--accent)}
.h-leftbar .sh{padding-left:10px;border-left:4px solid var(--accent2)}
.h-lineafter .sh{display:flex;align-items:center;gap:10px}.h-lineafter .sh::after{content:"";flex:1;height:1px;background:currentColor;opacity:.4}
.h-pill .sh span{display:inline-block;padding:3px 14px;border-radius:999px;background:var(--accent);color:#fff}
.h-boxed .sh span{display:inline-block;padding:2px 10px;border:2px solid currentColor}
.h-dotted .sh{padding-bottom:5px;border-bottom:2px dotted var(--accent2)}
.h-dotted .sh::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--accent2);margin-right:8px;vertical-align:middle}
.side{padding:30px 24px}
.side .photo{margin:0 auto 20px}
.side.dark{background:var(--side-bg);color:var(--side-text);--fill:var(--side-accent)}
.side.dark .sh,.side.dark .ic{color:var(--side-accent)}.side.dark .sh{border-color:var(--side-accent)}
.h-pill .side.dark .sh span{background:var(--side-accent);color:var(--side-bg)}
.side.dark .photo{border-color:var(--side-bg)}
.side.light{background:color-mix(in srgb,var(--accent) 7%,var(--paper))}
.side.tint{background:color-mix(in srgb,var(--accent2) 10%,var(--paper));border-right:3px solid var(--accent2)}
.side .contact{margin-bottom:20px}
.grid-side-l{display:grid;grid-template-columns:70mm 1fr;min-height:297mm}
.grid-side-l.thin{grid-template-columns:62mm 1fr;min-height:auto}
.grid-side-r{display:grid;grid-template-columns:1fr 68mm;min-height:297mm}
.nb{margin-bottom:18px}
.c-head{text-align:center;padding:34px 36px 18px;border-bottom:3px double var(--accent)}
.c-head .photo{margin:0 auto 12px}.c-head .nb{margin-bottom:10px}
.banner{background:var(--accent);color:#fff}
.banner-in{display:flex;align-items:center;gap:24px;padding:30px 36px 22px}
.banner .name{color:#fff}.banner .role{color:rgba(255,255,255,.85)}.banner .nb{margin:0}
.banner .photo{border-color:rgba(255,255,255,.6)}
.contact.strip{background:rgba(0,0,0,.22);padding:10px 36px;color:#fff}.contact.strip .ic{color:#fff}
.cols-21{display:grid;grid-template-columns:1.8fr 1fr;gap:28px}
.t-head{display:flex;align-items:center;gap:20px;padding:34px 36px 10px}
.t-head .nb{flex:1;margin:0}.t-mark{width:12px;align-self:stretch;background:linear-gradient(var(--accent),var(--accent2));border-radius:6px}
.t-contact{padding:8px 36px 12px;border-bottom:1px solid color-mix(in srgb,var(--accent) 25%,transparent)}
.timeline .s-exp .items,.timeline .s-edu .items{border-left:2px solid var(--accent2);margin-left:6px;padding-left:20px}
.timeline .s-exp .item,.timeline .s-edu .item{position:relative}
.timeline .s-exp .item::before,.timeline .s-edu .item::before{content:"";position:absolute;left:-27px;top:4px;width:12px;height:12px;border-radius:50%;background:var(--paper);border:3px solid var(--accent)}
.split-head{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:30px 36px 20px;border-bottom:4px solid var(--accent);background:color-mix(in srgb,var(--accent) 5%,var(--paper))}
.sh-left{display:flex;align-items:center;gap:18px}.sh-left .nb{margin:0}
.contact.right{align-items:flex-end;text-align:right}.contact.right li{flex-direction:row-reverse}
.rule-left{border-left:1px solid color-mix(in srgb,var(--accent) 25%,transparent);padding-left:22px}
.L-cards .page{background:color-mix(in srgb,var(--accent) 6%,#f4f5f7)}
.cards-wrap{padding:22px}
.card{background:var(--paper);border-radius:12px;padding:18px 20px;box-shadow:0 1px 4px rgba(0,0,0,.08);margin-bottom:14px}
.card-head{display:flex;flex-wrap:wrap;align-items:center;gap:20px;border-top:5px solid var(--accent)}
.card-head .nb{margin:0;flex:1}.card-head .contact{flex-basis:100%}
.cards{display:grid;grid-template-columns:1.7fr 1fr;gap:14px}
.g-head{display:flex;justify-content:space-between;align-items:center;padding:40px 36px 10px}.g-head .nb{margin:0}
.g-contact{padding:0 36px 16px}
.gutter .sec{display:grid;grid-template-columns:38mm 1fr;gap:18px;padding-top:14px;border-top:1px solid color-mix(in srgb,var(--text) 12%,transparent)}
.gutter .sh{font-size:10pt}
.topbar{height:12px;background:linear-gradient(90deg,var(--accent),var(--accent2))}
.x-head{text-align:center;padding:28px 36px 18px;border-bottom:1px solid color-mix(in srgb,var(--accent) 30%,transparent)}
.x-head .photo{margin:0 auto 12px}.x-head .nb{margin-bottom:10px}
.x-head .name{font-size:30pt;letter-spacing:3px;text-transform:uppercase;color:var(--text)}
.cols-x{display:grid;grid-template-columns:1fr 62mm;gap:26px}
.cols-x aside{border-left:2px solid var(--accent);padding-left:20px}
.a-head{background:linear-gradient(120deg,var(--accent),var(--accent2));clip-path:polygon(0 0,100% 0,100% 78%,0 100%);padding:34px 36px 54px;color:#fff}
.a-in{display:flex;justify-content:space-between;align-items:center}.a-in .nb{margin:0}
.a-head .name{color:#fff}.a-head .role{color:rgba(255,255,255,.85)}
@media print{body{background:none}.page{margin:0;box-shadow:none}}
@page{size:A4;margin:0}
"""


def font_url(t):
    fam = lambda f: f.replace(" ", "+") + ":wght@400;700"
    return f"https://fonts.googleapis.com/css2?family={fam(t['head'])}&family={fam(t['body'])}&display=swap"


def build(i):
    li, ti = i % 10, (i // 10 + i) % 10
    layout_name, layout_fn = LAYOUTS[li]
    t = THEMES[ti]
    o = dict(heading=HEADINGS[(i // 10 + 2 * i) % 6], skill=SKILL_STYLES[(i // 3) % 4], photo=PHOTOS[(i // 7 + i) % 4])
    p = PERSONAS[(i // 10) % 4]
    vars_css = (f":root{{--accent:{t['accent']};--accent2:{t['accent2']};--text:{t['text']};--muted:{t['muted']};"
                f"--paper:{t['paper']};--side-bg:{t['side_bg']};--side-text:{t['side_text']};"
                f"--side-accent:{t['side_accent']};--head:'{t['head']}';--body:'{t['body']}'}}")
    label = f"{layout_name} · {t['key'].title()}"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(p['name'])} – CV (Template {i + 1}: {e(label)})</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_url(t)}" rel="stylesheet">
<style>{vars_css}{BASE_CSS}</style>
</head>
<body class="L-{layout_name.lower().replace(' ', '-')} h-{o['heading']}">
<!-- Template {i + 1}: layout={layout_name}, theme={t['key']}, headings={o['heading']}, skills={o['skill']}, photo={o['photo']} -->
<!-- To use a real photo, replace the initials inside <div class="photo ..."> with <img src="photo.jpg" alt=""> -->
<div class="page">
{layout_fn(p, o)}
</div>
</body>
</html>
"""
    return doc, label, o


def main():
    os.makedirs(OUT, exist_ok=True)
    cards = []
    for i in range(100):
        doc, label, o = build(i)
        fn = f"template{i + 1}.html"
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(doc)
        cards.append(f'<a class="c" href="{fn}" target="_blank"><div class="fr"><iframe src="{fn}" loading="lazy" '
                     f'tabindex="-1" scrolling="no"></iframe></div><div class="cap"><b>Template {i + 1}</b>'
                     f'<span>{e(label)} · {o["heading"]} · {o["skill"]}</span></div></a>')
    index = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>100 Classic CV Templates (v1)</title>
<style>body{{font-family:system-ui,sans-serif;background:#f1f3f6;margin:0;padding:30px}}h1{{margin:0 0 20px}}a.back{{color:#666}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:22px}}
.c{{background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,.08);text-decoration:none;color:#222;transition:transform .15s}}
.c:hover{{transform:translateY(-4px)}}.fr{{height:300px;overflow:hidden;position:relative;background:#e9ebef}}
.fr iframe{{width:850px;height:1200px;border:0;transform:scale(.25);transform-origin:0 0;pointer-events:none;position:absolute;left:0;top:0}}
.cap{{padding:10px 12px;display:flex;flex-direction:column;gap:2px}}.cap span{{font-size:12px;color:#666}}</style></head>
<body><p><a class="back" href="../index.html">← All levels</a></p><h1>100 Classic CV Templates (v1)</h1><div class="g">{''.join(cards)}</div></body></html>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index)
    print("Generated 100 templates + index.html in", OUT)


if __name__ == "__main__":
    main()
