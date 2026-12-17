"""Draws the hand-designed graphics: hero, project cards, stack, agent loop, footer.

    python3 scripts/art.py        # rewrites assets/*-dark.svg and *-light.svg

Edit the words below and run it again. The numbers on the project cards come
from each project's own README and code; change them there first.
"""
import math
import random

from kit import Svg, advances, keyframes, n, width

ROLES = ["Software Engineer", "Flutter Engineer", "AI Application Builder",
         "Automation Engineer", "Exploring Forward Deployed Engineering"]

STACK = {
    "stack-build": ("Technology stack: mobile, frontend, backend, databases and infrastructure", [
        ("Mobile", [("flutter", "Flutter"), ("dart", "Dart"), ("swift", "SwiftUI"), ("kotlin", "Kotlin")]),
        ("Frontend", [("react", "React"), ("nextdotjs", "Next.js"), ("typescript", "TypeScript"), ("tailwindcss", "Tailwind")]),
        ("Backend", [("python", "Python"), ("fastapi", "FastAPI"), ("nodedotjs", "Node.js"), ("cloudflareworkers", "Workers")]),
        ("Databases and infrastructure", [("firebase", "Firebase"), ("supabase", "Supabase"), ("sqlite", "SQLite"), ("vercel", "Vercel")]),
    ]),
    "stack-craft": ("Technology stack: AI and LLM engineering, testing and automation, tools, design and motion", [
        ("AI and LLM engineering", [("googlegemini", "Gemini"), ("claude", "Claude"), ("openai", "OpenAI"), ("braces", "Typed output")]),
        ("Testing and automation", [("playwright", "Playwright"), ("check", "XCTest"), ("githubactions", "GitHub Actions")]),
        ("Tools and workflow", [("git", "Git"), ("github", "GitHub"), ("xcode", "Xcode"), ("claudecode", "Claude Code")]),
        ("Design and motion", [("figma", "Figma"), ("framer", "Motion"), ("rive", "Rive"), ("play", "Remotion")]),
    ]),
}


# --------------------------------------------------------------------- hero

