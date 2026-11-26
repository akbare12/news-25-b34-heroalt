#!/usr/bin/env python3
"""Render entry.png for news-25-b34-heroalt (build-time only, Pillow).

Layout 1024x640: header with DATE CHECK, one big Shenzhou/Tiangong
hero scene (left), two hero cards (right), grid of 47 numbered cards.
50 stories, 10 regions, all dated Wednesday 25 November 2026.
No figures from other dates (those belong to 22 Nov, not 25 Nov).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (255, 196, 0)
RED = (198, 32, 32)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (245, 246, 248)
LINE = (200, 205, 212)

REGION_COLORS = {
    "USA": (27, 79, 160), "CHINA": (198, 32, 32),
    "SOUTH KOREA": (0, 110, 90), "INDONESIA": (176, 92, 0),
    "EUROPE": (90, 40, 140), "MIDDLE EAST": (120, 70, 10),
    "UK": (40, 90, 140), "JAPAN": (160, 30, 90),
    "INDIA": (200, 90, 10), "WORLD": (60, 60, 60),
}

# (number, region, headline, also-line) — grid cards 4..50
GRID = [
    (4, "INDONESIA", "Bogor mine traps 17, 9 dead", "Rescue digs on"),
    (5, "INDONESIA", "Jakarta floods ease", "Roads reopen"),
    (6, "INDONESIA", "Indonesia cuts rates", "Rupiah steadies"),
    (7, "INDONESIA", "Bali arrivals climb", "Hotels fill up"),
    (8, "USA", "Fed hints December pause", "No change priced"),
    (9, "USA", "Thanksgiving travel record", "Airports brace"),
    (10, "USA", "US retail sales beat views", "Online jumps"),
    (11, "USA", "House passes defence bill", "Senate votes next"),
    (12, "USA", "California fires contained", "Evacuees return"),
    (13, "USA", "US jobless claims fall", "Jobs stay strong"),
    (14, "USA", "NASA sets Moon date", "Crew trains on"),
    (15, "CHINA", "Beijing unveils AI chip plan", "Funds flow local"),
    (16, "CHINA", "China factory output steadies", "Exports beat view"),
    (17, "CHINA", "Shanghai stocks end mixed", "Tech leads losses"),
    (18, "CHINA", "China EV sales keep climbing", "Charging grows"),
    (19, "CHINA", "Beijing air clears", "Schools reopen"),
    (20, "SOUTH KOREA", "Seoul backs chip firms", "Aid under review"),
    (21, "SOUTH KOREA", "Korea exports rise", "Ship orders soar"),
    (22, "SOUTH KOREA", "Seoul hosts AI safety talks", "40 nations attend"),
    (23, "EUROPE", "EU agrees energy package", "Gas caps extended"),
    (24, "EUROPE", "ECB holds rates steady", "Inflation easing"),
    (25, "EUROPE", "Paris metro strike snarls", "Talks resume"),
    (26, "EUROPE", "Germany exports rise", "Cars lead gain"),
    (27, "EUROPE", "Italy green energy fund", "Solar fast-tracked"),
    (28, "EUROPE", "Spain floods recede", "Aid pledged"),
    (29, "UK", "UK budget lifts health", "Tax frozen"),
    (30, "UK", "London markets edge up", "Banks lead gains"),
    (31, "UK", "UK rail fares frozen", "Commuters cheer"),
    (32, "JAPAN", "Japan inflation cools", "Food still climbs"),
    (33, "JAPAN", "Yen steadies after BOJ", "Traders watch"),
    (34, "JAPAN", "Tokyo tracks chip selloff", "Nikkei ends down"),
    (35, "JAPAN", "Japan disaster aid plan", "Drills expand"),
    (36, "INDIA", "India markets hit record", "Banks power rally"),
    (37, "INDIA", "Delhi air worsens", "Curbs return"),
    (38, "INDIA", "India launches rocket", "Orbit reached"),
    (39, "INDIA", "Monsoon session opens", "Key bills listed"),
    (40, "MIDDLE EAST", "OPEC+ weighs output call", "Oil holds steady"),
    (41, "MIDDLE EAST", "Saudi non-oil growth strong", "Tourism surges"),
    (42, "MIDDLE EAST", "Dubai expo draws crowds", "Deals signed"),
    (43, "MIDDLE EAST", "Qatar unveils gas project", "Output up by 2027"),
    (44, "WORLD", "COP31 talks near finish", "Gap splits talks"),
    (45, "WORLD", "UN warns finance gap", "Small states press"),
    (46, "WORLD", "Global aid summit pledges", "Focus on delivery"),
    (47, "WORLD", "Mars rover sends images", "New images hailed"),
    (48, "WORLD", "World Cup draw sets groups", "Hosts learn fate"),
    (49, "WORLD", "Antarctic ice hits low", "Alarm sounded"),
    (50, "WORLD", "Markets brace for Fed call", "Gold near record"),
]

TAGS = ["C", "R", "CL"]


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, num, r=9):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY)
    t = str(num)
    f = font(10, True)
    tw = draw.textlength(t, font=f)
    draw.text((x + r - tw / 2, y + r - 6), t, font=f, fill=WHITE)


def tag(draw, x, y, n):
    t = TAGS[n % 3]
    f = font(8, True)
    tw = draw.textlength(t, font=f)
    draw.rectangle([x - tw - 8, y, x, y + 12], fill=GOLD)
    draw.text((x - tw - 4, y + 1), t, font=f, fill=NAVY)


def hero_card(draw, x, y, w, h, num, region, headline, why, stat):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=REGION_COLORS[region])
    badge(draw, x + 8, y + 12, num, r=11)
    tag(draw, x + w - 8, y + 12, num)
    f_h = font(17, True)
    lines = wrap(draw, headline, f_h, w - 40)
    ly = y + 36
    for ln in lines[:2]:
        draw.text((x + 12, ly), ln, font=f_h, fill=INK)
        ly += 20
    # region label on its own line below the headline
    draw.text((x + 12, ly + 2), region, font=font(10, True),
              fill=REGION_COLORS[region])
    ly += 18
    f_w = font(10)
    for ln in wrap(draw, "WHY IT MATTERS: " + why, f_w, w - 24)[:2]:
        draw.text((x + 12, ly), ln, font=f_w, fill=GREY)
        ly += 13


def shenzhou_scene(draw, x, y, w, h):
    """Space scene: stars, rocket, Tiangong station, Earth arc."""
    draw.rectangle([x, y, x + w, y + h], fill=(8, 16, 44))
    import random
    rnd = random.Random(25)
    for _ in range(60):
        sx = x + rnd.randint(4, w - 4)
        sy = y + rnd.randint(4, h - 4)
        r = rnd.choice([1, 1, 2])
        draw.ellipse([sx, sy, sx + r, sy + r], fill=WHITE)
    # Earth arc at bottom
    draw.ellipse([x - 60, y + h - 34, x + w + 60, y + h + 150],
                 fill=(30, 90, 170))
    draw.ellipse([x - 60, y + h - 34, x + w + 60, y + h + 150],
                 outline=(90, 160, 230), width=2)
    # Tiangong station: core module + solar panels
    cx, cy = x + w - 150, y + 52
    draw.rectangle([cx - 90, cy - 8, cx - 20, cy + 8], fill=(180, 190, 210))
    draw.rectangle([cx + 20, cy - 8, cx + 90, cy + 8], fill=(180, 190, 210))
    draw.rectangle([cx - 20, cy - 14, cx + 20, cy + 14], fill=(220, 225, 235))
    draw.ellipse([cx - 34, cy - 10, cx - 20, cy + 10], fill=(200, 205, 215))
    draw.ellipse([cx + 20, cy - 10, cx + 34, cy + 10], fill=(200, 205, 215))
    # Shenzhou capsule docking below the core
    draw.rectangle([cx - 10, cy + 14, cx + 10, cy + 34], fill=GOLD)
    draw.polygon([(cx - 10, cy + 34), (cx + 10, cy + 34), (cx, cy + 48)],
                 fill=GOLD)
    # Rocket on the left, flame below (shortened to fit inside the scene
    # box: flame tip at ry+82 <= h, so no pixel reaches the headline)
    rx, ry = x + 70, y + 30
    draw.polygon([(rx - 16, ry + 44), (rx + 16, ry + 44), (rx, ry)],
                 fill=WHITE)
    draw.rectangle([rx - 16, ry + 44, rx + 16, ry + 68], fill=WHITE)
    draw.rectangle([rx - 26, ry + 60, rx - 16, ry + 74], fill=RED)
    draw.rectangle([rx + 16, ry + 60, rx + 26, ry + 74], fill=RED)
    draw.polygon([(rx - 12, ry + 68), (rx + 12, ry + 68), (rx, ry + 82)],
                 fill=(255, 140, 0))
    draw.ellipse([rx - 6, ry + 21, rx + 6, ry + 29], fill=NAVY)
    draw.text((x + 12, y + h - 22), "SHENZHOU-24  •  TIANGONG STATION",
              font=font(11, True), fill=GOLD)


def grid_card(draw, x, y, w, h, num, region, headline, also):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    badge(draw, x + 5, y + 4, num, r=8)
    tag(draw, x + w - 5, y + 4, num)
    f_h = font(10, True)
    lines = wrap(draw, headline, f_h, w - 26)
    draw.text((x + 24, y + 4), lines[0], font=f_h, fill=INK)
    if len(lines) > 1:
        draw.text((x + 5, y + 17), lines[1], font=f_h, fill=INK)
    # region label on its own line below the headline
    draw.text((x + 5, y + 30), region, font=font(8, True),
              fill=REGION_COLORS[region])
    f_a = font(8)
    for ln in wrap(draw, "ALSO: " + also, f_a, w - 10)[:1]:
        draw.text((x + 5, y + 41), ln, font=f_a, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 46], fill=NAVY)
    d.text((10, 9), "THE WORLD IN ONE PAGE", font=font(22, True), fill=WHITE)
    d.rectangle([W - 430, 8, W - 10, 38], fill=GOLD)
    d.text((W - 420, 13), "DATE CHECK: Wednesday 25 November 2026",
           font=font(14, True), fill=NAVY)

    # ---- hero scene: Shenzhou / Tiangong (left, big) ----
    sx, sy, sw, sh = 8, 54, 492, 242
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=CARD, outline=LINE, width=1)
    badge(d, sx + 8, sy + 8, 3, r=11)
    tag(d, sx + sw - 8, sy + 8, 3)
    # Render the scene onto its own layer and paste it: this clips the
    # scene (rocket, fins, Earth arc) strictly to its box, so no scene
    # pixel can ever reach the headline / WHY zone below it.
    _scene = Image.new("RGB", (sw - 16, 118), (8, 16, 44))
    _sd = ImageDraw.Draw(_scene)
    shenzhou_scene(_sd, 0, 0, sw - 16, 118)
    img.paste(_scene, (sx + 8, sy + 30))
    f_h = font(17, True)
    ly = sy + 154
    for ln in wrap(d, "SHENZHOU-24 DOCKS AT TIANGONG WITH FIRST FOREIGN ASTRONAUT",
                   f_h, sw - 24)[:2]:
        d.text((sx + 12, ly), ln, font=f_h, fill=INK)
        ly += 21
    d.text((sx + 12, ly + 2), "CHINA", font=font(10, True),
           fill=REGION_COLORS["CHINA"])
    ly += 20
    f_w = font(11)
    why = ("WHY IT MATTERS: Muhammad Zeeshan Ali of Pakistan becomes the "
           "first foreign astronaut aboard China's station, a milestone "
           "for Tiangong's global reach.")
    for ln in wrap(d, why, f_w, sw - 24)[:2]:
        d.text((sx + 12, ly), ln, font=f_w, fill=GREY)
        ly += 14

    # ---- hero card 1: Trump tariffs ----
    hero_card(d, 508, 54, 508, 122, 1, "USA",
              "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS, CHINA AT 20%",
              "The duties raise costs for importers and shoppers and risk "
              "retaliation from partners just as holiday trade peaks.",
              "14 PARTNERS  •  CHINA 20%")

    # ---- hero card 2: AI chip selloff ----
    hero_card(d, 508, 180, 508, 116, 2, "SOUTH KOREA",
              "AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
              "Samsung fell 9.87% and SK Hynix 11.05% as investors fled "
              "chip stocks on fears of weaker AI hardware demand.",
              "KOSPI -6.16%  •  SAMSUNG -9.87%  •  SK HYNIX -11.05%")

    # ---- grid: 47 cards, 8 cols x 6 rows ----
    cw, chh, gx, gy = 124, 52, 9, 304
    for i, (num, region, headline, also) in enumerate(GRID):
        col, row = i % 8, i // 8
        grid_card(d, gx + col * (cw + 2), gy + row * (chh + 2),
                  cw, chh, num, region, headline, also)

    # ---- footer ----
    d.text((9, 630), "Sources: wire reports, 25 November 2026  •  "
           "50 stories  •  10 regions", font=font(8), fill=GREY)

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
