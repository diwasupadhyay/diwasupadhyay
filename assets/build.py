"""Regenerates the SVGs in this folder:  python assets/build.py  (needs internet for the logos)"""
import base64
import urllib.request
from pathlib import Path
from xml.dom.minidom import parseString

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
BG, CARD, INK, MUTE = "#070d1f", "#0d1630", "#f1f5ff", "#9aa8c7"
CYAN, BLUE, VIOLET, PINK, GREEN, AMBER = "#22d3ee", "#60a5fa", "#a78bfa", "#f472b6", "#34d399", "#fbbf24"


def svg(name, w, h, label, body, css="", defs=""):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{label}" font-family="{FONT}"><defs>{defs}</defs>'
           f'<style>{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n')
    parseString(out)  # fails loudly on malformed XML
    (OUT / f"{name}.svg").write_text(out, encoding="utf-8")


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def gradient(i, *colors, moving=False):
    stops = "".join(f'<stop offset="{n/(len(colors)-1)}" stop-color="{c}"/>' for n, c in enumerate(colors))
    move = ('<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="2 0" dur="8s" repeatCount="indefinite"/>'
            if moving else "")
    spread = ' spreadMethod="reflect"' if moving else ""
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="{0 if moving else 1}"{spread}>{stops}{move}</linearGradient>'


def glow(i, color):
    return (f'<radialGradient id="{i}"><stop offset="0" stop-color="{color}" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def cat(x, y):
    return (f'<g transform="translate({x} {y})">'
            '<path class="tail" d="M28 -8C66 -2 76 -34 60 -56" fill="none" stroke="url(#fur)" stroke-width="11" stroke-linecap="round"/>'
            '<path d="M-34 0C-40 -42 -22 -68 0 -68S40 -42 34 0Z" fill="url(#fur)"/>'
            '<path d="M-25 -88L-23 -120L-3 -104ZM25 -88L23 -120L3 -104Z" fill="url(#fur)"/>'
            '<circle cy="-83" r="26" fill="url(#fur)"/>'
            f'<g class="eyes" fill="{BG}"><ellipse cx="-10" cy="-86" rx="3.5" ry="5"/><ellipse cx="10" cy="-86" rx="3.5" ry="5"/></g>'
            f'<path d="M-4 -76h8l-4 4z" fill="{BG}"/>'
            f'<path d="M-18 -74l-22 -3M-18 -69l-21 4M18 -74l22 -3M18 -69l21 4" stroke="{MUTE}" stroke-width="1.5"/>'
            f'<path d="M-13 0v-26M13 0v-26" stroke="{BG}" stroke-width="3" stroke-linecap="round"/></g>')


ROLES = ["Big Data engineering", "Full-stack development", "AI and data pipelines"]


def header(name, narrow):
    w, h, base = (600, 440, 402) if narrow else (1200, 420, 378)
    c = w / 2
    stars = "".join(f'<circle class="star" style="animation-delay:-{i*0.37:.2f}s" cx="{(i*197+41) % (w-60)+30}" '
                    f'cy="{(i*89+23) % (h-130)+24}" r="{1+i % 3*0.6}" fill="{INK}"/>' for i in range(36))
    words = "".join(f'<g class="role r{i}" opacity="{1 if i == 0 else 0}">'
                    + text(c, 232 if narrow else 224, r, 28 if narrow else 32, CYAN, 600, "middle") + "</g>"
                    for i, r in enumerate(ROLES))
    bx, cx = (70, 500) if narrow else (140, 1050)
    step = (cx - 34 - bx) / 4
    thread = f"M{bx} {base+2}q{step/2} -22 {step} 0" + f"t{step} 0" * 3
    py = 262 if narrow else 254
    body = (f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="28"/></clipPath><g clip-path="url(#clip)">'
            f'<rect width="{w}" height="{h}" fill="{BG}"/>'
            f'<circle class="blob" cx="{w*.12}" cy="40" r="{w*.3}" fill="url(#g1)"/>'
            f'<circle class="blob b2" cx="{w*.88}" cy="60" r="{w*.28}" fill="url(#g2)"/>'
            f'<circle class="blob b3" cx="{c}" cy="{h}" r="{w*.3}" fill="url(#g3)"/>{stars}'
            + text(c, 90 if narrow else 80, "Hey there, I am", 22, MUTE, 500, "middle")
            + text(c, 168 if narrow else 164, "Diwas Upadhyay", 62 if narrow else 88, "url(#name)", 800, "middle", 'letter-spacing="-2"')
            + words
            + f'<rect x="{c-205}" y="{py}" width="410" height="44" rx="22" fill="{CARD}" stroke="url(#edge)" stroke-width="2"/>'
            + f'<circle class="star" cx="{c-178}" cy="{py+22}" r="5" fill="{GREEN}"/>'
            + text(c + 10, py + 29, "Open to internships and full-time roles", 18, INK, 600, "middle")
            + f'<path d="{thread}" fill="none" stroke="url(#edge)" stroke-width="3" stroke-linecap="round"/>'
            + f'<g fill="none" stroke="{BG}" stroke-width="2"><circle cx="{bx}" cy="{base-18}" r="22" fill="{PINK}" stroke="none"/>'
              f'<path d="M{bx-20} {base-26}q20 14 40 2M{bx-20} {base-11}q18 -18 34 -23M{bx-9} {base+2}q6 -22 28 -28"/></g>'
            + cat(cx, base) + "</g>")
    css = (".tail{transform-origin:28px -8px;animation:sway 3s ease-in-out infinite}@keyframes sway{50%{transform:rotate(12deg)}}"
           ".eyes{transform-origin:0 -86px;animation:blink 4s infinite}@keyframes blink{94%,98%{transform:scaleY(1)}96%{transform:scaleY(.1)}}"
           ".star{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}"
           ".blob{animation:drift 12s ease-in-out infinite}.b2{animation-delay:-4s}.b3{animation-delay:-8s}@keyframes drift{50%{transform:translate(30px,24px)}}"
           # step-end swaps the words outright; a cross-fade printed two on top of each other
           ".role{animation:word 9s step-end infinite}.r1{animation-delay:3s}.r2{animation-delay:6s}"
           "@keyframes word{0%{opacity:1}33.33%,100%{opacity:0}}")
    defs = (gradient("name", CYAN, BLUE, VIOLET, PINK, moving=True) + gradient("edge", CYAN, VIOLET, PINK)
            + gradient("fur", BLUE, VIOLET) + glow("g1", BLUE) + glow("g2", VIOLET) + glow("g3", CYAN))
    svg(name, w, h, "Diwas Upadhyay. Big Data engineering, full-stack development, AI and data pipelines. "
        "Open to internships and full-time roles.", body, css, defs)


ICONS = {  # 24x24 line icons, drawn for these cards
    "notes": "M5 3h11l3 3v15H5zM8 9h8M8 13h8M8 17h5",
    "skip": "M4 6l7 6-7 6zM13 6l7 6-7 6zM21 5v14",
    "agent": "M6 3l13 9-6 1.5 3.5 6.5-3 1.5-3.5-6.5-4 4z",
    "crop": "M12 21V10M12 13C12 8 8 6 4 6c0 5 3 7 8 7M12 10c0-4 3-7 8-7 0 5-3 7-8 7",
    "paper": "M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5zM8.5 12l2.5 2.5 4.5-5",
}


def icon(kind, x, y, size, color):
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size*.28}" fill="{color}" fill-opacity=".16"/>'
            f'<path transform="translate({x+size*.22} {y+size*.22}) scale({size*.56/24})" d="{ICONS[kind]}" fill="none" '
            f'stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def frame(w, h, a, b):
    """Card with a coloured edge and a light travelling round it. The 6px margin is the gap between cards."""
    r = f'x="7" y="7" width="{w-14}" height="{h-14}" rx="20"'
    return (f'<rect {r} fill="{CARD}"/><circle cx="{w-50}" cy="30" r="110" fill="url(#g)" clip-path="url(#clip)"/>'
            f'<rect {r} fill="none" stroke="url(#e)" stroke-width="2" stroke-opacity=".55"/>'
            f'<rect class="run" {r} fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round" pathLength="100" stroke-dasharray="14 86"/>'
            ), gradient("e", a, b) + glow("g", a) + f'<clipPath id="clip"><rect {r}/></clipPath>'


