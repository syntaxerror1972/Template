#!/usr/bin/env python3
"""Generates 100 cinematic, animated, interactive HTML CV templates
(template1.html ... template100.html) + index.html gallery.

Each template = layout (10) x FX world (10) + heading style (6) + skill display (5)
+ photo style (4) + sample persona (4).

FX worlds: Matrix rain, Cyberpunk neon grid, Robotic HUD, Mechanical gears,
Cinematic film, Neural network, Retro terminal, Space warp, Holographic aurora,
Engineering blueprint.

Edit data below and re-run:  python3 generate.py
"""
import html
import math
import os

OUT = os.path.dirname(os.path.abspath(__file__))
e = html.escape

# --------------------------------------------------------------------------- sample people
PERSONAS = [
    {
        "name": "Alex Morgan", "title": "Senior Software Engineer",
        "email": "alex.morgan@email.com", "phone": "+1 555 123 4567",
        "location": "Austin, TX", "web": "alexmorgan.dev", "linkedin": "linkedin.com/in/alexmorgan",
        "summary": "Software engineer with 8+ years of experience building scalable web platforms and APIs. "
                   "Passionate about clean architecture, mentoring, and shipping products that users love.",
        "experience": [
            ("Senior Software Engineer", "Northwind Labs", "2021 – Present", "Austin, TX",
             ["Led a team of 6 engineers to rebuild the billing platform, cutting failures by 40%.",
              "Designed event-driven microservices handling 2M+ requests per day.",
              "Introduced code review guidelines and CI pipelines adopted company-wide."]),
            ("Software Engineer", "BrightPath Software", "2018 – 2021", "Dallas, TX",
             ["Built customer-facing dashboards in React and TypeScript.",
              "Reduced page load times by 55% through caching and code splitting.",
              "Mentored 4 junior developers through onboarding."]),
            ("Junior Developer", "Pixel Forge Studio", "2016 – 2018", "Houston, TX",
             ["Developed REST APIs in Python and Node.js.",
              "Wrote automated tests raising coverage from 30% to 85%.",
              "Collaborated with designers on responsive UI components."]),
        ],
        "education": [
            ("B.Sc. Computer Science", "University of Texas", "2012 – 2016", "GPA 3.8 / 4.0"),
            ("Cloud Architecture Program", "Online Tech Academy", "2020", "Professional certificate"),
        ],
        "skills": [("JavaScript / TypeScript", 95), ("Python", 85), ("React", 90), ("Node.js", 88),
                   ("AWS", 80), ("Docker / K8s", 75), ("PostgreSQL", 82), ("System Design", 85)],
        "languages": [("English", 5), ("Spanish", 3), ("German", 2)],
        "certs": [("AWS Certified Solutions Architect", "2022"), ("Certified Scrum Master", "2020")],
        "projects": [("OpenMetrics Dashboard", "Open-source monitoring dashboard with 3k+ GitHub stars."),
                     ("TaskFlow CLI", "Developer productivity tool used by 500+ engineers.")],
        "interests": ["Hiking", "Chess", "Open Source", "Photography"],
    },
    {
        "name": "Priya Sharma", "title": "Marketing Manager",
        "email": "priya.sharma@email.com", "phone": "+44 7700 900123",
        "location": "London, UK", "web": "priyasharma.co", "linkedin": "linkedin.com/in/priyasharma",
        "summary": "Results-driven marketing manager with 7 years of experience in digital campaigns, "
                   "brand strategy, and growth marketing across B2B and B2C markets.",
        "experience": [
            ("Marketing Manager", "Bluebell Brands", "2020 – Present", "London, UK",
             ["Grew organic traffic by 120% in 18 months through a content-led SEO strategy.",
              "Managed a £1.2M annual budget across paid search, social and display.",
              "Launched 3 product campaigns generating 15k+ qualified leads."]),
            ("Digital Marketing Specialist", "Harbor & Co", "2017 – 2020", "Manchester, UK",
             ["Ran email automation programs with 38% average open rates.",
              "Improved paid social ROAS from 2.1x to 4.3x.",
              "Coordinated with sales to align messaging and lead scoring."]),
            ("Marketing Assistant", "Greenleaf Media", "2015 – 2017", "Leeds, UK",
             ["Produced weekly social content for 12 client accounts.",
              "Assisted with event planning for 20+ industry events.",
              "Compiled monthly performance reports for stakeholders."]),
        ],
        "education": [
            ("M.A. Marketing & Communications", "University of Leeds", "2013 – 2015", "Distinction"),
            ("B.A. Business Administration", "University of Leeds", "2010 – 2013", "First Class Honours"),
        ],
        "skills": [("SEO / SEM", 92), ("Content Strategy", 90), ("Google Analytics", 88), ("Paid Social", 85),
                   ("Email Automation", 80), ("Brand Strategy", 87), ("Copywriting", 84), ("Leadership", 82)],
        "languages": [("English", 5), ("Hindi", 5), ("French", 3)],
        "certs": [("Google Ads Certification", "2023"), ("HubSpot Inbound Marketing", "2021")],
        "projects": [("Rebrand 2022", "Led full rebrand across 6 markets, lifting brand recall by 25%."),
                     ("Growth Playbook", "Internal playbook adopted by 4 regional teams.")],
        "interests": ["Travel", "Yoga", "Podcasts", "Cooking"],
    },
    {
        "name": "Daniel Okafor", "title": "Financial Analyst",
        "email": "daniel.okafor@email.com", "phone": "+1 555 987 6543",
        "location": "New York, NY", "web": "danielokafor.com", "linkedin": "linkedin.com/in/danielokafor",
        "summary": "Detail-oriented financial analyst with 6 years of experience in forecasting, valuation, "
                   "and investment analysis. Skilled at turning complex data into clear decisions.",
        "experience": [
            ("Senior Financial Analyst", "Summit Capital Group", "2021 – Present", "New York, NY",
             ["Built 3-statement models supporting $250M in investment decisions.",
              "Automated monthly reporting, saving 30 analyst hours per month.",
              "Presented quarterly forecasts to the executive committee."]),
            ("Financial Analyst", "Meridian Partners", "2018 – 2021", "Boston, MA",
             ["Performed DCF and comparables valuations for 40+ companies.",
              "Identified cost savings of $1.8M through variance analysis.",
              "Supported due diligence for two acquisitions."]),
            ("Junior Analyst", "Oakridge Advisory", "2017 – 2018", "Boston, MA",
             ["Maintained financial databases and client reports.",
              "Prepared pitch book materials for senior bankers.",
              "Conducted industry and market research."]),
        ],
        "education": [
            ("MBA, Finance", "Columbia Business School", "2015 – 2017", "Dean's List"),
            ("B.Sc. Economics", "University of Lagos", "2010 – 2014", "First Class"),
        ],
        "skills": [("Financial Modeling", 95), ("Excel / VBA", 92), ("Valuation", 90), ("SQL", 78),
                   ("Power BI", 82), ("Forecasting", 88), ("Python", 70), ("Risk Analysis", 84)],
        "languages": [("English", 5), ("Yoruba", 5), ("French", 2)],
        "certs": [("CFA Level III Candidate", "2024"), ("Financial Modeling & Valuation Analyst", "2019")],
        "projects": [("Portfolio Risk Model", "Monte Carlo risk tool adopted by the investment team."),
                     ("Budget Automation", "Python pipeline replacing 15 manual spreadsheets.")],
        "interests": ["Basketball", "Investing", "Reading", "Mentoring"],
    },
    {
        "name": "Sofia Rossi", "title": "UX / UI Designer",
        "email": "sofia.rossi@email.com", "phone": "+39 345 678 9012",
        "location": "Milan, Italy", "web": "sofiarossi.design", "linkedin": "linkedin.com/in/sofiarossi",
        "summary": "Product designer with 5 years of experience crafting intuitive digital experiences. "
                   "I combine user research, interaction design, and visual craft to solve real problems.",
        "experience": [
            ("Senior Product Designer", "Lumen Digital", "2022 – Present", "Milan, Italy",
             ["Redesigned the onboarding flow, increasing activation by 32%.",
              "Built and maintained a design system used by 5 product teams.",
              "Ran 40+ user interviews and usability studies."]),
            ("UI Designer", "Studio Vela", "2019 – 2022", "Rome, Italy",
             ["Designed web and mobile apps for 15+ clients.",
              "Created high-fidelity prototypes in Figma.",
              "Partnered with developers to ensure pixel-perfect delivery."]),
            ("Design Intern", "Arco Creative", "2018 – 2019", "Florence, Italy",
             ["Produced brand assets and marketing visuals.",
              "Assisted with wireframes and user flows.",
              "Contributed to 3 award-shortlisted campaigns."]),
        ],
        "education": [
            ("M.A. Interaction Design", "Politecnico di Milano", "2016 – 2018", "110/110 cum laude"),
            ("B.A. Graphic Design", "Accademia di Belle Arti", "2013 – 2016", "Honours"),
        ],
        "skills": [("Figma", 95), ("User Research", 88), ("Prototyping", 92), ("Design Systems", 90),
                   ("Illustrator", 80), ("HTML / CSS", 72), ("Accessibility", 84), ("Motion Design", 70)],
        "languages": [("Italian", 5), ("English", 4), ("Spanish", 3)],
        "certs": [("Google UX Design Certificate", "2021"), ("NN/g UX Certification", "2023")],
        "projects": [("Healthy Habits App", "Concept app featured in a design showcase."),
                     ("Museum Wayfinding", "Accessible signage and mobile guide for a city museum.")],
        "interests": ["Illustration", "Ceramics", "Cycling", "Film"],
    },
]

# --------------------------------------------------------------------------- FX worlds
# scene = canvas animation, name = name reveal effect, intro = opening sequence
FX = [
    dict(key="matrix", title="Matrix Code", scene="matrix", name="decode", intro="decode",
         accent="#00ff66", accent2="#00b347", text="#b9f6cb", muted="#55b874", paper="#020a04", bg="#000000",
         side_bg="#00180a", side_text="#b9f6cb", side_accent="#00ff66", on="#001a08",
         head="Share Tech Mono", body="Fira Code"),
    dict(key="cyber", title="Cyberpunk Neon", scene="cyber", name="glitch", intro="glitch",
         accent="#ff2a6d", accent2="#05d9e8", text="#f3eaff", muted="#a98fd6", paper="#0d0221", bg="#0d0221",
         side_bg="#1a0638", side_text="#f3eaff", side_accent="#05d9e8", on="#0d0221",
         head="Orbitron", body="Rajdhani"),
    dict(key="hud", title="Robotic HUD", scene="hud", name="decode", intro="hud",
         accent="#00e5ff", accent2="#ff9f1c", text="#d7f6ff", muted="#6fa3b8", paper="#03111d", bg="#010a12",
         side_bg="#052033", side_text="#d7f6ff", side_accent="#ff9f1c", on="#03111d",
         head="Exo 2", body="Titillium Web"),
    dict(key="gears", title="Mechanical Gears", scene="embers", name="rise", intro=None,
         accent="#d4a24c", accent2="#c46a2b", text="#f0e2c8", muted="#a8916b", paper="#1c1611", bg="#110d09",
         side_bg="#2a2018", side_text="#f0e2c8", side_accent="#e8b765", on="#1c1611",
         head="Bebas Neue", body="Barlow"),
    dict(key="cinema", title="Cinematic Film", scene="dust", name="rise", intro="cine",
         accent="#e6b54a", accent2="#d4573b", text="#eee6d6", muted="#9a8f7a", paper="#0b0a09", bg="#030303",
         side_bg="#15120f", side_text="#eee6d6", side_accent="#e6b54a", on="#0b0a09",
         head="Cinzel", body="Montserrat"),
    dict(key="neural", title="Neural Network", scene="net", name="shimmer", intro=None,
         accent="#8b6cff", accent2="#00d4ff", text="#e3e8ff", muted="#8a93b8", paper="#0a0f1f", bg="#060914",
         side_bg="#11183a", side_text="#e3e8ff", side_accent="#00d4ff", on="#0a0f1f",
         head="Space Grotesk", body="Inter"),
    dict(key="terminal", title="Retro Terminal", scene="wave", name="decode", intro="boot",
         accent="#ffb000", accent2="#ff7a00", text="#ffd58a", muted="#b08a3e", paper="#0c0a05", bg="#050402",
         side_bg="#171208", side_text="#ffd58a", side_accent="#ffb000", on="#0c0a05",
         head="IBM Plex Mono", body="IBM Plex Mono"),
    dict(key="space", title="Space Warp", scene="warp", name="rise", intro="space",
         accent="#8ab4ff", accent2="#ff7ad9", text="#e6ecff", muted="#8892b8", paper="#050816", bg="#000000",
         side_bg="#0b1030", side_text="#e6ecff", side_accent="#ff7ad9", on="#050816",
         head="Audiowide", body="Exo 2"),
    dict(key="holo", title="Holographic Aurora", scene="bokeh", name="shimmer", intro=None,
         accent="#6ee7f9", accent2="#c084fc", text="#eef2ff", muted="#9aa5c8", paper="#0b1020", bg="#070a16",
         side_bg="#121a35", side_text="#eef2ff", side_accent="#c084fc", on="#0b1020",
         head="Syne", body="Manrope"),
    dict(key="blueprint", title="Engineering Blueprint", scene="blue", name="decode", intro=None,
         accent="#ffffff", accent2="#7fd3ff", text="#eaf4ff", muted="#9cc3ee", paper="#0b2a5b", bg="#082150",
         side_bg="#0a2350", side_text="#eaf4ff", side_accent="#7fd3ff", on="#0b2a5b",
         head="Roboto Mono", body="Roboto Condensed"),
]
SINGLE_WEIGHT = {"Share Tech Mono", "Bebas Neue", "Audiowide"}

