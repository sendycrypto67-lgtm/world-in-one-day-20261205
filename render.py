# render.py — draws the news front page for Saturday 5 December 2026.
# Build-time only: the entry program (main.ts) just copies the PNG it makes.
# Deterministic: same inputs, same bytes (PIL writes no timestamps into PNG).
# Run: python3 render.py  ->  entry.png (1024x1024, under 1 MiB)

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (20, 20, 20)
RED = (178, 34, 24)
NAVY = (20, 42, 84)
GOLD = (201, 162, 39)
GRAY = (90, 86, 78)
DARK = (20, 33, 61)
WHITE = (255, 255, 255)
GREEN = (0, 102, 62)
BLUE = (24, 90, 160)
ORANGE = (232, 126, 32)
BTC = (247, 147, 26)
LIGHTRED = (246, 220, 214)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Outer frame
d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=3)

# ---------- Masthead ----------
center(d, 24, "THE WORLD IN ONE DAY", font(SERIF_B, 66), INK)
d.line([28, 112, W - 28, 112], fill=INK, width=3)
center(d, 122, "SATURDAY, 5 DECEMBER 2026", font(SANS_B, 26), INK)
center(d, 150, "WORLD SOIL DAY  •  INTERNATIONAL VOLUNTEER DAY",
       font(SANS_B, 13), GRAY)
d.line([28, 172, W - 28, 172], fill=INK, width=2)
d.line([28, 177, W - 28, 177], fill=INK, width=1)

# ---------- Lead story: Bitcoin below $50,000 ----------
LX0, LY0, LX1, LY1 = 28, 190, W - 28, 478
d.rectangle([LX0, LY0, LX1, LY1], fill=WHITE, outline=INK, width=2)
d.text((48, 204), "THE LEAD STORY", font=font(SANS_B, 15), fill=RED)
d.text((48, 228), "BITCOIN BREAKS", font=font(SERIF_B, 54), fill=INK)
d.text((48, 286), "BELOW $50,000", font=font(SERIF_B, 54), fill=INK)
d.text((48, 352), "AI encryption scare triggers worst week since 2022",
       font=font(SANS_B, 20), fill=INK)
body = ("The NSA warns AI findings could threaten crypto encryption. "
        "Bitcoin falls to about $48,500, down 18% in a week. "
        "No attack has been shown.")
for i, line in enumerate(wrap(d, body, font(SANS, 19), 556)):
    d.text((48, 392 + i * 26), line, font=font(SANS, 19), fill=(60, 58, 52))

# Price chart: $54,000 Thursday to ~$48,500 Friday, red $50,000 line
cx0, cy0, cx1, cy1 = 668, 216, 956, 420
d.rectangle([cx0, cy0, cx1, cy1], fill=(253, 250, 244), outline=INK, width=2)
# y scale: $56,000 top, $46,000 bottom
def py(price):
    return cy1 - (price - 46000) / (56000 - 46000) * (cy1 - cy0)
# falling price line: Thu $54,200 -> Fri $48,500 (fill drawn first so
# gridline labels stay visible on top of it)
pts = [(cx0 + 8, py(54200)), (cx0 + 70, py(53100)), (cx0 + 130, py(52400)),
       (cx0 + 185, py(49800)), (cx0 + 235, py(49200)), (cx1 - 10, py(48500))]
d.polygon(pts + [(cx1 - 10, cy1), (cx0 + 8, cy1)], fill=LIGHTRED)
# gridlines + labels
for price in (56000, 52000, 48000):
    y = py(price)
    d.line([cx0, y, cx1, y], fill=(220, 216, 208), width=1)
    d.text((cx0 + 6, y - 18), f"${price // 1000}k", font=font(SANS_B, 12), fill=GRAY)
# dashed $50,000 line
y50 = py(50000)
for x in range(cx0, cx1, 12):
    d.line([x, y50, min(x + 7, cx1), y50], fill=RED, width=2)
d.text((cx0 + 6, y50 + 4), "$50,000", font=font(SANS_B, 12), fill=RED)
d.line(pts, fill=RED, width=4, joint="curve")
for (x, y) in (pts[0], pts[-1]):
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=INK, width=1)
d.text((cx0 + 8, py(54200) - 22), "THU $54,200", font=font(SANS_B, 12), fill=INK)
d.text((cx1 - 92, py(48500) + 8), "FRI $48,500", font=font(SANS_B, 12), fill=RED)
# Bitcoin badge under the chart
d.rectangle([668, 436, 956, 466], fill=BTC)
center(d, 440, "FEAR INDEX 4/100 — A RECORD LOW", font(SANS_B, 14), WHITE, 668, 956)

# ---------- Row 2: Bolton / Lebanon ----------
def panel(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=INK, width=2)