RUN = ".run{animation:run 6s linear infinite}@keyframes run{to{stroke-dashoffset:-100}}"


def chips(items, x, y, color):
    out = []
    for s in items:
        w = len(s) * 7.4 + 22
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{color}" fill-opacity=".14"/>'
                   + text(x + w / 2, y + 18, s, 13, color, 600, "middle"))
        x += w + 8
    return "".join(out)


PROJECTS = [
    ("meeting-notes", "notes", "Quick Meeting Notes", ["Desktop notepad that files notes", "under your current meeting"], ["Tauri", "Rust", "Svelte"], AMBER, PINK),
    ("lazyskip", "skip", "LazySkip", ["Chrome extension that skips intros", "and recaps while you watch"], ["JavaScript", "Chrome"], GREEN, CYAN),
    ("wingent", "agent", "Wingent", ["Experimental AI agent that works", "a Windows PC from a written goal"], ["Python", "FastAPI", "React"], VIOLET, BLUE),
    ("crop-price", "crop", "Crop Price Predictor", ["Machine learning web app that", "forecasts crop market prices"], ["Random Forest", "React", "Node.js"], CYAN, GREEN),
]

SI = "https://cdn.jsdelivr.net/npm/simple-icons@13/icons/{}.svg"  # one-colour logos, tinted below
DEVICON = "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/{}.svg"  # full-colour logos
# name: simple-icons slug and tint (light tints for brands that are black), or a devicon path
STACK = {
    "Python": ("python", "#4b8bbe"), "Java": "java/java-original", "JavaScript": ("javascript", "#f7df1e"),
    "TypeScript": ("typescript", "#4f9be8"), "Rust": ("rust", "#f1f5ff"),
    "React": ("react", "#61dafb"), "Next.js": ("nextdotjs", "#f1f5ff"), "Svelte": ("svelte", "#ff5a2a"),
    "Tauri": ("tauri", "#24c8db"), "HTML5": ("html5", "#ef6a3a"), "CSS3": "css3/css3-original",
    "Tailwind CSS": ("tailwindcss", "#38bdf8"),
    "Node.js": ("nodedotjs", "#6cc24a"), "Express.js": ("express", "#f1f5ff"), "FastAPI": ("fastapi", "#12b5a5"),
    "MongoDB": ("mongodb", "#4db33d"), "MySQL": ("mysql", "#5aa0c8"),
    "Apache Spark": ("apachespark", "#f07a2b"), "Hadoop": ("apachehadoop", "#66ccff"), "Hive": ("apachehive", "#fdee21"),
    "pandas": ("pandas", "#c4b5fd"), "NumPy": ("numpy", "#6f9ee8"), "scikit-learn": ("scikitlearn", "#f89939"),
    "Docker": ("docker", "#38a1f3"), "Kubernetes": ("kubernetes", "#5b8def"), "Jenkins": "jenkins/jenkins-original",
    "Git": ("git", "#f05032"), "GitHub": ("github", "#f1f5ff"), "VS Code": "vscode/vscode-original",
    "Postman": ("postman", "#ff6c37"),
}


