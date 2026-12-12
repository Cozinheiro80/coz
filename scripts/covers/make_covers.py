#!/usr/bin/env python3
"""Generate the hand-drawn "sketchnote" cover SVGs of the AI in Everyday Life saga.

Style: cream paper, italic serif title with a yellow highlighter swoosh, doodle
shapes with a slight wobble, pastel blobs, handwritten labels, three pills at the
bottom. All text is converted to outlines, so the SVG renders identically
everywhere (including inside an <img> tag, where web fonts cannot load).

Usage (needs fontTools):  python make_covers.py [slug-prefix ...]
Fonts (Crimson Pro, Patrick Hand, SIL Open Font License) are downloaded on first
run into ./fonts (git-ignored).
"""
import math
import sys
import urllib.request
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "public" / "articles"
FONTS = HERE / "fonts"
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_FILES = {
    "PatrickHand-Regular.ttf": BASE + "patrickhand/PatrickHand-Regular.ttf",
    "CrimsonPro-Italic.ttf": BASE + "crimsonpro/CrimsonPro-Italic%5Bwght%5D.ttf",
}

# Palette (taken from the reference drawing)
PAPER = "#FAF7F0"
NAVY = "#1F2A5C"
GREY = "#7A86A8"
RED = "#C0392B"
GREEN = "#3A8F2E"
ORANGE = "#B7791F"
ARROW = "#4A6FB5"
BLUE = "#C9DDF5"
YELLOW = "#FDE7A0"
GREENBG = "#CDEBC4"
PINK = "#F8CACA"


def ensure_fonts():
    FONTS.mkdir(exist_ok=True)
    for name, url in FONT_FILES.items():
        target = FONTS / name
        if not target.exists():
            print("downloading", name)
            urllib.request.urlretrieve(url, target)


class Font:
    def __init__(self, path, wght=None):
        f = TTFont(path)
        if wght and "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": wght})
        self.gs = f.getGlyphSet()
        self.cmap = f.getBestCmap()
        self.upm = f["head"].unitsPerEm
        self.hmtx = f["hmtx"]

    def width(self, s, size):
        return sum(self.hmtx[self.cmap[ord(c)]][0] for c in s) * size / self.upm

    def path(self, s, size, x, y, anchor="start", fill=NAVY, bold=0.0):
        w = self.width(s, size)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        k = size / self.upm
        pen = SVGPathPen(self.gs, ntos=lambda v: f"{v:.1f}")
        cx = x0
        for ch in s:
            g = self.cmap[ord(ch)]
            self.gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
            cx += self.hmtx[g][0] * k
        stroke = f' stroke="{fill}" stroke-width="{bold}" stroke-linejoin="round"' if bold else ""
        return f'<path d="{pen.getCommands()}" fill="{fill}"{stroke}/>'


