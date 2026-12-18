#!/usr/bin/env python3
"""Generate the animated SVGs used by README.md.

Same system as oakvx.github.io (assets/nero/nero.css): matte black, warm
white, one lotus-pink accent, Archivo 900 expanded for titles, Cascadia for
metadata, Reenie Beanie for the handwritten notes, and the pencil stroke
drawn over the page.

GitHub shows these through <img>, which loads no external files: the fonts
are subset to the glyphs each SVG uses and embedded as data URIs. The fonts
come from the portfolio repo and are cached in .cache/fonts (not committed).

Motion: every animation is an entrance that ends on the element's normal
style, so prefers-reduced-motion can simply switch animations off and the
SVG shows its final frame.

    pip install fonttools brotli
    python tools/gen_nero.py     # writes name.<hash>.svg and points README.md at them
"""
import base64
import hashlib
import html
import io
import math
import random
import re
import urllib.request
from functools import lru_cache
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "nero"
CACHE = ROOT / ".cache" / "fonts"
SITE = "https://raw.githubusercontent.com/oakvx/oakvx.github.io/HEAD/assets/"

# nero.css
NERO, BIANCO, LOTO, LOTO_TESTO = "#050505", "#E8E6E1", "#EE6B9B", "#F7A1C2"
GRAFITE, SUPERFICIE = "#292929", "#0c0c0c"
LINEA, LINEA_FORTE = "rgb(232 230 225 / .14)", "rgb(232 230 225 / .28)"
MATITA = "rgb(232 230 225 / .86)"
ENTRA, MORBIDO = "cubic-bezier(.16,1,.3,1)", "cubic-bezier(.65,0,.35,1)"

FONTS = {
    # css family: (cache file, path on the site, @font-face descriptors)
    "Nero Sans": ("archivo.woff2", "nero/fonts/archivo.woff2", "font-weight:100 900;font-stretch:62% 125%"),
    "Nero Mono": ("cascadia-code.woff2", "cascadia-code.woff2", "font-weight:200 700"),
    "Nero Mano": ("ReenieBeanie.woff2", "nero/fonts/ReenieBeanie.woff2", "font-weight:400"),
}
SANS = "'Nero Sans', 'Helvetica Neue', Arial, sans-serif"
MONO = "'Nero Mono', ui-monospace, Menlo, Consolas, monospace"
MANO = "'Nero Mano', 'Segoe Print', cursive"

CALM = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


# ---------------------------------------------------------------- fonts

def font_file(family):
    name, remote, _ = FONTS[family]
    path = CACHE / name
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(SITE + remote) as r:
            path.write_bytes(r.read())
    return path


def font_face(family, text):
    # no timestamp refresh: same input, same bytes, same ?v= in the README
    font = TTFont(font_file(family), recalcTimestamp=False)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = []
    opts.notdef_outline = True
    sub = subset.Subsetter(opts)
    sub.populate(text=text + " ")
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{data}) format('woff2');{FONTS[family][2]}}}"


@lru_cache(None)
def _instance(family, wght, wdth):
    font = TTFont(font_file(family))
    if "fvar" in font:
        axes = {a.axisTag for a in font["fvar"].axes}
        loc = {k: v for k, v in (("wght", wght), ("wdth", wdth)) if k in axes}
        font = instancer.instantiateVariableFont(font, loc)
    return font["cmap"].getBestCmap(), font["hmtx"], font["head"].unitsPerEm


def width(text, size, family="Nero Sans", wght=900, wdth=125, tracking=0.0):
    """Advance width of a line, kerning ignored: good enough to place marks."""
    cmap, hmtx, upm = _instance(family, wght, wdth)
    units = sum(hmtx[cmap.get(ord(c), ".notdef")][0] for c in text)
    return units * size / upm + tracking * size * len(text)


# ---------------------------------------------------------------- svg

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def plain(markup):
    return html.unescape(re.sub(r"<[^>]+>", "", markup))


