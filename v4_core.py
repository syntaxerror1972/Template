"""Core building blocks for v4: unique palettes, unique font pairings,
surface (shape) styles, avatars and small helpers."""
import colorsys
import html
import math

e = html.escape


# --------------------------------------------------------------------------- colour
def hx(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, max(0, min(1, l)), max(0, min(1, s)))
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def lum(c):
    c = c.lstrip("#")
    rgb = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    rgb = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
    return .2126 * rgb[0] + .7152 * rgb[1] + .0722 * rgb[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


def fix(fg, bg, h, s, l, target=4.5):
    """Nudge lightness of fg until it reaches the target contrast on bg."""
    dark_bg = lum(bg) < .2
    for _ in range(40):
        if contrast(fg, bg) >= target:
            return fg
        l += .025 if dark_bg else -.025
        fg = hx(h, s, l)
    return fg


MODES = ["light", "dark", "pastel", "neon", "paper", "midnight", "vivid", "earth", "mono", "duo"]
OFFS = [180, 150, 120, 35, 60, 210, 90, -40, 165, 240]


def palette(i):
    """A unique colour combination for template i (hue walks the golden angle)."""
    h = (i * 137.508 + 12) % 360
    mode = MODES[(i * 3 + i // 10) % 10]
    h2 = h + OFFS[(i * 7) % 10]
    h3 = h + OFFS[(i * 7 + 3) % 10] + 15
    if mode == "light":
        bg, sf, ink = hx(h, .25, .97), "#ffffff", hx(h, .45, .12)
        a1, a2, a3 = hx(h, .75, .45), hx(h2, .7, .45), hx(h3, .8, .55)
    elif mode == "dark":
        bg, sf, ink = hx(h, .3, .07), hx(h, .28, .12), hx(h, .2, .93)
        a1, a2, a3 = hx(h, .9, .62), hx(h2, .85, .62), hx(h3, .9, .65)
    elif mode == "pastel":
        bg, sf, ink = hx(h, .6, .93), hx(h, .7, .97), hx(h, .5, .16)
        a1, a2, a3 = hx(h, .65, .5), hx(h2, .6, .5), hx(h3, .7, .72)
    elif mode == "neon":
        bg, sf, ink = hx(h + 200, .45, .05), hx(h + 200, .4, .09), "#f2f4ff"
        a1, a2, a3 = hx(h, 1, .58), hx(h2, 1, .6), hx(h3, 1, .62)
    elif mode == "paper":
        bg, sf, ink = hx(40, .45, .92), hx(42, .5, .96), hx(h, .35, .14)
        a1, a2, a3 = hx(h, .6, .38), hx(h2, .55, .4), hx(h3, .6, .5)
    elif mode == "midnight":
        bg, sf, ink = hx(h, .55, .1), hx(h, .45, .16), hx(h, .3, .95)
        a1, a2, a3 = hx(h2, .85, .66), hx(h3, .85, .64), hx(h, .9, .7)
    elif mode == "vivid":
        bg, sf, ink = hx(h, .85, .55), hx(h, .9, .96), hx(h, .7, .1)
        a1, a2, a3 = hx(h2, .9, .3), hx(h3, .85, .35), hx(h2, .95, .7)
    elif mode == "earth":
        bg, sf, ink = hx(h, .18, .88), hx(h, .2, .94), hx(h, .3, .15)
        a1, a2, a3 = hx(h, .45, .35), hx(h2, .4, .38), hx(h3, .5, .5)
    elif mode == "mono":
        dark = i % 2 == 0
        bg = hx(h, .05, .06 if dark else .98)
        sf = hx(h, .05, .11 if dark else 1)
        ink = hx(h, .05, .94 if dark else .08)
        a1, a2, a3 = hx(h, .95, .6 if dark else .48), ink, hx(h, .7, .75 if dark else .35)
    else:  # duo
        bg, sf, ink = hx(h, .7, .16), hx(h, .6, .22), hx(h2, .9, .9)
        a1, a2, a3 = hx(h2, .95, .66), hx(h2 + 30, .9, .7), hx(h, .9, .7)
    dark_bg = lum(bg) < .2
    a1 = fix(a1, bg, h if mode not in ("midnight", "vivid", "duo") else h2, .85, .5, 3.2)
    mu = hx(h, .15, .68 if dark_bg else .38)
    mu = fix(mu, bg, h, .15, .68 if dark_bg else .38, 4.5)
    ln = hx(h, .2, .25 if dark_bg else .85) if mode != "vivid" else hx(h, .6, .42)
    on = "#ffffff" if lum(a1) < .4 else hx(h, .6, .08)
    return dict(mode=mode, bg=bg, sf=sf, ink=ink, mu=mu, a1=a1, a2=a2, a3=a3, ln=ln, on=on,
                dark=dark_bg, h=round(h))


# --------------------------------------------------------------------------- fonts (one display face per template)
DISPLAY = [
    "Bricolage Grotesque", "Syne", "Unbounded", "Space Grotesk", "Fraunces", "Playfair Display", "Orbitron",
    "Bebas Neue", "Righteous", "Abril Fatface", "Archivo Black", "Audiowide", "Bangers", "Barlow Condensed",
    "Bodoni Moda", "Bungee", "Chakra Petch", "Cinzel", "Comfortaa", "Cormorant Garamond", "DM Serif Display",
    "Dela Gothic One", "Exo 2", "Fredoka", "Gloock", "Italiana", "Josefin Sans", "Jost", "Kanit", "Krona One",
    "Lexend Zetta", "Libre Baskerville", "Lobster", "Major Mono Display", "Marcellus", "Michroma", "Monoton",
    "Montserrat", "Oswald", "Pacifico", "Permanent Marker", "Poiret One", "Press Start 2P", "Prata",
    "Quicksand", "Racing Sans One", "Raleway", "Rubik Mono One", "Russo One", "Saira Condensed", "Shrikhand",
    "Silkscreen", "Six Caps", "Space Mono", "Special Elite", "Staatliches", "Teko", "Tenor Sans", "Titan One",
    "Ultra", "Unica One", "Urbanist", "VT323", "Vollkorn", "Wallpoet", "Yeseva One", "Zilla Slab", "Zen Dots",
    "Big Shoulders Display", "Rammetto One", "Bowlby One SC", "Climate Crisis", "Rampart One", "Rubik Glitch",
    "Bagel Fat One", "Black Ops One", "Changa One", "Coda", "Gugi", "Lilita One", "Londrina Solid", "Notable",
    "Oxanium", "Passion One", "Paytone One", "Quantico", "Red Hat Display", "Rozha One", "Sacramento",
    "Sedgwick Ave Display", "Sigmar One", "Tilt Warp", "Viga", "Young Serif", "Instrument Serif",
    "Familjen Grotesk", "Gabarito", "Geologica", "Anton", "Alfa Slab One",
]
assert len(DISPLAY) == 100 and len(set(DISPLAY)) == 100
# fonts that are very wide / pixel / script need smaller sizes
SCALE = {"Press Start 2P": .5, "Monoton": .7, "Rubik Mono One": .62, "Krona One": .66, "Michroma": .66,
         "Lexend Zetta": .58, "Major Mono Display": .7, "Silkscreen": .7, "Wallpoet": .72, "Zen Dots": .72,
         "Orbitron": .8, "Climate Crisis": .62, "Rampart One": .8, "Unbounded": .8, "Bungee": .82,
         "Audiowide": .82, "Bowlby One SC": .8, "Dela Gothic One": .8, "Rammetto One": .72, "Sigmar One": .78,
         "Ultra": .8, "Titan One": .88, "Black Ops One": .85, "Gugi": .85, "Sacramento": 1.15, "Six Caps": 1.35,
         "Bebas Neue": 1.1, "Teko": 1.15, "Big Shoulders Display": 1.08, "Italiana": .95, "Pacifico": .85,
         "Shrikhand": .85, "VT323": 1.15, "Space Mono": .8, "Special Elite": .85, "Tilt Warp": .85,
         "Bagel Fat One": .82, "Lobster": .95, "Paytone One": .88, "Passion One": 1, "Racing Sans One": .9,
         "Anton": 1.05, "Alfa Slab One": .85, "Abril Fatface": .9, "Notable": .68}
BODY = ["Inter", "DM Sans", "Figtree", "Manrope", "Nunito Sans", "Karla", "Rubik", "Work Sans", "IBM Plex Sans",
        "Source Sans 3", "Lato", "Mulish", "Outfit", "Plus Jakarta Sans", "Lexend", "Public Sans",
        "Atkinson Hyperlegible", "Hanken Grotesk", "Libre Franklin", "IBM Plex Mono", "Lora", "Source Serif 4",
        "Crimson Pro", "Merriweather Sans", "Onest"]
WEIGHTS = {  # single-weight display faces
    "Abril Fatface", "Alfa Slab One", "Anton", "Archivo Black", "Audiowide", "Bangers", "Bebas Neue", "Black Ops One",
    "Bowlby One SC", "Bungee", "Changa One", "Climate Crisis", "DM Serif Display", "Dela Gothic One", "Gloock",
    "Gugi", "Italiana", "Krona One", "Lilita One", "Lobster", "Major Mono Display", "Marcellus", "Michroma",
    "Monoton", "Notable", "Pacifico", "Permanent Marker", "Poiret One", "Prata", "Press Start 2P", "Racing Sans One",
    "Rammetto One", "Rampart One", "Righteous", "Rozha One", "Rubik Glitch", "Rubik Mono One", "Russo One",
    "Sacramento", "Sedgwick Ave Display", "Shrikhand", "Sigmar One", "Six Caps", "Special Elite", "Staatliches",
    "Tenor Sans", "Titan One", "Ultra", "Unica One", "VT323", "Viga", "Wallpoet", "Yeseva One", "Zen Dots",
    "Coda", "Passion One", "Paytone One", "Instrument Serif", "Young Serif", "Silkscreen", "Bagel Fat One",
    "Tilt Warp", "Space Mono", "Gabarito", "Quantico", "Oxanium", "Londrina Solid",
}


def fonts(i):
    d = DISPLAY[(i * 37) % 100]
    b = BODY[(i * 7 + i // 25) % len(BODY)]
    def q(name, w):
        return "family=" + name.replace(" ", "+") + w
    dw = "" if d in WEIGHTS else ":wght@400;700"
    if d in ("Space Mono",):
        dw = ":wght@400;700"
    url = ("https://fonts.googleapis.com/css2?" + q(d, dw) + "&" + q(b, ":wght@400;600;700" if b not in ("IBM Plex Mono",) else ":wght@400;600")
           + "&family=JetBrains+Mono:wght@400;700&display=swap")
    return d, b, url, SCALE.get(d, 1)


# --------------------------------------------------------------------------- surface / shape language
SURFACES = {
    "brutal": """.cd{background:var(--sf);border:3px solid var(--ink);border-radius:14px;box-shadow:6px 6px 0 var(--ink)}
.cd.hov:hover{transform:translate(-3px,-3px);box-shadow:9px 9px 0 var(--ink)}
.btn{border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);border-radius:12px}
.btn:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}""",
    "glass": """.cd{background:color-mix(in srgb,var(--sf) 55%,transparent);backdrop-filter:blur(16px) saturate(1.4);-webkit-backdrop-filter:blur(16px) saturate(1.4);border:1px solid color-mix(in srgb,var(--ink) 16%,transparent);border-radius:22px;box-shadow:0 20px 50px -25px rgba(0,0,0,.5)}
.cd.hov:hover{transform:translateY(-5px);border-color:var(--a1)}
.btn{border-radius:999px;border:1px solid color-mix(in srgb,var(--ink) 25%,transparent);backdrop-filter:blur(8px)}""",
    "soft": """.cd{background:var(--bg);border-radius:26px;box-shadow:10px 10px 24px color-mix(in srgb,#000 22%,var(--bg)),-10px -10px 24px color-mix(in srgb,#fff 55%,var(--bg))}
.cd.hov:hover{box-shadow:inset 6px 6px 14px color-mix(in srgb,#000 18%,var(--bg)),inset -6px -6px 14px color-mix(in srgb,#fff 50%,var(--bg))}
.btn{border-radius:16px;box-shadow:5px 5px 12px color-mix(in srgb,#000 22%,var(--bg)),-5px -5px 12px color-mix(in srgb,#fff 55%,var(--bg))}""",
    "flat": """.cd{background:var(--sf);border-radius:6px}
.cd.hov:hover{background:color-mix(in srgb,var(--a1) 12%,var(--sf))}
.btn{border-radius:4px}""",
    "line": """.cd{background:transparent;border:1px solid var(--ln);border-radius:0}
.cd.hov:hover{border-color:var(--a1);background:color-mix(in srgb,var(--a1) 6%,transparent)}
.btn{border-radius:0;border:1px solid var(--ink)}""",
    "paper": """.cd{background:var(--sf);border-radius:3px;box-shadow:0 1px 2px rgba(0,0,0,.15),0 12px 22px -14px rgba(0,0,0,.45);background-image:repeating-linear-gradient(transparent 0 27px,color-mix(in srgb,var(--a1) 14%,transparent) 27px 28px)}
.cd:nth-child(odd){rotate:-.6deg}.cd:nth-child(even){rotate:.5deg}
.cd.hov:hover{rotate:0deg;transform:scale(1.02)}
.btn{border-radius:3px;border:2px dashed var(--ink)}""",
    "neon": """.cd{background:color-mix(in srgb,var(--sf) 80%,transparent);border:1px solid var(--a1);border-radius:10px;box-shadow:0 0 0 1px color-mix(in srgb,var(--a1) 30%,transparent),0 0 22px -4px var(--a1),inset 0 0 22px -12px var(--a1)}
.cd.hov:hover{box-shadow:0 0 0 1px var(--a1),0 0 38px -2px var(--a1),inset 0 0 30px -10px var(--a1)}
.btn{border:1px solid var(--a1);border-radius:6px;box-shadow:0 0 14px -2px var(--a1)}""",
    "pill": """.cd{background:var(--sf);border-radius:36px;box-shadow:0 2px 0 color-mix(in srgb,var(--ink) 8%,transparent),0 24px 40px -30px var(--a1)}
.cd.hov:hover{transform:translateY(-6px) scale(1.01)}
.btn{border-radius:999px}""",
    "angular": """.cd{background:var(--sf);border-radius:0;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,22px 100%,0 calc(100% - 22px));border-left:4px solid var(--a1)}
.cd.hov:hover{background:color-mix(in srgb,var(--a1) 10%,var(--sf))}
.btn{border-radius:0;clip-path:polygon(0 0,calc(100% - 10px) 0,100% 10px,100% 100%,10px 100%,0 calc(100% - 10px))}""",
    "pixel": """.cd{background:var(--sf);border-radius:0;box-shadow:0 -4px 0 0 var(--ink),0 4px 0 0 var(--ink),-4px 0 0 0 var(--ink),4px 0 0 0 var(--ink),8px 8px 0 0 color-mix(in srgb,var(--ink) 35%,transparent);margin:4px}
.cd.hov:hover{transform:translate(-2px,-2px)}
.btn{border-radius:0;box-shadow:0 -3px 0 0 var(--ink),0 3px 0 0 var(--ink),-3px 0 0 0 var(--ink),3px 0 0 0 var(--ink)}""",
}
SURFACE_KEYS = list(SURFACES)


def surface_for(i, pal):
    k = SURFACE_KEYS[(i * 3 + 1) % 10]
    if k == "soft" and pal["mode"] in ("neon", "vivid", "duo"):
        k = "glass"
    if k == "neon" and not pal["dark"]:
        k = "line"
    return k


# --------------------------------------------------------------------------- icons
IC = {
    "mail": '<path d="M3 5h18v14H3z"/><path d="M3 6l9 7 9-7"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "pin": '<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "web": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3.5 3 3.5 17 0 20M12 2c-3.5 3-3.5 17 0 20"/>',
    "in": '<rect x="2" y="2" width="20" height="20" rx="3"/><path d="M7 10v7M7 7v.01M11 17v-7M11 13a3 3 0 0 1 6 0v4"/>',
    "cap": '<path d="M12 4L1 9l11 5 11-5z"/><path d="M5 11v5c0 2 3 4 7 4s7-2 7-4v-5"/>',
    "star": '<path d="M12 2l3 7 7 .8-5.3 4.8 1.6 7.4L12 18l-6.3 4 1.6-7.4L2 9.8 9 9z"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 13h18"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>',
    "heart": '<path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
    "copy": '<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M4 16V4h12"/>',
    "send": '<path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
}


def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{IC[name]}</svg>'


# --------------------------------------------------------------------------- avatar
SKIN = ["#f1c7a3", "#d9a066", "#8d5a3b", "#e8b48f"]
HAIR = ["#2b1d14", "#14100d", "#0d0b0a", "#5a3420"]


def avatar(pi, uid="av", talk=False):
    """Illustrated SVG avatar for persona pi. Eyes blink; mouth has an id for lip-sync."""
    skin, hair = SKIN[pi % 4], HAIR[pi % 4]
    back = {0: "", 1: f'<path d="M58 70 C40 120 44 190 60 214 L140 214 C156 190 160 120 142 70Z" fill="{hair}"/>',
            2: "", 3: f'<path d="M50 80 C30 140 40 200 56 226 L144 226 C160 200 170 140 150 80Z" fill="{hair}"/>'}[pi % 4]
    top = {0: f'<path d="M52 92 C48 50 80 34 104 36 C132 36 154 56 148 96 C140 74 120 66 100 70 C82 66 64 74 52 92Z" fill="{hair}"/>',
           1: f'<path d="M50 104 C44 52 78 32 102 32 C130 32 158 52 150 104 C144 76 128 62 104 66 C96 78 70 84 50 104Z" fill="{hair}"/>',
           2: f'<path d="M54 86 C54 52 78 38 100 38 C124 38 148 52 146 86 C138 70 122 62 100 62 C80 62 62 70 54 86Z" fill="{hair}"/><g fill="{hair}">' +
              "".join(f'<circle cx="{60 + k * 10}" cy="{56 - (4 if k % 2 else 0)}" r="9"/>' for k in range(9)) + '</g>',
           3: f'<path d="M48 110 C40 50 78 30 104 30 C134 30 162 54 152 112 C146 84 136 70 120 64 C110 76 80 80 60 76 C54 88 50 98 48 110Z" fill="{hair}"/>'}[pi % 4]
    shirt = "var(--a1)"
    return f'''<svg class="avatar" id="{uid}" viewBox="0 0 200 240" role="img" aria-label="Illustrated portrait">
<defs><linearGradient id="{uid}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--a2)"/><stop offset="1" stop-color="var(--a1)"/></linearGradient></defs>
<rect width="200" height="240" fill="url(#{uid}g)" opacity=".35"/>
{back}
<path d="M30 240 C34 196 64 178 100 178 C136 178 166 196 170 240Z" fill="{shirt}"/>
<rect x="88" y="150" width="24" height="34" rx="10" fill="{skin}" filter="brightness(.92)"/>
<g class="av-head">
<ellipse cx="50" cy="112" rx="8" ry="12" fill="{skin}"/><ellipse cx="150" cy="112" rx="8" ry="12" fill="{skin}"/>
<ellipse cx="100" cy="106" rx="50" ry="58" fill="{skin}"/>
<ellipse cx="72" cy="128" rx="10" ry="6" fill="#ff7a8a" opacity=".35"/><ellipse cx="128" cy="128" rx="10" ry="6" fill="#ff7a8a" opacity=".35"/>
<path d="M70 92 Q80 86 90 90 M110 90 Q120 86 130 92" stroke="{hair}" stroke-width="4" fill="none" stroke-linecap="round"/>
<g class="av-eye"><ellipse cx="80" cy="108" rx="6" ry="7.5" fill="#1b120d"/><circle cx="78" cy="105" r="2" fill="#fff"/></g>
<g class="av-eye"><ellipse cx="120" cy="108" rx="6" ry="7.5" fill="#1b120d"/><circle cx="118" cy="105" r="2" fill="#fff"/></g>
<path d="M97 120 Q100 124 103 120" stroke="#00000055" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path id="{uid}m" class="av-mouth" d="M88 136 Q100 146 112 136 Q100 140 88 136Z" fill="#b2434f"/>
{top}
</g></svg>'''


def robot_svg(cls="bot"):
    return f'''<svg class="{cls}" viewBox="0 0 76 84" aria-hidden="true">
<line x1="38" y1="6" x2="38" y2="17" stroke="var(--a1)" stroke-width="3" stroke-linecap="round"/>
<circle class="bot-ant" cx="38" cy="5" r="4.5" fill="var(--a2)"/>
<rect x="3" y="28" width="8" height="15" rx="4" fill="var(--a2)"/><rect x="65" y="28" width="8" height="15" rx="4" fill="var(--a2)"/>
<rect x="9" y="16" width="58" height="42" rx="15" fill="var(--a1)"/><rect x="15" y="22" width="46" height="30" rx="11" fill="#11131f"/>
<ellipse class="bot-eye" cx="29" cy="35" rx="4.5" ry="6" fill="#8ef0d0"/><ellipse class="bot-eye" cx="47" cy="35" rx="4.5" ry="6" fill="#8ef0d0"/>
<path d="M31 44q7 5 14 0" fill="none" stroke="#8ef0d0" stroke-width="2.6" stroke-linecap="round"/>
<rect x="18" y="61" width="40" height="21" rx="10" fill="var(--a2)"/><circle cx="38" cy="71.5" r="4" fill="#fff" opacity=".85"/>
<g class="bot-arm"><line x1="58" y1="68" x2="71" y2="55" stroke="var(--a2)" stroke-width="6" stroke-linecap="round"/><circle cx="72" cy="54" r="4.5" fill="var(--a2)"/></g>
</svg>'''


def initials(name):
    return "".join(w[0] for w in name.split()[:2]).upper()


def years(p):
    """Total years of experience from the earliest start year."""
    ys = []
    for job in p["experience"]:
        try:
            ys.append(int(job[2][:4]))
        except ValueError:
            pass
    return max(1, 2026 - min(ys)) if ys else 5


def start_year(job):
    try:
        return int(job[2][:4])
    except ValueError:
        return 2020


def end_year(job):
    t = job[2].split("–")[-1].strip()
    return 2026 if not t[:4].isdigit() else int(t[:4])