class Canvas:
    def __init__(self):
        self.shapes, self.texts = [], []
        self.hand = Font(FONTS / "PatrickHand-Regular.ttf")
        self.serif = Font(FONTS / "CrimsonPro-Italic.ttf", wght=600)

    # ---- text -------------------------------------------------------------
    def label(self, s, x, y, size=28, fill=NAVY, anchor="middle", bold=0.0):
        self.texts.append(self.hand.path(s, size, x, y, anchor, fill, bold))

    def title(self, lines):
        y = 112
        for i, line in enumerate(lines):
            self.texts.append(self.serif.path(line, 62, 100, y + i * 70))
        w = self.serif.width(lines[-1], 62)
        yl = y + (len(lines) - 1) * 70
        self.shapes.append(
            f'<path d="M96,{yl - 14} L{104 + w},{yl - 20}" stroke="#FFE08A" stroke-width="34" '
            f'stroke-linecap="round" opacity="0.85"/>'
        )
        self.shapes.append(
            f'<path d="M100,{yl + 16} Q{100 + w / 2},{yl + 9} {104 + w},{yl + 12}" stroke="#F0B429" '
            f'stroke-width="3.5" stroke-linecap="round" fill="none"/>'
        )

    def part(self, n):
        self.label(f"AI in everyday life  ·  part {n}", 1500, 70, 28, GREY, "end")

    # ---- shapes -----------------------------------------------------------
    def blob(self, x, y, w, h, color, r=40, op=0.95):
        self.shapes.append(
            f'<rect x="{x - 8}" y="{y - 6}" width="{w + 16}" height="{h + 14}" rx="{r}" fill="{color}" opacity="{op}" filter="url(#rough)"/>'
        )

    def rect(self, x, y, w, h, r=18, fill="#FFFFFF", stroke=NAVY, sw=4.5, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.shapes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
        )

    def circle(self, x, y, r, fill="#FFFFFF", stroke=NAVY, sw=4.5):
        self.shapes.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def line(self, x1, y1, x2, y2, color=NAVY, sw=4.5):
        self.shapes.append(
            f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'
        )

    def poly(self, d, color=NAVY, sw=4.5, fill="none"):
        self.shapes.append(
            f'<path d="{d}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" fill="{fill}"/>'
        )

    def arrow(self, x1, y1, x2, y2, color=ARROW, bend=-22, sw=5):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + bend
        ang = math.atan2(y2 - my, x2 - mx)
        p1 = (x2 - 20 * math.cos(ang - 0.5), y2 - 20 * math.sin(ang - 0.5))
        p2 = (x2 - 20 * math.cos(ang + 0.5), y2 - 20 * math.sin(ang + 0.5))
        self.poly(f"M{x1},{y1} Q{mx},{my} {x2},{y2}", color, sw)
        self.poly(f"M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f}", color, sw)

    def pill(self, cx, cy, text, fill, size=30, h=64, w=None):
        w = w or self.hand.width(text, size) + 70
        self.blob(cx - w / 2, cy - h / 2, w, h, fill, r=h / 2 + 6, op=0.9)
        self.rect(cx - w / 2, cy - h / 2, w, h, r=h / 2 - 8, fill=fill, sw=4)
        self.label(text, cx, cy + size * 0.33, size)
        return w

    def pills(self, texts, y=796):
        fills = [BLUE, YELLOW, GREENBG]
        sizes = [self.hand.width(t, 30) + 70 for t in texts]
        gap, total = 34, sum(sizes) + 34 * (len(texts) - 1)
        x = 800 - total / 2
        for t, w, f in zip(texts, sizes, fills):
            self.pill(x + w / 2, y, t, f)
            x += w + gap

    def card_text(self, cx, title, subs, sub_color, y=640):
        self.label(title, cx, y, 38, NAVY, bold=0.9)
        for i, s in enumerate(subs):
            self.label(s, cx, y + 40 + i * 31, 26, sub_color)

    # ---- icons ------------------------------------------------------------
    def robot(self, cx, cy):
        self.blob(cx - 112, cy - 135, 224, 270, BLUE, r=60)
        self.line(cx, cy - 98, cx, cy - 66)
        self.circle(cx, cy - 104, 9, "#F5A623", sw=3.5)
        self.line(cx - 62, cy + 50, cx - 100, cy + 108)
        self.line(cx + 62, cy + 50, cx + 100, cy + 108)
        self.rect(cx - 96, cy - 40, 16, 44, r=6, sw=4)
        self.rect(cx + 80, cy - 40, 16, 44, r=6, sw=4)
        self.rect(cx - 80, cy - 66, 160, 108, r=28, sw=5)
        self.circle(cx - 32, cy - 20, 9, NAVY, NAVY, 1)
        self.circle(cx + 32, cy - 20, 9, NAVY, NAVY, 1)
        self.poly(f"M{cx - 30},{cy + 8} Q{cx},{cy + 26} {cx + 30},{cy + 8}", NAVY, 4)
        self.rect(cx - 62, cy + 46, 124, 72, r=14, sw=5)
        self.circle(cx, cy + 82, 7, "#FFFFFF", NAVY, 3.5)

    def paper(self, cx, cy, w=190, h=240, lines=3, stack=False, tint=YELLOW):
        x, y = cx - w / 2, cy - h / 2
        self.blob(x - 12, y - 4, w + 24, h + 12, tint, r=36)
        if stack:
            self.rect(x + 22, y - 14, w, h, r=6, sw=4)
            self.rect(x + 11, y - 7, w, h, r=6, sw=4)
        self.rect(x, y, w, h, r=6, sw=5)
        self.poly(f"M{x + w - 44},{y} L{x + w},{y + 44} L{x + w - 44},{y + 44} Z", NAVY, 4, "#E8EDF7")
        for i in range(lines):
            self.line(x + 28, y + 80 + i * 38, x + w - 40 - (i % 2) * 30, y + 80 + i * 38, "#8E97B5", 5)

    def checkmark(self, cx, cy, s=1.0, color=GREEN, sw=9):
        self.poly(f"M{cx - 26 * s},{cy} L{cx - 7 * s},{cy + 22 * s} L{cx + 30 * s},{cy - 24 * s}", color, sw)

    def magnifier(self, cx, cy, r=36):
        self.line(cx + r * 0.7, cy + r * 0.7, cx + r * 1.9, cy + r * 1.9, NAVY, 13)
        self.circle(cx, cy, r, "#EAF3FF", NAVY, 6)

    def pencil(self, cx, cy):
        self.shapes.append(f'<g transform="translate({cx},{cy}) rotate(-38)">')
        self.rect(-70, -15, 110, 30, r=5, fill="#FFE08A", sw=4.5)
        self.shapes.append(
            f'<path d="M40,-15 L82,0 L40,15 Z" fill="#FAF1DD" stroke="{NAVY}" stroke-width="4.5" stroke-linejoin="round"/>'
        )
        self.rect(-92, -15, 24, 30, r=5, fill=PINK, sw=4.5)
        self.shapes.append("</g>")

    def person(self, cx, cy):
        self.blob(cx - 90, cy - 105, 180, 215, GREENBG, r=50)
        self.circle(cx, cy - 40, 38)
        self.poly(f"M{cx - 70},{cy + 90} Q{cx - 70},{cy + 10} {cx},{cy + 10} Q{cx + 70},{cy + 10} {cx + 70},{cy + 90} Z", NAVY, 5, "#FFFFFF")

    def svg(self):
        return (
            '<svg width="1600" height="900" viewBox="0 0 1600 900" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
            "  <defs>\n"
            '    <filter id="wobble" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.016" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>\n'
            '    <filter id="rough" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="11" xChannelSelector="R" yChannelSelector="G"/></filter>\n'
            "  </defs>\n"
            f'  <rect width="1600" height="900" fill="{PAPER}"/>\n'
            '  <g filter="url(#wobble)">\n    ' + "\n    ".join(self.shapes) + "\n  </g>\n"
            "  <g>\n    " + "\n    ".join(self.texts) + "\n  </g>\n</svg>\n"
        )