GRANA = (
    '<filter id="grana" x="-5%" y="-30%" width="110%" height="160%">'
    '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter>'
)

BASE = f"""
.meta{{font:400 14px {MONO};fill:{BIANCO};fill-opacity:.6;letter-spacing:.06em}}
.ln{{stroke:{LINEA}}}
.pen path{{fill:none;stroke:{MATITA};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;
  filter:url(#grana);animation:pen .7s {ENTRA} both}}
.pen.loto path{{stroke:{LOTO}}}
.su{{animation:su .9s {ENTRA} both}}
.in{{animation:in .8s ease both}}
@keyframes pen{{from{{stroke-dasharray:1 1;stroke-dashoffset:1}}to{{stroke-dasharray:1 1;stroke-dashoffset:0}}}}
@keyframes su{{from{{opacity:0;transform:translateY(40px)}}}}
@keyframes in{{from{{opacity:0}}}}
"""


FILES = {}  # svg stem -> file written this run


def svg(name, w, h, title, style, body, fonts=("Nero Sans", "Nero Mono")):
    text = plain(body) + title
    faces = "\n".join(font_face(f, text) for f in fonts)
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
        f"<title>{esc(title)}</title>\n<defs>{GRANA}</defs>\n"
        f"<style>\n{faces}\n{BASE}\n{style}\n{CALM}\n</style>\n"
        f'<rect width="{w}" height="{h}" fill="{NERO}"/>\n{body}\n</svg>\n'
    ).encode()
    # the content hash goes in the file name: GitHub sends README images to
    # raw.githubusercontent.com without any ?query, and that URL stays cached
    # for minutes, so only a new name makes a regenerated SVG show up at once
    stem = name.removesuffix(".svg")
    out = OUT / f"{stem}.{hashlib.sha256(doc).hexdigest()[:8]}.svg"
    for old in [OUT / name, *OUT.glob(f"{stem}.????????.svg")]:
        if old != out and old.exists():
            old.unlink()
    out.write_bytes(doc)
    FILES[stem] = out.name
    print(f"{out.name:<24} {len(doc) / 1024:6.1f} KB")


# ---------------------------------------------------------------- pencil

