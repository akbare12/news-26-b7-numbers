"""Render entry.png for make.fun news-image-20261126 (Thursday 26 Nov 2026).
Layout V5: masthead, DATE CHECK strip, 3 hero columns with big-number badges,
10 cards (2 rows x 5), full-width map with numbered pins + legend, ALSO strip,
footer. All facts from KANON-20261126.md (verified 26 Nov 2026).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FDS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


NAVY = (15, 42, 74)
NAVY2 = (23, 63, 105)
INK = (18, 22, 28)
MUT = (92, 102, 114)
LINE = (205, 212, 220)
BG = (255, 255, 255)
CARD = (244, 246, 248)
AMBER = (255, 196, 66)
AMBER_BG = (255, 243, 205)
RED = (178, 34, 34)
GREEN = (27, 120, 55)
GOLD = (176, 124, 0)

HEROES = [
    {"num": "100", "tag": "USA  |  NEW YORK", "cls": "C",
     "head": "MACY'S 100TH PARADE POSTPONED",
     "deck": "Thanksgiving parade delayed by a huge storm - first weather postponement in 100 years.",
     "stat": "GUSTS 60 MPH  |  BACK SAT 28 NOV, 08:30 ET",     "why": "WHY IT MATTERS: America's most-watched parade, a century old, stopped by weather on Thanksgiving Day itself.",
     "art": "balloon"},
    {"num": "2M", "tag": "GULF  |  HORMUZ", "cls": "CL",
     "head": "IRGC CLAIMS 2 TANKERS HIT BY MINES",
     "deck": "Iran says two tankers exploded near Khasab; one carries 2 million barrels. Claim unverified.",
     "stat": "BRENT $93.8  -  BLAST 50 NM W OF DUBAI",
     "why": "WHY IT MATTERS: The world's busiest oil chokepoint under fire as the Iran war widens.",
     "art": "tanker"},
    {"num": "14", "tag": "GLOBAL  |  MARKETS", "cls": "C",
     "head": "TRUMP TARIFFS: MARKETS REBOUND",
     "deck": "Stocks rally as new levies are judged milder than feared - no stacking on July tariffs.",
     "stat": "STOXX +1.6%  -  MSCI +0.4%  -  FUTURES +0.5%",
     "why": "WHY IT MATTERS: Fourteen partners face new tariffs, but relief rallies show the salvo landed softer than feared.",
     "art": "chart"},
]

CARDS = [
    ("C", "GAZA", "ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
     "Khaled Abu Nada and his wife die in a Deir al-Balah strike.",
     "9 KILLED - 3RD NIGHT RUNNING"),
    ("C", "UKRAINE", "RUSSIAN MISSILE HITS KYIV MALL",
     "Ballistic strike wounds 7; 113 drones in the night raid.",
     "7 WOUNDED - 113 DRONES"),
    ("C", "INDONESIA", "BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "Illegal gold mine floods 100 m underground after heavy rain.",
     "13 DEAD - 13 MISSING"),
    ("R", "ISRAEL", "JUDGE URGES DROP OF NETANYAHU BRIBERY CASE",
     "Prosecutors urged to drop Case 4000, the only bribery charge.",
     "CASE 4000 - ONLY BRIBERY"),
    ("C", "NORTH KOREA", "KIM TOURS NUCLEAR PLANT, URGES TACTICAL ARMS",
     "Kim Jong Un pushes wider use of tactical nuclear weapons.",
     "KCNA - THU 26 NOV"),
    ("C", "SPACE", "FCC CLEARS SPACEX 'STARMIND': 1M SATELLITES",
     "First US nod for orbital data centres with AI chips aboard.",
     "1M MODULES - OK'D 25 NOV"),
    ("C", "BRITAIN", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic; year to June 2026.",
     "77,000 - LOWEST SINCE 1997"),    ("C", "RUSSIA", "RUSSIA APPROVES RECORD POST-SOVIET MILITARY BUDGET",
     "Moscow locks in its biggest defence budget since Soviet times.",
     "RECORD POST-SOVIET BUDGET"),
    ("C", "THAILAND", "BANGKOK OIL DEPOT BLAST INJURES 7",
     "Blast at a Bangkok oil depot; fire out in about 30 minutes.",
     "7 INJURED - EVAC ALERT"),
    ("C", "GERMANY", "GERMANY ARRESTS 2 OVER SYNAGOGUE PLOT",
     "Iraqi suspects held in Cologne and Heidelberg; raids follow.",
     "2 HELD - COLOGNE + HEIDELBERG"),
]

ALSO = [  # (class letter, story) - every item carries its C/R/CL letter
    ("R", "Eisenkot seals first Israel coalition deal"),
    ("C", "Merz warns Russia's aims go beyond Ukraine"),
    ("R", "Britain on alert over drone threat to airbases"),
    ("C", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    ("C", "Poundland enters administration; 11,000 jobs at risk"),
    ("C", "Malaysia sues Google for $146M over harmful content"),
    ("C", "Kenya court halts US-backed Ebola facility"),
    ("R", "Belarus offers to fly Zelensky to Moscow; he declines"),
    ("C", "Kushner calls Putin a 'significant figure' of politics"),
    ("C", "Estonia decides to close its border"),
    ("C", "Copernicus: longest stretch yet above 2\u00b0C warming"),
    ("R", "Nvidia halts AI server shipments to 4 countries"),
    ("C", "US Bitcoin funds hit a record $4.94bn"),
    ("C", "Philadelphia's oldest Thanksgiving parade cancelled"),
    ("C", "NYC Mayor Mamdani to miss Saturday parade after foot surgery"),
    ("C", "UKMTO: blast 50 nm west of Dubai; crew safe, no damage"),
    ("C", "Saudi defences down 2 ballistic missiles aimed at Riyadh"),
    ("C", "OPEC+ to meet 29 Nov on 2027 output"),
    ("C", "Gold $3,572/oz, down 8% in a month"),
    ("C", "Nvidia \u22123.91% to $149.30 on Wednesday"),
    ("C", "Wall Street shut for Thanksgiving; S&P futures +0.5%"),
    ("R", "Ukraine drones hit Savasleyka base; 5 jets damaged"),
    ("C", "Couple aged 37 and 38 killed in Kharkiv strike"),
    ("C", "18 wounded in Kryvyi Rih attack"),
    ("CL", "Cargo ship near Odesa claimed hit"),
    ("C", "UN rights chief Turk warns of atrocity-crime risk in Gaza"),
    ("C", "NYC balloon rule: no giants if gusts top 34 mph"),
    ("C", "Wind warning for NYC from 10:00 Thu; gusts to 60 mph"),
    ("C", "Dollar flat at 103.71"),
    ("C", "WTI +0.2% to $83.32 on Thursday"),
    ("C", "Brent closed Wed +3.5% at $94.61 a barrel"),
    ("C", "S&P 500 \u22120.25% Wed; Nasdaq \u22120.62%, at one point \u22124%"),
    ("C", "Dow +0.33% Wed as Nvidia slid"),
    ("C", "Nvidia $2.3tn below its October peak"),
    ("R", "Subkhankulovo pumping station burns, 1,300 km from border"),
    ("C", "Parade halted 1942-44 for WWII, never before for weather"),
]

PINS = [  # (number, lon, lat, label)
    (1, -74.0, 40.7, "NEW YORK - PARADE"),
    (2, 56.5, 26.5, "HORMUZ - TANKERS"),
    (3, 30.5, 50.4, "KYIV - MISSILE"),
    (4, 34.5, 31.5, "GAZA - STRIKE"),
    (5, 106.8, -6.6, "BOGOR - MINE FLOOD"),
    (6, 100.5, 13.75, "BANGKOK - DEPOT BLAST"),
    (7, -0.1, 51.5, "LONDON - MIGRATION"),
    (8, 13.4, 52.5, "BERLIN - PLOT ARRESTS"),
    (9, 125.75, 39.0, "PYONGYANG - NUCLEAR"),
    (10, 37.6, 55.75, "MOSCOW - BUDGET"),
]

CLS_COLOR = {"C": GREEN, "R": (176, 124, 0), "CL": RED}


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines, each fitting max_w."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(draw, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def shrink_to_fit(draw, s, path, size, max_w, min_size=7):
    """Largest font size (<= size) that fits max_w; asserts it fits."""
    sz = size
    while sz > min_size and text_w(draw, s, font(path, sz)) > max_w:
        sz -= 1
    f = font(path, sz)
    assert text_w(draw, s, f) <= max_w, "LINE TOO WIDE: %r" % s
    return f


def cls_badge(d, x, y, cls, s=16):
    """Letter badge: C green, R gold, CL red. Returns width used."""
    col = CLS_COLOR[cls]
    w = 20 if cls != "CL" else 30
    d.rounded_rectangle([x, y, x + w, y + s], radius=3, fill=col)
    d.text((x + w / 2, y + s / 2), cls, font=font(FDB, 11),
           fill=(255, 255, 255), anchor="mm")
    return w


def draw_balloon_art(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 232, 245))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(120, 128, 136))
    for i in range(5):
        d.line([x0 + 8 + i * 4, y1 - 26, x0 + 8 + i * 4, y1], fill=(90, 96, 104))
    cx = x0 + (x1 - x0) // 2 - 30
    cy = y0 + 52
    d.ellipse([cx - 52, cy - 38, cx + 52, cy + 30], fill=(226, 84, 66),
              outline=(140, 40, 30), width=2)
    d.ellipse([cx + 58, cy - 22, cx + 118, cy + 28], fill=(240, 178, 52),
              outline=(150, 100, 20), width=2)
    d.ellipse([cx - 118, cy - 18, cx - 62, cy + 26], fill=(66, 120, 190),
              outline=(30, 70, 130), width=2)
    d.polygon([(cx - 52, cy + 28), (cx - 34, cy + 52), (cx - 18, cy + 28)],
              fill=(226, 84, 66))
    d.polygon([(cx + 62, cy + 26), (cx + 78, cy + 48), (cx + 96, cy + 26)],
              fill=(240, 178, 52))


def draw_tanker_art(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(250, 226, 190))
    d.rectangle([x0, y1 - 34, x1, y1], fill=(38, 84, 124))
    for i in range(6):
        d.arc([x0 + 10 + i * 52, y1 - 44, x0 + 52 + i * 52, y1 - 14],
              0, 180, fill=(120, 170, 210), width=2)
    hx, hy = x0 + (x1 - x0) // 2, y0 + 46
    d.rectangle([hx - 110, hy - 6, hx + 110, hy + 22], fill=(60, 60, 66))
    d.rectangle([hx + 52, hy - 30, hx + 100, hy - 6], fill=(90, 90, 96))
    for j, fy in enumerate([hy - 44, hy - 66, hy - 88]):
        d.ellipse([hx - 8 + j * 14, fy - 10, hx + 8 + j * 14, fy + 10],
                  fill=(255, 176, 32), outline=(200, 90, 0), width=2)
    d.polygon([(hx - 8, hy - 44), (hx + 4, hy - 30), (hx + 16, hy - 44)],
              fill=(255, 120, 20))


def draw_chart_art(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 240, 224))
    d.line([x0 + 14, y1 - 18, x1 - 14, y1 - 18], fill=(120, 130, 120), width=2)
    vals = [26, 34, 30, 44, 40, 56, 52, 70, 66, 84]
    bw = (x1 - x0 - 40) // len(vals)
    for i, v in enumerate(vals):
        bx = x0 + 20 + i * bw
        top = y1 - 18 - v
        d.rectangle([bx + 3, top, bx + bw - 3, y1 - 18], fill=(27, 120, 55))
    d.line([x0 + 20, y1 - 18 - 26, x1 - 24, y1 - 18 - 84], fill=(178, 34, 34),
           width=3)
    d.ellipse([x1 - 30, y1 - 18 - 90, x1 - 18, y1 - 18 - 78],
              fill=(178, 34, 34))


ART = {"balloon": draw_balloon_art, "tanker": draw_tanker_art,
       "chart": draw_chart_art}


def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=AMBER)
    d.text((16, 14), "THE WORLD IN ONE PAGE", font=font(FDS, 34),
           fill=(255, 255, 255))
    f = shrink_to_fit(d, "THURSDAY 26 NOVEMBER 2026", FDB, 24, 400)
    d.text((W - 16, 22), "THURSDAY 26 NOVEMBER 2026", font=f,
           fill=AMBER, anchor="ra")
    d.text((16, 58), "49 stories  |  10+ regions  |  all from 26 Nov 2026",
           font=font(FDB, 14), fill=(200, 214, 228))
    d.text((W - 16, 58), "C = CONFIRMED   R = REPORTED   CL = CLAIM",
           font=font(FDB, 12), fill=(200, 214, 228), anchor="ra")


def draw_datecheck(d):
    d.rectangle([0, 88, W, 126], fill=AMBER_BG)
    d.line([0, 126, W, 126], fill=LINE, width=1)
    l1 = "DATE CHECK - NOT 26 NOV:  COP31 failed (22 Nov)  |  Shenzhou-24 launch (25 Nov)  |  Cairo tanker blast (25 Nov)"
    l2 = "Cartagena hostages freed (25 Nov)  |  Australia-Solomon pact (25 Nov)  |  UK energy +26% (25 Nov)  |  Huawei verdict (24 Nov)"
    f1 = shrink_to_fit(d, l1, FDB, 13, W - 32)
    f2 = shrink_to_fit(d, l2, FDB, 13, W - 32)
    d.text((16, 93), l1, font=f1, fill=(90, 50, 0))
    d.text((16, 110), l2, font=f2, fill=(90, 50, 0))


def draw_heroes(d):
    y0, y1 = 134, 372
    hw, gap = 328, 8
    for i, h in enumerate(HEROES):
        x0 = 8 + i * (hw + gap)
        x1 = x0 + hw
        d.rectangle([x0, y0, x1, y1], outline=LINE, width=1, fill=(255, 255, 255))
        ART[h["art"]](d, (x0 + 1, y0 + 1, x1 - 1, y0 + 88))
        # big-number badge: solid opaque chip over the scene corner
        bx, by = x0 + 10, y0 + 10
        bw = 74 if len(h["num"]) <= 2 else 96
        d.rounded_rectangle([bx, by, bx + bw, by + 40], radius=6,
                            fill=NAVY, outline=(255, 255, 255), width=2)
        d.text((bx + bw / 2, by + 20), h["num"], font=font(FDB, 24),
               fill=AMBER, anchor="mm")
        # solid label band BELOW the art - never text on the art itself
        ly = y0 + 88
        d.rectangle([x0 + 1, ly, x1 - 1, y1 - 1], fill=(255, 255, 255))
        bw2 = cls_badge(d, x0 + 10, ly + 6, h["cls"])
        tf = shrink_to_fit(d, h["tag"], FDB, 12, hw - 24 - bw2 - 6)
        d.text((x0 + 10 + bw2 + 6, ly + 6), h["tag"], font=tf, fill=MUT)
        hf = font(FDB, 17)
        lines = wrap(d, h["head"], hf, hw - 20)
        yy = ly + 26
        for ln in lines[:2]:
            d.text((x0 + 10, yy), ln, font=hf, fill=INK)
            yy += 19
        df = font(FD, 12)
        dlines = wrap(d, h["deck"], df, hw - 20)
        for ln in dlines[:2]:
            d.text((x0 + 10, yy), ln, font=df, fill=(60, 68, 78))
            yy += 14
        sf = shrink_to_fit(d, h["stat"], FDB, 11, hw - 20)
        d.text((x0 + 10, y1 - 42), h["stat"], font=sf, fill=NAVY2)
        wf = font(FD, 10)
        wlines = wrap(d, h["why"], wf, hw - 20)
        assert len(wlines) <= 2, "WHY too long: %r" % h["why"]
        wy = y1 - 28
        for ln in wlines:
            d.text((x0 + 10, wy), ln, font=wf, fill=MUT)
            wy += 13


def draw_cards(d):
    y0 = 380
    cw, ch, gap = 197, 146, 8
    for i, (cls, region, head, deck, stat) in enumerate(CARDS):
        r, c = divmod(i, 5)
        x0 = 8 + c * (cw + gap)
        x1 = x0 + cw
        yy0 = y0 + r * (ch + gap)
        yy1 = yy0 + ch
        d.rectangle([x0, yy0, x1, yy1], outline=LINE, width=1, fill=CARD)
        bw = cls_badge(d, x0 + 8, yy0 + 8, cls)
        rf = shrink_to_fit(d, region, FDB, 11, cw - 16 - bw - 5)
        d.text((x0 + 8 + bw + 5, yy0 + 8), region, font=rf, fill=MUT)
        hf = font(FDB, 13)
        lines = wrap(d, head, hf, cw - 16)
        y = yy0 + 30
        for ln in lines[:3]:
            d.text((x0 + 8, y), ln, font=hf, fill=INK)
            y += 16
        df = font(FD, 11)
        dlines = wrap(d, deck, df, cw - 16)
        for ln in dlines[:2]:
            d.text((x0 + 8, y), ln, font=df, fill=(60, 68, 78))
            y += 14
        sf = shrink_to_fit(d, stat, FDB, 10, cw - 16)
        d.text((x0 + 8, yy1 - 18), stat, font=sf, fill=NAVY2)


def draw_map(d):
    y0, y1 = 688, 800
    d.rectangle([8, y0, 1016, y1], outline=LINE, width=1, fill=(255, 255, 255))
    d.text((16, y0 + 5), "WHERE IT HAPPENED - 26 NOVEMBER 2026",
           font=font(FDB, 12), fill=NAVY2)
    mx0, my0, mx1, my1 = 16, 712, 632, 796
    d.rectangle([mx0, my0, mx1, my1], fill=(196, 222, 240))
    # abstract continents (light land shapes, equirectangular frame)
    for box in [(30, 716, 210, 758), (190, 762, 258, 796), (300, 714, 362, 738),
                (310, 738, 382, 782), (382, 712, 600, 762), (540, 772, 600, 792)]:
        d.ellipse(box, fill=(226, 230, 214), outline=(190, 196, 182), width=1)
    nudge = {3: (-4, 3), 8: (-2, -3), 10: (3, -3)}
    for num, lon, lat, label in PINS:
        x = mx0 + (lon + 170) / 360.0 * (mx1 - mx0)
        y = my1 - (lat + 55) / 130.0 * (my1 - my0)
        dx, dy = nudge.get(num, (0, 0))
        x, y = x + dx, y + dy
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        nf = font(FDB, 10 if num < 10 else 8)
        d.text((x, y), str(num), font=nf, fill=(255, 255, 255), anchor="mm")
    # legend: two columns, numbered pins -> real story places
    lx = 648
    lf = font(FDB, 11)
    for i, (num, lon, lat, label) in enumerate(PINS):
        col, row = divmod(i, 5)
        x = lx + col * 188
        y = y0 + 26 + row * 14
        s = "%d  %s" % (num, label)
        f = shrink_to_fit(d, s, FDB, 11, 182)
        d.text((x, y), s, font=f, fill=INK)
    d.text((lx, y1 - 16), "Pins sit on the real places of the stories above.",
           font=font(FD, 10), fill=MUT)


def draw_also(d):
    y0 = 808
    d.text((8, y0), "ALSO ON 26 NOVEMBER - 36 MORE STORIES",
           font=font(FDB, 14), fill=NAVY)
    d.line([8, y0 + 20, 1016, y0 + 20], fill=LINE, width=1)
    colw = 330
    for i, (cls, text) in enumerate(ALSO):
        col, row = divmod(i, 12)
        x = 8 + col * (colw + 6)
        y = y0 + 26 + row * 11
        d.text((x, y), "\u2022", font=font(FDB, 10), fill=INK)
        d.text((x + 10, y), cls, font=font(FDB, 10), fill=CLS_COLOR[cls])
        f = shrink_to_fit(d, text, FD, 10, colw - 28, min_size=9)
        d.text((x + 28, y), text, font=f, fill=INK)


def draw_footer(d):
    y0 = 968
    d.rectangle([0, y0, W, H], fill=NAVY)
    f1 = shrink_to_fit(d, "SOURCES: REUTERS  |  AP  |  BBC  |  CNN  |  XINHUA  |  NPR  |  UKMTO  |  ONS  |  KCNA  |  FCC",
                       FDB, 11, W - 32)
    d.text((16, y0 + 8), "SOURCES: REUTERS  |  AP  |  BBC  |  CNN  |  XINHUA  |  NPR  |  UKMTO  |  ONS  |  KCNA  |  FCC",
           font=f1, fill=(200, 214, 228))
    f2 = shrink_to_fit(d, "All stories happened or were first reported on Thursday 26 November 2026.  -  THE WORLD IN ONE PAGE",
                       FD, 11, W - 32)
    d.text((16, y0 + 26), "All stories happened or were first reported on Thursday 26 November 2026.  -  THE WORLD IN ONE PAGE",
           font=f2, fill=(160, 176, 192))


def main():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 36, "counts"
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    draw_heroes(d)
    draw_cards(d)
    draw_map(d)
    draw_also(d)
    draw_footer(d)
    img.save(OUT, "PNG", optimize=True)
    n = os.path.getsize(OUT)
    print("wrote %s bytes=%d size=%dx%d" % (OUT, n, W, H))
    print("stories=%d (heroes 3 + cards 10 + also %d)" % (3 + 10 + len(ALSO), len(ALSO)))
    assert n <= 1048576, "PNG over 1 MiB"


if __name__ == "__main__":
    main()
