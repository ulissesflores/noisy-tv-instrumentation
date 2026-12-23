# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``data/measurements.json`` and ``output/results.json``;
no number is typed by hand. Claim map ("no picture without a claim"): banner, card 1 and the
chart, the cosine noise floor at 32 and 384 dimensions; card 2 and the chart, the two ranking
signals of the frozen calibration; card 3, the curiosity intensity of the ghost gap; card 4,
the dimension where ``1/sqrt(d)`` meets the strongest signal.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/noisy-tv-instrumentation
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def fit(s: str, width: int, most: int) -> list[str]:
    """Wrap ``s`` and refuse a text that needs more than ``most`` lines, instead of cutting it."""
    lines = wrap(s, width)
    if len(lines) > most:
        raise ValueError(f"{len(lines)} lines, at most {most}: {s}")
    return lines


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(fit(tag, 78 if not rtl else 66, 2)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        for k, line in enumerate(fit(T["cards"][i], 30 if not rtl else 26, 3)):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    alt = "; ".join(f"{n} {lbl}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            26,
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def measure() -> dict:
    """Read every number the pictures show from the declared data and the derived results.

    Returns
    -------
    dict
        ``floor32``, ``floor384``, ``decay``, ``importance``, ``intensity``, ``crossing`` and
        ``pairs``; also written to ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    data = json.loads((ROOT / "data" / "measurements.json").read_text(encoding="utf-8"))
    res = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    sig = {v["name"]: v["value"] for v in data["signals_vs_noise"]["values"]}
    decay = sig["one full day of memory decay"]
    return {
        "floor32": res["noise_floor"]["d32"],
        "floor384": res["noise_floor"]["d384"],
        "decay": decay,
        "importance": sig["one point of importance"],
        "intensity": res["ghost_gap"]["intensity"],
        "crossing": round(1 / decay**2),
        "pairs": 20000,
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "floor": fmt(f["floor32"], lang, 3),
        "s1": fmt(f["decay"], lang, 3),
        "s2": fmt(f["importance"], lang, 3),
    }


SPEC = {
    "repo": "noisy-tv-instrumentation",
    "mark": "wave",
    "vars": _vars,
    "text": {
        "en": dict(
            title="The Noisy TV in the Instrument",
            tag="At 32 dimensions the spread of the cosine of random vectors ({floor}) exceeds two declared ranking signals ({s1}, {s2}).",
            chips="instrumentation of LLM-agent curiosity  ·  seed 0, 20,000 random pairs  ·  sealed SHA-256 chain",
            cards=[
                "noise floor of a cosine similarity at 32 dimensions (random pairs)",
                "the strongest declared signal: one day of memory decay",
                "of 1.0: trigger intensity for a gap set to one sigma (a scenario)",
                "dimension at which the noise floor falls to the level of that signal",
            ],
            chart_title="Noise floor against two declared ranking signals",
            note="Noise from 20,000 random pairs per dimension (seed 0); signals from a frozen calibration, data/measurements.json.",
        ),
        "pt-BR": dict(
            title="A TV de ruído no instrumento",
            tag="Com 32 dimensões, a dispersão do cosseno de vetores aleatórios ({floor}) supera dois sinais de ordenação declarados ({s1}, {s2}).",
            chips="instrumentação da curiosidade de agentes LLM  ·  semente 0, 20.000 pares aleatórios  ·  cadeia SHA-256 selada",
            cards=[
                "piso de ruído do cosseno com 32 dimensões (pares aleatórios)",
                "o sinal declarado mais forte: um dia de decaimento da memória",
                "de 1,0: intensidade do gatilho para lacuna de um sigma (cenário)",
                "dimensão em que o piso de ruído cai ao nível desse sinal",
            ],
            chart_title="Piso de ruído e dois sinais de ordenação declarados",
            note="Ruído de 20.000 pares aleatórios por dimensão (semente 0); sinais de uma calibração congelada, data/measurements.json.",
        ),
        "es": dict(
            title="La TV con ruido en el instrumento",
            tag="Con 32 dimensiones, la dispersión del coseno de vectores aleatorios ({floor}) supera dos señales de ordenación declaradas ({s1}, {s2}).",
            chips="instrumentación de la curiosidad de agentes LLM  ·  semilla 0, 20.000 pares aleatorios  ·  cadena SHA-256 sellada",
            cards=[
                "piso de ruido del coseno con 32 dimensiones (pares aleatorios)",
                "la señal declarada más fuerte: un día de decaimiento de la memoria",
                "de 1,0: intensidad del disparador para brecha de un sigma (escenario)",
                "dimensión en la que el piso de ruido baja al nivel de esa señal",
            ],
            chart_title="Piso de ruido y dos señales de ordenación declaradas",
            note="Ruido de 20.000 pares aleatorios por dimensión (semilla 0); señales de una calibración congelada, data/measurements.json.",
        ),
        "it": dict(
            title="La TV rumorosa nello strumento",
            tag="Con 32 dimensioni, la dispersione del coseno di vettori casuali ({floor}) supera due segnali di ordinamento dichiarati ({s1}, {s2}).",
            chips="strumentazione della curiosità degli agenti LLM  ·  seme 0, 20.000 coppie casuali  ·  catena SHA-256 sigillata",
            cards=[
                "rumore di fondo del coseno a 32 dimensioni (coppie casuali)",
                "il segnale dichiarato più forte: un giorno di decadimento della memoria",
                "su 1,0: intensità del trigger per un divario di un sigma (scenario)",
                "dimensione in cui il rumore di fondo scende al livello di quel segnale",
            ],
            chart_title="Rumore di fondo e due segnali di ordinamento dichiarati",
            note="Rumore da 20.000 coppie casuali per dimensione (seme 0); segnali da una calibrazione congelata, data/measurements.json.",
        ),
        "he": dict(
            title="הטלוויזיה הרועשת בתוך המכשיר",
            tag="ב-32 ממדים, פיזור הקוסינוס של וקטורים אקראיים ({floor}) גדול משני אותות דירוג מוצהרים ({s1}, {s2}).",
            chips="מכשור הסקרנות של סוכני LLM  ·  זרע 0, 20,000 זוגות אקראיים  ·  שרשרת SHA-256 חתומה",
            cards=[
                "רצפת הרעש של הקוסינוס ב-32 ממדים (זוגות אקראיים)",
                "האות המוצהר החזק ביותר: יום אחד של דעיכת זיכרון",
                "מתוך 1.0: עוצמת הטריגר לפער של סיגמא אחת (תרחיש)",
                "הממד שבו רצפת הרעש יורדת לרמת האות הזה",
            ],
            chart_title="רצפת הרעש ושני אותות דירוג מוצהרים",
            note="רעש מ-20,000 זוגות אקראיים לכל ממד (זרע 0); אותות מכיול קפוא, data/measurements.json.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["floor32"], lang, 3), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["decay"], lang, 3), "tone": "ink"},
        {"value": lambda f, lang: fmt(f["intensity"], lang, 2), "tone": "acc"},
        {"value": lambda f, lang: "d\u2248" + str(f["crossing"]), "tone": "neg"},
    ],
    "chart": {
        "decimals": 3,
        "rows": [
            {
                "label": {
                    "en": "Noise floor, 32 dimensions",
                    "pt-BR": "Piso de ruído, 32 dimensões",
                    "es": "Piso de ruido, 32 dimensiones",
                    "it": "Rumore di fondo, 32 dimensioni",
                    "he": "רצפת רעש, 32 ממדים",
                },
                "value": lambda f: f["floor32"],
                "tone": "acc",
            },
            {
                "label": {
                    "en": "Signal: one day of memory decay",
                    "pt-BR": "Sinal: um dia de decaimento",
                    "es": "Señal: un día de decaimiento",
                    "it": "Segnale: un giorno di decadimento",
                    "he": "אות: יום של דעיכת זיכרון",
                },
                "value": lambda f: f["decay"],
                "tone": "flat",
            },
            {
                "label": {
                    "en": "Signal: one point of importance",
                    "pt-BR": "Sinal: um ponto de importância",
                    "es": "Señal: un punto de importancia",
                    "it": "Segnale: un punto di importanza",
                    "he": "אות: נקודת חשיבות אחת",
                },
                "value": lambda f: f["importance"],
                "tone": "flat",
            },
            {
                "label": {
                    "en": "Noise floor, 384 dimensions",
                    "pt-BR": "Piso de ruído, 384 dimensões",
                    "es": "Piso de ruido, 384 dimensiones",
                    "it": "Rumore di fondo, 384 dimensioni",
                    "he": "רצפת רעש, 384 ממדים",
                },
                "value": lambda f: f["floor384"],
                "tone": "neg",
            },
        ],
    },
}
# The chart footnote is the language-specific ``note`` of the texts.
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