HEADINGS = ["underline", "leftbar", "lineafter", "pill", "boxed", "dotted"]
SKILL_STYLES = ["bars", "rings", "matrix", "tags", "dots"]
PHOTOS = ["circle", "rounded", "square", "none"]

ICONS = {
    "email": '<path d="M3 5h18v14H3z"/><path d="M3 6l9 7 9-7"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
    "location": '<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "web": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3.5 3 3.5 17 0 20M12 2c-3.5 3-3.5 17 0 20"/>',
    "linkedin": '<rect x="2" y="2" width="20" height="20" rx="3"/><path d="M7 10v7M7 7v.01M11 17v-7M11 13a3 3 0 0 1 6 0v4"/>',
}
SEC_ICONS = {
    "Profile": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    "Experience": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 12h18"/>',
    "Education": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    "Skills": '<rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "Languages": ICONS["web"],
    "Certifications": '<circle cx="12" cy="9" r="6"/><path d="M8 14l-2 8 6-3 6 3-2-8"/>',
    "Projects": '<path d="M12 2c4 3 6 7 5 12l-3 3h-4l-3-3C6 9 8 5 12 2z"/><circle cx="12" cy="9" r="2"/><path d="M7 17l-3 4M17 17l3 4"/>',
    "Interests": '<path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-3 4.5 4.5 0 0 1 8 3c0 6-8 11-8 11z"/>',
}


def svg(paths, cls):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'


# --------------------------------------------------------------------------- components
def contact(p, cls="contact"):
    items = "".join(f'<li title="Click to copy">{svg(ICONS[k], "ic")}<span>{e(p[k])}</span></li>'
                    for k in ("email", "phone", "location", "web", "linkedin"))
    return f'<ul class="{cls}">{items}</ul>'


def photo(p, style):
    if style == "none":
        return ""
    initials = "".join(w[0] for w in p["name"].split()[:2])
    return f'<div class="photo photo-{style}"><b>{initials}</b></div>'


def sec(title, body, cls=""):
    return (f'<section class="sec {cls}"><h2 class="sh">{svg(SEC_ICONS[title], "si")}<span>{e(title)}</span></h2>'
            f'<div class="sb">{body}</div></section>')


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
        f'<div class="org">{e(s)}</div><div class="note">{e(n)}</div></div>'
        for d, s, dt, n in p["education"])
    return sec("Education", f'<div class="items">{items}</div>', "s-edu")


def dots(n):
    return '<span class="dots">' + "".join(
        f'<i class="{"on" if k < n else ""}" style="--k:{k}"></i>' for k in range(5)) + "</span>"


def skills(p, style):
    sk = p["skills"]
    if style == "bars":
        body = "".join(
            f'<div class="bar-row"><div class="br-h"><span>{e(n)}</span><b><i class="num" data-n="{v}">{v}</i>%</b></div>'
            f'<div class="bar"><i style="--w:{v}%"></i></div></div>' for n, v in sk)
    elif style == "rings":
        c = 2 * math.pi * 24
        body = '<div class="rings">' + "".join(
            f'<div class="ring"><svg viewBox="0 0 60 60"><circle class="tr" cx="30" cy="30" r="24"/>'
            f'<circle class="pr" cx="30" cy="30" r="24" style="--off:{c * (1 - v / 100):.1f}px"/></svg>'
            f'<b class="num" data-n="{v}">{v}</b><span>{e(n)}</span></div>' for n, v in sk) + "</div>"
    elif style == "matrix":
        rows = ""
        for n, v in sk:
            lit = round(v / 10)
            cells = "".join(
                f'<i class="{"on" if k < lit else ""}" style="--d:{k * 70}ms;--o:{0.35 + 0.065 * k:.2f}"></i>'
                for k in range(10))
            rows += f'<div class="mx-row"><span>{e(n)}</span><div class="mx">{cells}</div></div>'
        body = f'<div class="mx-head"><span>SKILL MATRIX</span><span>LVL 0 → 10</span></div>{rows}'
    elif style == "tags":
        body = '<div class="tags">' + "".join(
            f'<span class="tag" style="--k:{k}">{e(n)}</span>' for k, (n, _) in enumerate(sk)) + "</div>"
    else:
        body = "".join(f'<div class="dot-row"><span>{e(n)}</span>{dots(round(v / 20))}</div>' for n, v in sk)
    return sec("Skills", f'<div class="skills sk-{style}">{body}</div>', "s-skills")


def languages(p):
    words = {5: "Native", 4: "Fluent", 3: "Intermediate", 2: "Basic", 1: "Beginner"}
    body = "".join(f'<div class="dot-row"><span>{e(n)} <small>{words[v]}</small></span>{dots(v)}</div>'
                   for n, v in p["languages"])
    return sec("Languages", body, "s-lang")


def certs(p):
    body = "".join(f'<div class="cert"><b>{e(n)}</b><span class="date">{e(y)}</span></div>' for n, y in p["certs"])
    return sec("Certifications", body, "s-certs")


def projects(p):
    body = "".join(f'<div class="proj"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in p["projects"])
    return sec("Projects", body, "s-proj")


def interests(p):
    return sec("Interests", '<div class="tags soft">' + "".join(
        f'<span class="tag" style="--k:{k}">{e(i)}</span>' for k, i in enumerate(p["interests"])) + "</div>", "s-int")


def name_block(p, cls="nb"):
    return f'<div class="{cls}"><h1 class="name">{e(p["name"])}</h1><div class="role">{e(p["title"])}</div></div>'


# --------------------------------------------------------------------------- layouts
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


# --------------------------------------------------------------------------- FX extras (html)
def gear_svg(teeth, ro, ri, cls, style):
    pts = []
    step = 2 * math.pi / teeth
    for k in range(teeth):
        for frac, r in ((0, ri), (0.12, ro), (0.45, ro), (0.57, ri)):
            a = k * step + frac * step
            pts.append(f"{r * math.cos(a):.1f},{r * math.sin(a):.1f}")
    d = "M" + " L".join(pts) + "Z"
    circ = lambda cx, cy, r: f" M{cx + r:.1f},{cy:.1f} a{r:.1f},{r:.1f} 0 1 0 {-2 * r:.1f},0 a{r:.1f},{r:.1f} 0 1 0 {2 * r:.1f},0Z"
    d += circ(0, 0, ri * 0.22)
    for k in range(6):
        a = k * math.pi / 3
        d += circ(ri * 0.58 * math.cos(a), ri * 0.58 * math.sin(a), ri * 0.17)
    s = ro * 2 + 4
    return (f'<svg class="{cls}" style="{style}" width="{s:.0f}" height="{s:.0f}" viewBox="{-ro - 2} {-ro - 2} {s} {s}">'
            f'<path fill-rule="evenodd" d="{d}"/></svg>')


def fx_extras(t, p, level=3):
    k = t["key"]
    out = ""
    if k == "gears":
        out += ('<div class="gearbox">'
                + gear_svg(28, 230, 205, "g g1", "right:-140px;top:-140px")
                + gear_svg(14, 118, 96, "g g2", "right:262px;top:96px")
                + gear_svg(22, 180, 158, "g g1 slow", "left:-110px;bottom:-110px")
                + gear_svg(11, 92, 74, "g g2 slow", "left:190px;bottom:40px")
                + gear_svg(9, 70, 55, "g g1", "left:40px;top:38vh") + "</div>")
    if k == "holo":
        out += '<div class="aurora"><i></i><i></i><i></i></div>'
    if k in ("cinema", "space"):
        out += '<div id="vig"></div>'
    if level == 3 or k == "cinema":
        out += '<div id="grain"></div>'

    name, title = e(p["name"]), e(p["title"])
    intro = t["intro"]
    if intro == "decode":
        out += (f'<div id="intro"><div class="intro-in mono"><div class="dec" data-text="ESTABLISHING SECURE LINK..."></div>'
                f'<div class="dec" data-text="DECRYPTING PROFILE: {name.upper()}"></div>'
                f'<div class="dec" data-text="ACCESS GRANTED_"></div><small>click to skip</small></div></div>')
    elif intro == "glitch":
        out += (f'<div id="intro"><div class="intro-in"><h1 class="glitch" data-text="{name}">{name}</h1>'
                f'<small>// LOADING CV.EXE</small><div class="loadbar"><i></i></div></div></div>')
    elif intro == "hud":
        out += (f'<div id="intro"><div class="intro-in"><div class="hud-rings"><i></i><i></i><i></i><b>◎</b></div>'
                f'<div class="dec" data-text="IDENTITY SCAN COMPLETE"></div><small>ACCESS GRANTED · {name.upper()}</small></div></div>')
    elif intro == "cine":
        out += (f'<div id="intro" class="cine"><div class="lb t"></div><div class="lb b"></div><div class="intro-in">'
                f'<small>A CAREER IN THREE ACTS</small><h1>{name}</h1><small>{title}</small></div></div>')
    elif intro == "boot":
        lines = ["[ OK ] Initializing CV kernel v2.6", "[ OK ] Mounting /experience",
                 f"[ OK ] Loading skills module ({len(p['skills'])} entries)", "[ OK ] Verifying credentials",
                 f"&gt; Launching profile: {name}<span class='caret'></span>"]
        ps = "".join(f'<p style="--d:{k * 0.38:.2f}s">{l}</p>' for k, l in enumerate(lines))
        out += f'<div id="intro"><div class="intro-in mono boot">{ps}</div></div>'
    elif intro == "space":
        out += (f'<div id="intro" class="clear"><div class="intro-in"><small>ENGAGING HYPERDRIVE · DESTINATION</small>'
                f'<h1 class="track">{name}</h1><small>{title}</small></div></div>')
    return out


# --------------------------------------------------------------------------- CSS
BASE_CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:auto}
body{background:var(--bg);font-family:var(--body),system-ui,sans-serif;color:var(--text);font-size:10pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact;overflow-x:hidden}
#fx{position:fixed;inset:0;z-index:0;pointer-events:none}
.page{width:210mm;min-height:297mm;margin:40px auto 90px;position:relative;z-index:2;overflow:hidden;
 background:color-mix(in srgb,var(--paper) 86%,transparent);backdrop-filter:blur(5px);-webkit-backdrop-filter:blur(5px);
 border:1px solid color-mix(in srgb,var(--accent) 30%,transparent);
 box-shadow:0 0 40px color-mix(in srgb,var(--accent) 20%,transparent),0 20px 60px rgba(0,0,0,.6)}
