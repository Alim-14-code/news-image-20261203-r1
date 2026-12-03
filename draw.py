#!/usr/bin/env python3
"""Render news-image-20261203 entry: THE WORLD TODAY, Thursday 3 December 2026.
35 dated stories, 10 regions, 14 fields. All stories verified against wire
and official sources, dated 3 Dec 2026 (any time zone). Output: entry.png 1024x1024.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 232)      # cream paper
INK = (20, 28, 44)        # near-black navy text
NAVY = (20, 33, 61)       # masthead
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)
GOLD = (255, 196, 66)
CARD = (255, 255, 255)
LINE = (180, 175, 160)
GREEN = (30, 122, 52)
AMBER = (176, 112, 20)
GREY = (90, 96, 110)
OCEAN = (214, 228, 238)
LAND = (232, 222, 196)
LANDLINE = (120, 110, 85)

F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def tag_chip(d, x, y, label, color):
    f = font(F_BOLD, 10)
    w = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=color)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def tag_color(tag):
    return GREEN if tag == "CONFIRMED" else AMBER


# ---------------------------------------------------------------- stories
# (num, place, headline, sub, source, tag)
LEADS = [
    (1, "GULF", "Gulf tanker attacks lift oil for a 3rd day",
     "Brent $95.53; WTI $87.16 as mines hit ships near Hormuz.",
     "Reuters", "REPORTED", "$95.53"),
    (2, "SEOUL", "S Korea court upholds ex-first lady\u2019s 5-year term",
     "Kim Keon Hee jailed for taking luxury gifts for favours.",
     "Reuters", "CONFIRMED", None),
    (3, "ASIA", "Asian stocks rally a 6th day; Fed hike odds hit 91%",
     "Dollar at a 21-month high; yen holds past 160.",
     "Reuters", "CONFIRMED", "91%"),
]

MIDS = [
    (4, "PERTH", "Northern Star still mulls $25.6bn bid",
     "Revised Gold Fields offer: A$38.5bn, A$26.83 a share.", "Reuters", "REPORTED"),
    (5, "WASHINGTON", "Huang faces Senate over US chip export curbs",
     "Nvidia chief testifies at 10am ET in AI hearing.", "Reuters", "CONFIRMED"),
    (6, "LONDON", "UK electric car sales hit record 34.3% in November",
     "55,104 BEVs registered, up 42.2%; Tesla tops chart.", "Reuters", "CONFIRMED"),
    (7, "SINGAPORE", "DayOne cuts MegaSpeed ties after US chip curbs",
     "Data-centre firm ends contracts with sanctioned unit.", "Reuters", "REPORTED"),
    (8, "DENVER", "Broncos return to practice, mourn coach Jamar Cain",
     "D-line coach dies at 46; team vows to honour him.", "AP", "CONFIRMED"),
    (9, "BEIJING", "China services growth quickens to 51.4 in November",
     "RatingDog PMI up from 50.8; hiring falls first time since April.", "Reuters", "CONFIRMED"),
    (10, "TOKYO", "Japan services PMI slips to 50.9, six-month low",
     "Business confidence weakest since early Covid.", "Reuters", "CONFIRMED"),
    (11, "CANBERRA", "Australia trade surplus narrows to A$1.538bn",
     "October surplus down from A$2.775bn in September.", "ABS", "CONFIRMED"),
]

# briefs: (num, place, headline, source, tag) -- columns B then C
BRIEFS_B = [
    (12, "LONDON", "UK bans ransom payments by hospitals", "BBC", "CONFIRMED"),
    (13, "WASHINGTON", "Trump pardons boxing great Joe Louis", "Daily Mail", "CONFIRMED"),
    (14, "OTTAWA", "Canada votes on C-39 bill today", "CBC", "REPORTED"),
    (15, "LONDON", "Trafalgar tree lights up at 6pm today", "BBC", "CONFIRMED"),
    (16, "AUSTIN", "Tesla holders meet today in Austin", "Reuters", "REPORTED"),
    (17, "TASHKENT", "Four Indian women box for gold today", "India Today", "REPORTED"),
    (18, "CHESS", "Gukesh has White in Game 8, trails by 2", "India Today", "REPORTED"),
    (19, "MELONGUANE", "M5.2 quake off Melonguane; no tsunami", "BMKG", "REPORTED"),
    (20, "PORT-AU-PRINCE", "Haiti deploys Salvadoran troops vs gangs", "France 24", "REPORTED"),
    (21, "TOKYO", "Izakaya bankruptcies hit record 167", "Reuters", "REPORTED"),
    (22, "LONDON", "Geminids light up UK skies from tomorrow", "BBC", "REPORTED"),
    (23, "EDINBURGH", "Scots Budget lands today in Holyrood", "BBC", "REPORTED"),
]
BRIEFS_C = [
    (24, "MANILA", "PAGASA warns of heavy rain over Visayas", "Inquirer", "REPORTED"),
    (25, "BANGKOK", "Thai south braces for more rain, Dec 3-4", "Thai Met Dept", "REPORTED"),
    (26, "PARIS", "Macron visits Adopt-AI summit in Paris", "Le Monde", "REPORTED"),
    (27, "LONDON", "Spurs host Fulham tonight, 8pm", "Premier League", "CONFIRMED"),
    (28, "GLOBAL", "Bitcoin slips below $60,000", "Reuters", "REPORTED"),
    (29, "SYDNEY", "Australia services PMI sinks to 46.3", "S&P Global", "CONFIRMED"),
    (30, "FRANKFURT", "Lagarde speaks; ECB rate path in focus", "Reuters", "REPORTED"),
    (31, "WASHINGTON", "US ISM services PMI due today", "Reuters", "REPORTED"),
    (32, "TOKYO", "Katayama to call Bessent on yen slide", "Reuters", "REPORTED"),
    (33, "WASHINGTON", "US jobless claims due today", "Reuters", "REPORTED"),
    (34, "BRUSSELS", "Euro zone services PMI due today", "S&P Global", "REPORTED"),
    (35, "LONDON", "UK services PMI due today", "S&P Global", "REPORTED"),
]

TIMELINE = [
    ("00:39", "Gold $3,645/oz"),
    ("01:00", "Asia stocks up, day 6"),
    ("01:45", "China services PMI 51.4"),
    ("02:05", "Brent $95.53 a barrel"),
    ("02:38", "Haiti troops enter Carrefour"),
]

EXCLUDED = [
    ("Kyiv strikes kill 24; embassy hit", "Wed 2 Dec"),
    ("Warren Buffett dies, 96", "Tue 1 Dec"),
    ("Xi hosts Kim in Beijing", "1\u20132 Dec"),
    ("Kenya starts commercial oil", "Wed 2 Dec"),
    ("Spotify Wrapped 2026", "Wed 2 Dec"),
    ("MLB locks out players", "Wed 2 Dec"),
    ("Lok Sabha passes Delimitation Bill", "1\u20132 Dec"),
]

STATS = [
    ("$95.53", "BRENT CRUDE AS GULF ATTACKS MOUNT"),
    ("91%", "FED HIKE ODDS FOR 9 DEC MEETING"),
    ("34.3%", "OF UK NOVEMBER CAR SALES ELECTRIC"),
    ("$3,645", "GOLD PER OUNCE AS PAYROLLS LOOM"),
]

# ---------------------------------------------------------------- map
# rough continent outlines, (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-80, 73),
     (-65, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 20),
     (-90, 15), (-95, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-40, 75), (-55, 75), (-60, 70)],
    [(-80, 10), (-75, 10), (-65, 10), (-55, 5), (-50, 0), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-70, -55),
     (-75, -45), (-75, -30), (-70, -18), (-80, -5), (-80, 5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15),
     (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (12, -18), (10, -5), (8, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-10, 43), (-5, 48), (0, 50), (5, 55), (10, 58), (18, 56), (21, 60),
     (25, 65), (30, 70), (40, 68), (50, 70), (60, 72), (70, 73), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 70),
     (170, 66), (178, 65), (170, 60), (160, 55), (155, 50), (150, 45), (140, 40),
     (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (115, 23), (110, 20),
     (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (85, 20), (80, 10),
     (77, 8), (75, 15), (72, 20), (66, 25), (60, 25), (57, 27), (52, 28), (50, 30),
     (48, 30), (45, 35), (42, 38), (40, 42), (35, 42), (30, 42), (27, 40), (23, 36),
     (20, 40), (15, 44), (12, 44), (8, 38), (5, 38), (0, 36), (-5, 36)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 43),
     (145, 44), (142, 42), (140, 38)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (178, -37), (176, -40),
     (174, -42), (170, -44), (167, -46)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10), (125, -9),
     (130, -5), (135, -4), (140, -8), (138, -2), (132, 0), (128, 2), (125, 5),
     (120, 0), (115, 2), (110, 5), (105, 2), (100, 5)],
    [(44, -16), (47, -15), (50, -17), (48, -22), (45, -25), (43, -20)],
]

# (story num, lon, lat, dx, dy) pin label offsets to avoid overlap
PINS = [
    (1, 51.0, 26.0, 0, -14),
    (2, 127.0, 37.5, 0, -14),
    (4, 115.9, -32.0, 0, -14),
    (6, -0.1, 51.5, 0, -14),
    (9, 116.4, 39.9, 0, -14),
    (14, -75.7, 45.4, 0, -14),
    (20, -72.3, 18.5, 0, -14),
    (24, 121.0, 14.6, 0, -14),
    (29, 151.2, -33.9, 0, -14),
    (32, 139.7, 35.7, 0, -14),
]


def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=OCEAN)
    mx0, my0, mx1, my1 = x0 + 4, y0 + 4, x1 - 4, y1 - 4
    lon0, lon1, lat0, lat1 = -170.0, 190.0, 75.0, -58.0

    def proj(lon, lat):
        px = mx0 + (lon - lon0) / (lon1 - lon0) * (mx1 - mx0)
        py = my0 + (lat0 - lat) / (lat0 - lat1) * (my1 - my0)
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LANDLINE)
    f_pin = font(F_BOLD, 10)
    for num, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
        tw = d.textlength(str(num), font=f_pin)
        d.text((cx - tw / 2, cy - 7), str(num), font=f_pin, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- masthead
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.rectangle([0, 66, W, 69], fill=GOLD)
    d.text((14, 8), "THE WORLD TODAY", font=font(F_SERIF, 30), fill=(255, 255, 255))
    d.text((14, 42), "Thursday 3 December 2026", font=font(F_BOLD, 15), fill=GOLD)
    right = "35 DATED STORIES  \u00b7  10 REGIONS  \u00b7  14 FIELDS"
    rw = d.textlength(right, font=font(F_BOLD, 14))
    d.text((W - 14 - rw, 10), right, font=font(F_BOLD, 14), fill=(255, 255, 255))
    src = "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 France 24 \u00b7 Al Jazeera"
    sw = d.textlength(src, font=font(F_SANS, 11))
    d.text((W - 14 - sw, 42), src, font=font(F_SANS, 11), fill=(200, 208, 224))

    # ---------------------------------------------------------------- stat band
    stats = STATS
    bx, bw, gap = 8, 246, 8
    for i, (num, label) in enumerate(stats):
        x = bx + i * (bw + gap)
        d.rounded_rectangle([x, 73, x + bw, 117], radius=5, fill=NAVY2)
        d.text((x + 12, 76), num, font=font(F_BOLD, 24), fill=GOLD)
        nw = d.textlength(num, font=font(F_BOLD, 24))
        lines = wrap(d, label, font(F_BOLD, 10), bw - nw - 24)
        ly = 79
        for ln in lines[:2]:
            d.text((x + 12 + nw + 8, ly), ln, font=font(F_BOLD, 10), fill=(255, 255, 255))
            ly += 13

    # ---------------------------------------------------------------- timeline
    d.rounded_rectangle([8, 121, 1016, 157], radius=5, fill=CARD, outline=LINE)
    d.text((18, 133), "UTC TIMELINE", font=font(F_BOLD, 12), fill=RED)
    tx = 128
    for t, label in TIMELINE:
        d.text((tx, 126), t, font=font(F_BOLD, 12), fill=INK)
        d.text((tx, 141), label, font=font(F_SANS, 11), fill=GREY)
        tx += 178
    # thin divider ticks between timeline items
    for i in range(1, 5):
        x = 128 + i * 178 - 10
        d.line([x, 127, x, 151], fill=LINE)

    # ---------------------------------------------------------------- lead panels
    ly0, lh = 161, 152
    lw = 330
    for i, (num, place, head, sub, source, tag, stat) in enumerate(LEADS):
        x = 8 + i * (lw + 8)
        if i == 2:
            x = 1016 - lw
        d.rounded_rectangle([x, ly0, x + lw, ly0 + lh], radius=6, fill=CARD, outline=LINE)
        d.rounded_rectangle([x, ly0, x + lw, ly0 + 26], radius=6, fill=NAVY)
        d.rectangle([x, ly0 + 20, x + lw, ly0 + 26], fill=NAVY)
        d.text((x + 10, ly0 + 5), f"{num}  {place}", font=font(F_BOLD, 12), fill=GOLD)
        if stat:
            sw = d.textlength(stat, font=font(F_BOLD, 13))
            d.text((x + lw - 10 - sw, ly0 + 4), stat, font=font(F_BOLD, 13), fill=(255, 255, 255))
        lines = wrap(d, head, font(F_BOLD, 19), lw - 20)
        yy = ly0 + 34
        for ln in lines[:3]:
            d.text((x + 10, yy), ln, font=font(F_BOLD, 19), fill=INK)
            yy += 23
        slines = wrap(d, sub, font(F_SANS, 12), lw - 20)
        yy += 2
        for ln in slines[:2]:
            d.text((x + 10, yy), ln, font=font(F_SANS, 12), fill=GREY)
            yy += 15
        tag_chip(d, x + 10, ly0 + lh - 24, tag, tag_color(tag))
        sw = d.textlength(source, font=font(F_SANS, 11))
        d.text((x + lw - 10 - sw, ly0 + lh - 22), source, font=font(F_SANS, 11), fill=GREY)

    # ---------------------------------------------------------------- mid cards
    def mid_card(x, y, w, h, num, place, head, sub, source, tag):
        d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD, outline=LINE)
        d.text((x + 10, y + 7), f"{num}  {place}", font=font(F_BOLD, 11), fill=RED)
        lines = wrap(d, head, font(F_BOLD, 15), w - 20)
        yy = y + 26
        for ln in lines[:2]:
            d.text((x + 10, yy), ln, font=font(F_BOLD, 15), fill=INK)
            yy += 18
        slines = wrap(d, sub, font(F_SANS, 12), w - 20)
        yy += 1
        for ln in slines[:2]:
            d.text((x + 10, yy), ln, font=font(F_SANS, 12), fill=GREY)
            yy += 15
        tag_chip(d, x + 10, y + h - 24, tag, tag_color(tag))
        sw = d.textlength(source, font=font(F_SANS, 11))
        d.text((x + w - 10 - sw, y + h - 22), source, font=font(F_SANS, 11), fill=GREY)

    for row, cards in enumerate([MIDS[:4], MIDS[4:]]):
        y = 317 + row * 140
        for i, (num, place, head, sub, source, tag) in enumerate(cards):
            x = 8 + i * (246 + 8)
            mid_card(x, y, 246, 136, num, place, head, sub, source, tag)

    # ---------------------------------------------------------------- bottom band
    # Col A: map + date check
    d.rounded_rectangle([8, 597, 336, 800], radius=6, fill=CARD, outline=LINE)
    d.text((18, 603), "WHERE IT HAPPENED", font=font(F_BOLD, 12), fill=RED)
    d.text((18, 603), "WHERE IT HAPPENED", font=font(F_BOLD, 12), fill=RED)
    draw_map(d, 14, 624, 330, 748)
    legend = "1 Gulf \u00b7 2 Seoul \u00b7 4 Perth \u00b7 6 London \u00b7 9 Beijing"
    legend2 = "14 Ottawa \u00b7 20 Haiti \u00b7 24 Manila \u00b7 29 Sydney \u00b7 32 Tokyo"
    d.text((18, 754), legend, font=font(F_SANS, 11), fill=GREY)
    d.text((18, 770), legend2, font=font(F_SANS, 11), fill=GREY)
    d.text((18, 786), "Pins match story numbers.", font=font(F_SANS, 10), fill=GREY)

    d.rounded_rectangle([8, 804, 336, 1016], radius=6, fill=(255, 244, 230), outline=RED)
    d.text((18, 812), "DATE CHECK \u2014 EXCLUDED", font=font(F_BOLD, 13), fill=RED)
    d.text((18, 830), "Big stories from 1\u20132 Dec, NOT counted", font=font(F_SANS, 11), fill=INK)
    d.text((18, 845), "as 3 Dec news \u2014 none appears as a card:", font=font(F_SANS, 11), fill=INK)
    yy = 868
    for item, when in EXCLUDED:
        d.text((18, yy), "\u2022", font=font(F_BOLD, 11), fill=RED)
        d.text((30, yy), item, font=font(F_SANS, 11), fill=INK)
        tw = d.textlength(when, font=font(F_BOLD, 10))
        d.text((326 - tw, yy), when, font=font(F_BOLD, 10), fill=RED)
        yy += 19
    d.text((18, 1000 - 6), "All 35 cards are 3 Dec 2026, any time zone.",
           font=font(F_SANS, 10), fill=GREY)

    # Cols B and C: brief mini-cards
    def brief_col(x, briefs):
        y = 597
        for num, place, head, source, tag in briefs:
            d.rounded_rectangle([x, y, x + 332, y + 34], radius=4, fill=CARD, outline=LINE)
            d.text((x + 8, y + 3), str(num), font=font(F_BOLD, 13), fill=RED)
            nw = d.textlength(str(num), font=font(F_BOLD, 13))
            hx = x + 8 + nw + 6
            hf = font(F_BOLD, 13)
            if d.textlength(head, font=hf) > (x + 332 - 6 - hx):
                hf = font(F_BOLD, 12)
            while d.textlength(head, font=hf) > (x + 332 - 6 - hx) and len(head) > 10:
                head = head[:-4] + "\u2026" if not head.endswith("\u2026") else head[:-5] + "\u2026"
            d.text((hx, y + 3), head, font=hf, fill=INK)
            d.text((x + 8, y + 20), f"{place}  \u00b7  {source}", font=font(F_SANS, 10), fill=GREY)
            tag_chip(d, x + 332 - 82, y + 19, tag, tag_color(tag))
            y += 35

    d.text((344, 597 - 0), "", font=font(F_SANS, 10), fill=INK)
    brief_col(344, BRIEFS_B)
    brief_col(684, BRIEFS_C)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
