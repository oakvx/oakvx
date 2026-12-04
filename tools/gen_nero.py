#!/usr/bin/env python3
"""Generate the animated "Nero" SVGs used by README.md.

Nero = matte black, warm white, one crimson accent (same tokens as
oakvx.github.io/assets/nero/nero.css). Animations are pure CSS inside
each SVG, so GitHub renders them through <img>; every file honours
prefers-reduced-motion.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "nero"
NERO, BIANCO, CREMISI, ROSSO, GRAFITE = "#050505", "#E8E6E1", "#E5243B", "#FF5A68", "#292929"
SERIF = "Fraunces, Georgia, 'Times New Roman', serif"
SANS = "Archivo, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', ui-monospace, Menlo, Consolas, monospace"
CALM = "@media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important;transform:none!important}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(name, w, h, title, style, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
        f"<title>{esc(title)}</title>\n<style>\n{style}\n{CALM}\n</style>\n"
        f'<rect width="{w}" height="{h}" fill="{NERO}"/>\n{body}\n</svg>\n',
        encoding="utf-8",
    )


def hero():
    w, h = 1200, 520
    letters = "oakvx"
    spans = "".join(
        f'<tspan class="l" style="animation-delay:{0.15 + i*0.09:.2f}s">{c}</tspan>' for i, c in enumerate(letters)
    )
    style = f"""
.k{{font:500 15px {MONO};fill:{BIANCO};opacity:.55;letter-spacing:.12em}}
.big{{font:300 230px {SERIF};fill:{BIANCO};letter-spacing:-.04em}}
.l{{opacity:0;animation:up .9s cubic-bezier(.16,1,.3,1) forwards}}
.dot{{fill:{CREMISI};animation:up .9s .7s cubic-bezier(.16,1,.3,1) forwards,beat 2.4s 1.8s ease-in-out infinite}}
.line{{stroke:{BIANCO};stroke-opacity:.14}}
.bar{{fill:{CREMISI};transform-origin:60px 0;transform:scaleX(0);animation:grow 1.2s .5s cubic-bezier(.65,0,.35,1) forwards}}
.claim{{font:400 30px {SERIF};fill:{BIANCO};opacity:0;animation:fade 1s 1.1s forwards}}
.it{{font-style:italic;fill:{ROSSO}}}
.sub{{font:400 17px {SANS};fill:{BIANCO};opacity:0;animation:fade 1s 1.5s forwards}}
.cur{{fill:{CREMISI};animation:blink 1s steps(1) infinite}}
.tick{{animation:fade 1s 2s both}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(0)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes beat{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:.8}}}}
@keyframes blink{{50%{{opacity:0}}}}
.dot{{transform-box:fill-box;transform-origin:center}}
"""
    body = f"""
<line class="line" x1="60" y1="70" x2="1140" y2="70"/>
<text class="k" x="60" y="52">00 — SVILUPPO · DESIGN · REVERSE ENGINEERING</text>
<text class="k" x="1140" y="52" text-anchor="end">SASSUOLO · 44.54°N</text>
<text class="big" x="48" y="300">{spans}<tspan class="l dot" style="animation-delay:.7s">.</tspan></text>
<rect class="bar" x="60" y="338" width="240" height="4"/>
<text class="claim" x="60" y="400">Faccio siti, software e grafica. Di solito funzionano al primo colpo. <tspan class="it">Di solito.</tspan></text>
<text class="sub" x="60" y="446">Gabriele Lucia · Ingegneria Informatica @ UNIMORE · developer &amp; graphic designer</text>
<line class="line" x1="60" y1="480" x2="1140" y2="480"/>
<g class="tick"><text class="k" x="60" y="505">↓ scorri</text><rect class="cur" x="1128" y="492" width="12" height="16"/></g>
"""
    svg("hero.svg", w, h, "oakvx — Gabriele Lucia. I make websites, software and graphics. They usually work first try. Usually.", style, body)


def heading(slug, num, title, note):
    w, h = 1200, 120
    style = f"""
.n{{font:400 italic 22px {SERIF};fill:{ROSSO}}}
.t{{font:400 54px {SERIF};fill:{BIANCO};letter-spacing:-.02em}}
.note{{font:400 15px {MONO};fill:{BIANCO};opacity:.55;letter-spacing:.06em}}
.ln{{stroke:{BIANCO};stroke-opacity:.14}}
.u{{fill:{CREMISI};transform:scaleX(0);transform-origin:0 0;animation:g 1.1s .2s cubic-bezier(.65,0,.35,1) forwards}}
.r{{animation:r .9s cubic-bezier(.16,1,.3,1) both}}
@keyframes g{{to{{transform:scaleX(1)}}}}
@keyframes r{{from{{opacity:0;transform:translateY(24px)}}to{{opacity:1;transform:none}}}}
"""
    body = f"""
