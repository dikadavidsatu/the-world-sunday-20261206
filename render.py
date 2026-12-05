#!/usr/bin/env python3
"""Compose THE WORLD front page for Sunday 6 December 2026.

Every story below was reported by the named source on 5 December 2026
and was still developing into Sunday 6 December (UTC); the Gambia count
and Israel's coalition deadline fall on the Sunday itself.  The page
says so on every card instead of back-dating anything.  Drawing is
plain Pillow shapes and type, seeded so two runs are byte-identical.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (22, 20, 18)
RED = (178, 32, 44)
NAVY = (24, 42, 74)
TEAL = (18, 104, 110)
OCHRE = (196, 132, 32)
GREY = (92, 86, 76)
F = "/usr/share/fonts/truetype/liberation/"
SERIF_B = F + "LiberationSerif-Bold.ttf"
SERIF = F + "LiberationSerif-Regular.ttf"
SERIF_I = F + "LiberationSerif-Italic.ttf"
SANS_B = F + "LiberationSans-Bold.ttf"
SANS = F + "LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(20261206)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, fnt, width, leading, fill=INK, max_lines=99):
    for line in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(y, text, fnt, fill=INK):
    d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)


def rule(y, x0=24, x1=1000, wdt=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)


def kicker(x, y, text, fill=RED):
    d.rectangle([x, y + 1, x + 9, y + 13], fill=fill)
    d.text((x + 15, y), text, font=font(SANS_B, 13), fill=fill)
    return y + 20


def source_line(x, y, text, width):
    rule(y, x, x + width, 1, (176, 166, 148))
    d.text((x, y + 5), text, font=font(SANS_B, 11.5), fill=NAVY)


def grain():
    for _ in range(17000):
        x, y = rng.randrange(W), rng.randrange(H)
        tone = rng.choice([(232, 222, 200), (238, 230, 212), (226, 214, 190)])
        d.point((x, y), fill=tone)


def halftone(x0, y0, x1, y1, colour, step=9):
    for yy in range(y0, y1, step):
        off = 4 if (yy // step) % 2 else 0
        for xx in range(x0 + off, x1, step):
            d.ellipse([xx, yy, xx + 2.4, yy + 2.4], fill=colour + (70,))


# ---------------------------------------------------------------- scenes
def scene_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 205, 160))
    d.ellipse([x + w - 78, y + 12, x + w - 34, y + 56], fill=(226, 158, 62))
    for i, (peak, tone) in enumerate([(0.30, (150, 104, 74)), (0.55, (118, 80, 60)),
                                      (0.82, (88, 62, 52))]):
        base = y + h
        d.polygon([(x + w * (peak - 0.34), base), (x + w * peak, y + 26 + i * 14),
                   (x + w * (peak + 0.34), base)], fill=tone)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(104, 74, 54))
    hx = x + 52  # mine headframe
    d.line([(hx, y + h - 24), (hx + 26, y + 44)], fill=INK, width=5)
    d.line([(hx + 52, y + h - 24), (hx + 26, y + 44)], fill=INK, width=5)
    d.line([(hx + 8, y + h - 58), (hx + 44, y + h - 58)], fill=INK, width=4)
    d.ellipse([hx + 17, y + 36, hx + 35, y + 54], outline=INK, width=4)
    for i in range(6):  # camp tents
        tx = x + 150 + i * 34
        d.polygon([(tx, y + h - 24), (tx + 14, y + h - 46), (tx + 28, y + h - 24)],
                  fill=(240, 234, 218), outline=INK)
    halftone(x + 4, y + 4, x + w - 4, y + 40, (196, 132, 32))


def scene_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 216, 228))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(30, 92, 128))
    for i in range(9):
        sx = x + 10 + i * (w // 9)
        d.arc([sx, y + h - 30, sx + 26, y + h - 12], 180, 360, fill=(240, 248, 250), width=2)
    jx, jy = x + w // 2, y + 26
    d.polygon([(jx - 58, jy + 16), (jx + 30, jy), (jx + 66, jy + 8), (jx + 30, jy + 18),
               (jx - 40, jy + 24)], fill=(70, 84, 98))
    d.polygon([(jx - 6, jy + 14), (jx - 34, jy + 34), (jx + 16, jy + 20)], fill=(52, 66, 80))
    d.polygon([(jx - 52, jy + 14), (jx - 66, jy - 6), (jx - 38, jy + 8)], fill=(52, 66, 80))
    d.ellipse([jx + 26, jy + 2, jx + 48, jy + 12], fill=(170, 214, 232))
    d.line([(jx - 58, jy + 18), (x + 18, y + h - 26)], fill=(250, 250, 248), width=3)
    d.ellipse([x + 30, y + h - 34, x + 74, y + h - 14], fill=(238, 150, 40), outline=INK)


def scene_tunnel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 62, 72))
    d.pieslice([x + 34, y + 8, x + w - 34, y + h + 58], 180, 360, fill=(24, 24, 28))
    d.rectangle([x + 34, y + h // 2, x + w - 34, y + h], fill=(24, 24, 28))
    for i in range(7):
        fx = x + 62 + i * 26 + rng.randrange(6)
        fh = 22 + rng.randrange(20)
        d.polygon([(fx, y + h - 8), (fx + 9, y + h - 8 - fh), (fx + 18, y + h - 8)],
                  fill=(232, 108, 32) if i % 2 else (246, 178, 54))
    for i in range(16):
        sx, sy = x + 40 + rng.randrange(w - 80), y + 8 + rng.randrange(26)
        d.ellipse([sx, sy, sx + 14, sy + 9], fill=(150, 150, 152, 120))


def scene_tents(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(172, 196, 208))
    for i in range(46):
        rx, ry = x + rng.randrange(w), y + rng.randrange(h - 26)
        d.line([(rx, ry), (rx - 4, ry + 11)], fill=(240, 248, 252), width=2)
    for i in range(5):
        tx = x + 14 + i * ((w - 28) // 5)
        d.polygon([(tx, y + h - 20), (tx + 24, y + h - 52), (tx + 48, y + h - 20)],
                  fill=(242, 238, 226), outline=INK)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(74, 118, 140))
    for i in range(8):
        sx = x + 8 + i * (w // 8)
        d.arc([sx, y + h - 27, sx + 28, y + h - 9], 180, 360, fill=(235, 246, 250), width=2)


def scene_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 34, 48))
    cx, cy = x + w // 2, y + h // 2
    d.rounded_rectangle([cx - 34, cy - 24, cx + 34, cy + 24], 6,
                        fill=(20, 120, 80), outline=(150, 230, 190), width=2)
    d.text((cx - 17, cy - 9), "AI", font=font(SANS_B, 19), fill=(235, 255, 244))
    for i in range(-2, 3):
        d.line([(cx + i * 14, cy - 24), (cx + i * 14, cy - 36)], fill=(190, 220, 205), width=3)
        d.line([(cx + i * 14, cy + 24), (cx + i * 14, cy + 36)], fill=(190, 220, 205), width=3)
    pts = [(x + 14, y + 16), (x + 70, y + 24), (x + 118, y + 18), (x + 168, y + 40),
           (x + 222, y + 34), (x + w - 16, y + h - 14)]
    d.line(pts, fill=(246, 96, 84), width=4)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 210, 120))


def scene_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 226))
    d.rounded_rectangle([x + w // 2 - 46, y + 26, x + w // 2 + 46, y + h - 10], 8,
                        fill=(120, 128, 134), outline=INK, width=3)
    d.rectangle([x + w // 2 - 30, y + 38, x + w // 2 + 30, y + 46], fill=INK)
    d.ellipse([x + w // 2 - 13, y + 6, x + w // 2 + 13, y + 32],
              fill=(214, 48, 60), outline=INK, width=2)
    for i, tone in enumerate([(214, 48, 60), (42, 110, 180), (42, 160, 90)]):
        bx = x + 34 + i * 34
        d.ellipse([bx, y + h - 34, bx + 24, y + h - 10], fill=tone, outline=INK, width=2)


def scene_wave(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 186))
    d.ellipse([x + w - 70, y + 8, x + w - 22, y + 56], fill=(238, 150, 44))
    for row, tone in enumerate([(238, 128, 52), (214, 84, 48), (176, 52, 52)]):
        pts = [(x + i * 16, y + 16 + row * 10 + (5 if i % 2 else -3))
               for i in range(w // 16 + 1)]
        d.line(pts, fill=tone, width=6)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(36, 104, 140))


def scene_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    d.polygon([(x + 30, y + 22), (x + w // 2, y + 4), (x + w - 30, y + 22)],
              fill=(120, 96, 70), outline=INK)
    for i in range(6):
        cx = x + 44 + i * ((w - 88) // 5)
        d.rectangle([cx - 7, y + 26, cx + 7, y + h - 14], fill=(248, 244, 232), outline=INK)
    d.rectangle([x + 24, y + h - 14, x + w - 24, y + h - 6], fill=(120, 96, 70))


# ---------------------------------------------------------------- masthead
grain()
rule(18, wdt=5)
d.text((24, 30), "SUNDAY\nEDITION", font=font(SANS_B, 14), fill=GREY, spacing=3)
right = "ONE PAGE ·\nTHE WHOLE DAY"
d.multiline_text((1000 - 118, 30), right, font=font(SANS_B, 14), fill=GREY,
                 spacing=3, align="right")
centred(24, "THE WORLD", font(SERIF_B, 76))
rule(112, wdt=2)
d.rectangle([24, 118, 1000, 146], fill=NAVY)
centred(124, "Sunday, 6 December 2026  ·  the news as reported overnight into Sunday",
        font(SANS_B, 16.5), fill=(248, 244, 232))
d.rectangle([24, 150, 1000, 174], fill=(238, 228, 204))
d.text((34, 155), "MARKETS AT THE WEEKEND CLOSE   S&P 500 7,297  -1.5%    "
       "NASDAQ 24,187  -2.4%    NIKKEI 59,945  -2.7%    BRENT $91.63    GOLD $3,783",
       font=font(SANS_B, 13.5), fill=INK)

# ---------------------------------------------------------------- lead story
LX, LY, LW = 24, 186, 648
y = kicker(LX, LY, "PAKISTAN  ·  LEAD STORY  ·  STILL DEVELOPING ON SUNDAY")
y = text_block(LX, y + 2, "Hostages held at copper mine after deadly raid",
               font(SERIF_B, 37), LW, 39, max_lines=2)
y = text_block(LX, y + 4,
               "Separatist gunmen stormed the Reko Diq copper-gold camp in Balochistan, "
               "killing at least five people and seizing about two dozen hostages, "
               "including at least two Australians and two South Africans.",
               font(SERIF, 17.5), LW, 22)
scene_mine(LX, y + 8, 356, 112)
by = text_block(LX + 372, y + 8,
                "Security forces said more than 950 people had been brought to safety "
                "and much of the camp cleared, while the remaining hostages were held "
                "in one part of it. The Balochistan Liberation Front claimed the "
                "attack. Reko Diq, half-owned by Canada's Barrick Mining, is one of "
                "the world's largest undeveloped copper-gold deposits.",
                font(SERIF, 15), LW - 372, 19)
source_line(LX, max(y + 130, by + 8),
            "BBC News · reported 5 Dec 2026 · Sunday 6 Dec edition", LW)
lead_bottom = max(y + 130, by + 8) + 26

# ---------------------------------------------------------------- right rail
RX, RW = 692, 308
d.line([(676, 186), (676, lead_bottom)], fill=(176, 166, 148), width=2)
y = kicker(RX, 186, "SUNDAY WATCH  ·  THE GAMBIA", TEAL)
y = text_block(RX, y + 2, "Marble votes counted; Barrow seeks third term",
               font(SERIF_B, 25), RW, 28)
scene_ballot(RX, y + 6, RW, 72)
y = text_block(RX, y + 86,
               "Gambians voted on Saturday by dropping a glass marble into a sealed "
               "drum. Results are expected on Sunday: President Adama Barrow wants a "
               "third five-year term, challenged by Ousainou Darboe and Talib Bensouda "
               "in a country with no constitutional term limit.",
               font(SERIF, 14.5), RW, 18.5)
source_line(RX, y + 6, "AP · France 24 · 5-6 Dec 2026", RW)
rail_bottom = y + 34

# ---------------------------------------------------------------- card grid
CARDS = [
    ("STRAIT OF HORMUZ", RED, scene_jet,
     "Pilot rescued after US F-16 goes down",
     "A US fighter jet crashed near the strait and its pilot was pulled from "
     "the water with help from an unmanned drone boat, US officials said.",
     "BBC News · Reuters · reported 5 Dec 2026"),
    ("CHINA", OCHRE, scene_tunnel,
     "Tunnel truck fire kills 26 in Fujian",
     "A semi-trailer caught fire inside a highway tunnel in Fujian on Friday "
     "evening, trapping people inside. State media put the toll at 26.",
     "BBC News · state media · reported 5 Dec 2026"),
    ("GAZA", TEAL, scene_tents,
     "Floods swamp tent camps; WHO warns on disease",
     "Storms flooded 12 displacement camps. WHO warned meningitis cases had "
     "reached 570 since mid-October, four times last year's level.",
     "Al Jazeera · WHO · reported 5 Dec 2026"),
    ("TECHNOLOGY", NAVY, scene_chip,
     "Nvidia delays filing; shares slide again",
     "Nvidia told the SEC its quarterly report needs more time after finding "
     "\"material weaknesses\" in controls. Shares fell about 8% on Friday.",
     "Reuters · SEC filing · reported 5 Dec 2026"),
    ("UNITED STATES", RED, scene_court,
     "Ex-adviser Bolton jailed for six months",
     "Former national security adviser John Bolton was sentenced to six "
     "months in prison for mishandling classified material.",
     "Reuters · BBC News · reported 5 Dec 2026"),
    ("CLIMATE", OCHRE, scene_wave,
     "UN: strongest El Niño on record into 2027",
     "The UN warned the strongest El Niño on record will peak and persist "
     "into 2027, threatening harvests and food prices worldwide.",
     "UN News · Bloomberg · reported 5 Dec 2026"),
]

grid_y = max(lead_bottom, rail_bottom) + 8
rule(grid_y, wdt=3)
col_w = (976 - 32) // 3
card_h = (1000 - grid_y - 14) // 2
for idx, (kick, tone, scene, head, body, src) in enumerate(CARDS):
    cx = 24 + (idx % 3) * (col_w + 16)
    cy = grid_y + 10 + (idx // 3) * card_h
    if idx % 3:
        d.line([(cx - 8, cy), (cx - 8, cy + card_h - 14)],
               fill=(196, 186, 166), width=1)
    y = kicker(cx, cy, kick, tone)
    y = text_block(cx, y + 1, head, font(SERIF_B, 20.5), col_w, 23, max_lines=3)
    scene(cx, y + 5, col_w, 50)
    y = text_block(cx, y + 61, body, font(SERIF, 13.4), col_w, 16.5, max_lines=5)
    source_line(cx, cy + card_h - 34, src, col_w)

rule(1000 - 2, wdt=4)
img.save("entry.png", optimize=True)
print("entry.png written")
