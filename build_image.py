#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026.

Own PIL generator for the make.fun bounty
"Sum up 28 November's world news in one image".
Every story was re-verified against 2+ independent sources
and dated to Saturday 28 November 2026 before drawing.

Run:  python3 build_image.py   -> writes entry.png next to this file.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# --- palette ---------------------------------------------------------------
PAPER = (246, 241, 229)      # warm newsprint cream
NAVY = (22, 35, 63)          # masthead + kicker bars
NAVY_SOFT = (43, 58, 92)
GOLD = (201, 162, 39)        # masthead rule + accents
RED = (158, 32, 32)          # lead kicker + footer label
INK = (28, 28, 28)           # headline text
BODY = (58, 58, 58)          # body text
PANEL = (255, 255, 255)      # panel fill
BORDER = (120, 120, 110)     # panel outline
SKY_NIGHT = (16, 24, 46)     # drone-scene sky

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text, truncating to max_lines with an ellipsis if needed."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    while lines and draw.textlength(lines[-1] + " …", font=fnt) > max_w:
        lines[-1] = lines[-1].rsplit(" ", 1)[0]
    lines[-1] += " …"
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# --- scene painters (all coordinates relative to the panel width) ----------

def scene_ballot(d, x, y, w, h):
    """Lead scene: ballot box, ballot paper with a check, rising sun."""
    sun_r = min(52, h // 3)
    d.ellipse([x + w - 2 * sun_r - 8, y + 6,
               x + w - 8, y + 6 + 2 * sun_r], fill=(196, 52, 40))
    box_w = int(w * 0.62)
    d.rectangle([x + 10, y + h * 0.42, x + 10 + box_w, y + h - 8],
                fill=NAVY)
    d.rectangle([x + 10, y + h * 0.42, x + 10 + box_w, y + h * 0.42 + 12],
                fill=NAVY_SOFT)
    pw, ph = 64, 84
    px, py = x + 10 + box_w // 2 - pw // 2, y + h * 0.42 - ph + 6
    d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255),
                outline=INK, width=2)
    d.line([px + 12, py + 52, px + 26, py + 68, px + 52, py + 26],
           fill=(34, 139, 34), width=6)
    d.text((x + 24, y + h - 44), "VOTE", font=SANS_B(20),
           fill=(255, 255, 255))


def scene_school(d, x, y, w, h):
    """School building with a cracked wall and dust cloud."""
    d.rectangle([x + 6, y + h * 0.38, x + w - 6, y + h - 4],
                fill=(214, 196, 160))
    d.polygon([(x + 2, y + h * 0.40), (x + w // 2, y + 4),
               (x + w - 2, y + h * 0.40)], fill=RED)
    for i in range(3):
        wx = x + int(w * (0.10 + 0.26 * i))
        d.rectangle([wx, y + h * 0.52, wx + int(w * 0.16), y + h * 0.72],
                    fill=(90, 120, 150))
    d.line([x + w * 0.78, y + h * 0.44, x + w * 0.84, y + h * 0.62,
            x + w * 0.78, y + h * 0.80, x + w * 0.86, y + h - 6],
           fill=(90, 60, 40), width=3)
    d.ellipse([x + 4, y + h - 22, x + int(w * 0.34), y + h - 4],
              fill=(200, 190, 175))
    d.ellipse([x + int(w * 0.24), y + h - 28, x + int(w * 0.54), y + h - 8],
              fill=(210, 200, 185))


def scene_wedding(d, x, y, w, h):
    """Two gold rings over village huts."""
    for i in range(3):
        hx = x + int(w * (0.04 + 0.24 * i))
        hw = int(w * 0.18)
        d.polygon([(hx, y + h * 0.62), (hx + hw // 2, y + h * 0.34),
                   (hx + hw, y + h * 0.62)],
                  fill=(120, 80, 50) if i != 1 else (150, 100, 60))
        d.rectangle([hx + 2, y + h * 0.62, hx + hw - 2, y + h - 4],
                    fill=(190, 160, 120))
    r = int(h * 0.26)
    cx, cy = x + int(w * 0.82), y + int(h * 0.30)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=5)
    d.ellipse([cx - r + 14, cy - r + 12, cx + r + 14, cy + r + 12],
              outline=GOLD, width=5)


def scene_drones(d, x, y, w, h):
    """Night sky, searchlights and three drone silhouettes."""
    d.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    for fx, fy in ((0.08, 0.14), (0.30, 0.30), (0.55, 0.10),
                   (0.85, 0.24), (0.95, 0.08)):
        sx, sy = x + int(w * fx), y + int(h * fy)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.polygon([(x + int(w * 0.08), y + h), (x + int(w * 0.38), y + 4),
               (x + int(w * 0.48), y + 4), (x + int(w * 0.26), y + h)],
              fill=(60, 70, 110))
    d.polygon([(x + int(w * 0.74), y + h), (x + int(w * 0.60), y + 8),
               (x + int(w * 0.68), y + 8), (x + int(w * 0.90), y + h)],
              fill=(60, 70, 110))
    for fx, fy in ((0.22, 0.45), (0.55, 0.62), (0.82, 0.38)):
        dx, dy = x + int(w * fx), y + int(h * fy)
        d.ellipse([dx - 12, dy - 6, dx + 12, dy + 6], fill=(200, 200, 210))
        d.line([dx - 22, dy - 8, dx - 22, dy + 8], fill=(200, 200, 210),
               width=2)
        d.line([dx + 22, dy - 8, dx + 22, dy + 8], fill=(200, 200, 210),
               width=2)
        d.line([dx, dy + 6, dx, dy + 16], fill=(200, 200, 210), width=2)
        d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(255, 90, 60))