<line class="ln" x1="0" y1="1" x2="1200" y2="1"/>
<text class="n" x="6" y="44">({num})</text>
<g class="r"><text class="t" x="70" y="78">{esc(title)}</text></g>
<text class="note" x="1194" y="44" text-anchor="end">{esc(note)}</text>
<rect class="u" x="70" y="98" width="120" height="3"/>
"""
    svg(f"h-{slug}.svg", w, h, title, style, body)


def terminal():
    w, h = 1200, 300
    lines = [
        ("$ readelf -h payload.elf", BIANCO),
        ("00000000  7f 45 4c 46 02 01 01 09", ROSSO),
        ("Class:    ELF64", BIANCO),
        ("OS/ABI:   FreeBSD", BIANCO),
        ("Machine:  x86-64", BIANCO),
        ("# evidence or it didn't happen", ROSSO),
    ]
    style = f"""
.m{{font:400 22px {MONO};opacity:0;animation:in .01s forwards}}
.bx{{fill:#0c0c0c;stroke:{BIANCO};stroke-opacity:.14}}
.d{{fill:{GRAFITE}}}
.cur{{fill:{CREMISI};animation:b 1s steps(1) infinite}}
@keyframes in{{to{{opacity:1}}}}
@keyframes b{{50%{{opacity:0}}}}
"""
    body = f'<rect class="bx" x="1" y="1" width="{w-2}" height="{h-2}" rx="6"/>'
    body += "".join(f'<circle class="d" cx="{30+i*22}" cy="28" r="6"/>' for i in range(3))
    body += f'<text x="{w-24}" y="34" text-anchor="end" style="font:400 14px {MONO};fill:{BIANCO};opacity:.5">middleManPS4 — tty</text>'
    for i, (t, c) in enumerate(lines):
        body += f'<text class="m" x="32" y="{86+i*34}" fill="{c}" style="animation-delay:{0.4+i*0.55:.2f}s">{esc(t)}</text>'
    body += f'<rect class="cur" x="32" y="{86+len(lines)*34-20}" width="12" height="24"/>'
    svg("terminal.svg", w, h, "readelf on a PS4 payload: ELF64, FreeBSD, x86-64. Evidence or it didn't happen.", style, body)


def piko():
    w, h = 1200, 260
    steps = ["1. apri Blocco note", "2. scrivi il testo indicato", "3. salva come appunti.txt"]
    style = f"""
.k{{font:400 15px {MONO};fill:{BIANCO};opacity:.55;letter-spacing:.08em}}
.s{{font:400 24px {SANS};fill:{BIANCO};opacity:0;animation:f .6s forwards}}
.bx{{fill:#0c0c0c;stroke:{BIANCO};stroke-opacity:.14}}
.ok{{fill:{CREMISI};animation:p 2.4s 2.4s ease-in-out infinite}}
.no{{fill:none;stroke:{BIANCO};stroke-opacity:.28}}
.bt{{font:600 18px {SANS}}}
.wait{{fill:{ROSSO};animation:b 1.2s steps(1) infinite}}
@keyframes f{{from{{opacity:0;transform:translateX(-16px)}}to{{opacity:1;transform:none}}}}
@keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.6}}}}
@keyframes b{{50%{{opacity:0}}}}
"""
    body = f'<rect class="bx" x="1" y="1" width="{w-2}" height="{h-2}" rx="6"/>'
    body += '<text class="k" x="32" y="44">PIANO · IN ATTESA DI APPROVAZIONE</text><circle class="wait" cx="420" cy="39" r="5"/>'
    for i, s in enumerate(steps):
        body += f'<text class="s" x="32" y="{100+i*44}" style="animation-delay:{0.4+i*0.5:.1f}s">{esc(s)}</text>'
    body += f'<rect class="ok" x="900" y="160" width="130" height="48" rx="24"/><text class="bt" x="965" y="190" text-anchor="middle" fill="{NERO}">Approva</text>'
    body += f'<rect class="no" x="1044" y="160" width="124" height="48" rx="24"/><text class="bt" x="1106" y="190" text-anchor="middle" fill="{BIANCO}">Rifiuta</text>'
    svg("piko.svg", w, h, "Piko writes a plan and waits for your approval before touching anything.", style, body)


def flow():
    w, h = 1200, 200
    nodes = ["chiave LAN", "auth", "adattatore OpenAI / Anthropic", "routing per modello", "backend 1 · 2"]
    xs = [30, 230, 400, 720, 960]
    ws = [170, 140, 290, 210, 210]
    style = f"""