def hero(theme):
    s = Svg(846, 400, theme, "Owais Taha. Software Engineer, Flutter Engineer, AI Application Builder, "
            "Automation Engineer, exploring Forward Deployed Engineering. Berlin, Germany.",
            "Beside the name, four floating layers (interface, logic, model, data) pass a signal down and back up.")
    c = s.c
    s.defs.append(f'<radialGradient id="glow"><stop stop-color="{c["violet"]}" stop-opacity="{.20 if theme == "dark" else .13}"/>'
                  f'<stop offset=".55" stop-color="{c["blue"]}" stop-opacity="{.07 if theme == "dark" else .05}"/>'
                  f'<stop offset="1" stop-color="{c["blue"]}" stop-opacity="0"/></radialGradient>'
                  f'<linearGradient id="acc" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["violet"]}"/>'
                  f'<stop offset=".55" stop-color="{c["blue"]}"/><stop offset="1" stop-color="{c["cyan"]}"/></linearGradient>')
    s.add(s.panel(r=16), '<ellipse cx="640" cy="205" rx="300" ry="190" fill="url(#glow)"/>')

    # -- the four layers, bottom first
    cx, ys = 640, [104, 168, 232, 296]
    names = ["interface", "logic", "model", "data"]
    T = 7
    bar = lambda x, y, w, h=7, f="ghost", extra="": (
        f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{h}" rx="{h / 2}" fill="{c.get(f, f)}" {extra}/>')

    ui = (bar(-52, -72, 42, 8, "faint") + f'<circle cx="46" cy="-68" r="6" fill="{c["ghost"]}"/>'
          + f'<rect x="-53" y="-52" width="106" height="58" rx="9" fill="{c["bg2"]}" stroke="{c["line"]}"/>'
          + f'<rect class="res" x="-53" y="-52" width="106" height="58" rx="9" fill="url(#acc)"/>'
          + f'<path class="spark" d="M-39 -36H14M-39 -23H30M-39 -10H2" fill="none" stroke="#fff" stroke-width="5.5" '
            f'stroke-linecap="round" stroke-linejoin="round" pathLength="1"/>'
          + bar(-53, 18, 70) + bar(-53, 32, 50)
          + f'<rect x="-53" y="52" width="106" height="20" rx="10" fill="{c["ink"]}"/>' + bar(-18, 59, 36, 6, "bg")
          + f'<circle class="tap" cx="0" cy="62" r="14" fill="none" stroke="{c["cyan"]}" stroke-width="3"/>')
    logic = "".join(bar(-53 + i * 12, -68 + r * 17, w, 7, f) for r, (i, w, f) in enumerate(
        [(0, 44, "violet"), (1, 62, "ghost"), (2, 48, "ghost"), (2, 30, "blue"), (1, 22, "ghost"),
         (1, 70, "ghost"), (2, 40, "cyan"), (0, 18, "violet")]))
    model = "".join(f'<circle class="nd d{(i * 3 + j * 5) % 7}" cx="{-45 + i * 18}" cy="{-63 + j * 18}" r="4.6" fill="{c["violet"]}"/>'
                    for i in range(6) for j in range(8))
    data = "".join(bar(-53, -70 + r * 20, 22, 8, "faint") + bar(-24, -70 + r * 20, 46 - (r * 13) % 20, 8)
                   + bar(32, -70 + r * 20, 21, 8) for r in range(8))
    data += f'<rect class="row" x="-59" y="4" width="118" height="20" rx="6" fill="{c["cyan"]}" fill-opacity=".22" stroke="{c["cyan"]}"/>'

    # when each layer lights up, in % of the loop: on the way down, then on the way back
    beats = [(5, 66), (14, 58), (22, 42), (30, None)]
    layers = []
    for i in (3, 2, 1, 0):
        inner = [ui, logic, model, data][i]
        m = f"matrix(.866 .5 -.866 .5 {cx} {ys[i]})"
        plate = 'x="-65" y="-85" width="130" height="170" rx="14"'
        layers.append(
            f'<g class="ly l{i}"><g transform="matrix(.866 .5 -.866 .5 {cx} {ys[i] + 6})"><rect {plate} fill="{c["line"]}"/></g>'
            f'<g transform="{m}"><rect {plate} fill="{c["raise_"]}" fill-opacity=".96" stroke="{c["line"]}" stroke-width="1.4"/>{inner}'
            f'<rect class="hit h{i}" {plate} fill="{c["blue"]}" fill-opacity=".09" stroke="url(#acc)" stroke-width="2.6"/></g></g>')
        a, b = beats[i]
        fr = [(0, "opacity:0"), (a - 2, "opacity:0"), (a + 1, "opacity:1"), (a + 9, "opacity:0")]
        if b:
            fr += [(b - 2, "opacity:0"), (b + 1, "opacity:1"), (b + (16 if i == 2 else 9), "opacity:0")]
            if i == 2:
                fr[4:] = [(38, "opacity:0"), (41, "opacity:1"), (53, "opacity:1"), (58, "opacity:0")]
        s.css(f".h{i}{{opacity:0;animation:h{i} {T}s linear infinite}}" + keyframes(f"h{i}", fr + [(100, "opacity:0")]))
        s.css(f".l{i}{{animation:in{i} 1.3s cubic-bezier(.16,1,.3,1) both}}"
              f"@keyframes in{i}{{from{{transform:translateY({200 - ys[i]}px);opacity:0}}}}")
    rails = (f'<path d="M{cx + 130} {ys[0] - 8}V{ys[3] - 8}M{cx - 130} {ys[0] + 12}V{ys[3] + 12}" stroke="{c["ghost"]}" '
             f'stroke-width="1.4" stroke-dasharray="2 5" stroke-linecap="round"/>')
    dot = lambda cls, x, y, f: (f'<g class="motion {cls}"><circle cx="{x}" cy="{y}" r="8" fill="{c[f]}" opacity=".22"/>'
                                f'<circle cx="{x}" cy="{y}" r="3.4" fill="{c[f]}"/></g>')
    span = ys[3] - ys[0]
    s.css(f".dn{{animation:dn {T}s linear infinite}}.up{{animation:up {T}s linear infinite}}"
          + keyframes("dn", [(0, "opacity:0"), (5, "opacity:0;transform:translateY(0)"), (6.5, "opacity:1"),
                             (30, f"opacity:1;transform:translateY({span}px)"), (32, f"opacity:0;transform:translateY({span}px)"), (100, "opacity:0")])
          + keyframes("up", [(0, "opacity:0"), (33, "opacity:0;transform:translateY(0)"), (35, "opacity:1"),
                             (41, f"transform:translateY(-{ys[3] - ys[2]}px)"), (53, f"transform:translateY(-{ys[3] - ys[2]}px)"),
                             (66, f"opacity:1;transform:translateY(-{span}px)"), (68, f"opacity:0;transform:translateY(-{span}px)"), (100, "opacity:0")]))
    s.css(f".res{{animation:res {T}s ease infinite}}.spark{{stroke-dasharray:1;animation:spark {T}s ease infinite}}"
          f".tap{{opacity:0;transform-origin:0 62px;animation:tap {T}s ease-out infinite}}.row{{animation:row {T}s ease infinite}}"
          + keyframes("res", [(0, "opacity:1"), (3, "opacity:0"), (67, "opacity:0"), (72, "opacity:1"), (100, "opacity:1")])
          + keyframes("spark", [(0, "stroke-dashoffset:0"), (3, "stroke-dashoffset:1"), (70, "stroke-dashoffset:1"), (82, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")])
          + keyframes("tap", [(0, "opacity:0;transform:scale(.3)"), (2, "opacity:1;transform:scale(.5)"), (8, "opacity:0;transform:scale(2)"), (100, "opacity:0")])
          + keyframes("row", [(0, "opacity:.0"), (29, "opacity:0"), (32, "opacity:1"), (90, "opacity:1"), (100, "opacity:0")]))
    s.css(".nd{opacity:.45;animation:nd 2.1s ease-in-out infinite}@keyframes nd{50%{opacity:1}}"
          + "".join(f".d{k}{{animation-delay:-{k * .3:.1f}s}}" for k in range(7)))
    labels = "".join(s.text(cx + 139, ys[i] - 4.5, t, 10, "faint", "m") for i, t in enumerate(names))
    s.add('<g class="planes">', rails, *layers, dot("dn", cx + 130, ys[0] - 8, "cyan"), dot("up", cx - 130, ys[3] + 12, "violet"),
          f'<g class="wide">{labels}</g></g>')

    # -- the words
    s.add('<g class="name">', s.text(44, 168, "Owais Taha", 78, "ink", "b", track=-.035), "</g>")
    size, typed, t = 24, [], 0.0
    lines, caret, spans = [], [(0.0, 0.0)], []
    for r in ROLES:
        xs, w = advances(r, "r", -.01)
        stops = [x * size / 1000 for x in xs[1:]] + [w * size / 1000]
        track = [(t, 0.0)]
        for x in stops:
            t += .055
            track.append((t, x))
        t += 1.9
        for x in reversed([0.0] + stops[:-1]):
            t += .02
            track.append((t, x))
        t += .35
        spans.append(track)
        caret += track
    for i, (r, tr) in enumerate(zip(ROLES, spans)):
        pts = ([(0.0, 0.0)] if tr[0][0] > 0 else []) + tr
        s.defs.append(f'<clipPath id="c{i}"><rect x="-2" y="-26" width="0" height="36"><animate attributeName="width" '
                      f'calcMode="discrete" dur="{t:.2f}s" repeatCount="indefinite" '
                      f'keyTimes="{";".join(f"{a / t:.4f}".rstrip("0").rstrip(".") for a, _ in pts)}" '
                      f'values="{";".join(n(v + 2) if v else "0" for _, v in pts)}"/></rect></clipPath>')
        lines.append(f'<g clip-path="url(#c{i})">{s.text(0, 0, r, size, "violet", "r", track=-.01)}</g>')
    caret = [p for i, p in enumerate(caret) if i == 0 or p[0] > caret[i - 1][0]]
    s.add('<g class="role"><g class="motion">', *lines,
          f'<rect x="3" y="-20" width="2" height="25" rx="1" fill="{c["cyan"]}"><animate attributeName="x" calcMode="discrete" '
          f'dur="{t:.2f}s" repeatCount="indefinite" keyTimes="{";".join(f"{a / t:.4f}".rstrip("0").rstrip(".") for a, _ in caret)}" '
          f'values="{";".join(n(v + 3) for _, v in caret)}"/></rect></g>',
          f'<g class="still">{s.text(0, 0, ROLES[0], size, "violet", "r", track=-.01)}</g></g>')
    s.add('<g class="wide">', s.text(46, 270, "Five years of shipping apps.", 16.5, "soft"),
          s.text(46, 294, "Now building with a model in the loop.", 16.5, "soft"),
          s.text(46, 356, "Berlin, Germany", 12, "faint", "m"), "</g>")
    s.css(".role{transform:translate(46px,212px)}"
          "@media(max-width:560px){.wide{display:none}.planes{transform:translate(98px,-6px) scale(.87)}"
          ".name{transform:translate(-8px,-2px) scale(1.08)}.role{transform:translate(40px,366px) scale(1.5)}}")
    s.add(s.trace(11, 16, 14))
    s.save("hero")


# ----------------------------------------------------------- project cards

CW, CH, ART = 415, 302, 164


def card(slug, theme, title, lines, stack, art, desc, linked=True):
    s = Svg(CW, CH, theme, f"{title}. {' '.join(lines)} {'Built with ' + stack.replace(' · ', ', ') + '.' if linked else ''}".strip(), desc)
    c = s.c
    # Browsers start the loop when the card scrolls into view: open on a finished picture, then replay.
    s.gap, s.start = 6, {"deutech-fit": 5, "doodlemark": 6, "neu-khata": 6, "workshop": 6}.get(slug, 0)
    s.defs.append(f'<clipPath id="art"><path d="M1 {ART}V14.5A13.5 13.5 0 0 1 14.5 1H{CW - 14.5}A13.5 13.5 0 0 1 {CW - 1} 14.5V{ART}Z"/></clipPath>')
    s.add(s.panel(), f'<g clip-path="url(#art)"><rect width="{CW}" height="{ART}" fill="{c["bg2"]}"/>')
    art(s)
    s.add(f'</g><path d="M1 {ART}H{CW - 1}" stroke="{c["line"]}"/>')
    s.add(s.text(22, 200, title, 21, "ink", "b", track=-.02))
    if linked:
        s.add(f'<path d="M{CW - 33} 199 l9 -9 m-7.5 0 h7.5 v7.5" fill="none" stroke="{c["faint"]}" stroke-width="1.6" '
              'stroke-linecap="round" stroke-linejoin="round"/>')
    for i, l in enumerate(lines):
        assert width(l, 14.5) <= CW - 44, (title, l, width(l, 14.5))
        s.add(s.text(22, 226 + i * 21, l, 14.5, "soft"))
    assert width(stack, 11.5, "m") <= CW - 44, (title, stack)
    s.add(s.text(22, 281, stack, 11.5, "faint", "m"))
    s.save(f"projects/{slug}")


def captions(s, T, items, y=149, x=22):
    """Small status line under the drawing. items: (text, from%, to%). The last one is the resting state."""
    for i, (t, a, b) in enumerate(items):
        last = i == len(items) - 1
        fr = [(0, "opacity:1")] if a == 0 else [(0, "opacity:0"), (a, "opacity:0"), (a + 2, "opacity:1")]
        fr += [(b - 2, "opacity:1"), (b, "opacity:0"), (99, "opacity:0"), (100, f"opacity:{int(a == 0)}")]
        s.css(f".cap{i}{{opacity:{int(last)};animation:cap{i} {T}s linear infinite}}" + keyframes(f"cap{i}", fr))
        s.add(f'<g class="cap{i}">{s.text(x, y, t, 11, "faint", "m")}</g>')


def art_training(s):
    c, T, step = s.c, 9, 5.66
    cols, rows, x0, y0 = 66, 20, 23.5, 17
    d = "".join(f"M{x0} {n(y0 + r * step)}h{n((cols - 1) * step + .1)}" for r in range(rows)) + f"M{x0} {n(y0 + rows * step)}h{n(3 * step + .1)}"
    s.add(f'<path class="all" d="{d}" stroke="{c["faint"]}" stroke-width="2" stroke-linecap="round" stroke-dasharray="0 {step}"/>')
    rnd = random.Random(7)
    pts = rnd.sample([(i, j) for i in range(cols) for j in range(rows)], 74)
    days = [(6, 13), (17, 5), (29, 14), (40, 4), (51, 12), (61, 5)]
    pts = [p for p in pts if p not in days]
    groups = {}
    for i, j in pts:
        groups.setdefault(i * 11 // cols, []).append((i, j))
    for g, ps in sorted(groups.items()):
        s.add(f'<path class="cd" style="animation-delay:{g * .16:.2f}s" d="' + "".join(
            f"M{n(x0 + i * step)} {n(y0 + j * step)}h.1" for i, j in ps) + f'" stroke="{c["cyan"]}" stroke-width="3.6" stroke-linecap="round"/>')
    P = [(x0 + i * step, y0 + j * step) for i, j in days]
    s.add('<path class="wk" pathLength="1" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in P)
          + f'" fill="none" stroke="{c["violet"]}" stroke-width="2" stroke-linejoin="round"/>')
    for i, (x, y) in enumerate(P):
        s.add(f'<circle class="dy" style="animation-delay:{i * .22:.2f}s;transform-origin:{n(x)}px {n(y)}px" cx="{n(x)}" cy="{n(y)}" r="6.5" '
              f'fill="{c["bg2"]}" stroke="{c["violet"]}" stroke-width="2.4"/>')
    s.add(f'<rect class="sw motion" x="0" y="8" width="1.6" height="122" fill="{c["cyan"]}"/>')
    s.css(f".all{{opacity:.3;animation:all {T}s linear infinite}}.cd{{animation:cd {T}s linear infinite}}.sw{{animation:sw {T}s linear infinite}}"
          f".wk{{stroke-dasharray:1;animation:wk {T}s ease infinite}}.dy{{animation:dy {T}s ease infinite}}"
          + keyframes("all", [(0, "opacity:.75"), (12, "opacity:.75"), (32, "opacity:.3"), (95, "opacity:.3"), (100, "opacity:.75")])
          + keyframes("cd", [(0, "opacity:0"), (12, "opacity:0"), (13.5, "opacity:1"), (80, "opacity:1"), (84, "opacity:0"), (100, "opacity:0")])
          + keyframes("sw", [(0, "opacity:0;transform:translateX(16px)"), (11.9, "opacity:0;transform:translateX(16px)"), (12, "opacity:.9;transform:translateX(16px)"),
                             (32, "opacity:.9;transform:translateX(398px)"), (33, "opacity:0;transform:translateX(398px)"), (100, "opacity:0")])
          + keyframes("wk", [(0, "stroke-dashoffset:1;opacity:1"), (48, "stroke-dashoffset:1"), (64, "stroke-dashoffset:0"), (94, "stroke-dashoffset:0;opacity:1"), (97, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:1;opacity:0")])
          + keyframes("dy", [(0, "transform:scale(0)"), (47, "transform:scale(0)"), (50, "transform:scale(1.2)"), (52, "transform:scale(1)"), (80, "transform:scale(1)"), (83, "transform:scale(0)"), (100, "transform:scale(0)")]))
    captions(s, T, [("1,324 real exercises", 0, 18), ("68–87 candidates reach the model", 20, 47), ("one week, zero invented exercises", 49, 96)], y=150)


def art_deutech(s):
    c, T = s.c, 8
    bar = lambda x, y, w, f="ghost": f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{c[f]}"/>'
    s.add(f'<rect x="22" y="20" width="226" height="170" rx="9" fill="{c["raise_"]}" stroke="{c["line"]}"/>',
          s.text(36, 42, "Software Engineer (m/f/d)", 11.5, "ink", "b"), bar(36, 53, 190), bar(36, 66, 168), bar(36, 79, 182),
          f'<rect class="mk" x="32" y="91" width="150" height="20" rx="5" fill="{c["violet"]}" fill-opacity=".28"/>',
          s.text(37, 105, "gute Deutschkenntnisse", 11.5, "ink"), bar(190, 98, 40), bar(36, 119, 176), bar(36, 132, 120))
    s.add(f'<g class="bm motion"><rect x="22" y="20" width="226" height="1.8" fill="{c["cyan"]}"/>'
          f'<rect x="22" y="0" width="226" height="20" fill="{c["cyan"]}" opacity=".10"/></g>')
    s.add(f'<path class="ln" pathLength="1" d="M184 101 C226 101 226 74 262 74" fill="none" stroke="{c["violet"]}" stroke-width="1.8"/>')
    s.add('<g class="bd">', f'<rect x="262" y="34" width="131" height="80" rx="11" fill="{c["raise_"]}" stroke="{c["violet"]}"/>',
          s.text(276, 80, "B2", 42, "ink", "b", track=-.03), s.text(276, 101, "German expected", 11.5, "soft"), "</g>")
    s.css(f".mk{{animation:mk {T}s ease infinite}}.bm{{animation:bm {T}s linear infinite}}.ln{{stroke-dasharray:1;animation:ln {T}s ease infinite}}"
          f".bd{{transform-origin:262px 74px;animation:bd {T}s cubic-bezier(.16,1,.3,1) infinite}}"
          + keyframes("bm", [(0, "opacity:0;transform:translateY(0)"), (4, "opacity:1;transform:translateY(0)"), (34, "opacity:1;transform:translateY(143px)"), (35, "opacity:0;transform:translateY(143px)"), (100, "opacity:0")])
          + keyframes("mk", [(0, "opacity:0"), (21, "opacity:0"), (24, "opacity:1"), (94, "opacity:1"), (98, "opacity:0"), (100, "opacity:0")])
          + keyframes("ln", [(0, "stroke-dashoffset:1;opacity:1"), (30, "stroke-dashoffset:1"), (40, "stroke-dashoffset:0"), (94, "stroke-dashoffset:0;opacity:1"), (98, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:1;opacity:0")])
          + keyframes("bd", [(0, "opacity:0;transform:scale(.9)"), (38, "opacity:0;transform:scale(.9)"), (46, "opacity:1;transform:scale(1)"), (94, "opacity:1;transform:scale(1)"), (98, "opacity:0;transform:scale(1)"), (100, "opacity:0")]))
    captions(s, T, [("reading the ad", 4, 30), ("hidden in the ad", 42, 96)], x=262, y=137)


def _bez(p, q, r, t, k=14):
    return [tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * d + u ** 3 * e
                  for a, b, d, e in zip(p, q, r, t)) for u in (i / k for i in range(k + 1))]


def art_doodle(s):
    c, T = s.c, 9
    s.defs.append(f'<pattern id="gr" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="7.5" cy="7.5" r=".8" fill="{c["ghost"]}"/></pattern>'
                  f'<linearGradient id="rk" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["violet"]}"/><stop offset="1" stop-color="{c["cyan"]}"/></linearGradient>')
    s.add(f'<rect width="{CW}" height="{ART}" fill="url(#gr)"/>')
    ox, oy = 207, 74
    P = lambda x, y: (ox + x * 1.12, oy + y * 1.12)
    f = lambda *q: " ".join(f"{n(x)} {n(y)}" for x, y in (P(*z) for z in q))
    body = [((0, -54), (24, -34), (26, -4), (17, 24)), ((-17, 24), (-26, -4), (-24, -34), (0, -54))]
    clean = [f"M{f((0, -54))}C{f((24, -34), (26, -4), (17, 24))}L{f((-17, 24))}C{f((-26, -4), (-24, -34), (0, -54))}Z",
             f"M{f((22, 0))}C{f((36, 8), (38, 22), (36, 36))}L{f((17, 24))}", f"M{f((-22, 0))}C{f((-36, 8), (-38, 22), (-36, 36))}L{f((-17, 24))}",
             f"M{f((-9, 31))}C{f((-8, 42), (-3, 48), (0, 54))}C{f((3, 48), (8, 42), (9, 31))}"]
    rnd = random.Random(11)
    raw = [_bez(*body[0]) + [(17 - i * 5, 24) for i in range(7)] + _bez(*body[1]),
           _bez((22, 0), (36, 8), (38, 22), (36, 36)) + [(30, 32), (24, 28), (17, 24)],
           _bez((-22, 0), (-36, 8), (-38, 22), (-36, 36)) + [(-30, 32), (-24, 28), (-17, 24)],
           _bez((-9, 31), (-8, 42), (-3, 48), (0, 54)) + _bez((0, 54), (3, 48), (8, 42), (9, 31)),
           [(9 * math.cos(a / 3), -14 + 9 * math.sin(a / 3)) for a in range(21)]]
    sk = ""
    for line in raw:
        w = [(x + rnd.uniform(-1.9, 1.9) + 1.5, y + rnd.uniform(-1.9, 1.9)) for x, y in line]
        pts = [P(*q) for q in w]
        sk += f"M{n(pts[0][0])} {n(pts[0][1])}" + "".join(
            f"Q{n(a[0])} {n(a[1])} {n((a[0] + b[0]) / 2)} {n((a[1] + b[1]) / 2)}" for a, b in zip(pts[1:], pts[2:]))
    s.add(f'<path class="sk" pathLength="1" d="{sk}" fill="none" stroke="{c["faint"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s.add(f'<path class="fl" d="{clean[0]}" fill="url(#rk)" fill-opacity=".22"/>')
    wx, wy = P(0, -14)
    s.add(f'<g class="vc" fill="none" stroke="url(#rk)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
          + "".join(f'<path pathLength="1" d="{d}"/>' for d in clean) + f'<circle pathLength="1" cx="{n(wx)}" cy="{n(wy)}" r="10"/></g>')
    nodes = [(0, -54), (17, 24), (-17, 24), (36, 36), (-36, 36), (0, 54)]
    hs = [((0, -54), (24, -34)), ((0, -54), (-24, -34)), ((17, 24), (26, -4)), ((-17, 24), (-26, -4))]
    g = "".join(f'<path d="M{f(a)}L{f(b)}" stroke="{c["blue"]}" stroke-width="1.2"/><circle cx="{n(P(*b)[0])}" cy="{n(P(*b)[1])}" r="2.8" fill="{c["blue"]}"/>' for a, b in hs)
    g += "".join(f'<rect x="{n(P(*q)[0] - 3.5)}" y="{n(P(*q)[1] - 3.5)}" width="7" height="7" rx="1" fill="{c["bg2"]}" stroke="{c["ink"]}" stroke-width="1.5"/>' for q in nodes)
    s.add(f'<g class="no">{g}</g>')
    s.css(f".sk{{opacity:0;stroke-dasharray:1;animation:sk {T}s ease-in-out infinite}}.vc *{{stroke-dasharray:1;animation:vc {T}s ease-in-out infinite}}"
          f".fl{{animation:ap {T}s ease infinite}}.no{{animation:ap {T}s ease infinite}}"
          + keyframes("sk", [(0, "stroke-dashoffset:1;opacity:1"), (30, "stroke-dashoffset:0;opacity:1"), (42, "stroke-dashoffset:0;opacity:.8"), (56, "stroke-dashoffset:0;opacity:0"), (99, "opacity:0;stroke-dashoffset:0"), (100, "opacity:0;stroke-dashoffset:1")])
          + keyframes("vc", [(0, "stroke-dashoffset:1;opacity:0"), (36, "stroke-dashoffset:1;opacity:0"), (37, "stroke-dashoffset:1;opacity:1"), (56, "stroke-dashoffset:0;opacity:1"), (94, "stroke-dashoffset:0;opacity:1"), (98, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:1;opacity:0")])
          + keyframes("ap", [(0, "opacity:0"), (56, "opacity:0"), (61, "opacity:1"), (94, "opacity:1"), (98, "opacity:0"), (100, "opacity:0")]))
    captions(s, T, [("finger doodle", 0, 34), ("real vector, ready to export", 40, 96)], y=150)


def art_khata(s):
    c, T = s.c, 9
    s.add(f'<rect x="22" y="20" width="236" height="112" rx="9" fill="{c["raise_"]}" stroke="{c["line"]}"/>')
    rows = [("gave", "+1,200", "violet", 74), ("received", "-450", "cyan", 58), ("gave", "+800", "violet", 86)]
    for i, (k, amt, col, w) in enumerate(rows):
        y = 46 + i * 34
        a = 6 + i * 16
        s.add(f'<g class="r{i}"><circle cx="43" cy="{y - 4}" r="9" fill="{c[col]}" fill-opacity=".22" stroke="{c[col]}" stroke-width="1.3"/>'
              f'<rect x="61" y="{y - 11}" width="{w}" height="6" rx="3" fill="{c["ghost"]}"/>', s.text(61, y + 6, k, 10.5, "faint"),
              s.text(244, y + 1, amt, 14.5, "ink", "m", "end"), "</g>")
        s.css(f".r{i}{{animation:r{i} {T}s cubic-bezier(.16,1,.3,1) infinite}}" + keyframes(f"r{i}", [
            (0, "opacity:0;transform:translateY(10px)"), (a, "opacity:0;transform:translateY(10px)"), (a + 6, "opacity:1;transform:translateY(0)"), (94, "opacity:1;transform:translateY(0)"), (98, "opacity:0"), (100, "opacity:0")]))
        if i < 2:
            s.add(f'<path d="M34 {y + 13}H246" stroke="{c["line"]}"/>')
    s.add(s.text(274, 34, "Balance", 11.5, "faint"))
    for i, (v, a, b) in enumerate([("0", 0, 9), ("1,200", 9, 25), ("750", 25, 41), ("1,550", 41, 99)]):
        s.css(f".b{i}{{opacity:{int(i == 3)};animation:b{i} {T}s step-end infinite}}" + keyframes(f"b{i}", (
            [(0, "opacity:1"), (b, "opacity:0"), (100, "opacity:0")] if i == 0 else [(0, "opacity:0"), (a, "opacity:1"), (b, "opacity:0"), (100, "opacity:0")])))
        s.add(f'<g class="b{i}">{s.text(274, 62, v, 28, "ink", "b", track=-.02)}</g>')
    s.add('<g class="wa">', f'<path d="M286 80H381a10 10 0 0 1 10 10V112a10 10 0 0 1 -10 10H290l-14 9V90a10 10 0 0 1 10 -10Z" fill="{c["blue"]}" fill-opacity=".18" stroke="{c["blue"]}"/>',
          s.text(288, 98, "Reminder", 11.5, "ink", "b"), s.text(288, 113, "due Friday", 11.5, "soft"),
          f'<path d="M365 110l3.5 3.5 6 -7M371 113l1 .6 6 -7" fill="none" stroke="{c["cyan"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.css(f".wa{{transform-origin:276px 128px;animation:wa {T}s cubic-bezier(.16,1,.3,1) infinite}}" + keyframes("wa", [
        (0, "opacity:0;transform:scale(.7)"), (54, "opacity:0;transform:scale(.7)"), (60, "opacity:1;transform:scale(1)"), (94, "opacity:1;transform:scale(1)"), (98, "opacity:0;transform:scale(1)"), (100, "opacity:0")]))
    s.add(s.text(22, 151, "stored on the phone, no connection needed", 11, "faint", "m"))


def art_soft(s):
    c, T = s.c, 8
    dark = s.name == "dark"
    paper, pl = ("#f7f4ee", "#d9d3c7") if dark else ("#ffffff", "#d8d3ca")
    ed = "#cfc8ba"
    X, W, H = 207, 92, 84                                # paper centre, size
    top = 14
    mid = top + H / 2
    s.add(f'<path d="M127 78a9 9 0 0 1 9 -9h44l10 10h89a9 9 0 0 1 9 9v60H127Z" fill="{c["ghost"]}"/>')
    s.add('<g class="pp">',
          f'<path d="M{X - W / 2} {mid}h{W}v{H / 2 - 8}a8 8 0 0 1 -8 8h-{W - 16}a8 8 0 0 1 -8 -8Z" fill="{paper}" stroke="{ed}"/>',
          f'<path d="M{X - 34} {mid + 12}h50M{X - 34} {mid + 24}h36" stroke="{pl}" stroke-width="4" stroke-linecap="round"/>',
          f'<g class="fd"><path d="M{X - W / 2} {mid}h{W}v-{H / 2 - 8}a8 8 0 0 0 -8 -8h-{W - 16}a8 8 0 0 0 -8 8Z" fill="{paper}" stroke="{ed}"/>',
          f'<g class="ft"><path d="M{X - 12} {mid - 26}h44M{X - 34} {mid - 12}h62" stroke="{pl}" stroke-width="4" stroke-linecap="round"/>',
          f'<rect x="{X - 37}" y="{mid - 34}" width="17" height="17" rx="5" fill="{c["violet"]}"/></g></g></g>')
    s.add('<g class="fr">', f'<path d="M119 100a10 10 0 0 1 10 -10h156a10 10 0 0 1 10 10l-5 46a10 10 0 0 1 -10 9H134a10 10 0 0 1 -10 -9Z" fill="{c["raise_"]}" stroke="{c["line"]}"/>',
          s.text(138, 136, "Notes", 14, "ink", "b"))
    s.add(f'<g class="n8">{s.text(276, 136, "8", 14, "faint", "m", "end")}</g><g class="n9">{s.text(276, 136, "9", 14, "violet", "m", "end")}</g></g>')
    s.css(f".pp{{opacity:0;animation:pp {T}s cubic-bezier(.5,0,.2,1) infinite}}.fd{{transform-origin:{X}px {mid}px;animation:fd {T}s cubic-bezier(.5,0,.3,1) infinite}}"
          f".ft{{animation:ft {T}s step-end infinite}}.fr{{transform-origin:207px 155px;animation:fr {T}s ease infinite}}"
          f".n8{{opacity:0;animation:n8 {T}s step-end infinite}}.n9{{animation:n9 {T}s step-end infinite}}"
          + keyframes("pp", [(0, "opacity:0;transform:translateY(-16px)"), (7, "opacity:1;transform:translateY(0)"), (48, "opacity:1;transform:translateY(0)"), (54, "opacity:1;transform:translateY(-10px)"), (66, "opacity:1;transform:translateY(56px)"), (67, "opacity:0;transform:translateY(56px)"), (100, "opacity:0;transform:translateY(-16px)")])
          + keyframes("fd", [(0, "transform:scaleY(1)"), (26, "transform:scaleY(1)"), (42, "transform:scaleY(-1)"), (80, "transform:scaleY(-1)"), (81, "transform:scaleY(1)"), (100, "transform:scaleY(1)")])
          + keyframes("ft", [(0, "opacity:1"), (34, "opacity:0"), (81, "opacity:1"), (100, "opacity:1")])
          + keyframes("fr", [(0, "transform:scale(1)"), (65, "transform:scale(1)"), (69, "transform:scale(1.04,.95)"), (74, "transform:scale(1)"), (100, "transform:scale(1)")])
          + keyframes("n8", [(0, "opacity:1"), (67, "opacity:0"), (97, "opacity:1"), (100, "opacity:1")])
          + keyframes("n9", [(0, "opacity:0"), (67, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")]))
    for i, (w, a, b) in enumerate([("write", 4, 25), ("fold", 25, 50), ("file", 50, 80)]):
        s.add(f'<g class="w{i}">{s.text(22, 98 + i * 18, w, 11.5, "ink", "m")}</g>')
        s.css(f".w{i}{{opacity:.75;animation:w{i} {T}s linear infinite}}" + keyframes(f"w{i}", [(0, "opacity:.4"), (a, "opacity:.4"), (a + 2, "opacity:1"), (b - 2, "opacity:1"), (b, "opacity:.4"), (100, "opacity:.4")]))


def art_workshop(s):
    c, T = s.c, 9
    s.add(f'<rect x="22" y="22" width="371" height="104" rx="9" fill="{c["raise_"]}" stroke="{c["line"]}"/>')
    old, new = "locator('#submit-btn')", "getByRole('button', { name: 'Submit' })"
    s.add(s.text(38, 48, "await page.", 12, "faint", "m"))
    s.add('<g class="od">', s.text(38, 70, old, 12, "bad", "m"),
          f'<path class="st" pathLength="1" d="M36 66H{n(40 + width(old, 12, "m"))}" stroke="{c["bad"]}" stroke-width="1.6"/></g>')
    w = width(new, 12, "m")
    s.defs.append(f'<clipPath id="nw"><rect class="ty" x="36" y="82" width="{n(w + 6)}" height="20"/></clipPath>')
    s.add(f'<g clip-path="url(#nw)">{s.text(38, 96, new, 12, "cyan", "m")}</g>')
    s.add(f'<g class="ok"><circle cx="371" cy="44" r="9" fill="{c["cyan"]}" fill-opacity=".18" stroke="{c["cyan"]}" stroke-width="1.3"/>'
          f'<path d="M367 44.5l3 3 5.4 -6" fill="none" stroke="{c["cyan"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.css(f".st{{stroke-dasharray:1;animation:st {T}s ease infinite}}.od{{opacity:.55;animation:od {T}s ease infinite}}"
          f".ty{{transform-origin:36px 0;animation:ty {T}s steps({len(new)}) infinite}}.ok{{transform-origin:371px 44px;animation:ok {T}s ease infinite}}"
          + keyframes("st", [(0, "stroke-dashoffset:1"), (16, "stroke-dashoffset:1"), (24, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")])
          + keyframes("od", [(0, "opacity:0"), (4, "opacity:1"), (24, "opacity:1"), (32, "opacity:.55"), (95, "opacity:.55"), (100, "opacity:0")])
          + keyframes("ty", [(0, "transform:scaleX(0)"), (36, "transform:scaleX(0)"), (56, "transform:scaleX(1)"), (96, "transform:scaleX(1);animation-timing-function:step-end"), (98, "transform:scaleX(0)"), (100, "transform:scaleX(0)")])
          + keyframes("ok", [(0, "opacity:0;transform:scale(.4)"), (58, "opacity:0;transform:scale(.4)"), (62, "opacity:1;transform:scale(1.15)"), (65, "opacity:1;transform:scale(1)"), (95, "opacity:1;transform:scale(1)"), (98, "opacity:0"), (100, "opacity:0")]))
    captions(s, T, [("the button changed, the test broke", 5, 34), ("the agent finds it again", 38, 96)], y=149)


PROJECTS = [
    ("training-arc", "Training Arc",
     ["Weekly gym plans from an LLM that can only pick real", "exercises. Calories are computed in code, never by AI."],
     "Next.js · TypeScript · Gemini · zod · Playwright", art_training,
     "1,324 dots stand for the exercise dataset. A filter keeps about 80 candidates and six of them join into a plan."),
    ("deutech-fit", "DeuTech Fit",
     ["Chrome extension that finds the German level a job ad", "hides, then checks the role against your visa."],
     "TypeScript · React · Plasmo · Gemini", art_deutech,
     "A scan line reads a job ad, highlights the phrase gute Deutschkenntnisse and reports level B2."),
    ("doodlemark", "Doodlemark",
     ["iPad app that turns a finger doodle into a real SVG logo.", "CI checks the SVG against the canvas, pixel by pixel."],
     "Swift · SwiftUI · PencilKit · XCTest", art_doodle,
     "A shaky rocket sketch is redrawn as clean vector curves with anchor points."),
    ("neu-khata", "Neu Khata",
     ["Offline-first ledger for small shops: who owes what,", "what is overdue, and a WhatsApp reminder in one tap."],
     "Flutter · Riverpod · Isar · GoRouter", art_khata,
     "Ledger entries arrive one by one, the balance updates, and a reminder is sent."),
    ("softnotes", "SoftNotes",
     ["A motion study on iPhone: write a note, fold it in half,", "file it away. Native SwiftUI, zero dependencies."],
     "Swift · SwiftUI · XCTest · Remotion", art_soft,
     "A paper note folds in half and drops into a folder, whose count goes from 8 to 9."),
    ("workshop", "In the workshop",
     ["Splint: a test agent that repairs broken UI selectors.", "Physique OS: personal training and nutrition plans."],
     "repositories not public yet", art_workshop,
     "A broken test selector is crossed out and replaced by one that finds the button by its role."),
]


# ------------------------------------------------------------------- stack

def stack(theme):
    for slug, (title, rows) in STACK.items():
        s = Svg(415, 318, theme, title + ": " + "; ".join(f"{a}: {', '.join(t for _, t in b)}" for a, b in rows) + ".")
        s.add(s.panel())
        s.gap, T = 6, 12
        for r, (label, items) in enumerate(rows):
            y = 32 + r * 74
            if r:
                s.add(f'<path d="M22 {y - 21}H393" stroke="{s.c["line"]}"/>')
            s.add(s.text(22, y + 5, label, 12.5, "faint"))
            ws = [(23 if i else 0) + width(t, 14) for i, t in items]
            gap = min(20, (371 - sum(ws)) / max(1, len(items) - 1))
            assert gap >= 9, (label, gap)
            x = 22
            for (ic, t), w in zip(items, ws):
                if ic:
                    s.add(s.icon(ic, x, y + 18, 17, s.c["soft"]), f'<g class="gl g{r}">{s.icon(ic, x, y + 18, 17, ["violet", "blue", "cyan", "violet"][r])}</g>')
                s.add(s.text(x + (23 if ic else 0), y + 31.5, t, 14, "ink"))
                x += w + gap
            s.css(f".g{r}{{animation-delay:{r * T / 4 - T}s}}")
        s.css(f".gl{{opacity:0;animation:gl {T}s ease infinite}}" + keyframes("gl", [(0, "opacity:0"), (6, "opacity:1"), (22, "opacity:1"), (30, "opacity:0"), (100, "opacity:0")]))
        s.save(slug)


# -------------------------------------------------------------- agent loop

def loop(theme):
    s = Svg(415, 296, theme, "An agent loop: plan, retrieve, act, check, then around again.",
            "A light travels around four stations. The middle explains the station it is passing.")
    c, T = s.c, 12
    x0, y0, x1, y1, r = 74, 62, 341, 234, 40
    s.add(s.panel())
    s.gap = 10
    d = f"M{x0 + r} {y0}H{x1 - r}A{r} {r} 0 0 1 {x1} {y0 + r}V{y1 - r}A{r} {r} 0 0 1 {x1 - r} {y1}H{x0 + r}A{r} {r} 0 0 1 {x0} {y1 - r}V{y0 + r}A{r} {r} 0 0 1 {x0 + r} {y0}Z"
    s.defs.append(f'<linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["violet"]}"/><stop offset="1" stop-color="{c["cyan"]}"/></linearGradient>')
    s.add(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="2"/>',
          f'<path class="run motion" pathLength="100" d="{d}" fill="none" stroke="url(#lg)" stroke-width="3" stroke-linecap="round"/>')
    s.css(f".run{{stroke-dasharray:12 88;stroke-dashoffset:6;animation:run {T}s linear infinite}}@keyframes run{{from{{stroke-dashoffset:6}}to{{stroke-dashoffset:-94}}}}")
    W, H = x1 - x0, y1 - y0
    per = 2 * (W + H) - 8 * r + 2 * math.pi * r
    q = math.pi * r / 2
    # distance along the track (from its start, top left) to the middle of each side
    half_w, half_h = (W - 2 * r) / 2, (H - 2 * r) / 2
    at = [half_w, 2 * half_w + q + half_h, 3 * half_w + 2 * q + 2 * half_h, 4 * half_w + 3 * q + 3 * half_h]
    st = [("Plan", "split the goal", "into steps", (x0 + x1) / 2, y0), ("Retrieve", "pull in the", "right context", x1, (y0 + y1) / 2),
          ("Act", "call a tool with", "typed arguments", (x0 + x1) / 2, y1), ("Check", "validate, retry", "or fall back", x0, (y0 + y1) / 2)]
    for i, (name, a, b, x, y) in enumerate(st):
        p = at[i] / per * 100
        w = width(name, 13.5, "b") + 26
        s.add(f'<rect x="{n(x - w / 2)}" y="{n(y - 15)}" width="{n(w)}" height="30" rx="15" fill="{c["raise_"]}" stroke="{c["line"]}" stroke-width="1.3"/>',
              f'<rect class="s{i}" x="{n(x - w / 2)}" y="{n(y - 15)}" width="{n(w)}" height="30" rx="15" fill="{c["violet"]}" fill-opacity=".16" stroke="url(#lg)" stroke-width="1.8"/>',
              s.text(x, y + 4.8, name, 13.5, "ink", "b", "middle"))
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        s.add(f'<g class="s{i} t{i}">', s.text(mx, my - 3, a, 14, "soft", "r", "middle"), s.text(mx, my + 17, b, 14, "soft", "r", "middle"), "</g>")
        lo, hi = max(p - 8, 0), min(p + 15, 99)
        s.css(f".s{i}{{opacity:0;animation:s{i} {T}s linear infinite}}" + keyframes(f"s{i}", [(0, "opacity:0"), (lo, "opacity:0"), (lo + 2.5, "opacity:1"), (hi, "opacity:1"), (min(hi + 2.5, 99.5), "opacity:0"), (100, "opacity:0")]))
    s.css("@media(prefers-reduced-motion:reduce){.t3{opacity:1!important}}")
    s.save("agent-loop")


# ------------------------------------------------------------------ footer

def footer(theme):
    s = Svg(846, 132, theme, "Have something worth building?")
    c = s.c
    s.defs.append(f'<linearGradient id="ln"><stop stop-color="{c["violet"]}" stop-opacity="0"/><stop offset=".3" stop-color="{c["violet"]}"/>'
                  f'<stop offset=".6" stop-color="{c["blue"]}"/><stop offset=".8" stop-color="{c["cyan"]}"/><stop offset="1" stop-color="{c["cyan"]}" stop-opacity="0"/></linearGradient>')
    s.add(f'<g class="hd">{s.text(423, 62, "Have something worth building?", 34, "ink", "b", "middle", -.03)}</g>')
    s.add(f'<path d="M0 108H846" stroke="{c["line"]}"/><rect class="gl" x="260" y="107" width="326" height="2" fill="url(#ln)"/>')
    s.css(".gl{animation:gl 7s ease-in-out infinite alternate}@keyframes gl{from{transform:translateX(-260px)}to{transform:translateX(260px)}}"
          ".hd{transform-origin:423px 52px}@media(max-width:560px){.hd{transform:scale(1.45)}}")
    s.save("footer")


def buttons(theme):
    for slug, icon, label in [("portfolio", None, "Portfolio"), ("linkedin", "linkedin", "LinkedIn"), ("email", "gmail", "Email"), ("github", "github", "GitHub")]:
        w = round(width(label, 14.5, "b") + 56)
        s = Svg(w, 42, theme, label)
        s.add(s.panel(r=21, fill="raise_"))
        if icon:
            s.add(s.icon(icon, 17, 13.5, 15, "violet"))
        else:
            s.add(f'<g fill="none" stroke="{s.c["violet"]}" stroke-width="1.6"><circle cx="24.5" cy="21" r="7.2"/><path d="M17.3 21h14.4M24.5 13.8c4.6 4.4 4.6 10 0 14.4c-4.6 -4.4 -4.6 -10 0 -14.4Z"/></g>')
        s.add(s.text(39, 26, label, 14.5, "ink", "b"))
        s.save(f"links/{slug}")


if __name__ == "__main__":
    for t in ("dark", "light"):
        hero(t)
        for slug, title, lines, st, art, desc in PROJECTS:
            card(slug, t, title, lines, st, art, desc, linked=slug != "workshop")
        stack(t)
        loop(t)
        footer(t)
        buttons(t)