PY0, PY1 = 494, 748
# Panel A: Bolton jailed
panel(28, PY0, 500, PY1)
d.text((48, 510), "UNITED STATES", font=font(SANS_B, 14), fill=RED)
d.text((48, 532), "SIX MONTHS FOR", font=font(SERIF_B, 30), fill=INK)
d.text((48, 566), "BOLTON", font=font(SERIF_B, 30), fill=INK)
bolt = ("Trump's ex-adviser John Bolton, 78, is jailed for keeping classified "
        "files. Prosecutors sought five years; the fine is $2.25 million.")
for i, line in enumerate(wrap(d, bolt, font(SANS, 18), 432)):
    d.text((48, 612 + i * 24), line, font=font(SANS, 18), fill=(60, 58, 52))
# Prison bars, clear of the body text
for k in range(6):
    x = 392 + k * 16
    d.rectangle([x, 686, x + 8, 734], fill=INK)
d.text((48, 700), "SELF-SURRENDER FEB. 8", font=font(SANS_B, 13), fill=GRAY)

# Panel B: Lebanon grenade attack
panel(524, PY0, 996, PY1)
d.text((544, 510), "MIDDLE EAST", font=font(SANS_B, 14), fill=RED)
d.text((544, 532), "BLAST AT THE", font=font(SERIF_B, 30), fill=INK)
d.text((544, 566), "PROTEST", font=font(SERIF_B, 30), fill=INK)
leb = ("A grenade attack wounds three Lebanese soldiers amid Hezbollah "
       "protests, the day's most reported story around the world.")
for i, line in enumerate(wrap(d, leb, font(SANS, 18), 432)):
    d.text((544, 612 + i * 24), line, font=font(SANS, 18), fill=(60, 58, 52))
# Blast starburst
import math
bx, by = 938, 700
burst = []
for k in range(16):
    r = 26 if k % 2 == 0 else 11
    a = -math.pi / 2 + k * math.pi / 8
    burst.append((bx + r * math.cos(a), by + r * math.sin(a)))
d.polygon(burst, fill=RED, outline=INK, width=1)
d.text((544, 724), "3 SOLDIERS WOUNDED", font=font(SANS_B, 14), fill=GRAY)

# ---------- Row 3: Putin / Kyiv ----------
QY0, QY1 = 764, 936
panel(28, QY0, 500, QY1)
d.text((48, 780), "RUSSIA", font=font(SANS_B, 14), fill=RED)
d.text((48, 802), "PUTIN: DONBAS", font=font(SERIF_B, 28), fill=INK)
d.text((48, 834), "OR WAR", font=font(SERIF_B, 28), fill=INK)
put = ("Putin, in India, says Russia will take Donbas by force unless "
       "Kyiv withdraws.")
for i, line in enumerate(wrap(d, put, font(SANS, 17), 432)):
    d.text((48, 872 + i * 22), line, font=font(SANS, 17), fill=(60, 58, 52))
# Red arrow pointing right, top-right of the panel, clear of the text
d.line([330, 822, 462, 822], fill=RED, width=6)
d.polygon([(462, 810), (486, 822), (462, 834)], fill=RED)
d.text((330, 844), "WITKOFF: \u2018VERY USEFUL\u2019", font=font(SANS_B, 12), fill=GRAY)

panel(524, QY0, 996, QY1)
d.text((544, 780), "EUROPE", font=font(SANS_B, 14), fill=RED)
d.text((544, 802), "KYIV HIT A THIRD", font=font(SERIF_B, 28), fill=INK)
d.text((544, 834), "DAY", font=font(SERIF_B, 28), fill=INK)
kyiv = ("Eight killed Thursday, four at the Oasis mall. Germany summons "
        "the envoy and sends more missiles.")
for i, line in enumerate(wrap(d, kyiv, font(SANS, 17), 432)):
    d.text((544, 872 + i * 22), line, font=font(SANS, 17), fill=(60, 58, 52))
# Smoke columns over a flame base, top-right of the panel, clear of the text
for sx in (890, 918, 946):
    d.ellipse([sx - 12, 794, sx + 12, 820], fill=(120, 118, 110))
    d.rectangle([sx - 8, 810, sx + 8, 832], fill=(120, 118, 110))
d.polygon([(882, 838), (898, 816), (914, 838)], fill=ORANGE, outline=INK, width=1)
d.polygon([(918, 838), (934, 814), (950, 838)], fill=ORANGE, outline=INK, width=1)
d.text((862, 848), "OASIS MALL, OBOLON", font=font(SANS_B, 12), fill=GRAY)

# ---------- Footer ticker ----------
d.rectangle([28, 946, 996, 1002], fill=DARK)
ticker = ("ALSO TODAY:  RBI lifts repo rate to 6%  \u2022  "
          "Fort Hood execution goes ahead  \u2022  "
          "Gukesh draws Game 9, Sindarov leads by 2  \u2022  "
          "Sarov nuclear fire kills 5  \u2022  "
          "UN seeks $2.8bn for Horn of Africa")
tlines = wrap(d, ticker, font(SANS_B, 16), 936)
for i, line in enumerate(tlines[:2]):
    d.text((48, 954 + i * 21), line, font=font(SANS_B, 16), fill=WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