def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def stroke(points, rnd, jitter=1.6):
    """A hand-drawn line through points: Catmull-Rom with a little tremble."""
    pts = [(x + rnd.uniform(-jitter, jitter), y + rnd.uniform(-jitter, jitter)) for x, y in points]
    d = f"M{_f(pts[0][0])} {_f(pts[0][1])}"
    for i in range(len(pts) - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{_f(c1[0])} {_f(c1[1])} {_f(c2[0])} {_f(c2[1])} {_f(p2[0])} {_f(p2[1])}"
    return d


def pen(paths, delay, cls=""):
    """Paths drawn one after the other, like two passes of a pencil."""
    out = f'<g class="pen {cls}" aria-hidden="true">'
    for i, d in enumerate(paths):
        out += f'<path pathLength="1" d="{d}" style="animation-delay:{delay + i * 0.14:.2f}s"/>'
    return out + "</g>"


def underline(x1, x2, y, seed, delay, cls=""):
    rnd = random.Random(seed)
    n = max(4, int((x2 - x1) / 60))
    a = [(x1 + (x2 - x1) * i / n, y + rnd.uniform(-1.5, 1.5)) for i in range(n + 1)]
    b = [(x1 + 10 + (x2 - x1 - 4) * i / n, y + 5 + rnd.uniform(-1.5, 1.5)) for i in range(n + 1)]
    return pen([stroke(a, rnd), stroke(b, rnd)], delay, cls)


def loop(cx, cy, rx, ry, seed, delay, cls=""):
    """An ellipse that does not quite close, as drawn round a word."""
    rnd = random.Random(seed)
    pts = []
    for i in range(15):
        t = -2.6 + i * (2 * math.pi + .5) / 14
        k = 1 + rnd.uniform(-.04, .04) + i * .006
        pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    return pen([stroke(pts, rnd, 1.2)], delay, cls)


def arrow(points, seed, delay):
    rnd = random.Random(seed)
    (xa, ya), (xb, yb) = points[-2], points[-1]
    ang = math.atan2(yb - ya, xb - xa)
    head = [
        [(xb + 16 * math.cos(ang + s * 2.6), yb + 16 * math.sin(ang + s * 2.6)), (xb, yb)] for s in (1, -1)
    ]
    return pen([stroke(points, rnd)] + [stroke(h, rnd, .6) for h in head], delay)


# ---------------------------------------------------------------- pieces

def hero():
    w, h = 1200, 560
    size, x0, base = 200, 52, 330
    word = "oakvx"
    spans = "".join(
        f'<tspan class="l" style="animation-delay:{0.15 + i * 0.08:.2f}s">{c}</tspan>' for i, c in enumerate(word)
    )
    end = x0 + width(word, size, tracking=-.035)
    claim, solito = "Faccio siti, software e grafica. Di solito funzionano al primo colpo.", "Di solito."
    cw = width(claim + " ", 30, wght=400, wdth=100)
    sw = width(solito, 30, wght=400, wdth=100)
    nx, ny = 700, 128
    style = f"""
.big{{font:900 {size}px {SANS};font-stretch:125%;letter-spacing:-.035em;fill:{BIANCO}}}
.l{{animation:su 1s {ENTRA} both}}
.dot{{fill:{LOTO}}}
.claim{{font:400 30px {SANS};fill:{BIANCO}}}
.em{{fill:{LOTO_TESTO}}}
.fatti{{font:400 16px {MONO};fill:{BIANCO};fill-opacity:.6;letter-spacing:.04em}}
.fatti tspan.s{{fill:{LOTO}}}
.mano{{font:400 40px {MANO};fill:{BIANCO}}}
.ombra{{filter:url(#ombra)}}
.acqua{{animation:deriva 18s ease-in-out infinite alternate}}
.onda{{fill:none;stroke:{BIANCO};stroke-width:1.5;opacity:0;transform-box:fill-box;transform-origin:center;
  animation:onda 4.8s cubic-bezier(.2,.6,.3,1) infinite}}
@keyframes deriva{{from{{transform:none}}to{{transform:translate(-14px,-6px) scale(1.025)}}}}
@keyframes onda{{0%{{opacity:0;transform:scale(.15)}}12%{{opacity:.55}}100%{{opacity:0;transform:scale(1)}}}}
"""
    # the pond of oakvx.github.io, one frame of it (assets/nero/lago.jpg), behind the name;
    # a veil darkens it towards the bottom so the lines below sit on black, as on the site
    lago = base64.b64encode((OUT / "lago.jpg").read_bytes()).decode()
    onde = "".join(
        f'<ellipse class="onda" cx="{x}" cy="{y}" rx="{r}" ry="{r * .62:.0f}" style="animation-delay:{d}s"/>'
        for x, y, r, d in ((215, 132, 70, .4), (1080, 262, 84, 2.0), (612, 206, 60, 3.3), (430, 300, 52, 1.2))
    )
    body = f"""
<defs>
<linearGradient id="velo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{NERO}" stop-opacity=".55"/><stop offset=".2" stop-color="{NERO}" stop-opacity=".12"/>
<stop offset=".5" stop-color="{NERO}" stop-opacity=".2"/><stop offset=".68" stop-color="{NERO}" stop-opacity=".9"/>
<stop offset=".76" stop-color="{NERO}"/></linearGradient>
<filter id="ombra" x="-10%" y="-20%" width="120%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="{NERO}" flood-opacity=".55"/></filter>
<clipPath id="bordo"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<g clip-path="url(#bordo)" aria-hidden="true">
<image class="acqua" href="data:image/jpeg;base64,{lago}" x="-10" y="-6" width="{w + 20}" height="{h + 12}" preserveAspectRatio="xMidYMid slice"/>
{onde}
<rect width="{w}" height="{h}" fill="url(#velo)"/>
</g>
<text class="meta" x="60" y="52">GABRIELE LUCIA — SVILUPPO E DESIGN</text>
<text class="meta" x="1140" y="52" text-anchor="end">SASSUOLO · 44.53° N — 10.78° E</text>
<line class="ln" x1="60" y1="72" x2="1140" y2="72"/>
<text class="big ombra" x="{x0}" y="{base}">{spans}<tspan class="l dot" style="animation-delay:.6s">.</tspan></text>
<g class="in ombra" style="animation-delay:1.3s">
<text class="mano" transform="translate({nx} {ny}) rotate(-4)"><tspan x="0" y="0">Per l’anagrafe, Gabriele Lucia.</tspan><tspan x="22" y="40">Per tutti, oakvx.</tspan></text>
</g>
{arrow([(nx + 330, ny + 52), (nx + 360, ny + 110), (end + 90, ny + 168)], "freccia", 1.6)}
<g class="in" style="animation-delay:.9s">
<text class="claim" x="60" y="410">{esc(claim)} <tspan class="em">{solito}</tspan></text>
</g>
{underline(60 + cw - 4, 60 + cw + sw + 4, 424, "solito", 1.9, "loto")}
<g class="in" style="animation-delay:1.1s">
<text class="fatti" x="60" y="470">Sviluppatore software in TecnoFerrari <tspan class="s">·</tspan> Ingegneria Informatica a UNIMORE <tspan class="s">·</tspan> Sassuolo</text>
</g>
<line class="ln" x1="60" y1="508" x2="1140" y2="508"/>
"""
    svg("hero.svg", w, h,
        "oakvx. Gabriele Lucia. Faccio siti, software e grafica. Di solito funzionano al primo colpo. Di solito.",
        style, body, fonts=("Nero Sans", "Nero Mono", "Nero Mano"))


def heading(slug, num, label, title, em):
    w, h = 1200, 212
    size = min(58, 58 * 1190 / max(width(t, 58, tracking=-.035) for t in (title, em)))
    ew = width(em, size, tracking=-.035)
    lw = width(f"{num} {label}", 13, "Nero Mono", wght=700, wdth=100, tracking=.08) + 24
    style = f"""
.tag{{fill:{LOTO}}}
.tagt{{font:700 13px {MONO};letter-spacing:.08em;fill:#fff}}
.t{{font:900 {size}px {SANS};font-stretch:125%;letter-spacing:-.035em;fill:{BIANCO}}}
.e{{fill:{LOTO}}}
"""
    body = f"""
<line class="ln" x1="0" y1="1" x2="1200" y2="1"/>
<rect class="tag" x="0" y="22" width="{lw:.0f}" height="28"/>
<text class="tagt" x="12" y="41">{num} {esc(label)}</text>
<g class="su"><text class="t" x="-3" y="112">{esc(title)}</text></g>
<g class="su" style="animation-delay:.12s"><text class="t e" x="-3" y="170">{esc(em)}</text></g>
{underline(0, ew, 194, slug, .7, "loto")}
"""
    svg(f"h-{slug}.svg", w, h, f"{title} {em}", style, body)


def piko():
    w, h = 1200, 260
    steps = ["1. apri Blocco note", "2. scrivi il testo indicato", "3. salva come appunti.txt"]
    style = f"""
.bx{{fill:{SUPERFICIE};stroke:{LINEA}}}
.s{{font:400 24px {SANS};fill:{BIANCO};animation:s .6s {ENTRA} both}}
.ok{{fill:{LOTO}}}
.no{{fill:none;stroke:{LINEA_FORTE}}}
.bt{{font:700 18px {SANS}}}
.wait{{fill:{LOTO};animation:b 1.2s steps(1) infinite}}
.mano{{font:400 32px {MANO};fill:{BIANCO}}}
@keyframes s{{from{{opacity:0;transform:translateX(-16px)}}}}
@keyframes b{{50%{{opacity:0}}}}
"""
    body = f'<rect class="bx" x="1" y="1" width="{w-2}" height="{h-2}"/>'
    body += '<text class="meta" x="32" y="44">PIANO · IN ATTESA DI APPROVAZIONE</text><circle class="wait" cx="372" cy="39" r="5"/>'
    for i, s in enumerate(steps):
        body += f'<text class="s" x="32" y="{100+i*44}" style="animation-delay:{0.4+i*0.5:.1f}s">{esc(s)}</text>'
    body += f'<rect class="ok" x="860" y="160" width="130" height="48" rx="24"/><text class="bt" x="925" y="190" text-anchor="middle" fill="{NERO}">Approva</text>'
    body += f'<rect class="no" x="1044" y="160" width="124" height="48" rx="24"/><text class="bt" x="1106" y="190" text-anchor="middle" fill="{BIANCO}">Rifiuta</text>'
    body += loop(925, 184, 84, 34, "approva", 2.2)
    body += '<g class="in" style="animation-delay:2.5s"><text class="mano" x="760" y="122" transform="rotate(-5 760 122)">il passo che aspetta: approvi tu</text></g>'
    svg("piko.svg", w, h, "Piano di Piko in attesa di approvazione: apri Blocco note, scrivi il testo, salva come appunti.txt. Approva / Rifiuta.",
        style, body, fonts=("Nero Sans", "Nero Mono", "Nero Mano"))


def flow():
    w, h = 1200, 200
    nodes = ["chiave LAN", "auth", "adattatore OpenAI / Anthropic", "instradamento per modello", "backend 1 · 2"]
    xs = [30, 220, 380, 700, 980]
    ws = [170, 140, 300, 260, 190]
    style = f"""
.bx{{fill:{SUPERFICIE};stroke:{LINEA_FORTE}}}
.t{{font:400 18px {SANS};fill:{BIANCO}}}
.lnf{{stroke:{LINEA_FORTE};stroke-width:2}}
.pk{{fill:{LOTO};animation:run 3.2s {MORBIDO} infinite}}
@keyframes run{{0%{{transform:translateX(0);opacity:0}}8%{{opacity:1}}92%{{opacity:1}}100%{{transform:translateX(1080px);opacity:0}}}}
"""
    body = '<text class="meta" x="30" y="40">YAG — FLUSSO DI UNA RICHIESTA</text>'
    body += '<line class="lnf" x1="60" y1="120" x2="1140" y2="120"/>'
    for x, wd, n in zip(xs, ws, nodes):
        body += f'<rect class="bx" x="{x}" y="96" width="{wd}" height="48" rx="24"/><text class="t" x="{x+wd/2}" y="126" text-anchor="middle">{esc(n)}</text>'
    for d in (0, 1.6):
        body += f'<circle class="pk" cx="60" cy="168" r="6" style="animation-delay:{d}s"/>'
    svg("yag-flow.svg", w, h, "Flusso di una richiesta YAG: chiave LAN, auth, adattatore OpenAI/Anthropic, instradamento per modello, backend.", style, body)


def terminal():
    w, h = 1200, 300
    lines = [
        ("$ readelf -h payload.elf", BIANCO),
        ("00000000  7f 45 4c 46 02 01 01 09", LOTO_TESTO),
        ("Class:    ELF64", BIANCO),
        ("OS/ABI:   FreeBSD", BIANCO),
        ("Machine:  x86-64", BIANCO),
    ]
    style = f"""
.m{{font:400 22px {MONO};white-space:pre;animation:in .01s both}}
.bx{{fill:{SUPERFICIE};stroke:{LINEA}}}
.d{{fill:{GRAFITE}}}
.cur{{fill:{LOTO};animation:b 1s steps(1) infinite}}
.mano{{font:400 38px {MANO};fill:{BIANCO}}}
@keyframes b{{50%{{opacity:0}}}}
"""
    body = f'<rect class="bx" x="1" y="1" width="{w-2}" height="{h-2}"/>'
    body += "".join(f'<circle class="d" cx="{30+i*22}" cy="28" r="6"/>' for i in range(3))
    body += f'<text class="meta" x="{w-24}" y="33" text-anchor="end">MIDDLEMANPS4 — TTY</text>'
    for i, (t, c) in enumerate(lines):
        body += f'<text class="m" x="32" y="{86+i*34}" fill="{c}" style="animation-delay:{0.4+i*0.55:.2f}s">{esc(t)}</text>'
    body += f'<rect class="cur" x="32" y="{86+len(lines)*34-20}" width="12" height="24"/>'
    body += '<g class="in" style="animation-delay:3.4s"><text class="mano" x="760" y="200" transform="rotate(-4 760 200)">evidence or it didn’t happen</text></g>'
    body += underline(770, 1130, 214, "prova", 3.7)
    svg("terminal.svg", w, h, "readelf su un payload PS4: ELF64, FreeBSD, x86-64. Evidence or it didn't happen.",
        style, body, fonts=("Nero Sans", "Nero Mono", "Nero Mano"))


def contact():
    w, h = 1200, 330
    size = 150
    a = width("Scrivi", size, tracking=-.035)
    b = width("mi.", size, tracking=-.035)
    style = f"""
.t{{font:900 {size}px {SANS};font-stretch:125%;letter-spacing:-.035em;fill:{BIANCO}}}
.e{{fill:{LOTO}}}
.ar{{font:900 90px {SANS};fill:{LOTO};animation:n 1.6s ease-in-out 1.4s infinite}}
@keyframes n{{50%{{transform:translateX(12px)}}}}
"""
    body = f"""
<line class="ln" x1="60" y1="40" x2="1140" y2="40"/>
<text class="meta" x="60" y="76">05 — CONTATTI</text>
<g class="su"><text class="t" x="54" y="240">Scrivi<tspan class="e">mi.</tspan></text></g>
{loop(54 + a + b / 2, 192, b / 2 + 16, 64, "mi", .9, "loto")}
<text class="ar" x="1050" y="236">→</text>
<text class="meta" x="60" y="300">UN LAVORO, UN PROGETTO, O PER DIRMI CHE IL SITO NON TI PIACE.</text>
"""
    svg("contact.svg", w, h, "Scrivimi. Per un lavoro, un progetto o per dirmi che il sito non ti piace.", style, body)


def version_readme():
    """Point every ./assets/nero/<stem>[.<hash>].svg[?v=...] link in README.md
    at the file this run wrote."""
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")

    def tag(m):
        name = FILES.get(m.group(1))
        return f"./assets/nero/{name}" if name else m.group(0)

    new = re.sub(r"\./assets/nero/([\w-]+?)(?:\.[0-9a-f]{8})?\.svg(?:\?v=[0-9a-f]+)?", tag, text)
    if new != text:
        readme.write_text(new, encoding="utf-8")
        print("README.md                image links updated")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hero()
    for a in [
        ("lavori", "01", "LAVORI", "Quattro progetti.", "Ne avrei altri, ma questi reggono."),
        ("percorso", "02", "PERCORSO", "Da Sassuolo a Siviglia", "e ritorno."),
        ("mestiere", "03", "MESTIERE", "Tre cose che so fare.", "Le altre le imparo quando servono."),
        ("sito", "04", "QUESTO SITO", "Questo sito", "lo rifaccio di continuo."),
    ]:
        heading(*a)
    piko(); flow(); terminal(); contact()
    version_readme()


if __name__ == "__main__":
    main()