def tool(name):
    """A chip with the logo and its name. The logo is embedded, since GitHub blocks SVGs from loading anything."""
    src = STACK[name]
    url = DEVICON.format(src) if isinstance(src, str) else SI.format(src[0])
    logo = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "readme-build"}), timeout=30).read()
    if not isinstance(src, str):
        logo = logo.replace(b"<svg ", f'<svg fill="{src[1]}" '.encode(), 1)
    w = int(len(name) * 8.6) + 68
    body = (f'<rect x="4" y="4" width="{w-8}" height="40" rx="12" fill="{CARD}" stroke="#2a3a66" stroke-width="1.5"/>'
            f'<image x="16" y="13" width="22" height="22" href="data:image/svg+xml;base64,{base64.b64encode(logo).decode()}"/>'
            + text(46, 29, name, 15, INK, 600))
    file = "tool-" + "".join(c for c in name.lower() if c.isalnum())
    svg(file, w, 48, name, body)


for slug, kind, title, lines, tech, a, b in PROJECTS:
    edge, defs = frame(400, 220, a, b)
    body = (edge + icon(kind, 28, 30, 48, a) + text(90, 61, title, 21, INK, 700)
            + "".join(text(28, 112 + i * 23, s, 16, MUTE) for i, s in enumerate(lines))
            + chips(tech, 28, 168, a))
    svg(f"card-{slug}", 400, 220, f"{title}: {' '.join(lines)}. Built with {', '.join(tech)}.", body, RUN, defs)

TITLE = "Real-Time Anomaly Detection in IoT Networks Using Deep Learning Models and Large Language Models"
for name, narrow, lines in [
    ("publication", False, ["Real-Time Anomaly Detection in IoT Networks Using", "Deep Learning Models and Large Language Models"]),
    ("publication-narrow", True, ["Real-Time Anomaly Detection", "in IoT Networks Using Deep", "Learning Models and Large", "Language Models"]),
]:
    w, h = (400, 320) if narrow else (800, 190)
    tx, ty = (30, 136) if narrow else (134, 68)
    edge, defs = frame(w, h, AMBER, PINK)
    body = (edge + icon("paper", 30, 30 if narrow else 56, 64 if narrow else 78, AMBER)
            + "".join(text(tx, ty + i * 28, s, 21, INK, 700) for i, s in enumerate(lines))
            + text(tx, ty + len(lines) * 28 + 8, "IEEE ICSigSys 2026", 16, MUTE)
            + text(tx, ty + len(lines) * 28 + 40, "Read on IEEE Xplore", 16, AMBER, 700))
    svg(name, w, h, f"Publication: {TITLE}. IEEE ICSigSys 2026.", body, RUN, defs)

header("header", False)
header("header-narrow", True)
for name, label, a, b in [("portfolio", "Portfolio", CYAN, BLUE), ("linkedin", "LinkedIn", BLUE, VIOLET), ("email", "Email", VIOLET, PINK)]:
    # the empty margin around the pill is the gap between buttons, so it survives wrapping
    svg(f"button-{name}", 180, 60, label, '<rect x="8" y="7" width="164" height="46" rx="23" fill="url(#e)"/>'
        + text(90, 37, label, 18, BG, 800, "middle"), defs=gradient("e", a, b))
# userSpaceOnUse-free: a horizontal line has no height for a gradient to stretch over, so this is a thin rect
svg("divider", 800, 14, "Section divider", '<rect x="100" y="5" width="600" height="4" rx="2" fill="url(#e)"/>',
    defs='<linearGradient id="e" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/>'
         '<stop offset=".35" stop-color="#22d3ee"/><stop offset=".65" stop-color="#a78bfa"/>'
         '<stop offset="1" stop-color="#f472b6" stop-opacity="0"/></linearGradient>')
for name in STACK:
    tool(name)
