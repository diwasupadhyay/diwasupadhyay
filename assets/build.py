"""Regenerates the SVGs in this folder:  python assets/build.py  (needs internet for the logos)"""
import base64
import urllib.request
from pathlib import Path
from xml.dom.minidom import parseString

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
CARD, INK, MUTE = "#0d1630", "#f1f5ff", "#9aa8c7"
BLUE, LINE = "#60a5fa", "#25345c"


def svg(name, w, h, label, body, css=""):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{label}" font-family="{FONT}">'
           f'<style>{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n')
    parseString(out)  # fails loudly on malformed XML
    (OUT / f"{name}.svg").write_text(out, encoding="utf-8")


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def cat(x, y):
    return (f'<g transform="translate({x} {y})">'
            f'<path class="tail" d="M28 -8C66 -2 76 -34 60 -56" fill="none" stroke="{BLUE}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M-34 0C-40 -42 -22 -68 0 -68S40 -42 34 0Z" fill="{BLUE}"/>'
            f'<path d="M-25 -88L-23 -120L-3 -104ZM25 -88L23 -120L3 -104Z" fill="{BLUE}"/>'
            f'<circle cy="-83" r="26" fill="{BLUE}"/>'
            f'<g class="eyes" fill="{CARD}"><ellipse cx="-10" cy="-86" rx="3.5" ry="5"/><ellipse cx="10" cy="-86" rx="3.5" ry="5"/></g>'
            f'<path d="M-4 -76h8l-4 4z" fill="{CARD}"/>'
            f'<path d="M-18 -74l-22 -3M-18 -69l-21 4M18 -74l22 -3M18 -69l21 4" stroke="{MUTE}" stroke-width="1.5"/>'
            f'<path d="M-13 0v-26M13 0v-26" stroke="{CARD}" stroke-width="3" stroke-linecap="round"/></g>')


ROLES = ["Big Data engineering", "Full-stack development", "AI and data pipelines"]


def header(name, narrow):
    w, h, base = (600, 440, 402) if narrow else (1200, 400, 358)
    c = w / 2
    words = "".join(f'<g class="role r{i}" opacity="{1 if i == 0 else 0}">'
                    + text(c, 212 if narrow else 196, r, 28 if narrow else 30, BLUE, 600, "middle") + "</g>"
                    for i, r in enumerate(ROLES))
    bx, cx = (70, 500) if narrow else (140, 1050)
    step = (cx - 34 - bx) / 4
    thread = f"M{bx} {base+2}q{step/2} -22 {step} 0" + f"t{step} 0" * 3
    py = 244 if narrow else 228
    body = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="24" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
            + text(c, 140 if narrow else 130, "Diwas Upadhyay", 62 if narrow else 78, INK, 800, "middle", 'letter-spacing="-2"')
            + words
            + f'<rect x="{c-205}" y="{py}" width="410" height="44" rx="22" fill="none" stroke="{LINE}" stroke-width="2"/>'
            + f'<circle cx="{c-178}" cy="{py+22}" r="5" fill="#34d399"/>'
            + text(c + 10, py + 29, "Open to internships and full-time roles", 18, INK, 600, "middle")
            + f'<path d="{thread}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round"/>'
            + f'<g fill="none" stroke="{CARD}" stroke-width="2"><circle cx="{bx}" cy="{base-18}" r="22" fill="{BLUE}" stroke="none"/>'
              f'<path d="M{bx-20} {base-26}q20 14 40 2M{bx-20} {base-11}q18 -18 34 -23M{bx-9} {base+2}q6 -22 28 -28"/></g>'
            + cat(cx, base))
    css = (".tail{transform-origin:28px -8px;animation:sway 3s ease-in-out infinite}@keyframes sway{50%{transform:rotate(12deg)}}"
           ".eyes{transform-origin:0 -86px;animation:blink 4s infinite}@keyframes blink{94%,98%{transform:scaleY(1)}96%{transform:scaleY(.1)}}"
           # step-end swaps the words outright; a cross-fade printed two on top of each other
           ".role{animation:word 9s step-end infinite}.r1{animation-delay:3s}.r2{animation-delay:6s}"
           "@keyframes word{0%{opacity:1}33.33%,100%{opacity:0}}")
    svg(name, w, h, "Diwas Upadhyay. Big Data engineering, full-stack development, AI and data pipelines. "
        "Open to internships and full-time roles.", body, css)