def scene_oil(d, x, y, w, h):
    """Refinery towers with flame and smoke."""
    for fx, fw, fh in ((0.06, 0.16, 0.62), (0.28, 0.13, 0.78),
                       (0.46, 0.16, 0.52)):
        tx = x + int(w * fx)
        d.rectangle([tx, y + h * (1 - fh), tx + int(w * fw), y + h - 4],
                    fill=(110, 110, 110))
    tx = x + int(w * 0.28)
    d.polygon([(tx, y + h * 0.22), (tx + int(w * 0.065), y + 2),
               (tx + int(w * 0.13), y + h * 0.22)], fill=(80, 80, 80))
    fx = x + int(w * 0.72)
    d.polygon([(fx, y + h * 0.62), (fx + 18, y + h * 0.18),
               (fx + 36, y + h * 0.62)], fill=(240, 120, 20))
    d.polygon([(fx + 9, y + h * 0.62), (fx + 18, y + h * 0.36),
               (fx + 27, y + h * 0.62)], fill=(250, 200, 40))
    for fx2, fy, r in ((0.14, 0.10, 9), (0.35, 0.02, 11), (0.54, 0.08, 8)):
        sx, sy = x + int(w * fx2), y + int(h * fy)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(190, 190, 190))


def scene_shield(d, x, y, w, h):
    """City skyline, missile arc and an interceptor burst."""
    base = y + h - 4
    for fx, fw, fh in ((0.03, 0.15, 0.42), (0.20, 0.12, 0.60),
                       (0.34, 0.14, 0.36), (0.50, 0.12, 0.52)):
        bx = x + int(w * fx)
        d.rectangle([bx, base - int(h * fh), bx + int(w * fw), base],
                    fill=(70, 80, 105))
    d.arc([x + int(w * 0.10), y - int(h * 0.35), x + int(w * 0.98),
           y + h + 10], 200, 330, fill=(200, 60, 40), width=3)
    mx, my = x + int(w * 0.86), y + int(h * 0.22)
    d.polygon([(mx, my), (mx + 26, my + 8), (mx, my + 16)],
              fill=(200, 60, 40))
    bx, by = x + int(w * 0.72), y + int(h * 0.42)
    for ang in range(0, 360, 45):
        ex = bx + int(20 * math.cos(math.radians(ang)))
        ey = by + int(20 * math.sin(math.radians(ang)))
        d.line([bx, by, ex, ey], fill=GOLD, width=3)
    d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=GOLD)


def scene_laptop(d, x, y, w, h):
    """Laptop with a warning triangle and an OFFLINE tag."""
    lx = x + int(w * 0.06)
    lw = int(w * 0.56)
    d.rectangle([lx, y + 12, lx + lw, y + h - 20], fill=(40, 50, 70))
    d.rectangle([lx + 8, y + 20, lx + lw - 8, y + h - 28],
                fill=(180, 210, 225))
    d.polygon([(lx - 8, y + h - 16), (lx + lw + 8, y + h - 16),
               (lx + lw + 16, y + h - 4), (lx - 16, y + h - 4)],
              fill=(60, 70, 90))
    cx, cy = lx + lw // 2, y + h // 2 - 4
    d.polygon([(cx, cy - 24), (cx + 24, cy + 16), (cx - 24, cy + 16)],
              fill=(230, 180, 30), outline=(150, 100, 10), width=2)
    d.text((cx - 4, cy - 12), "!", font=SANS_B(19), fill=(120, 60, 0))
    tag_w = 76
    d.rectangle([x + w - tag_w - 4, y + 6, x + w - 4, y + 28], fill=RED)
    d.text((x + w - tag_w + 2, y + 9), "OFFLINE", font=SANS_B(12),
           fill=(255, 255, 255))


