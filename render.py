#!/usr/bin/env python3
"""Route C renderer for news-image-20261203 (map-led).
Draws entry.png (1024x1024) from the story ledger in stories.py and
writes stories.md from the same data. Run: python3 render.py
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import CARDS, ONELINERS, COLUMNS, TIMELINE, DATE_CHECK, NUMBERS

W, H = 1024, 1024
M = 14                      # outer margin
CW = W - 2 * M              # content width

# ---- palette ----
INK = (26, 32, 44)          # near-black navy
NAVY = (13, 42, 84)         # masthead navy
RED = (178, 34, 34)         # pin / accent red
PAPER = (250, 247, 240)     # warm paper
CARD_BG = (255, 255, 255)
SEA = (214, 230, 240)       # map sea
LAND = (226, 216, 188)      # map land
LAND_EDGE = (120, 110, 88)
MUTED = (90, 96, 108)
GOLD = (176, 132, 24)
TEAL = (14, 110, 110)
RULE = (200, 204, 212)

FDIR = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)
def F(size):  return font("LiberationSans-Regular.ttf", size)
def FB(size): return font("LiberationSans-Bold.ttf", size)
def FI(size): return font("LiberationSans-Italic.ttf", size)
def FBI(size): return font("LiberationSans-BoldItalic.ttf", size)

def tw(draw, text, f):
    return draw.textlength(text, font=f)

def wrap(draw, text, f, width):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if tw(draw, trial, f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def fit_lines(draw, text, f, width, max_lines):
    """Wrap text; if it exceeds max_lines, shrink font stepwise."""
    size = f.size
    while size >= 8:
        ff = font(f.path.split("/")[-1], size) if hasattr(f, "path") else F(size)
        lines = wrap(draw, text, ff, width)
        if len(lines) <= max_lines:
            return lines, ff
        size -= 1
    ff = F(8)
    lines = wrap(draw, text, ff, width)
    return lines[:max_lines], ff

# ---- stylised world map (equirectangular, lon/lat polygons) ----
NA = [(-168,66),(-162,70),(-155,71),(-145,70),(-135,69),(-128,70),(-120,69),(-110,68),(-100,68),(-95,69),(-90,66),(-85,66),(-80,62),(-75,62),(-70,60),(-65,60),(-60,55),(-55,52),(-60,47),(-65,44),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-93,30),(-97,26),(-97,22),(-94,19),(-90,21),(-87,16),(-86,13),(-83,9),(-79,9),(-80,7),(-83,10),(-86,12),(-88,14),(-90,14),(-92,15),(-95,16),(-97,16),(-101,18),(-105,20),(-108,23),(-111,26),(-114,29),(-117,33),(-120,34),(-122,37),(-124,40),(-124,44),(-125,48),(-128,51),(-131,54),(-135,58),(-140,60),(-145,60),(-152,58),(-158,56),(-162,58),(-165,60),(-168,66)]
GREENLAND = [(-55,60),(-48,60),(-42,61),(-38,64),(-32,68),(-25,70),(-20,74),(-22,76),(-30,78),(-40,77),(-50,76),(-56,74),(-58,70),(-58,64),(-55,60)]
SA = [(-79,9),(-77,6),(-77,3),(-80,-2),(-81,-5),(-80,-9),(-77,-12),(-75,-15),(-72,-18),(-70,-20),(-70,-24),(-70,-30),(-71,-33),(-73,-37),(-73,-42),(-74,-46),(-74,-50),(-70,-53),(-66,-55),(-65,-52),(-64,-47),(-62,-42),(-58,-36),(-55,-34),(-51,-31),(-48,-28),(-44,-24),(-40,-21),(-38,-17),(-35,-13),(-35,-9),(-35,-6),(-38,-4),(-42,-3),(-45,-2),(-48,0),(-51,2),(-54,6),(-58,8),(-62,9),(-66,10),(-70,11),(-73,11),(-76,10),(-79,9)]
AFRICA = [(-17,15),(-16,20),(-14,24),(-12,28),(-9,31),(-5,35),(-1,35),(3,37),(9,37),(11,34),(15,32),(20,32),(25,31),(30,31),(33,30),(34,28),(36,25),(38,21),(39,18),(41,14),(44,11),(48,11),(51,11),(50,8),(46,4),(42,1),(40,-3),(40,-7),(39,-12),(36,-17),(34,-22),(32,-26),(29,-31),(26,-34),(21,-35),(18,-33),(16,-29),(14,-24),(13,-18),(12,-13),(12,-8),(10,-4),(9,0),(9,4),(6,4),(2,6),(-3,5),(-8,5),(-12,7),(-15,11),(-17,15)]
EURASIA = [(-10,36),(-9,38),(-9,42),(-4,44),(-2,46),(-4,48),(-1,50),(2,51),(4,53),(7,55),(8,57),(10,59),(7,61),(5,60),(6,62),(10,64),(14,66),(18,69),(22,70),(26,71),(30,70),(34,68),(38,68),(42,68),(47,68),(52,69),(58,69),(64,70),(70,72),(76,73),(82,74),(90,75),(98,76),(105,77),(112,75),(118,73),(124,72),(130,72),(136,72),(142,72),(148,71),(154,70),(160,69),(166,67),(171,66),(178,65),(178,63),(172,62),(166,60),(162,58),(158,53),(156,51),(150,59),(144,58),(141,52),(140,47),(138,43),(135,43),(131,42),(128,39),(126,40),(122,38),(120,35),(118,31),(116,27),(113,22),(110,20),(108,17),(106,11),(104,9),(101,7),(99,9),(97,11),(95,15),(93,18),(91,22),(89,22),(86,20),(83,18),(80,15),(78,10),(76,9),(74,13),(72,19),(70,21),(67,23),(64,25),(61,25),(58,26),(56,26),(54,27),(51,28),(49,30),(47,30),(44,29),(41,28),(39,25),(37,21),(35,17),(34,14),(36,12),(39,12),(43,12),(46,13),(50,15),(54,17),(58,21),(59,23),(57,26),(55,27),(52,28),(50,29),(48,30),(44,29),(42,28),(40,29),(38,31),(36,33),(33,36),(30,36),(26,38),(23,36),(19,40),(15,40),(12,42),(8,39),(3,38),(0,36),(-2,37),(-6,36),(-9,37),(-10,36)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51),(-2,50),(-5,50)]
JAPAN = [(130,31),(132,33),(135,34),(137,35),(139,36),(140,38),(141,40),(142,42),(144,44),(142,44),(140,41),(139,38),(137,37),(134,35),(131,33),(130,31)]
MADAGASCAR = [(44,-16),(47,-15),(50,-16),(50,-20),(47,-24),(45,-25),(44,-21),(44,-16)]
NZ = [(167,-45),(170,-42),(173,-40),(175,-38),(177,-38),(175,-40),(173,-42),(170,-44),(167,-46),(167,-45)]
INDONESIA = [(95,5),(98,3),(101,0),(104,-3),(107,-6),(110,-7),(113,-7),(116,-8),(119,-8),(120,-10),(122,-9),(125,-8),(128,-6),(131,-3),(133,-2),(136,-2),(138,-4),(140,-6),(141,-8),(138,-8),(134,-6),(130,-4),(127,-3),(124,0),(121,1),(118,0),(115,1),(112,-2),(109,-4),(106,-5),(103,-2),(100,0),(97,3),(95,5)]
PHILIPPINES = [(120,18),(122,17),(122,14),(121,13),(123,11),(124,10),(126,8),(126,6),(124,6),(122,7),(121,10),(120,13),(120,16),(120,18)]
CONTINENTS = [NA, GREENLAND, SA, AFRICA, EURASIA, UK, JAPAN, MADAGASCAR, NZ, INDONESIA, PHILIPPINES]

# pin pixel nudges so the two Washington pins (6 and 9) do not collide
PIN_DXDY = {6: (-9, -5), 9: (9, 5)}

def draw_map(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SEA, outline=RULE)
    lat_top, lat_bot = 74, -58
    def proj(lon, lat):
        x = x0 + (lon + 180) / 360.0 * (x1 - x0)
        y = y0 + (lat_top - lat) / (lat_top - lat_bot) * (y1 - y0)
        return (x, y)
    # graticule
    for lon in range(-150, 181, 30):
        x = x0 + (lon + 180) / 360.0 * (x1 - x0)
        d.line([(x, y0), (x, y1)], fill=(196, 214, 226), width=1)
    for lat in range(-60, 75, 30):
        y = y0 + (lat_top - lat) / (lat_top - lat_bot) * (y1 - y0)
        d.line([(x0, y), (x1, y)], fill=(196, 214, 226), width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # ocean labels
    d.text(proj(-155, 18), "PACIFIC", font=F(10), fill=(110, 140, 160))
    d.text(proj(155, 5), "PACIFIC", font=F(10), fill=(110, 140, 160))
    d.text(proj(-30, -8), "ATLANTIC", font=F(10), fill=(110, 140, 160))
    d.text(proj(75, -28), "INDIAN", font=F(10), fill=(110, 140, 160))
    d.text(proj(75, -34), "OCEAN", font=F(10), fill=(110, 140, 160))
    d.text(proj(-95, 68), "ARCTIC", font=F(9), fill=(110, 140, 160))
    # pins
    by_n = {c["n"]: c for c in CARDS}
    for n in range(1, 14):
        c = by_n[n]
        lon, lat = c["pin"]
        x, y = proj(lon, lat)
        dx, dy = PIN_DXDY.get(n, (0, 0))
        x += dx
        y += dy
        r = 10
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
        t = str(n)
        fw = tw(d, t, FB(11))
        d.text((x - fw / 2, y - 8), t, font=FB(11), fill=(255, 255, 255))
    return proj

def label_chip(d, x, y, label):
    colors = {"OFFICIAL": TEAL, "REPORTED": NAVY, "CLAIM": (150, 60, 20), "SOURCES": (110, 90, 20)}
    col = colors.get(label, NAVY)
    f = FB(8)
    w = tw(d, label, f) + 8
    d.rounded_rectangle([x, y, x + w, y + 13], radius=6, fill=col)
    d.text((x + 4, y + 2), label, font=f, fill=(255, 255, 255))
    return w

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = M

    # ---------- header ----------
    d.text((M, y), "THE WORLD IN ONE PICTURE  \u00b7  MAKE.FUN NEWS-IMAGE", font=FB(11), fill=MUTED)
    d.text((W - M - tw(d, "40 STORIES  \u00b7  12 REGIONS  \u00b7  20 FIELDS", FB(11)), y),
           "40 STORIES  \u00b7  12 REGIONS  \u00b7  20 FIELDS", font=FB(11), fill=RED)
    y += 18
    d.text((M, y), "THURSDAY 3 DECEMBER 2026", font=FB(28), fill=NAVY)
    y += 34
    d.text((M, y), "The news of the day, verified against named sources \u2014 numbered pins mark the 13 biggest stories below.",
           font=F(11), fill=INK)
    y += 17
    d.line([(M, y), (W - M, y)], fill=NAVY, width=2)
    y += 7

    # ---------- map ----------
    map_title = "THE MAP \u2014 13 BIG STORIES, NUMBERED  (pin = story card below)"
    d.text((M, y), map_title, font=FB(11), fill=NAVY)
    y += 15
    map_y0, map_y1 = y, y + 124
    draw_map(d, M, map_y0, W - M, map_y1)
    y = map_y1 + 7

    # ---------- cards ----------
    cards_y0 = y
    col_w = (CW - 2 * 10) // 3
    band_h = 420
    d.text((M, cards_y0), "THE 13 BIG STORIES", font=FB(11), fill=NAVY)
    cards_top = cards_y0 + 15
    for ci, (col_name, nums) in enumerate(COLUMNS):
        x0 = M + ci * (col_w + 10)
        d.text((x0, cards_top), col_name, font=FB(10), fill=RED)
        col_top = cards_top + 14
        n = len(nums)
        ch = (band_h - 15 - 14 - (n - 1) * 6) // n
        cy = col_top
        for num in nums:
            c = next(cc for cc in CARDS if cc["n"] == num)
            d.rounded_rectangle([x0, cy, x0 + col_w, cy + ch], radius=5, fill=CARD_BG, outline=RULE)
            big = ch >= 110
            # source chip at top-right; pin + headline share the top row
            chip_w = label_chip(d, x0 + col_w - 66, cy + 6, c["label"])
            # pin number
            d.ellipse([x0 + 6, cy + 6, x0 + 24, cy + 24], fill=RED)
            t = str(num)
            d.text((x0 + 15 - tw(d, t, FB(11)) / 2, cy + 9), t, font=FB(11), fill=(255, 255, 255))
            tx = x0 + 29
            twd = col_w - 29 - 72
            # headline
            hl = c["headline"]
            hf = FB(12)
            while tw(d, hl, hf) > twd and hf.size > 9:
                hf = FB(hf.size - 1)
            d.text((tx, cy + 6), hl, font=hf, fill=INK)
            # region / field
            d.text((tx, cy + 22), f"{c['region'].upper()}  \u00b7  {c['field'].upper()}  \u00b7  {c['place'].upper()}",
                   font=F(8), fill=MUTED)
            # summary
            slines, sf = fit_lines(d, c["summary"], F(10), col_w - 34, 3 if big else 2)
            sy = cy + 34
            for ln in slines:
                d.text((tx, sy), ln, font=sf, fill=INK)
                sy += sf.size + 2
            # why it matters
            wy = sy + 1
            wlines, wf = fit_lines(d, "WHY: " + c["why"], FI(9), col_w - 34, 2 if big else 1)
            for ln in wlines:
                d.text((tx, wy), ln, font=wf, fill=(90, 60, 10))
                wy += wf.size + 2
            # source name (big cards only) at the bottom
            if big:
                src = c["source"]
                sf2 = F(8)
                while tw(d, src, sf2) > col_w - 34 and sf2.size > 7:
                    sf2 = F(sf2.size - 1)
                d.text((tx, cy + ch - 15), src, font=sf2, fill=MUTED)
            cy += ch + 6
    y = cards_y0 + band_h

    # ---------- numbers bar ----------
    d.rounded_rectangle([M, y, W - M, y + 40], radius=5, fill=NAVY)
    d.text((M + 10, y + 3), "THE DAY IN NUMBERS", font=FB(10), fill=(255, 210, 90))
    seg_w = (CW - 20) / len(NUMBERS)
    for i, (big, small) in enumerate(NUMBERS):
        cx = M + 10 + seg_w * i
        bf = FB(14)
        while tw(d, big, bf) > seg_w - 8 and bf.size > 10:
            bf = FB(bf.size - 1)
        d.text((cx + (seg_w - tw(d, big, bf)) / 2, y + 15), big, font=bf, fill=(255, 255, 255))
        sf = F(8)
        while tw(d, small, sf) > seg_w - 4 and sf.size > 7:
            sf = F(sf.size - 1)
        d.text((cx + (seg_w - tw(d, small, sf)) / 2, y + 29), small, font=sf, fill=(190, 205, 225))
    y += 40 + 7

    # ---------- one-liners ----------
    d.text((M, y), "THE REST OF THE DAY \u2014 27 MORE STORIES IN ONE LINE EACH", font=FB(11), fill=NAVY)
    y += 15
    ol_y0 = y
    rows = 9
    row_h = 18
    col_w2 = (CW - 2 * 10) // 3
    for ci in range(3):
        x0 = M + ci * (col_w2 + 10)
        for ri in range(rows):
            s = ONELINERS[ci * rows + ri]
            yy = ol_y0 + ri * row_h
            d.text((x0, yy), f"{s['n']}", font=FB(9), fill=RED)
            lw = tw(d, s["label"], FB(7))
            txt = s["text"]
            f = F(10)
            avail = col_w2 - 20 - lw - 6
            while tw(d, txt, f) > avail and f.size > 8:
                f = F(f.size - 1)
            d.text((x0 + 18, yy), txt, font=f, fill=INK)
            d.text((x0 + col_w2 - lw, yy + 1), s["label"], font=FB(7), fill=MUTED)
    y = ol_y0 + rows * row_h + 5

    # ---------- timeline ----------
    d.text((M, y), "HOW THE WEEK BUILT TO TODAY  (UTC)", font=FB(11), fill=NAVY)
    y += 14
    tl_y = y
    d.line([(M + 4, tl_y + 4), (W - M - 4, tl_y + 4)], fill=RULE, width=2)
    seg = CW / len(TIMELINE)
    for i, (dt, txt) in enumerate(TIMELINE):
        cx = M + seg * i + seg / 2
        d.ellipse([cx - 5, tl_y - 1, cx + 5, tl_y + 9], fill=RED, outline=(255, 255, 255), width=2)
        df = FB(10)
        d.text((cx - tw(d, dt, df) / 2, tl_y + 12), dt, font=df, fill=NAVY)
        tf = F(8)
        lines = wrap(d, txt, tf, seg - 8)
        ly = tl_y + 24
        for ln in lines[:2]:
            d.text((cx - tw(d, ln, tf) / 2, ly), ln, font=tf, fill=INK)
            ly += 10
    y = tl_y + 40

    # ---------- date check ----------
    d.rounded_rectangle([M, y, W - M, y + 38], radius=5, outline=GOLD, width=2, fill=(255, 251, 235))
    d.text((M + 8, y + 3), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", font=FB(10), fill=GOLD)
    dc = "  \u00b7  ".join(DATE_CHECK)
    lines, _ = fit_lines(d, dc, F(9), CW - 16, 2)
    ly = y + 15
    for ln in lines:
        d.text((M + 8, ly), ln, font=F(9), fill=INK)
        ly += 11
    y += 38 + 5

    # ---------- footer ----------
    d.line([(M, y), (W - M, y)], fill=RULE, width=1)
    y += 4
    f1 = ("CLAIM = asserted but disputed or single-source  \u00b7  OFFICIAL = government, company or UN statement  \u00b7  "
          "REPORTED = wire reporting  \u00b7  SOURCES = via 3 Dec news roundups.")
    d.text((M, y), f1, font=F(8), fill=MUTED)
    y += 10
    f2 = ("Sources: Reuters, AP, BBC, Xinhua, Berkshire Hathaway, Pentagon, EUNAVFOR, OHCHR, SAPS, USGS, OUP, IOM.  "
          "Built 3 Dec 2026, 00:00\u201308:00 UTC \u2014 the day is still young; watch for the evening refresh.")
    d.text((M, y), f2, font=F(8), fill=MUTED)
    y += 10
    d.text((M, y), "ROUTE C \u00b7 MAP-LED  \u00b7  news-image-20261203  \u00b7  make.fun", font=FB(8), fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")
    if y > H - 4:
        print("WARNING: content overflow, last y =", y)

if __name__ == "__main__":
    main()