XS = (280, 800, 1320)  # centres of the three columns


def cover1():
    c = Canvas()
    c.part(1)
    c.title(["Treat the first answer as the beginning", "of the research, not the end."])
    # 1. your question
    c.blob(150, 340, 260, 230, YELLOW, r=50)
    c.rect(170, 345, 220, 135, r=28, sw=5)
    c.poly("M212,480 L226,516 L258,480", NAVY, 5, "#FFFFFF")
    c.label("?", 280, 455, 110, NAVY, bold=1.5)
    c.magnifier(345, 520, 30)
    c.card_text(XS[0], "your question", ["context, not", "keywords"], GREY)
    # 2. AI draft
    c.robot(XS[1], 440)
    c.card_text(XS[1], "AI answer", ["a draft,", "not a verdict"], ORANGE)
    # 3. follow-ups
    chips = ["The skeptic", "Time horizon", "Real cost", "Failure case", "Alternatives", "What I forgot to ask"]
    c.blob(1095, 325, 450, 250, GREENBG, r=50)
    fills = [BLUE, YELLOW, PINK, GREENBG, BLUE, YELLOW]
    for i, t in enumerate(chips):
        col, row = i % 2, i // 2
        x, y = 1110 + col * 215, 345 + row * 70
        c.rect(x, y, 205, 54, r=22, fill=fills[i], sw=3.5)
        c.label(t, x + 102, y + 35, 22 if len(t) > 14 else 25)
    c.card_text(XS[2], "your follow-ups", ["ask again,", "from a new angle"], GREEN)
    c.arrow(430, 450, 620, 450)
    c.arrow(960, 450, 1090, 450, GREEN)
    c.pills(["ask for the case against", "change the angle", "verify the key claims"])
    return c


def cover2():
    c = Canvas()
    c.part(2)
    c.title(["Decide what you mean first.", "Let AI help you say it. Never let it decide."])
    c.paper(XS[0], 440, 190, 240, lines=3)
    c.pencil(XS[0] + 35, 505)
    c.card_text(XS[0], "your intent", ["what you mean,", "in plain words"], GREY)
    c.robot(XS[1], 440)
    c.card_text(XS[1], "AI pass", ["one change at a time:", "shorter, clearer"], ORANGE)
    c.paper(XS[2], 440, 190, 240, lines=3, tint=GREENBG)
    c.checkmark(XS[2], 520, 1.3)
    c.card_text(XS[2], "your edit", ["read aloud, check", "every detail"], GREEN)
    c.arrow(410, 450, 640, 450)
    c.arrow(940, 450, 1170, 450, GREEN)
    c.pills(["intent first", "one change at a time", "keep the hard ones"])
    return c


