"""Regenerates the SVGs in this folder:  python assets/build.py"""
from pathlib import Path
from xml.dom.minidom import parseString

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
THEMES = {  # the palette of diwas.tech
    "dark": dict(bg="#0a1628", ink="#e6f1ff", mute="#8892b0", accent="#60a5fa", line="#1d3461"),
    "light": dict(bg="#eef5ff", ink="#0a1628", mute="#4a5a7a", accent="#2563eb", line="#cfe0fa"),
}


def svg(w, h, label, body, css=""):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'role="img" aria-label="{label}" font-family="{FONT}">'
           f'<style>{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n')
    parseString(out)  # fails loudly on malformed XML
    return out


def text(x, y, s, size, fill, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="middle" {extra}>{s}</text>')


def cat(x, y, t):
    a, bg = t["accent"], t["bg"]
    return (f'<g transform="translate({x} {y})">'
            f'<path class="tail" d="M28 -8C66 -2 76 -34 60 -56" fill="none" stroke="{a}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M-34 0C-40 -42 -22 -68 0 -68S40 -42 34 0Z" fill="{a}"/>'
            f'<path d="M-25 -88L-23 -120L-3 -104ZM25 -88L23 -120L3 -104Z" fill="{a}"/>'
            f'<circle cy="-83" r="26" fill="{a}"/>'
            f'<g class="eyes" fill="{bg}"><ellipse cx="-10" cy="-86" rx="3.5" ry="5"/><ellipse cx="10" cy="-86" rx="3.5" ry="5"/></g>'
            f'<path d="M-4 -76h8l-4 4z" fill="{bg}"/>'
            f'<path d="M-18 -74l-22 -3M-18 -69l-21 4M18 -74l22 -3M18 -69l21 4" stroke="{t["mute"]}" stroke-width="1.5"/>'
            f'<path d="M-13 0v-26M13 0v-26" stroke="{bg}" stroke-width="3" stroke-linecap="round"/></g>')


def yarn(x, y, t):
    return (f'<g fill="none" stroke="{t["bg"]}" stroke-width="2"><circle cx="{x}" cy="{y}" r="22" fill="{t["accent"]}" stroke="none"/>'
            f'<path d="M{x-20} {y-8}q20 14 40 2M{x-20} {y+7}q18 -18 34 -23M{x-9} {y+20}q6 -22 28 -28M{x-17} {y-14}q20 2 26 34"/></g>')


CSS = (".tail{transform-origin:28px -8px;animation:sway 3s ease-in-out infinite}"
       "@keyframes sway{50%{transform:rotate(12deg)}}"
       ".eyes{transform-origin:0 -86px;animation:blink 4s infinite}"
       "@keyframes blink{94%,98%{transform:scaleY(1)}96%{transform:scaleY(.1)}}")


def header(t, narrow):
    w, h, base = (600, 440, 400) if narrow else (1200, 360, 320)
    c = w / 2
    b = [f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="24" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="2"/>',
         text(c, 108, "Diwas Upadhyay", 60 if narrow else 72, t["ink"], 800, 'letter-spacing="-1.5"')]
    if narrow:
        b += [text(c, 158, "Computer Science undergraduate", 26, t["mute"]),
              text(c, 192, "specialising in Big Data", 26, t["mute"])]
        py = 222
    else:
        b.append(text(c, 160, "Computer Science undergraduate specialising in Big Data", 26, t["mute"]))
        py = 188
    b += [f'<rect x="{c-205}" y="{py}" width="410" height="44" rx="22" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>',
          text(c, py + 29, "Open to internships and full-time roles", 19, t["accent"], 600)]
    bx, cx = (70, 500) if narrow else (140, 1050)
    step = (cx - 34 - bx) / 4
    thread = f"M{bx} {base+2}q{step/2} -22 {step} 0" + f"t{step} 0" * 3
    b += [f'<path d="{thread}" fill="none" stroke="{t["accent"]}" stroke-width="2.5" stroke-linecap="round"/>',
          yarn(bx, base - 18, t), cat(cx, base, t)]
    label = "Diwas Upadhyay, Computer Science undergraduate specialising in Big Data. Open to internships and full-time roles."
    return svg(w, h, label, "".join(b), CSS)


def button(name):
    # the empty margin around the pill is the gap between buttons, so it survives wrapping
    return svg(176, 56, name, '<rect x="9" y="7" width="158" height="42" rx="21" fill="#0a1628" stroke="#60a5fa" stroke-width="1.5"/>'
               + text(88, 34, name, 17, "#e6f1ff", 600))


for theme, t in THEMES.items():
    for suffix, narrow in (("", False), ("-narrow", True)):
        (OUT / f"header-{theme}{suffix}.svg").write_text(header(t, narrow), encoding="utf-8")
for name in ("Portfolio", "LinkedIn", "Email"):
    (OUT / f"button-{name.lower()}.svg").write_text(button(name), encoding="utf-8")