def scene_victoria(d, x, y, w, h):
    """Rough outline of Victoria with a ballot box and a check."""
    d.polygon([(x + int(w * 0.03), y + int(h * 0.22)),
               (x + int(w * 0.55), y + int(h * 0.08)),
               (x + int(w * 0.60), y + int(h * 0.42)),
               (x + int(w * 0.50), y + int(h * 0.92)),
               (x + int(w * 0.10), y + int(h * 0.86))],
              outline=NAVY, width=3)
    mx, my = x + int(w * 0.22), y + int(h * 0.38)
    d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=RED)
    d.text((mx + 8, my - 7), "MELBOURNE", font=SANS_B(11), fill=INK)
    bx0, bx1 = x + int(w * 0.68), x + w - 6
    d.rectangle([bx0, y + int(h * 0.34), bx1, y + h - 8], fill=NAVY)
    d.rectangle([bx0, y + int(h * 0.34), bx1, y + int(h * 0.34) + 10],
                fill=NAVY_SOFT)
    d.line([bx0 + 10, y + int(h * 0.66), bx0 + 22, y + int(h * 0.78),
            bx0 + 52, y + int(h * 0.44)], fill=(34, 139, 34), width=5)


# --- stories ---------------------------------------------------------------

STORIES = [
    dict(kicker="ELECTIONS  ·  TAIWAN", accent=RED, lead=True,
         scene=scene_ballot,
         headline="Chiang re-elected in Taipei as DPP doubles its local wins",
         body=("KMT's Chiang Wan-an beats Puma Shen 53.7% to 45.7% to keep "
               "Taipei. The DPP flips Taichung and five more areas, doubling "
               "its local posts to 10 of 22. Voters also back restarting "
               "nuclear power.")),
    dict(kicker="AFGHANISTAN", accent=NAVY, scene=scene_school,
         headline="School blast kills 10, wounds 110",
         body=("Most victims are children. Officials blame explosives stored "
               "at a nearby mine depot. The toll is disputed.")),
    dict(kicker="MYANMAR", accent=NAVY, scene=scene_wedding,
         headline="Airstrike on a wedding kills 21",
         body=("A junta jet hit a wedding in Moe Bye; 35 hurt. Nine died in "
               "Mrauk-U; 29 at a Magway school.")),
    dict(kicker="WAR IN UKRAINE", accent=NAVY, scene=scene_drones,
         headline="Russia says it downed 1,246 drones",
         body=("Moscow calls it a near-record attack; 400+ drones aimed at "
               "the capital. Nine killed across Ukraine.")),
    dict(kicker="WAR IN UKRAINE", accent=NAVY, scene=scene_oil,
         headline="Kyiv hits three Russian oil sites",
         body=("A hub near Samara, a station in Bashkortostan and a refinery "
               "were hit overnight; fires reported.")),
    dict(kicker="MIDDLE EAST", accent=NAVY, scene=scene_shield,
         headline="Missile aimed at Riyadh shot down",
         body=("Saudi defences shot down a cruise missile overnight, the "
               "second in two days. The Houthis claim airport and energy "
               "hits.")),
    dict(kicker="BRITAIN", accent=NAVY, scene=scene_laptop,
         headline="Benefits and pension sites hacked",
         body=("The DWP confirms a deliberate attack on Saturday. Portals "
               "are still offline, payments continue, and officials see no "
               "sign of stolen data.")),
    dict(kicker="AUSTRALIA", accent=NAVY, scene=scene_victoria,
         headline="Labor loses Victoria after 12 years",
         body=("The Coalition wins a majority. Jess Wilson, 36, is the first "
               "woman elected premier in her own right. Ben Carroll loses "
               "his seat.")),
]

FOOTER_ITEMS = [
    "World court rejects Argentina's bid to halt Falklands oil drilling, 18–3",
    "Spain votes Sunday as conservatives lead the polls",
    "Student protests turn violent in Tirana on Independence Day",
]


# --- layout ----------------------------------------------------------------