def cover3():
    c = Canvas()
    c.part(3)
    c.title(["Let AI show you where to look.", "Do the looking yourself where it counts."])
    c.paper(XS[0], 450, 190, 240, lines=3, stack=True, tint=PINK)
    c.label("40 pages", XS[0] - 5, 398, 30, RED, bold=0.5)
    c.card_text(XS[0], "the document", ["footnotes, annexes,", "exceptions"], GREY)
    c.robot(XS[1], 440)
    c.card_text(XS[1], "AI map", ["claims, with page", "and exact quote"], ORANGE)
    c.paper(XS[2] - 15, 435, 190, 240, lines=3, tint=GREENBG)
    c.magnifier(XS[2] + 20, 470, 42)
    c.checkmark(XS[2] - 18, 405, 0.9)
    c.card_text(XS[2], "your check", ["open the source,", "read what counts"], GREEN)
    c.arrow(430, 450, 640, 450)
    c.arrow(940, 450, 1170, 450, GREEN)
    c.pills(["map before summary", "exact quotes", "open the source"])
    return c


def cover4():
    c = Canvas()
    c.part(4)
    c.title(["If you cannot do it without the AI,", "you have not learned it yet."])
    steps = [
        (120, 570, "Map", "what to learn, in order", BLUE),
        (470, 505, "Explain", "ideas and examples", YELLOW),
        (820, 440, "Test me", "questions, no peeking", PINK),
        (1170, 375, "Do it alone", "no AI, no notes", GREENBG),
    ]
    for x, top, name, sub, fill in steps:
        h = 700 - top
        c.blob(x, top, 330, h, fill, r=30)
        c.rect(x, top, 330, h, r=22, fill=fill, sw=5)
        c.label(name, x + 165, top + 54, 40, NAVY, bold=0.9)
        c.label(sub, x + 165, top + 92, 26, ORANGE if name == "Explain" else GREY)
    # warning tag on step 2
    c.rect(500, 380, 270, 76, r=22, fill="#FFF3C4", stroke="#E0A526", sw=3.5, dash="10 8")
    c.label("feeling clear", 635, 412, 27, RED)
    c.label("isn't learning", 635, 443, 27, RED)
    c.arrow(635, 462, 635, 500, RED, bend=0, sw=4)
    # flag on the top step
    c.line(1470, 375, 1470, 311, NAVY, 5)
    c.poly("M1470,311 L1414,331 L1470,351 Z", GREEN, 4.5, "#A7E09B")
    c.pills(["hints, not solutions", "quiz me, no peeking", "blank-page test"])
    return c


def cover5():
    c = Canvas()
    c.part(5)
    c.title(["Ask the AI to argue against you,", "then decide yourself."])
    roles = [
        ("Pre-mortem", "it failed: why?", BLUE),
        ("Devil's advocate", "the best case against", PINK),
        ("What I don't know", "questions to ask first", YELLOW),
    ]
    for i, (name, sub, fill) in enumerate(roles):
        y = 318 + i * 128
        c.blob(100, y, 400, 100, fill, r=34)
        c.rect(100, y, 400, 100, r=22, fill=fill, sw=4.5)
        c.label(name, 300, y + 46, 36, NAVY, bold=0.8)
        c.label(sub, 300, y + 80, 25, GREY)
        c.arrow(510, y + 50, 655, 480, ARROW, bend=0, sw=4)
    c.robot(790, 440)
    c.card_text(790, "AI sparring partner", ["it pushes back,", "it does not choose"], ORANGE)
    c.arrow(920, 470, 1060, 470, GREEN, bend=-14)
    c.person(1250, 440)
    c.checkmark(1340, 380, 0.9)
    c.label("I choose", 1250, 600, 38, NAVY, bold=0.9)
    c.label("and I own the result", 1250, 640, 26, GREEN)
    c.pills(["write the decision first", "argue both sides", "check the facts"])
    return c


COVERS = {
    "ai-in-everyday-life-1-searching": cover1,
    "ai-in-everyday-life-2-writing": cover2,
    "ai-in-everyday-life-3-reading": cover3,
    "ai-in-everyday-life-4-learning": cover4,
    "ai-in-everyday-life-5-deciding": cover5,
}

if __name__ == "__main__":
    ensure_fonts()
    wanted = sys.argv[1:]
    for slug, fn in COVERS.items():
        if wanted and not any(slug.startswith(w) for w in wanted):
            continue
        (OUT / f"{slug}.svg").write_text(fn().svg(), encoding="utf-8")
        print("wrote", OUT / f"{slug}.svg")
