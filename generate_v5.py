"""v5: 100 hand-built concept CVs - every template is its own world."""
import os, importlib
from v5_core import P, page, e

MODS = ["v5_a", "v5_b", "v5_c", "v5_d", "v5_e", "v5_f", "v5_g", "v5_h", "v5_i", "v5_j"]


def concepts():
    out = []
    for m in MODS:
        try:
            out += importlib.import_module(m).CONCEPTS
        except ModuleNotFoundError:
            pass
    return out


def main():
    os.makedirs("v5", exist_ok=True)
    cs = concepts()
    meta = []
    for i, fn in enumerate(cs, 1):
        p = P(i - 1)
        t = fn(p)
        open(f"v5/template{i}.html", "w").write(page(p, t))
        meta.append((i, t.get("title", ""), p["name"]))
    cards = "".join(f'<a class="c" href="template{i}.html" data-t="{e(t.lower())}"><div class="im"><img loading="lazy" src="thumbs/t{i}.jpg" alt=""></div><div class="m"><b>{i:02d}</b><span>{e(t)}</span><em>{e(n)}</em></div></a>' for i, t, n in meta)
    idx = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>v5 · {len(meta)} Concept CVs</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@500;800&display=swap" rel="stylesheet"><style>
*{{box-sizing:border-box}}body{{margin:0;background:#0b0b0f;color:#f3f0ff;font:15px/1.5 'Syne',sans-serif}}
header{{padding:70px 5vw 30px}}h1{{font-size:clamp(2.6rem,7vw,6rem);line-height:.95;margin:0;background:linear-gradient(90deg,#ff5f6d,#ffc371,#47e5bc,#7f7fff);-webkit-background-clip:text;color:transparent}}
header p{{color:#a9a4c4;max-width:640px}}header a{{color:#ffc371}}input{{margin-top:16px;width:min(420px,100%);padding:12px 16px;border-radius:40px;border:1px solid #333;background:#15151d;color:#fff;font:inherit}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:22px;padding:20px 5vw 80px}}
.c{{text-decoration:none;color:inherit;border-radius:16px;overflow:hidden;background:#15151d;border:1px solid #23232f;transition:.35s cubic-bezier(.2,.8,.2,1)}}
.c:hover{{transform:translateY(-8px) rotate(-.6deg);border-color:#ffc371;box-shadow:0 30px 60px -20px #000}}
.im{{aspect-ratio:16/10;overflow:hidden;background:#222}}.im img{{width:100%;display:block;transition:transform 4s ease}}.c:hover img{{transform:translateY(calc(-100% + 160px))}}
.m{{display:flex;gap:10px;align-items:baseline;padding:12px 14px}}.m b{{color:#ffc371}}.m span{{font-weight:800;flex:1}}.m em{{color:#77738f;font-style:normal;font-size:12px}}
</style></head><body><header><a href="../index.html">← All levels</a><h1>{len(meta)} worlds.<br>{len(meta)} CVs.</h1>
<p>Level 5. Every template is its own concept: a separate layout, palette, typeface, interaction and animation system. The whole page is the CV.</p>
<input id="q" placeholder="Search concepts… (terminal, ocean, comic)"></header><div class="g">{cards}</div>
<script>q.oninput=function(){{var v=q.value.toLowerCase();document.querySelectorAll('.c').forEach(function(c){{c.style.display=c.dataset.t.includes(v)?'':'none'}})}}</script></body></html>"""
    open("v5/index.html", "w").write(idx)
    print("built", len(meta))


if __name__ == "__main__":
    main()