h1,h2,h3{font-family:var(--head),Georgia,serif;line-height:1.2}
.pad{padding:26px 36px}
.name{font-size:26pt;font-weight:700;color:var(--accent);letter-spacing:.3px;text-shadow:0 0 18px color-mix(in srgb,var(--accent) 45%,transparent)}
.role{font-size:12pt;color:var(--muted);margin-top:4px;letter-spacing:2px;text-transform:uppercase;min-height:1.4em}
.nb.big .name{font-size:30pt}.nb.huge .name{font-size:40pt;font-weight:400}
.nb{margin-bottom:18px}
.caret{display:inline-block;width:.55em;height:1em;background:var(--accent);vertical-align:-2px;margin-left:3px;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
/* sections + reveal */
.sec{margin-bottom:18px;opacity:0;transform:translateY(24px);transition:opacity .8s ease,transform .8s cubic-bezier(.2,.8,.2,1),filter .8s,clip-path .9s ease}
.sec.in{opacity:1;transform:none}
.sec:last-child{margin-bottom:0}
.sh{font-size:12pt;color:var(--accent);margin-bottom:10px;text-transform:uppercase;letter-spacing:1.5px;position:relative}
.si{width:18px;height:18px;vertical-align:-3px;margin-right:8px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 4px var(--accent));transition:transform .4s;flex:none}
.sec:hover .si{animation:pop .6s ease}
@keyframes pop{50%{transform:scale(1.45) rotate(-14deg)}}
.item{margin-bottom:12px;padding-left:0;transition:padding .3s}.item:last-child{margin-bottom:0}
.item:hover{padding-left:6px}.item:hover h3{color:var(--accent)}
.ih{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.ih h3,.proj h3{font-size:11pt;font-weight:700;transition:color .3s}
.date{font-size:8.5pt;color:var(--muted);white-space:nowrap;font-weight:600}
.org{color:var(--accent2);font-weight:600;font-size:9.5pt}
.note{color:var(--muted);font-size:9pt}
.item ul{margin:4px 0 0 16px}.item li{margin-bottom:2px}
.item li::marker{color:var(--accent)}
.proj{margin-bottom:8px;padding:8px 10px;border-radius:8px;border:1px solid transparent;transition:border-color .3s,background .3s}
.proj:hover{border-color:color-mix(in srgb,var(--accent) 45%,transparent);background:color-mix(in srgb,var(--accent) 7%,transparent)}
.proj p{color:var(--muted)}
.cert{display:flex;justify-content:space-between;gap:8px;margin-bottom:6px}
.tilt{transition:transform .2s ease-out;will-change:transform}
/* contact */
.contact{list-style:none;display:flex;flex-direction:column;gap:6px;font-size:9pt}
.contact li{display:flex;align-items:center;gap:8px;word-break:break-word;cursor:pointer;transition:color .25s,transform .25s}
.contact li:hover{color:var(--accent);transform:translateX(3px)}
.contact.inline{flex-direction:row;flex-wrap:wrap;gap:6px 18px}
.contact.center{justify-content:center}
.ic{width:15px;height:15px;flex:none;color:var(--accent);fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;transition:transform .3s,filter .3s}
.contact li:hover .ic{transform:scale(1.35) rotate(-12deg);filter:drop-shadow(0 0 6px var(--accent))}
/* photo */
.photo{width:96px;height:96px;flex:none;position:relative;display:flex;align-items:center;justify-content:center;font-family:var(--head);font-size:30pt;font-weight:700;color:var(--on);background:linear-gradient(135deg,var(--accent),var(--accent2));border:4px solid var(--paper);box-shadow:0 0 24px color-mix(in srgb,var(--accent) 50%,transparent)}
.photo b{font-weight:700}
.photo img{width:100%;height:100%;object-fit:cover;border-radius:inherit}
.photo::after{content:"";position:absolute;inset:-11px;border:2px dashed var(--accent2);border-radius:inherit;animation:spin 16s linear infinite}
.photo::before{content:"";position:absolute;inset:-19px;border:1px solid var(--accent);border-top-color:transparent;border-bottom-color:transparent;border-radius:inherit;animation:spin 7s linear infinite reverse;opacity:.7}
.photo-circle{border-radius:50%}.photo-rounded{border-radius:20px}.photo-square{border-radius:0}
@keyframes spin{to{transform:rotate(360deg)}}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:24px}
/* skills: bars */
.bar-row{margin-bottom:8px;font-size:9pt}.br-h{display:flex;justify-content:space-between}.br-h b{color:var(--fill,var(--accent));font-size:8.5pt}
.bar{height:6px;border-radius:3px;background:color-mix(in srgb,currentColor 14%,transparent);margin-top:3px;overflow:hidden}
.bar i{display:block;height:100%;width:0;border-radius:3px;background:linear-gradient(90deg,var(--fill,var(--accent)),var(--accent2));box-shadow:0 0 10px var(--fill,var(--accent));transition:width 1.5s cubic-bezier(.2,.8,.2,1) .2s;position:relative;overflow:hidden}
.bar i::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:translateX(-100%);animation:sweep 2.8s ease-in-out infinite}
@keyframes sweep{60%,100%{transform:translateX(100%)}}
.in .bar i{width:var(--w)}
/* skills: rings */
.rings{display:grid;grid-template-columns:repeat(auto-fill,minmax(66px,1fr));gap:10px 6px}
.ring{position:relative;text-align:center;font-size:7.5pt;line-height:1.2;cursor:default}
.ring svg{width:58px;height:58px;display:block;margin:0 auto 3px;transform:rotate(-90deg)}
.ring circle{fill:none;stroke-width:5}.ring .tr{stroke:color-mix(in srgb,currentColor 14%,transparent)}
.ring .pr{stroke:var(--fill,var(--accent));stroke-linecap:round;stroke-dasharray:150.8;stroke-dashoffset:150.8;transition:stroke-dashoffset 1.8s cubic-bezier(.2,.8,.2,1) .2s;filter:drop-shadow(0 0 4px var(--fill,var(--accent)))}
.in .ring .pr{stroke-dashoffset:var(--off)}
.ring b{position:absolute;top:19px;left:0;right:0;font-size:10pt;color:var(--fill,var(--accent))}
.ring b::after{content:"%";font-size:6.5pt}
/* skills: matrix */
.mx-head{display:flex;justify-content:space-between;font-size:7pt;letter-spacing:1.5px;opacity:.6;margin-bottom:6px;font-family:monospace}
.mx-row{display:grid;grid-template-columns:minmax(0,1fr) 46%;align-items:center;gap:8px;margin-bottom:5px;font-size:8.5pt}
.side .mx-row,.cols-21 aside .mx-row,.cols-x aside .mx-row,.cards .col:last-child .mx-row{grid-template-columns:1fr;gap:2px}
.mx{display:grid;grid-template-columns:repeat(10,1fr);gap:2px}
.mx i{height:10px;border-radius:1px;background:color-mix(in srgb,currentColor 10%,transparent);transition:background .2s,box-shadow .2s,opacity .2s;transition-delay:var(--d)}
.in .mx i.on{background:var(--fill,var(--accent));opacity:var(--o);box-shadow:0 0 6px var(--fill,var(--accent))}
.mx-row:hover .mx i.on{opacity:1}
/* tags */
.tags{display:flex;flex-wrap:wrap;gap:6px}
.tag{padding:3px 10px;border-radius:999px;font-size:8.5pt;background:var(--fill,var(--accent));color:var(--on);opacity:0;transform:scale(.6);transition:opacity .4s,transform .4s cubic-bezier(.34,1.56,.64,1),box-shadow .3s;transition-delay:calc(var(--k)*70ms)}
.in .tag{opacity:1;transform:none}
.tag:hover{transform:translateY(-3px) scale(1.06);box-shadow:0 0 14px var(--fill,var(--accent));transition-delay:0s}
.tags.soft .tag{background:transparent;border:1px solid currentColor;color:inherit}
/* dots */
.dot-row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;font-size:9pt}
.dot-row small{opacity:.65;font-size:8pt;margin-left:4px}
.dots{display:inline-flex;gap:4px;flex:none}.dots i{width:9px;height:9px;border-radius:50%;background:color-mix(in srgb,currentColor 16%,transparent);transition:background .3s,box-shadow .3s;transition-delay:calc(var(--k)*110ms + 250ms)}
.in .dots i.on{background:var(--fill,var(--accent));box-shadow:0 0 7px var(--fill,var(--accent))}
/* heading styles */
.h-underline .sh{padding-bottom:5px;border-bottom:2px solid var(--accent)}
.h-leftbar .sh{padding-left:10px;border-left:4px solid var(--accent2)}
.h-lineafter .sh{display:flex;align-items:center;gap:0}.h-lineafter .sh::after{content:"";flex:1;height:1px;margin-left:10px;background:linear-gradient(90deg,currentColor,transparent);opacity:.6}
.h-pill .sh span{display:inline-block;padding:3px 14px;border-radius:999px;background:var(--accent);color:var(--on)}
.h-boxed .sh span{display:inline-block;padding:2px 10px;border:2px solid currentColor}
.h-dotted .sh{padding-bottom:5px;border-bottom:2px dotted var(--accent2)}
/* sidebars */
.side{padding:34px 24px}
.side .photo{margin:6px auto 26px}
.side.dark{background:color-mix(in srgb,var(--side-bg) 92%,transparent);color:var(--side-text);--fill:var(--side-accent)}
.side.dark .sh,.side.dark .ic{color:var(--side-accent)}.side.dark .sh{border-color:var(--side-accent)}
.h-pill .side.dark .sh span{background:var(--side-accent);color:var(--side-bg)}
.side.light{background:color-mix(in srgb,var(--accent) 7%,transparent)}
.side.tint{background:color-mix(in srgb,var(--accent2) 9%,transparent);border-right:2px solid var(--accent2)}
.side .contact{margin-bottom:20px}
.grid-side-l{display:grid;grid-template-columns:70mm 1fr;min-height:297mm}
.grid-side-l.thin{grid-template-columns:62mm 1fr;min-height:auto}
.grid-side-r{display:grid;grid-template-columns:1fr 68mm;min-height:297mm}
/* L classic */
.c-head{text-align:center;padding:40px 36px 20px;border-bottom:3px double var(--accent)}
.c-head .photo{margin:0 auto 22px}.c-head .nb{margin-bottom:10px}
/* L banner */
.banner{background:linear-gradient(120deg,color-mix(in srgb,var(--accent) 28%,transparent),color-mix(in srgb,var(--accent2) 18%,transparent));border-bottom:1px solid var(--accent)}
.banner-in{display:flex;align-items:center;gap:30px;padding:34px 40px 24px}.banner .nb{margin:0}
.contact.strip{background:rgba(0,0,0,.3);padding:10px 36px}
.cols-21{display:grid;grid-template-columns:1.8fr 1fr;gap:28px}
/* L timeline */
.t-head{display:flex;align-items:center;gap:24px;padding:38px 40px 10px}
.t-head .nb{flex:1;margin:0}.t-mark{width:10px;align-self:stretch;background:linear-gradient(var(--accent),var(--accent2));border-radius:6px;box-shadow:0 0 14px var(--accent)}
.t-contact{padding:8px 36px 12px;border-bottom:1px solid color-mix(in srgb,var(--accent) 30%,transparent)}
.timeline .s-exp .items,.timeline .s-edu .items{border-left:2px solid var(--accent2);margin-left:6px;padding-left:20px}
.timeline .s-exp .item,.timeline .s-edu .item{position:relative}
.timeline .s-exp .item::before,.timeline .s-edu .item::before{content:"";position:absolute;left:-27px;top:4px;width:12px;height:12px;border-radius:50%;background:var(--paper);border:3px solid var(--accent);box-shadow:0 0 10px var(--accent);animation:pulse 2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 6px color-mix(in srgb,var(--accent) 0%,transparent),0 0 16px var(--accent)}}
/* L split */
.split-head{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:34px 36px 22px;border-bottom:3px solid var(--accent);background:color-mix(in srgb,var(--accent) 8%,transparent)}
.sh-left{display:flex;align-items:center;gap:30px}.sh-left .nb{margin:0}
.contact.right{align-items:flex-end;text-align:right}.contact.right li{flex-direction:row-reverse}
.rule-left{border-left:1px solid color-mix(in srgb,var(--accent) 30%,transparent);padding-left:22px}
/* L cards */
.L-cards .page{background:color-mix(in srgb,var(--paper) 45%,transparent)}
.cards-wrap{padding:22px}
.card{background:color-mix(in srgb,var(--paper) 88%,transparent);border:1px solid color-mix(in srgb,var(--accent) 22%,transparent);border-radius:12px;padding:18px 20px;margin-bottom:14px}
.card:hover{border-color:var(--accent);box-shadow:0 0 22px color-mix(in srgb,var(--accent) 30%,transparent)}
.card-head{display:flex;flex-wrap:wrap;align-items:center;gap:30px;border-top:4px solid var(--accent);padding:26px}
.card-head .nb{margin:0;flex:1}.card-head .contact{flex-basis:100%}
.cards{display:grid;grid-template-columns:1.7fr 1fr;gap:14px}
/* L gutter */
.g-head{display:flex;justify-content:space-between;align-items:center;padding:44px 44px 10px}.g-head .nb{margin:0}
.g-contact{padding:0 36px 16px}
.gutter .sec{display:grid;grid-template-columns:38mm 1fr;gap:18px;padding-top:14px;border-top:1px solid color-mix(in srgb,var(--accent) 18%,transparent)}
.gutter .sh{font-size:10pt}
/* L executive */
.topbar{height:8px;background:linear-gradient(90deg,var(--accent),var(--accent2),var(--accent));background-size:200%;animation:slide 4s linear infinite}
@keyframes slide{to{background-position:200% 0}}
.x-head{text-align:center;padding:34px 36px 18px;border-bottom:1px solid color-mix(in srgb,var(--accent) 30%,transparent)}
.x-head .photo{margin:0 auto 22px}.x-head .nb{margin-bottom:10px}
.x-head .name{font-size:28pt;letter-spacing:3px;text-transform:uppercase}
.cols-x{display:grid;grid-template-columns:1fr 62mm;gap:26px}
.cols-x aside{border-left:2px solid var(--accent);padding-left:20px}
/* L angled */
.a-head{background:linear-gradient(120deg,color-mix(in srgb,var(--accent) 35%,transparent),color-mix(in srgb,var(--accent2) 25%,transparent));clip-path:polygon(0 0,100% 0,100% 76%,0 100%);padding:38px 44px 60px}
.a-in{display:flex;justify-content:space-between;align-items:center}.a-in .nb{margin:0}