ICONS = {  # 24x24 line icons, drawn for these cards
    "notes": "M5 3h11l3 3v15H5zM8 9h8M8 13h8M8 17h5",
    "skip": "M4 6l7 6-7 6zM13 6l7 6-7 6zM21 5v14",
    "agent": "M6 3l13 9-6 1.5 3.5 6.5-3 1.5-3.5-6.5-4 4z",
    "crop": "M12 21V10M12 13C12 8 8 6 4 6c0 5 3 7 8 7M12 10c0-4 3-7 8-7 0 5-3 7-8 7",
    "paper": "M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5zM8.5 12l2.5 2.5 4.5-5",
}


def icon(kind, x, y, size, color=BLUE):
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size*.28}" fill="{color}" fill-opacity=".16"/>'
            f'<path transform="translate({x+size*.22} {y+size*.22}) scale({size*.56/24})" d="{ICONS[kind]}" fill="none" '
            f'stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def frame(w, h):
    """Flat card. The 6px margin is the gap between cards."""
    return f'<rect x="7" y="7" width="{w-14}" height="{h-14}" rx="14" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>'


def chips(items, x, y):
    out = []
    for s in items:
        w = len(s) * 7.4 + 22
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="6" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
                   + text(x + w / 2, y + 18, s, 13, MUTE, 600, "middle"))
        x += w + 8
    return "".join(out)


PROJECTS = [
    ("meeting-notes", "notes", "Quick Meeting Notes", ["Desktop notepad that files notes", "under your current meeting"], ["Tauri", "Rust", "Svelte"]),
    ("lazyskip", "skip", "LazySkip", ["Chrome extension that skips intros", "and recaps while you watch"], ["JavaScript", "Chrome"]),
    ("wingent", "agent", "Wingent", ["Experimental AI agent that works", "a Windows PC from a written goal"], ["Python", "FastAPI", "React"]),
    ("crop-price", "crop", "Crop Price Predictor", ["Machine learning web app that", "forecasts crop market prices"], ["Random Forest", "React", "Node.js"]),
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
    body = (f'<rect x="4" y="4" width="{w-8}" height="40" rx="12" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>'
            f'<image x="16" y="13" width="22" height="22" href="data:image/svg+xml;base64,{base64.b64encode(logo).decode()}"/>'
            + text(46, 29, name, 15, INK, 600))
    file = "tool-" + "".join(c for c in name.lower() if c.isalnum())
    svg(file, w, 48, name, body)


for slug, kind, title, lines, tech in PROJECTS:
    body = (frame(400, 220) + icon(kind, 28, 30, 48) + text(90, 61, title, 21, INK, 700)
            + "".join(text(28, 112 + i * 23, s, 16, MUTE) for i, s in enumerate(lines))
            + chips(tech, 28, 168))
    svg(f"card-{slug}", 400, 220, f"{title}: {' '.join(lines)}. Built with {', '.join(tech)}.", body)

TITLE = "Real-Time Anomaly Detection in IoT Networks Using Deep Learning Models and Large Language Models"
body = (frame(400, 128) + icon("paper", 24, 40, 48)
        + text(88, 45, "Real-Time Anomaly Detection in IoT", 15, INK, 700)
        + text(88, 66, "Networks Using Deep Learning and LLMs", 15, INK, 700)
        + text(88, 96, "IEEE ICSigSys 2026", 13, MUTE))
svg("publication", 400, 128, f"Publication: {TITLE}. IEEE ICSigSys 2026.", body)

header("header", False)
header("header-narrow", True)
for name, label in [("portfolio", "Portfolio"), ("linkedin", "LinkedIn"), ("email", "Email")]:
    # the empty margin around the button is the gap between buttons, so it survives wrapping
    svg(f"button-{name}", 180, 56, label, f'<rect x="8" y="7" width="164" height="42" rx="10" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>'
        + text(90, 34, label, 17, INK, 600, "middle"))
for name in STACK:
    tool(name)