.bx{{fill:#0c0c0c;stroke:{BIANCO};stroke-opacity:.28}}
.t{{font:400 18px {SANS};fill:{BIANCO}}}
.ln{{stroke:{BIANCO};stroke-opacity:.28;stroke-width:2}}
.pk{{fill:{CREMISI};animation:run 3.2s cubic-bezier(.65,0,.35,1) infinite}}
.k{{font:400 14px {MONO};fill:{BIANCO};opacity:.55;letter-spacing:.08em}}
@keyframes run{{0%{{transform:translateX(0);opacity:0}}8%{{opacity:1}}92%{{opacity:1}}100%{{transform:translateX(1080px);opacity:0}}}}
"""
    body = '<text class="k" x="30" y="40">YAG — FLUSSO DI UNA RICHIESTA</text>'
    body += f'<line class="ln" x1="60" y1="120" x2="1140" y2="120"/>'
    for x, wd, n in zip(xs, ws, nodes):
        body += f'<rect class="bx" x="{x}" y="96" width="{wd}" height="48" rx="24"/><text class="t" x="{x+wd/2}" y="126" text-anchor="middle">{esc(n)}</text>'
    for d in (0, 1.6):
        body += f'<circle class="pk" cx="60" cy="168" r="6" style="animation-delay:{d}s"/>'
    svg("yag-flow.svg", w, h, "YAG request flow: LAN key, auth, OpenAI/Anthropic adapter, per-model routing, backends.", style, body)


def marquee():
    w, h = 1200, 64
    words = "HTML · CSS · JavaScript · React · TypeScript · Node.js · PHP · C17 · Python · PostgreSQL · MySQL · T-SQL · Docker · Ollama · Ghidra · Canvas 2D · WebCodecs · Git · "
    style = f"""
.t{{font:400 italic 30px {SERIF};fill:{BIANCO}}}
.g{{animation:m 40s linear infinite}}
.ln{{stroke:{BIANCO};stroke-opacity:.14}}
@keyframes m{{to{{transform:translateX(-50%)}}}}
"""
    body = f'<line class="ln" x1="0" y1="1" x2="{w}" y2="1"/><line class="ln" x1="0" y1="{h-1}" x2="{w}" y2="{h-1}"/>'
    body += f'<g class="g"><text class="t" x="0" y="42">{esc(words*2)}<tspan fill="{CREMISI}">●</tspan></text></g>'
    svg("marquee.svg", w, h, "Toolbox: " + words, style, body)


def contact():
    w, h = 1200, 300
    style = f"""
.k{{font:400 15px {MONO};fill:{BIANCO};opacity:.55;letter-spacing:.1em}}
.t{{font:300 76px {SERIF};fill:{BIANCO};letter-spacing:-.03em}}
.it{{font-style:italic;fill:{ROSSO}}}
.r{{animation:r 1s cubic-bezier(.16,1,.3,1) both}}
.ar{{fill:{CREMISI};animation:n 1.6s ease-in-out infinite}}
.ln{{stroke:{BIANCO};stroke-opacity:.14}}
@keyframes r{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
@keyframes n{{50%{{transform:translateX(12px)}}}}
"""
    body = f"""
<line class="ln" x1="60" y1="40" x2="1140" y2="40"/>
<text class="k" x="60" y="80">(VI) CONTATTI</text>
<g class="r"><text class="t" x="56" y="170">Un progetto, un lavoro</text>
<text class="t" x="56" y="250">o un’idea <tspan class="it">strana?</tspan></text></g>
<g class="ar"><text class="t" x="1080" y="250" fill="{CREMISI}">→</text></g>
"""
    svg("contact.svg", w, h, "Got a project, a job or a weird idea? Write to me.", style, body)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hero()
    for a in [("ora", "i", "Adesso", "RIGHT NOW"), ("lavori", "ii", "Cinque progetti.", "NE AVREI ALTRI, MA QUESTI REGGONO"),
              ("percorso", "iii", "Percorso", "OGNI TAPPA SMUSSA UNO SPIGOLO"), ("mestiere", "iv", "Mestiere", "LE ALTRE LE IMPARO QUANDO SERVONO"),
              ("fuori", "v", "Fuori orario", "AFTER HOURS")]:
        heading(*a)
    terminal(); piko(); flow(); marquee(); contact()


if __name__ == "__main__":
    main()
