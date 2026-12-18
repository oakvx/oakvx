#!/usr/bin/env python3
"""Write the "Questo sito" block of README.md from oakvx.github.io's history.

Same rule as the site (assets/prisma/log.js): the last five commits leave
out merges and bots. The counters (changes, first change, working days,
busiest day) count every commit on the default branch, like the home page.

    GH_TOKEN=... python tools/sito.py      # token optional, raises the rate limit
"""
import json
import os
import re
import urllib.request
from collections import Counter
from datetime import datetime
from pathlib import Path

REPO = "oakvx/oakvx.github.io"
README = Path(__file__).resolve().parent.parent / "README.md"
try:
    from zoneinfo import ZoneInfo
    ROMA = ZoneInfo("Europe/Rome")
except Exception:  # no tz database: stay in UTC
    ROMA = None
MESI = "gen feb mar apr mag giu lug ago set ott nov dic".split()


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "oakvx-readme"})
    if os.environ.get("GH_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def commits():
    page, out = 1, []
    while True:
        batch = get(f"https://api.github.com/repos/{REPO}/commits?per_page=100&page={page}")
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def is_bot(c):
    name = (c["commit"].get("author") or {}).get("name", "")
    return name.endswith("[bot]") or (c.get("author") or {}).get("type") == "Bot"


def giorno(c):
    """The commit's day in Sassuolo, as the site shows it."""
    t = datetime.fromisoformat(c["commit"]["author"]["date"].replace("Z", "+00:00"))
    return (t.astimezone(ROMA) if ROMA else t).date()


def it(d):
    return f"{d.day} {MESI[d.month - 1]} {d.year}"


def block(lista):
    # the home page counts days in UTC (206 on 27 nov), the log shows local dates
    giorni = Counter(datetime.fromisoformat(c["commit"]["author"]["date"][:10]).date() for c in lista)
    record, quanti = max(giorni.items(), key=lambda kv: (kv[1], kv[0]))
    righe = [
        f"<sub><b>{len(lista)}</b> modifiche dal {it(min(giorni))} &nbsp;·&nbsp; "
        f"<b>{len(giorni)}</b> giorni di lavoro &nbsp;·&nbsp; giorno record <b>{quanti}</b>, il {it(record)}</sub>",
        "",
        "```console",
        "$ git log -5 --no-merges   # oakvx.github.io, niente bot",
    ]
    ultimi = [c for c in lista if len(c["parents"]) < 2 and not is_bot(c)][:5]
    for c in ultimi:
        msg = c["commit"]["message"].split("\n")[0]
        righe.append(f"{c['sha'][:7]}  {giorno(c).isoformat()}  {msg}")
    righe.append("```")
    return "\n".join(righe)


def main():
    nuovo = block(commits())
    testo = README.read_text(encoding="utf-8")
    fuori = re.sub(r"(<!-- SITO:START -->).*?(<!-- SITO:END -->)",
                   lambda m: f"{m.group(1)}\n{nuovo}\n{m.group(2)}", testo, flags=re.S)
    if fuori == testo and nuovo not in testo:
        raise SystemExit("README.md has no <!-- SITO:START --> / <!-- SITO:END --> block")
    README.write_text(fuori, encoding="utf-8")
    print(nuovo)


if __name__ == "__main__":
    main()
