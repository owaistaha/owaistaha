"""Tiny SVG toolkit for this profile. Standard library only.

GitHub shows README images in a sandbox: no JavaScript, no web fonts, no
external files. So text is drawn as vector outlines (Geist, SIL OFL) and all
motion is CSS or SMIL inside the SVG. Every animation rests in its finished
state, so `prefers-reduced-motion` simply shows the finished picture.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ATLAS = json.loads((ROOT / "scripts/data/glyphs.json").read_text("utf-8"))

THEMES = {
    "dark": dict(
        bg="#0b0c11", bg2="#11131b", raise_="#171a24", line="#262a37", ink="#f2f3f7",
        soft="#a6abbd", faint="#7b8196", ghost="#2c3040",
        violet="#9d8cff", blue="#5b9bff", cyan="#4fd8e6", bad="#ff8095",
        cells=["#1a1d28", "#33307a", "#5a50c8", "#5b9bff", "#4fd8e6"],
    ),
    "light": dict(
        bg="#fbfbfd", bg2="#f3f4f8", raise_="#ffffff", line="#dcdfe8", ink="#11131a",
        soft="#4c5266", faint="#666c80", ghost="#d3d7e2",
        violet="#6a55e0", blue="#2467d6", cyan="#0b8798", bad="#c8304c",
        cells=["#e9ebf1", "#cfc8fb", "#9d8cf5", "#4f7fe6", "#0f9bb0"],
    ),
}


def n(v):
    """Compact number."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def advances(s, font="r", track=0.0):
    """x position of every character in em/1000, plus the total width."""
    f = ATLAS["fonts"][font]
    xs, x = [], 0
    for i, c in enumerate(s):
        if i:
            x += f["kern"].get(s[i - 1] + c, 0)
        xs.append(x)
        x += f["glyphs"][c][0] + track * 1000
    return xs, x


def width(s, size, font="r", track=0.0):
    return advances(s, font, track)[1] * size / 1000


class Svg:
    def __init__(self, w, h, theme, title, desc=""):
        self.w, self.h, self.name, self.c = w, h, theme, THEMES[theme]
        self.title, self.desc = title, desc
        self.gap = 0        # transparent space below, so stacked cards do not touch
        self.start = 0      # seconds into the loop at which a visitor first sees it
        self.body, self.styles, self.defs, self.used = [], [], [], {}

    def add(self, *parts):
        self.body.extend(parts)

    def css(self, s):
        self.styles.append(s)

    def text(self, x, y, s, size, fill, font="r", anchor="start", track=0.0, attrs=""):
        """Text as outlines. `fill` is a theme key or any colour."""
        xs, w = advances(s, font, track)
        k = size / 1000
        x -= {"start": 0, "middle": w * k / 2, "end": w * k}[anchor]
        uses = []
        for c, gx in zip(s, xs):
            if c == " ":
                continue
            gid = self.used.setdefault((font, c), f"g{len(self.used)}")
            uses.append(f'<use href="#{gid}" x="{n(gx)}"/>')
        fill = self.c.get(fill, fill)
        return (f'<g fill="{fill}" transform="translate({n(x)} {n(y)}) scale({k:.5g} -{k:.5g})" {attrs}>'
                + "".join(uses) + "</g>")

    def icon(self, name, x, y, size, fill, attrs=""):
        box, d = ATLAS["icons"][name]
        return (f'<path fill="{self.c.get(fill, fill)}" transform="translate({n(x)} {n(y)}) '
                f'scale({size / box:.5g})" {attrs} d="{d}"/>')

    def panel(self, inset=0.5, r=14, fill="bg"):
        return (f'<rect x="{inset}" y="{inset}" width="{n(self.w - 2 * inset)}" height="{n(self.h - 2 * inset)}" '
                f'rx="{r}" fill="{self.c.get(fill, fill)}" stroke="{self.c["line"]}"/>')

    def trace(self, seconds=9, r=14, share=16, delay=0):
        """A light that travels around the panel border."""
        self.defs.append(
            f'<linearGradient id="tr" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{self.w}" y2="{self.h}">'
            f'<stop stop-color="{self.c["violet"]}"/><stop offset=".5" stop-color="{self.c["blue"]}"/>'
            f'<stop offset="1" stop-color="{self.c["cyan"]}"/></linearGradient>')
        self.css(f".tr{{stroke-dasharray:{share} {100 - share};animation:tr {seconds}s linear {delay}s infinite}}"
                 "@keyframes tr{to{stroke-dashoffset:-100}}")
        return (f'<rect class="tr" x=".75" y=".75" width="{self.w - 1.5}" height="{self.h - 1.5}" rx="{r}" '
                f'fill="none" stroke="url(#tr)" stroke-width="1.5" pathLength="100"/>')

    def render(self):
        glyphs = "".join(f'<path id="{gid}" d="{ATLAS["fonts"][f]["glyphs"][c][1]}"/>'
                         for (f, c), gid in self.used.items())
        if self.start:
            self.css(f"[class]{{animation-delay:-{self.start}s}}.vc *{{animation-delay:-{self.start}s}}")
        still = "@media(prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}.still{display:inline!important}}"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h + self.gap}" '
                f'viewBox="0 0 {self.w} {self.h + self.gap}" role="img" aria-label="{escape(self.title, True)}">'
                f"<title>{escape(self.title)}</title>"
                + (f"<desc>{escape(self.desc)}</desc>" if self.desc else "")
                + f"<style>.still{{display:none}}{''.join(self.styles)}{still}</style>"
                + f"<defs>{''.join(self.defs)}{glyphs}</defs>"
                + "".join(self.body) + "</svg>\n")

    def save(self, name):
        path = ASSETS / f"{name}-{self.name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        out = self.render()
        if not path.exists() or path.read_text("utf-8") != out:
            path.write_text(out, "utf-8")
        return path


def keyframes(name, frames):
    """frames: [(percent, css)] -> @keyframes rule, merging nothing, sorted."""
    return f"@keyframes {name}{{" + "".join(f"{n(p)}%{{{c}}}" for p, c in frames) + "}"
