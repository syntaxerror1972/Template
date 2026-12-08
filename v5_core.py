"""v5 core: tiny shared plumbing only (data, page shell, invisible JS helpers).
Every visible thing - layout, colours, fonts, animation - lives in each concept."""
import html
import json
import re
from generate import PERSONAS

e = html.escape


def P(i):
    return PERSONAS[i % 4]


def ex(p):
    out = []
    for r, c, d, l, b in p["experience"]:
        ys = re.findall(r"\d{4}", d)
        y0 = int(ys[0]) if ys else 2020
        y1 = int(ys[1]) if len(ys) > 1 else 2026
        out.append(dict(role=r, co=c, dates=d, loc=l, pts=b, y0=y0, y1=y1, n=y1 - y0))
    return out


def ed(p):
    return [dict(deg=a, sch=b, dates=c, note=d) for a, b, c, d in p["education"]]


def first(p):
    return p["name"].split()[0]


def last(p):
    return p["name"].split()[-1]


def ini(p):
    return "".join(w[0] for w in p["name"].split()[:2])


def yrs(p):
    return 2026 - min(x["y0"] for x in ex(p))


ICON = {
    "mail": '<path d="M3 6h18v12H3z"/><path d="m3 7 9 6 9-6"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/>',
    "pin": '<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "web": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    "dl": '<path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/>',
}


def ic(n, s=18, w=1.8):
    return ('<svg class="ic" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (s, s, w, ICON[n]))


def contacts(p):
    """(icon, label, href) for each contact channel."""
    return [("mail", p["email"], "mailto:" + p["email"]),
            ("phone", p["phone"], "tel:" + p["phone"].replace(" ", "")),
            ("pin", p["location"], "#"),
            ("web", p["web"], "https://" + p["web"]),
            ("in", p["linkedin"], "https://" + p["linkedin"])]


CORE_JS = r"""
(function(){var d=document.documentElement;d.classList.add('js');
window.THUMB=/thumb/.test(location.search);window.CALM=THUMB||matchMedia('(prefers-reduced-motion: reduce)').matches;
if(THUMB)d.classList.add('thumb');
window.$=function(s,r){return (r||document).querySelector(s)};window.$$=function(s,r){return Array.from((r||document).querySelectorAll(s))};
window.clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
window.onView=function(el,fn,th){if(!el)return;if(CALM){fn(el);return}var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){fn(x.target);o.unobserve(x.target)}})},{threshold:th||.18});o.observe(el)};
window.loop=function(fn){if(CALM){fn(0,0);return}var t0=performance.now(),l=t0;function f(t){fn((t-t0)/1000,(t-l)/1000);l=t;requestAnimationFrame(f)}requestAnimationFrame(f)};
window.count=function(el,to,dur,suf){if(CALM){el.textContent=to+(suf||'');return}var t0=performance.now();dur=dur||1400;(function f(t){var k=clamp((t-t0)/dur,0,1);k=1-Math.pow(1-k,3);el.textContent=Math.round(to*k)+(suf||'');if(k<1)requestAnimationFrame(f)})(t0)};
window.typeIt=function(el,txt,sp,done){if(CALM){el.textContent=txt;done&&done();return}var i=0;el.textContent='';(function s(){el.textContent=txt.slice(0,++i);if(i<txt.length)setTimeout(s,sp||28);else done&&done()})()};
window.scrollP=function(){var h=d.scrollHeight-innerHeight;return h>0?scrollY/h:0};
function rv(){$$('[data-r]').forEach(function(el){onView(el,function(x){var dl=+x.dataset.r||0;CALM?x.classList.add('in'):setTimeout(function(){x.classList.add('in')},dl)})})}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',rv):rv();
window.addEventListener('error',function(){$$('[data-r]').forEach(function(x){x.classList.add('in')})});
})();
"""

PRINT_CSS = """
@media print{[data-r]{opacity:1!important;transform:none!important;filter:none!important;clip-path:none!important}
canvas,.noprint{display:none!important}*{animation:none!important;transition:none!important}}
html.thumb *,html.thumb *::before,html.thumb *::after{animation-play-state:paused!important;transition:none!important}
html.thumb [data-r]{opacity:1!important;transform:none!important;filter:none!important;clip-path:none!important}
"""


def gfonts(fams):
    q = "&".join("family=" + f.replace(" ", "+") for f in fams)
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?%s&display=swap" rel="stylesheet">' % q)


def page(p, t):
    """t: dict(fonts=[...], vars={...}, css=str, body=str, js=str, title=str)"""
    vars_ = ";".join("--%s:%s" % kv for kv in t.get("vars", {}).items())
    cv = {k: p[k] for k in ("name", "title", "email", "phone", "location", "web", "linkedin", "summary",
                            "skills", "languages", "certs", "projects", "interests")}
    cv["exp"] = ex(p)
    cv["edu"] = ed(p)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['name'])} · {e(t.get('title', p['title']))}</title>
{gfonts(t['fonts'])}
<style>:root{{{vars_}}}*,*::before,*::after{{box-sizing:border-box}}html,body{{margin:0;overflow-x:clip}}img,svg{{max-width:100%}}a{{color:inherit}}
{t['css']}
{PRINT_CSS}</style></head>
<body>
{t['body']}
<script>window.CV={json.dumps(cv)};{CORE_JS}</script>
<script>try{{{t.get('js', '')}}}catch(err){{console.error(err);document.querySelectorAll('[data-r]').forEach(function(x){{x.classList.add('in')}})}}</script>
</body></html>"""