/* ===================== FX WORLDS ===================== */
/* name effects */
.glitch{position:relative}
.glitch::before,.glitch::after{content:attr(data-text);position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}
.glitch::before{color:var(--accent2);animation:gl1 2.6s infinite steps(1);clip-path:inset(100% 0 0 0)}
.glitch::after{color:#fff;animation:gl2 3.3s infinite steps(1);clip-path:inset(100% 0 0 0)}
@keyframes gl1{90%{clip-path:inset(15% 0 55% 0);transform:translate(-5px,0)}93%{clip-path:inset(55% 0 20% 0);transform:translate(5px,0)}96%{clip-path:inset(80% 0 4% 0);transform:translate(-3px,0)}99%{clip-path:inset(100% 0 0 0)}}
@keyframes gl2{86%{clip-path:inset(40% 0 40% 0);transform:translate(4px,0)}89%{clip-path:inset(5% 0 80% 0);transform:translate(-4px,0)}92%{clip-path:inset(100% 0 0 0)}}
.rise span{display:inline-block;opacity:0;transform:translateY(.7em) rotateX(90deg);animation:rise .8s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*55ms)}
@keyframes rise{to{opacity:1;transform:none}}
.shimmer{background:linear-gradient(90deg,var(--accent),var(--accent2),#fff,var(--accent2),var(--accent));background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 5s linear infinite}
@keyframes shine{to{background-position:250% 0}}

/* matrix */
.fx-matrix .name,.fx-matrix .sh{text-shadow:0 0 8px var(--accent)}
.fx-matrix .sh span::before{content:"> ";opacity:.7}
.fx-matrix .sec{filter:blur(8px)}.fx-matrix .sec.in{filter:none}
.fx-matrix .page{border-color:color-mix(in srgb,var(--accent) 55%,transparent)}
/* cyber */
body.fx-cyber{background:linear-gradient(#0d0221,#2a0a4a 58%,#0d0221)}
.fx-cyber .sh{font-style:italic}
.fx-cyber .page{box-shadow:0 0 0 1px var(--accent),0 0 30px color-mix(in srgb,var(--accent) 55%,transparent),0 0 80px color-mix(in srgb,var(--accent2) 25%,transparent)}
.fx-cyber .sec{transform:translateX(-40px) skewX(-10deg)}.fx-cyber .sec.in{transform:none}
.fx-cyber .name{text-shadow:2px 2px 0 var(--accent2),0 0 20px var(--accent)}
/* hud */
.fx-hud .sec{position:relative;clip-path:inset(-12px 100% -12px -12px)}
.fx-hud .sec.in{clip-path:inset(-12px -12px -12px -12px)}
.fx-hud .sec::before{content:"";position:absolute;inset:-8px;pointer-events:none;opacity:.75;background:
 linear-gradient(var(--accent),var(--accent)) 0 0/14px 2px,linear-gradient(var(--accent),var(--accent)) 0 0/2px 14px,
 linear-gradient(var(--accent),var(--accent)) 100% 0/14px 2px,linear-gradient(var(--accent),var(--accent)) 100% 0/2px 14px,
 linear-gradient(var(--accent),var(--accent)) 0 100%/14px 2px,linear-gradient(var(--accent),var(--accent)) 0 100%/2px 14px,
 linear-gradient(var(--accent),var(--accent)) 100% 100%/14px 2px,linear-gradient(var(--accent),var(--accent)) 100% 100%/2px 14px;background-repeat:no-repeat}
.fx-hud .page::after{content:"";position:absolute;left:0;right:0;height:140px;top:-140px;pointer-events:none;background:linear-gradient(transparent,color-mix(in srgb,var(--accent) 13%,transparent),transparent);animation:scan 7s linear infinite;z-index:3}
@keyframes scan{to{top:100%}}
.fx-hud .sec:hover .si,.fx-gears .sec:hover .si,.fx-blueprint .sec:hover .si{animation:spin 1.2s linear infinite}
/* gears */
.gearbox{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.gearbox .g{position:absolute;fill:var(--accent);opacity:.16;filter:drop-shadow(0 0 2px #000)}
.gearbox .g1{animation:spin 40s linear infinite}.gearbox .g2{animation:spin 20s linear infinite reverse}
.gearbox .slow.g1{animation-duration:55s}.gearbox .slow.g2{animation-duration:27.5s}
.fx-gears .page{background:repeating-linear-gradient(90deg,rgba(255,255,255,.018) 0 2px,transparent 2px 5px),color-mix(in srgb,var(--paper) 90%,transparent);border:3px solid color-mix(in srgb,var(--accent) 50%,transparent);border-radius:6px}
.fx-gears .sec{position:relative;transform:translateY(-36px) rotate(-2deg);transition-timing-function:ease,cubic-bezier(.34,1.56,.64,1)}
.fx-gears .sec.in{transform:none}
.fx-gears .sec::before{content:"";position:absolute;inset:-9px;pointer-events:none;background:
 radial-gradient(circle at 4px 4px,var(--accent) 2.5px,transparent 3.2px),radial-gradient(circle at calc(100% - 4px) 4px,var(--accent) 2.5px,transparent 3.2px),
 radial-gradient(circle at 4px calc(100% - 4px),var(--accent) 2.5px,transparent 3.2px),radial-gradient(circle at calc(100% - 4px) calc(100% - 4px),var(--accent) 2.5px,transparent 3.2px)}
.fx-gears .name{letter-spacing:2px}
/* cinema */
#grain{position:fixed;inset:-50%;z-index:8;pointer-events:none;opacity:.045;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");animation:grain .6s steps(4) infinite}
body.fx-cinema #grain{opacity:.1}
@keyframes grain{25%{transform:translate(-5%,3%)}50%{transform:translate(4%,-4%)}75%{transform:translate(-3%,5%)}}
#vig{position:fixed;inset:0;z-index:7;pointer-events:none;background:radial-gradient(ellipse at center,transparent 55%,rgba(0,0,0,.8))}
.fx-cinema .sec{transition-duration:1.8s,1.8s,1.8s,1.8s}
.fx-cinema .sec:not(.in){transform:scale(.96)}
.fx-cinema .sh{letter-spacing:4px}
/* neural */
.fx-neural .sec:not(.in){transform:translateY(30px) scale(.97)}
/* terminal */
.fx-terminal .page::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:3;background:repeating-linear-gradient(transparent 0 2px,rgba(0,0,0,.28) 2px 3px);animation:flick 5s infinite}
@keyframes flick{0%,100%{opacity:.85}48%{opacity:1}50%{opacity:.55}52%{opacity:1}}
.fx-terminal{text-shadow:0 0 5px color-mix(in srgb,var(--accent) 55%,transparent)}
.fx-terminal .sh span::before{content:"~$ cat ";opacity:.6;text-transform:none}
.fx-terminal .sh span::after{content:".txt";opacity:.6;text-transform:none}
.fx-terminal .sec:not(.in){transform:none}
/* space */
.fx-space .sec:not(.in){transform:scale(.85);filter:blur(4px)}
.fx-space .name{text-shadow:0 0 12px var(--accent),0 0 40px var(--accent2)}
/* holo */
.aurora{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;filter:blur(80px);opacity:.5}
.aurora i{position:absolute;width:55vw;height:55vw;border-radius:50%;animation:float 18s ease-in-out infinite alternate}
.aurora i:nth-child(1){background:var(--accent);left:-12vw;top:-15vw}
.aurora i:nth-child(2){background:var(--accent2);right:-18vw;top:18vh;animation-duration:23s}
.aurora i:nth-child(3){background:#3b5bfd;left:22vw;bottom:-30vw;animation-duration:27s}
@keyframes float{to{transform:translate(14vw,12vh) scale(1.25)}}
@property --ang{syntax:'<angle>';initial-value:0deg;inherits:false}
.fx-holo .page{border:none;border-radius:18px;background:color-mix(in srgb,var(--paper) 70%,transparent);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}
.fx-holo .page::before{content:"";position:absolute;inset:0;padding:2px;border-radius:inherit;pointer-events:none;z-index:4;background:conic-gradient(from var(--ang),var(--accent),var(--accent2),#fff,var(--accent));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:rotang 6s linear infinite}
@keyframes rotang{to{--ang:360deg}}
.fx-holo .sec:not(.in){transform:translateY(30px) rotateX(25deg);transform-origin:top}
/* blueprint */
body.fx-blueprint{background-color:var(--bg);background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:100px 100px,100px 100px,20px 20px,20px 20px}
.fx-blueprint .page{border:2px dashed rgba(255,255,255,.55);background:color-mix(in srgb,var(--paper) 78%,transparent);box-shadow:0 0 0 8px rgba(255,255,255,.04)}
.fx-blueprint .sec{outline:1px dashed transparent;outline-offset:6px;transition-property:opacity,transform,filter,clip-path,outline-color}
.fx-blueprint .sec:hover{outline-color:rgba(255,255,255,.45)}
.fx-blueprint .sec:not(.in){transform:translateX(30px)}

/* intro */
#intro{position:fixed;inset:0;z-index:100;display:grid;place-items:center;background:var(--bg);color:var(--accent);text-align:center;cursor:pointer;animation:introOut .7s ease 2.8s forwards}
#intro.clear{background:transparent}
#intro.cine{background:rgba(0,0,0,.88)}
@keyframes introOut{to{opacity:0;visibility:hidden}}
.intro-in h1{font-family:var(--head);font-size:clamp(32px,6vw,76px);letter-spacing:.08em;text-shadow:0 0 30px var(--accent)}
.intro-in small{display:block;letter-spacing:.4em;font-size:12px;color:var(--muted);margin:12px 0}
.mono{font-family:var(--body),monospace;text-align:left;font-size:17px;line-height:2}
.dec{min-height:2em}
.boot p{opacity:0;animation:fadeIn .05s forwards;animation-delay:var(--d)}
@keyframes fadeIn{to{opacity:1}}
.cine h1,.track{animation:track 2.4s cubic-bezier(.2,.8,.2,1) both}
@keyframes track{from{letter-spacing:1em;opacity:0;filter:blur(14px)}to{letter-spacing:.12em;opacity:1;filter:none}}
.lb{position:fixed;left:0;right:0;height:14vh;background:#000;animation:lbt .8s ease 2.4s forwards}.lb.t{top:0}.lb.b{bottom:0;animation-name:lbb}
@keyframes lbt{to{transform:translateY(-100%)}}@keyframes lbb{to{transform:translateY(100%)}}
.hud-rings{position:relative;width:170px;height:170px;margin:0 auto 26px}
.hud-rings i{position:absolute;inset:0;border-radius:50%;border:2px solid var(--accent);border-top-color:transparent;border-left-color:transparent;animation:spin 1.6s linear infinite}
.hud-rings i:nth-child(2){inset:22px;border-color:var(--accent2) transparent;animation-duration:1.1s;animation-direction:reverse}
.hud-rings i:nth-child(3){inset:48px;border:1px dashed var(--accent);animation-duration:4s}
.hud-rings b{position:absolute;inset:0;display:grid;place-items:center;font-size:30px;animation:blink .5s steps(1) infinite}
.loadbar{width:260px;height:4px;margin:16px auto 0;background:color-mix(in srgb,var(--accent) 20%,transparent)}
.loadbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--accent),var(--accent2));box-shadow:0 0 10px var(--accent);animation:load 2.4s ease forwards}
@keyframes load{to{width:100%}}

/* UI chrome */
#prog{position:fixed;top:0;left:0;height:3px;width:0;z-index:90;background:linear-gradient(90deg,var(--accent),var(--accent2));box-shadow:0 0 10px var(--accent)}
#glow{position:fixed;left:var(--mx,-999px);top:var(--my,-999px);width:420px;height:420px;transform:translate(-50%,-50%);border-radius:50%;pointer-events:none;z-index:5;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 14%,transparent),transparent 65%);mix-blend-mode:screen}
#ctrl{position:fixed;right:18px;bottom:18px;z-index:95;display:flex;gap:8px}
#ctrl button{font:600 12px var(--body),sans-serif;padding:9px 15px;border-radius:999px;border:1px solid var(--accent);background:color-mix(in srgb,var(--paper) 80%,transparent);color:var(--accent);cursor:pointer;backdrop-filter:blur(6px);transition:background .25s,color .25s,box-shadow .25s}
#ctrl button:hover{background:var(--accent);color:var(--on);box-shadow:0 0 16px var(--accent)}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,20px);opacity:0;z-index:96;padding:9px 18px;border-radius:8px;background:var(--accent);color:var(--on);font-size:13px;font-weight:600;transition:.3s;pointer-events:none}
#toast.show{opacity:1;transform:translate(-50%,0)}
body.paused *,body.paused *::before,body.paused *::after{animation-play-state:paused!important}
body.thumb *{transition:none!important}
body.thumb #ctrl,body.thumb #glow,body.thumb #prog,body.thumb #toast{display:none}
body.thumb .page{margin:0 auto}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.sec{opacity:1;transform:none;filter:none;clip-path:none}}
@media print{
 #fx,#intro,#ctrl,#toast,#prog,#glow,#grain,#vig,.gearbox,.aurora{display:none!important}
 body{background:var(--paper)!important}
 .page{margin:0;box-shadow:none;backdrop-filter:none;background:var(--paper);border:none}
 .sec{opacity:1!important;transform:none!important;filter:none!important;clip-path:none!important}
 .bar i{width:var(--w)!important}.ring .pr{stroke-dashoffset:var(--off)!important}.tag{opacity:1!important;transform:none!important}
}
@page{size:A4;margin:0}
"""

# --------------------------------------------------------------------------- JS
JS = r"""
(()=>{
const BD=document.body,FX=BD.dataset.scene,NFX=BD.dataset.name,KEY=BD.dataset.fx;
const thumb=location.search.includes('thumb');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(thumb)BD.classList.add('thumb');if(location.search.includes('still'))BD.classList.add('still');if(location.search.includes('nohero'))BD.classList.add('nohero');if(location.search.includes('onlyoutro'))BD.classList.add('onlyoutro');
const cs=getComputedStyle(BD),A=cs.getPropertyValue('--accent').trim(),B=cs.getPropertyValue('--accent2').trim();
const cv=document.getElementById('fx'),ctx=cv.getContext('2d');
let W=0,H=0,paused=false,scene=null;
const mouse={x:-999,y:-999,down:false};
addEventListener('mousemove',e=>{mouse.x=e.clientX;mouse.y=e.clientY;BD.style.setProperty('--mx',e.clientX+'px');BD.style.setProperty('--my',e.clientY+'px')});
addEventListener('mousedown',()=>mouse.down=true);addEventListener('mouseup',()=>mouse.down=false);
const R=Math.random,TAU=Math.PI*2;
const S={
 matrix(){const fs=16,ch='アイウエオカキクケコサシスセソタチツテト0123456789ABCDEF<>/{}=+*';let cols,drops,last=0;
  const init=()=>{cols=Math.ceil(W/fs);drops=Array.from({length:cols},()=>R()*-H/fs)};init();
  return{init,frame(t){if(t-last<45)return;last=t;ctx.fillStyle='rgba(0,0,0,.09)';ctx.fillRect(0,0,W,H);ctx.font=fs+'px monospace';
   for(let i=0;i<cols;i++){const x=i*fs,y=drops[i]*fs,near=Math.abs(x-mouse.x)<70;ctx.fillStyle=near?'#eaffef':A;ctx.globalAlpha=near?1:.8;
    ctx.fillText(ch[R()*ch.length|0],x,y);if(y>H&&R()>.975)drops[i]=0;drops[i]+=near?1.7:1}ctx.globalAlpha=1}}},
 cyber(){let t=0;return{frame(){t+=.006;ctx.clearRect(0,0,W,H);const hy=H*.6;
   const g=ctx.createLinearGradient(0,hy-260,0,hy);g.addColorStop(0,B);g.addColorStop(1,A);ctx.fillStyle=g;ctx.globalAlpha=.32;
   ctx.beginPath();ctx.arc(W/2,hy,230,Math.PI,0);ctx.fill();
   ctx.fillStyle='#0d0221';for(let k=0;k<6;k++){ctx.globalAlpha=1;ctx.fillRect(W/2-240,hy-20-k*26,480,3+k*.8)}
   ctx.strokeStyle=A;ctx.lineWidth=1.2;
   for(let i=-26;i<=26;i++){ctx.globalAlpha=.35;ctx.beginPath();ctx.moveTo(W/2+i*8,hy);ctx.lineTo(W/2+i*W/9,H);ctx.stroke()}
   for(let k=0;k<26;k++){const z=((k+t*12)%26)/26,y=hy+(H-hy)*z*z;ctx.globalAlpha=z*.85;ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
   ctx.globalAlpha=1}}},
 hud(){const r=22,hw=Math.sqrt(3)*r;let t=0;const blips=[];return{frame(){t+=.02;ctx.clearRect(0,0,W,H);ctx.lineWidth=1;ctx.strokeStyle=A;
   for(let row=0,y=0;y<H+r;row++,y+=r*1.5){for(let x=(row%2)*hw/2;x<W+hw;x+=hw){const d=Math.hypot(x-mouse.x,y-mouse.y);
     const a=.05+.045*Math.sin(t+x*.01+y*.013)+Math.max(0,.55-d/360);ctx.globalAlpha=a;ctx.beginPath();
     for(let k=0;k<6;k++){const an=Math.PI/3*k+Math.PI/6;ctx.lineTo(x+r*.9*Math.cos(an),y+r*.9*Math.sin(an))}ctx.closePath();ctx.stroke()}}
   const cx=W-150,cy=H-150,RR=118;ctx.strokeStyle=A;ctx.globalAlpha=.5;
   for(let i=1;i<=3;i++){ctx.beginPath();ctx.arc(cx,cy,RR*i/3,0,TAU);ctx.stroke()}
   ctx.beginPath();ctx.moveTo(cx-RR,cy);ctx.lineTo(cx+RR,cy);ctx.moveTo(cx,cy-RR);ctx.lineTo(cx,cy+RR);ctx.stroke();
   const ang=t*1.4;for(let k=0;k<40;k++){ctx.globalAlpha=(1-k/40)*.5;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(cx+RR*Math.cos(ang-k*.02),cy+RR*Math.sin(ang-k*.02));ctx.stroke()}
   if(R()<.03){const a=R()*TAU,d=R()*RR;blips.push({x:cx+d*Math.cos(a),y:cy+d*Math.sin(a),l:1})}
   ctx.fillStyle=B;blips.forEach(b=>{b.l-=.01;ctx.globalAlpha=Math.max(0,b.l);ctx.beginPath();ctx.arc(b.x,b.y,3,0,TAU);ctx.fill()});
   while(blips.length&&blips[0].l<=0)blips.shift();ctx.globalAlpha=1}}},
 embers(){let P=[];return{frame(){ctx.clearRect(0,0,W,H);if(P.length<110)P.push({x:R()*W,y:H+10,v:.4+R()*1.3,s:.8+R()*2.4,l:1,w:R()*TAU});
   for(const p of P){p.y-=p.v;p.w+=.03;p.x+=Math.sin(p.w)*.6;p.l-=.0022;ctx.globalAlpha=Math.max(0,p.l)*(.5+R()*.5);ctx.fillStyle=R()>.5?A:B;
    ctx.shadowBlur=8;ctx.shadowColor=B;ctx.beginPath();ctx.arc(p.x,p.y,p.s,0,TAU);ctx.fill()}ctx.shadowBlur=0;
   P=P.filter(p=>p.l>0&&p.y>-10);ctx.globalAlpha=1}}},
 dust(){const P=Array.from({length:140},()=>({x:R()*W,y:R()*H,vx:(R()-.5)*.25,vy:(R()-.5)*.25,s:R()*1.8+.3,p:R()*6}));let t=0;
  return{frame(){t+=.016;ctx.clearRect(0,0,W,H);
   const g=ctx.createRadialGradient(W/2,-120,0,W/2,-120,H*1.15);g.addColorStop(0,'rgba(255,236,190,.14)');g.addColorStop(1,'rgba(0,0,0,0)');
   ctx.fillStyle=g;ctx.globalAlpha=.75+.25*Math.sin(t*23)*Math.sin(t*7);ctx.fillRect(0,0,W,H);ctx.fillStyle=A;
   for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0)p.x=W;if(p.x>W)p.x=0;if(p.y<0)p.y=H;if(p.y>H)p.y=0;
    ctx.globalAlpha=.25+.3*Math.sin(t*2+p.p);ctx.beginPath();ctx.arc(p.x,p.y,p.s,0,TAU);ctx.fill()}
   if(R()<.04){ctx.globalAlpha=.25;ctx.fillStyle='#fff';ctx.fillRect(R()*W,0,1,H)}ctx.globalAlpha=1}}},
 net(){const N=Math.min(95,Math.floor(W*H/15000));const P=Array.from({length:N},()=>({x:R()*W,y:R()*H,vx:(R()-.5)*.5,vy:(R()-.5)*.5}));
  return{frame(){ctx.clearRect(0,0,W,H);ctx.lineWidth=1;
   for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1}
   for(let i=0;i<N;i++){const a=P[i];for(let j=i+1;j<N;j++){const b=P[j],d=Math.hypot(a.x-b.x,a.y-b.y);
     if(d<140){ctx.globalAlpha=(1-d/140)*.5;ctx.strokeStyle=A;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}}
    const dm=Math.hypot(a.x-mouse.x,a.y-mouse.y);if(dm<190){ctx.globalAlpha=(1-dm/190)*.9;ctx.strokeStyle=B;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(mouse.x,mouse.y);ctx.stroke()}
    ctx.globalAlpha=.9;ctx.fillStyle=dm<190?B:A;ctx.beginPath();ctx.arc(a.x,a.y,dm<190?3:2,0,TAU);ctx.fill()}ctx.globalAlpha=1}}},
 wave(){let t=0;return{frame(){t+=.03;ctx.clearRect(0,0,W,H);ctx.lineWidth=1.5;
   for(let k=0;k<3;k++){ctx.strokeStyle=k?B:A;ctx.globalAlpha=.28-k*.07;ctx.beginPath();
    for(let x=0;x<=W;x+=6){const y=H-100+Math.sin(x*.012+t*(1+k*.4))*30*Math.sin(t*.3+k)+Math.sin(x*.045-t*2)*6+(Math.abs(x-mouse.x)<80?Math.sin(x*.3+t*8)*14:0);
     x?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()}
   ctx.globalAlpha=.12;ctx.fillStyle=A;ctx.font='12px monospace';
   for(let i=0;i<6;i++)ctx.fillText(((t*1000+i*7919)|0).toString(16).toUpperCase().padStart(8,'0'),20,40+i*18);ctx.globalAlpha=1}}},
 warp(){const N=520;const reset=s=>{s.x=(R()-.5)*W;s.y=(R()-.5)*H;s.z=R()*W;s.pz=s.z;return s};
  const st=Array.from({length:N},()=>reset({}));let sp=2;const o={target:2,frame(){const tg=mouse.down?28:o.target;sp+=(tg-sp)*.05;
   ctx.fillStyle='rgba(0,0,0,.35)';ctx.fillRect(0,0,W,H);const cx=W/2+(mouse.x>0?(mouse.x-W/2)*.06:0),cy=H/2+(mouse.y>0?(mouse.y-H/2)*.06:0);
   for(const s of st){s.pz=s.z;s.z-=sp;if(s.z<1){reset(s);s.z=W;s.pz=W}
    const x=cx+s.x/s.z*W*.5,y=cy+s.y/s.z*W*.5,px=cx+s.x/s.pz*W*.5,py=cy+s.y/s.pz*W*.5;
    ctx.globalAlpha=Math.min(1,1.2-s.z/W);ctx.lineWidth=Math.max(.5,2.2-s.z/W*2);ctx.strokeStyle=s.x%7<1?B:'#dfe8ff';
    ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(x,y);ctx.stroke()}ctx.globalAlpha=1}};return o},
 bokeh(){const P=Array.from({length:28},()=>({x:R()*W,y:R()*H,r:30+R()*100,vx:(R()-.5)*.35,vy:(R()-.5)*.35,c:R()>.5?A:B}));
  return{frame(){ctx.clearRect(0,0,W,H);for(const p of P){const dm=Math.hypot(p.x-mouse.x,p.y-mouse.y);if(dm<200){p.x+=(p.x-mouse.x)/dm*.8;p.y+=(p.y-mouse.y)/dm*.8}
   p.x+=p.vx;p.y+=p.vy;if(p.x<-p.r)p.x=W+p.r;if(p.x>W+p.r)p.x=-p.r;if(p.y<-p.r)p.y=H+p.r;if(p.y>H+p.r)p.y=-p.r;
   const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);g.addColorStop(0,p.c+'40');g.addColorStop(1,p.c+'00');ctx.fillStyle=g;
   ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill()}}}},
 blue(){let t=0;const gear=(cx,cy,n,ro,ri,rot)=>{ctx.beginPath();for(let k=0;k<n;k++){const s=TAU/n,a=k*s+rot;
   [[0,ri],[.12,ro],[.45,ro],[.57,ri]].forEach(([f,r],i)=>{const an=a+f*s,X=cx+r*Math.cos(an),Y=cy+r*Math.sin(an);(k||i)?ctx.lineTo(X,Y):ctx.moveTo(X,Y)})}
   ctx.closePath();ctx.stroke();ctx.beginPath();ctx.arc(cx,cy,ri*.3,0,TAU);ctx.stroke();for(let k=0;k<6;k++){ctx.beginPath();ctx.arc(cx+ri*.6*Math.cos(k*TAU/6+rot),cy+ri*.6*Math.sin(k*TAU/6+rot),ri*.15,0,TAU);ctx.stroke()}};
  return{frame(){t+=.004;ctx.clearRect(0,0,W,H);ctx.strokeStyle='#cfe9ff';ctx.lineWidth=1.2;ctx.globalAlpha=.35;
   gear(W-150,160,24,118,100,t);gear(W-150-196,160+52,12,62,46,-t*2+.13);gear(150,H-150,20,100,84,-t*1.2);gear(150+152,H-150-70,10,52,38,t*2.4);
   ctx.globalAlpha=.3;ctx.beginPath();ctx.arc(170,170,90,0,(t*4)%TAU);ctx.stroke();ctx.beginPath();ctx.moveTo(80,170);ctx.lineTo(260,170);ctx.moveTo(170,80);ctx.lineTo(170,260);ctx.stroke();
   if(mouse.x>0){ctx.globalAlpha=.5;ctx.setLineDash([6,6]);ctx.beginPath();ctx.moveTo(0,mouse.y);ctx.lineTo(W,mouse.y);ctx.moveTo(mouse.x,0);ctx.lineTo(mouse.x,H);ctx.stroke();ctx.setLineDash([]);
    ctx.globalAlpha=.9;ctx.fillStyle='#fff';ctx.font='11px monospace';ctx.fillText('X:'+mouse.x+'  Y:'+mouse.y,mouse.x+10,mouse.y-10);
    ctx.beginPath();ctx.arc(mouse.x,mouse.y,14,0,TAU);ctx.stroke()}ctx.globalAlpha=1}}}
};
function size(){W=cv.width=innerWidth;H=cv.height=innerHeight;scene&&scene.init&&scene.init()}
size();addEventListener('resize',size);
scene=S[FX]?S[FX]():null;
let frames=0;
(function loop(t){if(!paused&&scene){scene.frame(t||0);frames++}if((thumb&&frames>120)||(reduce&&frames>2))return;requestAnimationFrame(loop)})(0);

const CH='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#$%&@*<>/';
function decode(el,text,dur){let st=null;const f=ts=>{st??=ts;const p=Math.min(1,(ts-st)/dur),n=Math.floor(p*text.length);
 el.textContent=text.slice(0,n)+text.slice(n).replace(/\S/g,()=>CH[R()*CH.length|0]);if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}

const intro=document.getElementById('intro');let started=false,delay=200;
if(intro){if(thumb||reduce)intro.remove();else{delay=3000;if(scene&&scene.target!==undefined)scene.target=30;
 intro.addEventListener('click',start);intro.querySelectorAll('.dec').forEach((el,i)=>setTimeout(()=>decode(el,el.dataset.text,800),i*750))}}

function count(n){const to=+n.dataset.n;if(thumb||reduce||BD.classList.contains('still')){n.textContent=to;return}let st=null;
 const f=ts=>{st??=ts;const p=Math.min(1,(ts-st)/1500);n.textContent=Math.round(to*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
const DEC=['matrix','hud','terminal','blueprint'].includes(KEY);
function reveal(s){if(s.classList.contains('in'))return;s.classList.add('in');s.querySelectorAll('.num').forEach(count);
 if(DEC&&!thumb&&!reduce){const sp=s.querySelector('.sh span');if(sp)decode(sp,sp.textContent,700)}}
function observe(){const secs=[...document.querySelectorAll('.sec')];
 if(thumb||reduce){secs.forEach(reveal);return}
 let ticking=false;
 const check=()=>{ticking=false;let k=0;const vh=innerHeight;
  secs.forEach(s=>{if(s.classList.contains('in'))return;const r=s.getBoundingClientRect();
   if(r.top<vh*.92&&r.bottom>0){s.style.transitionDelay=(k++*120)+'ms';reveal(s)}})};
 const req=()=>{if(!ticking){ticking=true;requestAnimationFrame(check)}};
 addEventListener('scroll',req,{passive:true});addEventListener('resize',req);
 check();setTimeout(check,100);setTimeout(check,600)}
addEventListener('beforeprint',()=>document.querySelectorAll('.sec').forEach(reveal));

function start(){if(started)return;started=true;if(intro)intro.remove();if(scene&&scene.target!==undefined)scene.target=2;
 const nm=document.querySelector('.name');
 if(nm){const txt=nm.textContent;
  if(NFX==='glitch'){nm.dataset.text=txt;nm.classList.add('glitch')}
  else if(!thumb&&!reduce){
   if(NFX==='decode')decode(nm,txt,1500);
   else if(NFX==='rise'){nm.innerHTML=[...txt].map((c,i)=>`<span style="--i:${i}">${c===' '?'&nbsp;':c.replace(/[&<>]/g,'')}</span>`).join('');nm.classList.add('rise')}
   else nm.classList.add('shimmer')}}
 const role=document.querySelector('.role');
 if(role&&!thumb&&!reduce){const t=role.textContent,tx=document.createTextNode(''),c=document.createElement('span');c.className='caret';
  role.textContent='';role.append(tx,c);let k=0;const iv=setInterval(()=>{tx.data=t.slice(0,++k);if(k>=t.length)clearInterval(iv)},55)}
 observe()}
if(thumb)start();else setTimeout(start,delay);

if(!thumb&&!reduce)document.querySelectorAll('.photo,.card,.proj,.ring').forEach(el=>{el.classList.add('tilt');
 el.addEventListener('mousemove',ev=>{const r=el.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;
  el.style.transitionDelay='0s';el.style.transform=`perspective(700px) rotateY(${x*14}deg) rotateX(${-y*14}deg) scale(1.03)`});
 el.addEventListener('mouseleave',()=>el.style.transform='')});

const toast=document.getElementById('toast');
function say(m){toast.textContent=m;toast.classList.add('show');clearTimeout(say.t);say.t=setTimeout(()=>toast.classList.remove('show'),1700)}
document.querySelectorAll('.contact li').forEach(li=>li.addEventListener('click',()=>{const t=li.textContent.trim();
 (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>say('Copied: '+t),()=>say(t))}));
const bm=document.getElementById('bMotion');
bm.onclick=()=>{paused=!paused;BD.classList.toggle('paused',paused);bm.textContent=paused?'▶ Motion':'❚❚ Motion'};
document.getElementById('bPrint').onclick=()=>{document.querySelectorAll('.sec').forEach(reveal);setTimeout(print,300)};
const prog=document.getElementById('prog');
addEventListener('scroll',()=>{const h=document.documentElement;prog.style.width=(h.scrollTop/((h.scrollHeight-h.clientHeight)||1)*100)+'%'},{passive:true});
})();
"""


def font_url(t):
    fams = []
    for f in dict.fromkeys([t["head"], t["body"]]):
        fams.append("family=" + f.replace(" ", "+") + ("" if f in SINGLE_WEIGHT else ":wght@400;700"))
    return "https://fonts.googleapis.com/css2?" + "&".join(fams) + "&display=swap"


# --------------------------------------------------------------------------- cinematic scroll layer
def split_word(word, start, drift=True):
    out = ""
    for k, ch in enumerate(word):
        n = start + k
        r = ((n * 37) % 11 - 5) / 5 if drift else 0
        out += f'<span class="c" style="--i:{n};--r:{r:.1f}">{e(ch)}</span>'
    return f'<span class="w">{out}</span>'


def hero_html(p):
    first, last = p["name"].split()[0], " ".join(p["name"].split()[1:])
    name = (f'<span class="ln">{split_word(first, 0)}</span><br>'
            f'<span class="ln last">{split_word(last, len(first))}</span>')
    return f'''<section class="hero" id="hero"><div class="hero-pin"><div class="hero-in">
<div class="eyebrow"><span class="dot"></span>Available for new opportunities</div>
<h1 class="hero-name" aria-label="{e(p['name'])}">{name}</h1>
<p class="hero-role"><b>{e(p['title'])}</b> &nbsp;/&nbsp; {e(p['location'])}</p>
<div class="hero-cta"><a class="btn mag" href="#cv">View my CV ↓</a><a class="btn ghost mag" href="mailto:{e(p['email'])}">Get in touch</a></div>
</div>
<div class="hero-meta l">{e(p['location'])}<br>{e(p['web'])}</div>
<div class="scroll-cue"><span>SCROLL</span><i></i></div>
<div class="hero-meta r">Curriculum Vitae<br>© 2026</div>
</div></section>'''


def marquee_html(p):
    row1 = "".join(f"<span>{e(n)}</span>" for n, _ in p["skills"])
    row2 = "".join(f"<span>{e(x)}</span>" for x in
                   [p["title"]] + [c for c, _ in p["certs"]] + p["interests"] + [l for l, _ in p["languages"]])
    return (f'<div class="marquees" aria-hidden="true"><div class="marquee m1"><div class="mq-track">{row1 * 2}</div></div>'
            f'<div class="marquee m2"><div class="mq-track">{row2 * 2}</div></div></div>')


def stats_html(p):
    start = min(int(x[2][:4]) for x in p["experience"])
    data = [(2026 - start, "+", "Years experience"), (len(p["experience"]), "", "Companies"),
            (len(p["skills"]), "", "Core skills"), (len(p["languages"]), "", "Languages")]
    cells = "".join(f'<div class="stat"><b><i class="num" data-n="{n}">{n}</i><em>{s}</em></b><span>{l}</span></div>'
                    for n, s, l in data)
    return f'<section class="sec stats">{cells}</section>'


def outro_html(p):
    words = ["Let's", "build", "something", "remarkable", "together."]
    h = " ".join(
        f'<span class="w"><span class="c" style="--i:{k}">{"<em>" + w + "</em>" if w == "remarkable" else e(w)}</span></span>'
        for k, w in enumerate(words))
    return f'''<section class="sec outro"><div class="eyebrow on"><span class="dot"></span>Open to work · 2026</div>
<h2>{h}</h2>
<a class="btn big mag" href="mailto:{e(p['email'])}">✉ {e(p['email'])}</a>
<footer><span>© 2026 {e(p['name'])}</span><a href="#hero">Back to top ↑</a></footer></section>'''


CINE_CSS = r"""
body.has-cur,body.has-cur a,body.has-cur button,body.has-cur li{cursor:none}
/* hero (pinned, scroll-scrubbed) */
.hero{position:relative;height:210vh;z-index:3}
.hero-pin{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:0 6vw}
.hero-pin::before{content:"";position:absolute;inset:-20%;pointer-events:none;background:radial-gradient(38% 48% at 18% 72%,color-mix(in srgb,var(--accent) 34%,transparent),transparent 70%),radial-gradient(38% 48% at 82% 28%,color-mix(in srgb,var(--accent2) 30%,transparent),transparent 70%);filter:blur(40px);animation:drift 16s ease-in-out infinite alternate;opacity:calc(.9 - var(--p,0)*.7)}
@keyframes drift{to{transform:translate(4%,-6%) rotate(8deg) scale(1.12)}}
.hero-in{position:relative;width:100%;max-width:1300px;transform:translateY(calc(var(--p,0)*-14vh)) scale(calc(1 + var(--p,0)*.35));opacity:calc(1 - var(--p,0)*1.6);filter:blur(calc(var(--p,0)*10px))}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font:600 11px/1 var(--body),monospace;letter-spacing:.28em;text-transform:uppercase;color:var(--muted);padding:10px 16px;border:1px solid color-mix(in srgb,var(--accent) 35%,transparent);border-radius:999px;background:color-mix(in srgb,var(--paper) 55%,transparent);backdrop-filter:blur(8px);margin-bottom:28px;opacity:0;transform:translateY(20px);transition:opacity 1s,transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:.15s}
.eyebrow .dot{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 10px var(--accent);animation:blink 1.6s infinite}
.hero-name{font-family:var(--head);font-size:clamp(56px,10.5vw,168px);line-height:.95;letter-spacing:-.02em;color:var(--text);font-weight:700}
.hero-name .last{color:var(--accent);text-shadow:0 0 40px color-mix(in srgb,var(--accent) 45%,transparent)}
.hero-name .w,.outro h2 .w{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .03em .12em}
.split-done .hero-name .w{overflow:visible}
.hero-name .c{display:inline-block;transform:translateY(115%) rotate(10deg);transition:transform 1.2s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i)*45ms + .1s);translate:0 calc(var(--p,0)*var(--r)*-170px);rotate:calc(var(--p,0)*var(--r)*28deg)}
.hero-on .hero-name .c{transform:none}
.hero-on .eyebrow,.hero-on .hero-role,.hero-on .hero-cta,.eyebrow.on{opacity:1;transform:none}
.hero-role{font-size:clamp(15px,1.5vw,20px);color:var(--muted);margin-top:26px;letter-spacing:.05em;opacity:0;transform:translateY(20px);transition:opacity 1s,transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:.75s}
.hero-role b{color:var(--accent2);font-weight:600}
.hero-cta{display:flex;gap:12px;margin-top:34px;opacity:0;transform:translateY(20px);transition:opacity 1s,transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:.95s}
.hero-a0 .hero-in{text-align:center}.hero-a0 .hero-cta{justify-content:center}
.hero-a2 .hero-in{text-align:right}.hero-a2 .hero-cta{justify-content:flex-end}
.hero-a2 .hero-name .last{color:transparent;-webkit-text-stroke:2px var(--accent);text-shadow:none}
.btn{display:inline-flex;align-items:center;gap:8px;padding:14px 26px;border-radius:999px;font:600 14px var(--body),sans-serif;text-decoration:none;background:var(--text);color:var(--paper);border:1px solid var(--text);transition:background .3s,color .3s,box-shadow .3s,border-color .3s,translate .25s ease-out}
.btn:hover{background:var(--accent);border-color:var(--accent);color:var(--on);box-shadow:0 0 34px var(--accent)}
.btn.ghost{background:color-mix(in srgb,var(--paper) 40%,transparent);color:var(--text);border-color:color-mix(in srgb,var(--text) 30%,transparent);backdrop-filter:blur(6px)}
.btn.big{font-size:clamp(16px,1.8vw,24px);padding:22px 40px}
.scroll-cue{position:absolute;bottom:34px;left:50%;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:10px;font:600 10px var(--body),monospace;letter-spacing:.4em;color:var(--muted);opacity:calc(1 - var(--p,0)*4)}
.scroll-cue i{width:1px;height:54px;background:color-mix(in srgb,var(--text) 20%,transparent);position:relative;overflow:hidden}
.scroll-cue i::after{content:"";position:absolute;left:0;top:-40%;width:100%;height:40%;background:var(--accent);animation:cue 1.8s cubic-bezier(.6,0,.4,1) infinite}
@keyframes cue{to{top:100%}}
.hero-meta{position:absolute;bottom:34px;font:600 10px/1.8 var(--body),monospace;letter-spacing:.25em;color:var(--muted);text-transform:uppercase;opacity:calc(1 - var(--p,0)*4)}
.hero-meta.l{left:5vw}.hero-meta.r{right:5vw;text-align:right;bottom:88px}
/* marquees (velocity-reactive) */
.marquees{position:relative;z-index:3;padding:50px 0 20px;overflow:hidden}
.marquee{overflow:hidden;white-space:nowrap;padding:18px 0;border-block:1px solid color-mix(in srgb,var(--accent) 30%,transparent);background:color-mix(in srgb,var(--paper) 75%,transparent);backdrop-filter:blur(6px)}
.marquee.m1{transform:rotate(-2deg) scale(1.06)}
.marquee.m2{transform:rotate(1.6deg) scale(1.06);margin-top:-4px;background:var(--accent);color:var(--on);border-color:transparent}
.mq-track{display:inline-flex;will-change:transform}
.mq-track span{font-family:var(--head);font-size:clamp(22px,3vw,40px);text-transform:uppercase;padding-left:28px;display:inline-flex;align-items:center;gap:28px}
.mq-track span::after{content:"✦";font-size:.55em;color:var(--accent2)}
.m2 .mq-track span::after{color:var(--on)}
/* stats */
.stats{position:relative;z-index:3;width:min(1100px,92vw);margin:90px auto 50px!important;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.stat{padding:28px 24px;border-radius:18px;border:1px solid color-mix(in srgb,var(--accent) 25%,transparent);background:color-mix(in srgb,var(--paper) 72%,transparent);backdrop-filter:blur(8px);transition:border-color .3s,box-shadow .3s}
.stat:hover{border-color:var(--accent);box-shadow:0 0 30px color-mix(in srgb,var(--accent) 35%,transparent)}
.stat b{display:block;font-family:var(--head);font-size:clamp(36px,4.2vw,62px);line-height:1;color:var(--accent);margin-bottom:10px}
.stat b i{font-style:normal}.stat b em{font-style:normal;color:var(--accent2)}
.stat span{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
/* stage: the CV swings up in 3D as you scroll */
.stage{position:relative;z-index:3;perspective:1600px;padding:20px 0 10px}
.stage .page{margin-top:0;transform-origin:50% 0;transform:rotateX(calc((1 - var(--e,1))*34deg)) scale(calc(.8 + var(--e,1)*.2)) translateY(calc((1 - var(--e,1))*90px));opacity:calc(.15 + var(--e,1)*.85)}
/* masked heading + staggered content reveal */
.sec .sh{overflow:hidden}
.sec .sh>*{transform:translateY(115%);transition:transform .9s cubic-bezier(.16,1,.3,1) .05s}
.sec.in .sh>*{transform:none}
.sec :is(.item,.proj,.cert,.bar-row,.dot-row,.mx-row,.ring,.summary,.stat){opacity:0;translate:0 22px;transition:opacity .7s ease calc(var(--j,0)*90ms + .15s),translate .9s cubic-bezier(.16,1,.3,1) calc(var(--j,0)*90ms + .15s),transform .25s ease-out,padding .3s,border-color .3s,background .3s,box-shadow .3s}
.sec.in :is(.item,.proj,.cert,.bar-row,.dot-row,.mx-row,.ring,.summary,.stat){opacity:1;translate:0 0}
/* experience progress line drawn by scroll */
.s-exp .items{position:relative}
.s-exp .items::before{content:"";position:absolute;left:-14px;top:4px;bottom:4px;width:2px;border-radius:2px;background:linear-gradient(var(--accent),var(--accent2));transform-origin:top;transform:scaleY(var(--sp,0));box-shadow:0 0 10px var(--accent)}
.timeline .s-exp .items::before{left:-2px}
.page .photo{translate:0 var(--py,0px)}
/* outro */
.outro{position:relative;z-index:3;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:12vh 6vw;margin:0!important}
.outro h2{font-family:var(--head);font-size:clamp(44px,7.5vw,120px);line-height:1;letter-spacing:-.02em;margin:26px 0 44px;color:var(--text);max-width:1200px}
.outro h2 .c{display:inline-block;transform:translateY(115%);transition:transform 1.1s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i)*90ms + .1s)}
.outro.in h2 .c{transform:none}
.outro h2 em{font-style:normal;color:var(--accent)}
.outro footer{position:absolute;bottom:80px;left:0;right:0;display:flex;justify-content:space-between;padding:0 5vw;font-size:12px;color:var(--muted);letter-spacing:.12em;text-transform:uppercase}
.outro footer a{color:inherit;text-decoration:none}.outro footer a:hover{color:var(--accent)}
/* custom cursor */
#cur{position:fixed;left:0;top:0;z-index:200;pointer-events:none;mix-blend-mode:difference}
#cur i{position:fixed;left:0;top:0;border-radius:50%}
#cur .dot{width:6px;height:6px;margin:-3px 0 0 -3px;background:#fff}
#cur .ring{width:38px;height:38px;margin:-19px 0 0 -19px;border:1px solid #fff;transition:width .3s,height .3s,margin .3s,background .3s}
#cur.hov .ring{width:74px;height:74px;margin:-37px 0 0 -37px;background:rgba(255,255,255,.14)}
body:not(.has-cur) #cur{display:none}
@media (max-width:820px){.stats{grid-template-columns:repeat(2,1fr)}.page{width:100%;min-height:auto}.grid-side-l,.grid-side-r,.cols-21,.cols-x,.cards,.grid2{grid-template-columns:1fr}.hero-meta{display:none}}
body.still *,body.still *::before,body.still *::after{transition:none!important}
body.nohero .hero,body.onlyoutro .hero,body.onlyoutro .marquees,body.onlyoutro .stats,body.onlyoutro .stage{display:none}
body.thumb .hero,body.thumb .marquees,body.thumb .stats,body.thumb .outro,body.thumb #cur{display:none}
body.thumb .stage .page{transform:none;opacity:1}
@media print{.hero,.marquees,.stats,.outro,#cur{display:none!important}.stage{perspective:none;padding:0}.stage .page{transform:none!important;opacity:1!important}
 .sec .sh>*{transform:none!important}.sec :is(.item,.proj,.cert,.bar-row,.dot-row,.mx-row,.ring,.summary){opacity:1!important;translate:none!important}}
"""

CINE_JS = r"""
// ===== cinematic scroll layer (smooth scroll, pinned hero scrub, 3D page entrance, marquee velocity, cursor, magnetic) =====
const hasCur=!thumb&&!reduce&&matchMedia('(pointer:fine)').matches;
document.querySelectorAll('.sec').forEach(s=>s.querySelectorAll('.item,.proj,.cert,.bar-row,.dot-row,.mx-row,.ring,.summary,.stat').forEach((c,j)=>c.style.setProperty('--j',j)));
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const maxY=()=>document.documentElement.scrollHeight-innerHeight;
let target=scrollY,curY=scrollY,smooth=false,vel=0,lastY=scrollY;
if(hasCur)addEventListener('wheel',ev=>{if(ev.ctrlKey)return;ev.preventDefault();
 target=clamp(target+ev.deltaY*(ev.deltaMode===1?40:1),0,maxY());smooth=true},{passive:false});
addEventListener('scroll',()=>{if(!smooth){target=curY=scrollY}},{passive:true});
function scrollToY(y){if(hasCur){target=clamp(y,0,maxY());curY=scrollY;smooth=true}else scrollTo({top:y,behavior:reduce?'auto':'smooth'})}
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',ev=>{const el=document.querySelector(a.getAttribute('href'));
 if(!el)return;ev.preventDefault();scrollToY(el.getBoundingClientRect().top+scrollY-(el.id==='cv'?20:0))}));
const hero=document.getElementById('hero'),stagePage=document.querySelector('.stage .page');
const exps=[...document.querySelectorAll('.s-exp .items')],photos=[...document.querySelectorAll('.page .photo')];
const tracks=[...document.querySelectorAll('.mq-track')].map((el,k)=>({el,x:k%2?-el.scrollWidth/2:0,dir:k%2?1:-1}));
function tick(){
 if(smooth){curY+=(target-curY)*.085;if(Math.abs(target-curY)<.5){curY=target;smooth=false}scrollTo(0,curY)}
 const y=scrollY,vh=innerHeight;vel+=((y-lastY)-vel)*.2;lastY=y;
 if(hero){const r=hero.getBoundingClientRect();hero.style.setProperty('--p',clamp(-r.top/(r.height-vh)).toFixed(4))}
 if(stagePage){const r=stagePage.getBoundingClientRect();stagePage.style.setProperty('--e',clamp((vh-r.top)/(vh*.8)).toFixed(4))}
 exps.forEach(el=>{const r=el.getBoundingClientRect();el.style.setProperty('--sp',clamp((vh*.75-r.top)/r.height).toFixed(4))});
 photos.forEach(el=>{const r=el.getBoundingClientRect();el.style.setProperty('--py',((r.top+r.height/2-vh/2)*-.06).toFixed(1)+'px')});
 tracks.forEach(t=>{const w=t.el.scrollWidth/2;if(!paused)t.x+=t.dir*(.7+Math.min(40,Math.abs(vel))*.35);
  if(t.x<-w)t.x+=w;if(t.x>0)t.x-=w;t.el.style.transform=`translateX(${t.x.toFixed(1)}px) skewX(${clamp(-vel*.25,-14,14).toFixed(2)}deg)`});
 requestAnimationFrame(tick)}
if(!thumb&&!reduce)requestAnimationFrame(tick);else{BD.classList.add('hero-on')}
if(hasCur){BD.classList.add('has-cur');const c=document.getElementById('cur'),d=c.querySelector('.dot'),rg=c.querySelector('.ring');let rx=-99,ry=-99;
 (function cl(){rx+=(mouse.x-rx)*.18;ry+=(mouse.y-ry)*.18;d.style.transform=`translate(${mouse.x}px,${mouse.y}px)`;rg.style.transform=`translate(${rx}px,${ry}px)`;requestAnimationFrame(cl)})();
 document.addEventListener('mouseover',ev=>c.classList.toggle('hov',!!ev.target.closest('a,button,.contact li,.card,.proj,.ring,.tag,.stat,.item')));
 document.querySelectorAll('.mag,#ctrl button').forEach(el=>{el.addEventListener('mousemove',ev=>{const r=el.getBoundingClientRect();
  el.style.translate=`${((ev.clientX-r.left-r.width/2)*.35).toFixed(1)}px ${((ev.clientY-r.top-r.height/2)*.35).toFixed(1)}px`});
  el.addEventListener('mouseleave',()=>el.style.translate='')})}
"""

CUR = '<div id="cur"><i class="dot"></i><i class="ring"></i></div>'
FULL_JS = JS.replace("started=true;", "started=true;BD.classList.add('hero-on');setTimeout(()=>BD.classList.add('split-done'),2300);", 1)
FULL_JS = FULL_JS[:FULL_JS.rstrip().rfind("})();")] + CINE_JS + "})();\n"


def build(i, level=3):
    v3 = level == 3
    li, ti = i % 10, (i // 10 + i) % 10
    layout_name, layout_fn = LAYOUTS[li]
    t = FX[ti]
    o = dict(heading=HEADINGS[(i // 10 + 2 * i) % 6], skill=SKILL_STYLES[(i + i // 10) % 5],
             photo=PHOTOS[(i // 7 + i) % 4])
    p = PERSONAS[(i // 10) % 4]
    vars_css = (f":root{{--accent:{t['accent']};--accent2:{t['accent2']};--text:{t['text']};--muted:{t['muted']};"
                f"--paper:{t['paper']};--bg:{t['bg']};--on:{t['on']};--side-bg:{t['side_bg']};--side-text:{t['side_text']};"
                f"--side-accent:{t['side_accent']};--head:'{t['head']}';--body:'{t['body']}'}}")
    label = f"{layout_name} · {t['title']}"
    lslug = layout_name.lower().replace(" ", "-")
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(p['name'])} – CV · Template {i + 1} ({e(label)})</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_url(t)}" rel="stylesheet">
<style>{vars_css}{BASE_CSS}{CINE_CSS if v3 else ''}</style>
</head>
<body class="L-{lslug} h-{o['heading']} fx-{t['key']} hero-a{(li + ti) % 3}" data-fx="{t['key']}" data-scene="{t['scene']}" data-name="{t['name']}">
<!-- Template {i + 1}: layout={layout_name}, fx={t['key']}, headings={o['heading']}, skills={o['skill']}, photo={o['photo']} -->
<!-- Real photo: replace <b>XX</b> inside <div class="photo ..."> with <img src="photo.jpg" alt=""> -->
<canvas id="fx"></canvas>
{fx_extras(t, p, level)}
<div id="prog"></div><div id="glow"></div>{CUR if v3 else ""}
{hero_html(p) if v3 else ""}
{marquee_html(p) if v3 else ""}
{stats_html(p) if v3 else ""}
<div class="stage" id="cv"><div class="page">
{layout_fn(p, o)}
</div></div>
{outro_html(p) if v3 else ''}
<div id="ctrl"><button id="bMotion" type="button">❚❚ Motion</button><button id="bPrint" type="button">⎙ Save PDF</button></div>
<div id="toast"></div>
<script>{FULL_JS if v3 else JS}</script>
</body>
</html>
"""
    return doc, label, o, t


def main(level=3, out=None):
    out = out or os.path.join(OUT, f"v{level}")
    os.makedirs(out, exist_ok=True)
    title = {2: "100 Animated CV Templates (v2)", 3: "100 Cinematic Scroll CV Templates (v3)"}[level]
    cards = []
    for i in range(100):
        doc, label, o, t = build(i, level)
        fn = f"template{i + 1}.html"
        with open(os.path.join(out, fn), "w", encoding="utf-8") as f:
            f.write(doc)
        cards.append(
            f'<a class="c" data-fx="{t["key"]}" href="{fn}" target="_blank" style="--a:{t["accent"]};--b:{t["accent2"]}">'
            f'<div class="fr"><iframe src="{fn}?thumb" loading="lazy" tabindex="-1" scrolling="no"></iframe></div>'
            f'<div class="cap"><b>Template {i + 1}</b><span>{e(label)}</span><small>{o["heading"]} · {o["skill"]} skills</small></div></a>')
    chips = '<button class="chip on" data-f="all">All</button>' + "".join(
        f'<button class="chip" data-f="{t["key"]}" style="--a:{t["accent"]}">{e(t["title"])}</button>' for t in FX)
    index = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{font-family:Inter,system-ui,sans-serif;background:radial-gradient(ellipse at top,#1a1440,#05060d 60%);color:#e6e8f5;margin:0;padding:34px;min-height:100vh}}
h1{{font-family:Orbitron,sans-serif;margin:0 0 6px;font-size:34px;background:linear-gradient(90deg,#00e5ff,#ff2a6d,#ffb000);-webkit-background-clip:text;background-clip:text;color:transparent}}
p.sub{{margin:0 0 20px;color:#8f94b8}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}}
.chip{{font:600 12px Inter,sans-serif;padding:8px 14px;border-radius:999px;border:1px solid #333a5c;background:#0f1225;color:#cfd3ee;cursor:pointer;transition:.2s}}
.chip:hover,.chip.on{{border-color:var(--a,#00e5ff);color:#fff;box-shadow:0 0 14px var(--a,#00e5ff)}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:24px}}
.c{{background:#0d1022;border:1px solid #23284a;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s,border-color .2s}}
.c:hover{{transform:translateY(-6px);border-color:var(--a);box-shadow:0 10px 30px -6px var(--a)}}
.c.hide{{display:none}}
.fr{{height:300px;overflow:hidden;position:relative;background:#000}}
.fr iframe{{width:900px;height:1200px;border:0;transform:scale(.256);transform-origin:0 0;pointer-events:none;position:absolute;left:0;top:0}}
.cap{{padding:11px 13px;display:flex;flex-direction:column;gap:2px;border-top:2px solid var(--a)}}
.cap span{{font-size:12px;color:var(--a)}}.cap small{{font-size:11px;color:#7d83a8}}
</style></head>
<body><p class="sub"><a href="../index.html" style="color:#8f94b8">← All levels</a></p><h1>{title}</h1>
<p class="sub">Animated, interactive HTML résumés across 10 FX worlds × 10 layouts. Click any card to open it live.</p>
<div class="chips">{chips}</div>
<div class="g">{''.join(cards)}</div>
<script>document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===b));
document.querySelectorAll('.c').forEach(c=>c.classList.toggle('hide',b.dataset.f!=='all'&&c.dataset.fx!==b.dataset.f))}})</script>
</body></html>"""
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(index)
    print("Generated 100 templates + index.html in", out)


if __name__ == "__main__":
    import sys
    levels = [int(a) for a in sys.argv[1:]] or [2, 3]
    for lv in levels:
        main(lv)