def draw_panel(d, box, story, head_size, body_size, max_body_lines):
    """Draw one story panel; text never overlaps the scene.

    The scene only gets the space left after kicker + headline + body,
    and is skipped entirely if less than 48 px remain.
    """
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=BORDER, width=1)
    lead = story.get("lead", False)
    d.rectangle([x0, y0, x1, y0 + 28], fill=story["accent"])
    d.text((x0 + 10, y0 + 6), story["kicker"], font=SANS_B(14),
           fill=(255, 255, 255))
    pad = 14
    # headline: shrink until it fits in two lines
    size = head_size
    hf = SERIF_B(size)
    hlines = wrap(d, story["headline"], hf, w - 2 * pad)
    while len(hlines) > 2 and size > 18:
        size -= 2
        hf = SERIF_B(size)
        hlines = wrap(d, story["headline"], hf, w - 2 * pad)
    hlead = size + 6
    y = draw_text_block(d, x0 + pad, y0 + 36, hlines, hf, INK, hlead)
    # body
    bf = SANS(body_size)
    blines = fit_lines(d, story["body"], bf, w - 2 * pad, max_body_lines)
    y = draw_text_block(d, x0 + pad, y + 6, blines, bf, BODY, body_size + 4)
    # scene in the remaining space
    scene_top = y + 6
    scene_h = y1 - 8 - scene_top
    if scene_h >= 48:
        story["scene"](d, x0 + pad, scene_top, w - 2 * pad, scene_h)


def draw_lead(d, box, story):
    """Full-width lead panel: text on the left, scene on the right."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=BORDER, width=1)
    d.rectangle([x0, y0, x1, y0 + 28], fill=story["accent"])
    d.text((x0 + 10, y0 + 6), story["kicker"], font=SANS_B(14),
           fill=(255, 255, 255))
    text_w = int(w * 0.62)
    pad = 14
    hf = SERIF_B(34)
    hlines = wrap(d, story["headline"], hf, text_w - 2 * pad)
    y = draw_text_block(d, x0 + pad, y0 + 38, hlines, hf, INK, 40)
    bf = SANS(17)
    blines = wrap(d, story["body"], bf, text_w - 2 * pad)
    draw_text_block(d, x0 + pad, y + 8, blines, bf, BODY, 22)
    scene_x = x0 + text_w + 10
    story["scene"](d, scene_x, y0 + 44, x1 - 10 - scene_x, y1 - y0 - 58)


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=SERIF_B(52),
           fill=(255, 255, 255))
    d.text((24, 78), "SATURDAY  ·  28 NOVEMBER 2026",
           font=SANS_B(19), fill=GOLD)
    right = "8 STORIES · ONE DAY"
    d.text((W - 24 - d.textlength(right, font=SANS_B(19)), 78), right,
           font=SANS_B(19), fill=(255, 255, 255))

    # lead: full width
    draw_lead(d, (24, 132, 1000, 372), STORIES[0])

    # row 2: four panels (Kunar, Myanmar, drones, oil)
    row2 = [(24, 388, 256, 648), (272, 388, 504, 648),
            (520, 388, 752, 648), (768, 388, 1000, 648)]
    for box, story in zip(row2, STORIES[1:5]):
        draw_panel(d, box, story, head_size=21, body_size=13,
                   max_body_lines=4)

    # row 3: three panels (Riyadh, DWP, Victoria)
    row3 = [(24, 664, 338, 924), (355, 664, 669, 924),
            (686, 664, 1000, 924)]
    for box, story in zip(row3, STORIES[5:8]):
        draw_panel(d, box, story, head_size=24, body_size=14,
                   max_body_lines=4)

    # footer strip
    d.rectangle([24, 940, 1000, 984], fill=(255, 255, 255),
                outline=BORDER, width=1)
    d.rectangle([24, 940, 150, 984], fill=RED)
    d.text((36, 952), "ALSO TODAY", font=SANS_B(15), fill=(255, 255, 255))
    footer = "  •  ".join(FOOTER_ITEMS)
    flines = wrap(d, footer, SANS(14), 1000 - 150 - 24 - 12)
    draw_text_block(d, 162, 946, flines, SANS(14), INK, 18)

    # credit line
    d.text((24, 992),
           "Drawn from Saturday's reporting — Reuters · AP · AFP · BBC · "
           "Ukrinform · PA",
           font=SANS(12), fill=BODY)

    img.save(path, "PNG", optimize=True)
    return img


if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    build(out)
    print("wrote", out)
