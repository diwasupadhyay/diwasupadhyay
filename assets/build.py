"""Regenerates the SVGs in this folder:  python assets/build.py"""
from pathlib import Path
from xml.dom.minidom import parseString

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#161b22", panel="#1f242d", field="#2a303a", ink="#f5f5f7", mute="#a1a1a8",
                 line="#30363d", key="#2a2a2f", edge="#47474f", accent="#ffd60a", mark="#ffd60a"),
    "light": dict(bg="#f4f4f6", panel="#ffffff", field="#f0f0f3", ink="#17171a", mute="#5f5f68",
                  line="#dcdce2", key="#ffffff", edge="#c4c4cc", accent="#ffd60a", mark="#8a6d00"),
}
SHIPPED = [("Quick Meeting Notes", "Windows and macOS"),
           ("LazySkip", "Chrome Web Store"),
           ("Wingent", "Experimental AI agent")]


def svg(w, h, t, label, body, css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="{FONT}">
<style>
{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
</style>
<rect width="{w}" height="{h}" rx="24" fill="{t['bg']}" stroke="{t['line']}"/>
{body}
</svg>
"""


def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def keys(x, y, t):
    out = []
    for i, (name, w) in enumerate([("Ctrl", 92), ("Shift", 104), ("Space", 190)]):
        out.append(f'<rect x="{x}" y="{y+6}" width="{w}" height="56" rx="12" fill="{t["edge"]}"/>'
                   f'<g class="key k{i}"><rect x="{x}" y="{y}" width="{w}" height="56" rx="12" fill="{t["key"]}" stroke="{t["edge"]}"/>'
                   + text(x + w / 2, y + 36, name, 22, t["ink"], 600, 'text-anchor="middle"') + "</g>")
        x += w + 14
    return "".join(out)


def panel(x, y, w, t):
    out = [f'<g class="panel"><rect x="{x}" y="{y}" width="{w}" height="340" rx="20" fill="{t["panel"]}" stroke="{t["line"]}"/>',
           f'<circle cx="{x+28}" cy="{y+30}" r="7" fill="#ff5f57"/>',
           text(x + w / 2, y + 37, "What I am building", 19, t["ink"], 600, 'text-anchor="middle"')]
    for i, (name, where) in enumerate(SHIPPED):
        ry = y + 62 + i * 70
        out.append(f'<g class="row r{i}"><rect x="{x+16}" y="{ry}" width="{w-32}" height="60" rx="12" fill="{t["field"]}"/>'
                   + text(x + 34, ry + 27, name, 20, t["ink"], 600)
                   + text(x + 34, ry + 49, where, 16, t["mute"]) + "</g>")
    fy = y + 276
    out.append(f'<rect x="{x+16}" y="{fy}" width="{w-32}" height="48" rx="12" fill="none" stroke="{t["accent"]}" stroke-width="2"/>'
               f'<rect class="caret" x="{x+32}" y="{fy+13}" width="2.5" height="22" fill="{t["mark"]}"/>'
               + text(x + 42, fy + 31, "What should I build next?", 18, t["mute"]) + "</g>")
    return "".join(out)


CSS = """
.key { animation: press .5s ease-in-out both }
.k0 { animation-delay: .3s } .k1 { animation-delay: .45s } .k2 { animation-delay: .6s }
@keyframes press { 50% { transform: translateY(6px) } }
.panel { animation: drop .6s cubic-bezier(.2,.9,.3,1.2) .9s }
@keyframes drop { 40% { transform: translateY(-12px) } }
.row { animation: nudge .5s ease-out }
.r0 { animation-delay: 1.3s } .r1 { animation-delay: 1.5s } .r2 { animation-delay: 1.7s }
@keyframes nudge { 50% { transform: translateX(8px) } }
.caret { animation: blink 1.1s steps(1) infinite }
@keyframes blink { 50% { opacity: 0 } }
"""
LABEL = ("Diwas Upadhyay. I build small apps that do the boring part for you. "
         "Building: Quick Meeting Notes, LazySkip, Wingent.")


def hero(t, narrow):
    head = [("I build small apps that do", t["ink"]), ("the boring part for you.", t["ink"])]
    w, h = (600, 830) if narrow else (1200, 440)
    body = [text(56, 112 if narrow else 126, "Diwas Upadhyay", 58 if narrow else 64, t["ink"], 800, 'letter-spacing="-1.5"')]
    y = 168 if narrow else 186
    for line, colour in head:
        body.append(text(56, y, line, 32, colour, 500))
        y += 44
    body.append(text(56, y + 10, "Final-year CS student, Big Data, at NIIT University", 20, t["mute"]))
    body.append(keys(56, 340 if narrow else 320, t))
    body.append(text(56, 424 if narrow else 408, "The shortcut that opens Quick Meeting Notes", 16, t["mute"]))
    body.append(panel(56, 456, 488, t) if narrow else panel(680, 50, 470, t))
    return svg(w, h, t, LABEL, "".join(body), CSS)


def loop(t, narrow):
    """Wingent's cycle: it repeats until the goal is met."""
    steps = [("Observe", "takes a screenshot"), ("Reason", "a vision model plans"),
             ("Act", "moves, clicks, types"), ("Verify", "looks again")]
    w, h = (600, 470) if narrow else (1200, 210)
    bw, bh = (488, 76) if narrow else (240, 108)
    body = []
    for i, (name, what) in enumerate(steps):
        x, y = (56, 24 + i * 108) if narrow else (36 + i * 296, 30)
        body.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="16" fill="{t["panel"]}" stroke="{t["line"]}"/>'
                    f'<rect class="on s{i}" x="{x}" y="{y}" width="{bw}" height="{bh}" rx="16" fill="none" stroke="{t["accent"]}" stroke-width="3"/>'
                    + text(x + 24, y + (32 if narrow else 46), name, 26, t["ink"], 700)
                    + text(x + 24, y + (60 if narrow else 80), what, 19, t["mute"]))
        if i < 3:
            d = f"M{w/2} {y+bh+8}v16m-7-7 7 7 7-7" if narrow else f"M{x+bw+14} 84h28m-9-9 9 9-9 9"
            body.append(f'<path d="{d}" fill="none" stroke="{t["mute"]}" stroke-width="2.5"/>')
    if not narrow:
        body.append(f'<path d="M1044 146v26q0 10-10 10H166q-10 0-10-10v-24m-8 9 8-9 8 9" fill="none" stroke="{t["mute"]}" stroke-width="2.5"/>')
    css = ".on { opacity: 0; animation: lit 6s infinite } @keyframes lit { 0%,22% { opacity: 1 } 28%,100% { opacity: 0 } }"
    css += "".join(f" .s{i} {{ animation-delay: {i*1.5}s }}" for i in range(4))
    return svg(w, h, t, "Wingent's loop: observe, reason, act, verify, then repeat.", "".join(body), css)


for theme, t in THEMES.items():
    for suffix, narrow in (("", False), ("-narrow", True)):
        for name, make in (("hero", hero), ("wingent", loop)):
            content = make(t, narrow)
            parseString(content)  # fails loudly on malformed XML
            (OUT / f"{name}-{theme}{suffix}.svg").write_text(content, encoding="utf-8")
