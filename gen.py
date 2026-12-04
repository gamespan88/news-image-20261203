#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Thursday 3 December 2026.
Illustrated front page drawn at 3x and downscaled. All stories verified
against the day's reporting (see brief); scenes are drawn editorial art."""
from PIL import Image, ImageDraw, ImageFont
import math, random

SS = 3
W = 1024 * SS
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, px): return ImageFont.truetype(FD + name, px * SS)
SER = "DejaVuSerif.ttf"; SERB = "DejaVuSerif-Bold.ttf"
SAN = "DejaVuSans.ttf"; SANB = "DejaVuSans-Bold.ttf"; SANO = "DejaVuSans-Oblique.ttf"

img = Image.new("RGB", (W, W), (250, 247, 240))
d = ImageDraw.Draw(img, "RGBA")
NAVY = (13, 34, 64); RED = (178, 34, 44); INK = (24, 26, 30); MUT = (96, 100, 108)
PAPER = (250, 247, 240); CARD = (255, 255, 255); LINE = (203, 199, 188)
GREEN = (22, 110, 62); AMBER = (176, 116, 10); BLUE = (30, 90, 168)

def rr(x, y, w, h, r, **kw): d.rounded_rectangle([x*SS, y*SS, (x+w)*SS, (y+h)*SS], radius=r*SS, **kw)
def rect(x, y, w, h, **kw): d.rectangle([x*SS, y*SS, (x+w)*SS, (y+h)*SS], **kw)
def txt(x, y, s, font, fill=INK, anchor="la"): d.text((x*SS, y*SS), s, font=font, fill=fill, anchor=anchor)
def tw(s, font): return d.textlength(s, font=font) / SS
def cx(center, y, s, font, fill=INK): txt(center - tw(s, font)/2, y, s, font, fill)
def wrap(s, font, width):
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if tw(t, font) <= width: cur = t
        else:
            if cur: out.append(cur)
            cur = w_
    if cur: out.append(cur)
    return out
def lines(x, y, s, font, width, lh, fill=INK, maxn=99):
    for ln in wrap(s, font, width)[:maxn]:
        txt(x, y, ln, font, fill); y += lh
    return y
def chip_rt(x_right, y, s, fill):
    f = F(SANB, 10); w = tw(s, f) + 14
    rr(x_right - w, y, w, 17, 4, fill=fill)
    txt(x_right - w/2, y + 8.5, s, f, (255, 255, 255), anchor="ma")
    return w
def status(x_right, y, s, kind):
    col = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": AMBER}[kind]
    f = F(SANB, 9); w = tw(s, f) + 12
    rr(x_right - w, y, w, 15, 3, outline=col, width=SS)
    txt(x_right - w/2, y + 7.5, s, f, col, anchor="ma")

# ---------------- masthead ----------------
rect(0, 0, 1024, 118, fill=NAVY)
txt(24, 13, "THE WORLD IN ONE DAY", F(SANB, 13), (240, 190, 90))
txt(1000, 13, "33 SOURCED STORIES · 13 DRAWN SCENES · 20 IN BRIEF · ALL TIMES UTC", F(SANB, 10.5), (200, 212, 232), anchor="ra")
txt(24, 30, "Thursday 3 December 2026", F(SERB, 55), (255, 255, 255))
txt(24, 96, "Kyiv mall struck after the all-clear · November breaches 2°C · India backs an 850-seat house · Europa Clipper flies past Earth", F(SER, 14.5), (214, 224, 240))
rect(0, 118, 1024, 4, fill=RED)

# ---------------- in numbers ----------------
txt(24, 130, "THURSDAY", F(SANB, 11), RED); txt(24, 145, "IN NUMBERS", F(SANB, 11), RED)
nums = [("4", "killed in the Kyiv shopping-mall strike"),
        ("+2.05°C", "November heat above pre-industrial, a first"),
        ("550 → 850", "India lower-house seat cap backed"),
        ("181,000", "new US jobless filings, lowest since May 1969"),
        ("3,915", "Nepal flood missing now declared dead"),
        ("20:14 UTC", "Europa Clipper's closest pass by Earth")]
nx = 128
for i, (big, small) in enumerate(nums):
    wdt = 146 if i < 5 else 148
    txt(nx, 128, big, F(SERB, 21), NAVY)
    lines(nx, 154, small, F(SAN, 9), wdt - 10, 11.5, MUT, 3)
    if i < 5: rect(nx + wdt - 4, 128, 1, 52, fill=LINE)
    nx += wdt
rect(0, 186, 1024, 1.5, fill=LINE)

# ---------------- scene helpers ----------------
def scene_box(x, y, w, h, sky):
    rr(x, y, w, h, 5, fill=sky)
    d.rounded_rectangle([x*SS, y*SS, (x+w)*SS, (y+h)*SS], radius=5*SS, outline=(0, 0, 0, 60), width=SS)
def num_badge(x, y, n):
    d.ellipse([(x)*SS, (y)*SS, (x+21)*SS, (y+21)*SS], fill=NAVY)
    txt(x + 10.5, y + 10.5, str(n), F(SANB, 11), (255, 255, 255), anchor="ma")

def sc_mall(x, y, w, h):
    scene_box(x, y, w, h, (196, 214, 228))
    # sky shading bands and a background tower block for depth
    rect(x, y, w, 12, fill=(176, 198, 218))
    rect(x, y + 12, w, 12, fill=(186, 206, 223))
    rr(x + w - 58, y + 18, 40, h - 44, 2, fill=(158, 172, 186), outline=(110, 122, 136), width=SS)
    for i in range(4):
        rect(x + w - 50, y + 26 + i * 12, 10, 7, fill=(120, 150, 175))
        rect(x + w - 34, y + 26 + i * 12, 10, 7, fill=(120, 150, 175))
    rect(x, y + h - 26, w, 26, fill=(120, 128, 138))
    rr(x + 26, y + 26, w - 120, h - 52, 3, fill=(232, 234, 236), outline=(90, 96, 104), width=SS)
    for i in range(6):
        rect(x + 40 + i * 34, y + 40, 24, 20, fill=(120, 160, 190))
    rect(x + 26, y + h - 52, w - 120, 10, fill=(178, 34, 44))
    # fire + smoke at roof right, kept inside the scene
    fx, fy = x + w - 116, y + 44
    for r_, c_ in [(13, (105, 105, 105)), (10, (135, 135, 135)), (7, (168, 168, 168))]:
        d.ellipse([(fx - r_)*SS, (fy - 26 - r_)*SS, (fx + r_)*SS, (fy - 26 + r_)*SS], fill=c_)
    for r_, c_ in [(17, (240, 120, 30)), (11, (250, 170, 40)), (6, (255, 220, 120))]:
        d.ellipse([(fx - r_)*SS, (fy + 8 - r_)*SS, (fx + r_)*SS, (fy + 8 + r_)*SS], fill=c_)
    # drone silhouette top-left with dashed path
    dx, dy = x + 44, y + 16
    for t in range(9):
        rect(dx + 12 + t * 13, dy + 8 + t * 2, 5, 2, fill=(70, 76, 84))
    d.polygon([(dx)*SS, (dy + 14)*SS, (dx + 16)*SS, (dy + 6)*SS, (dx + 30)*SS, (dy + 14)*SS, (dx + 16)*SS, (dy + 18)*SS], fill=(40, 44, 50))
    # fire truck
    rr(x + 14, y + h - 40, 44, 16, 2, fill=(200, 40, 40))
    rect(x + 48, y + h - 46, 12, 8, fill=(200, 40, 40))
    for wx in (x + 22, x + 48):
        d.ellipse([(wx)*SS, (y + h - 28)*SS, (wx + 9)*SS, (y + h - 19)*SS], fill=(30, 30, 30))

def sc_climate(x, y, w, h):
    scene_box(x, y, w, h, (16, 38, 66))
    base = y + h - 18
    # labelled chart of the verified Copernicus anchors: the December 2023
    # record (+1.78 = the mark November beat by 0.27), November itself, and
    # the 28 November daily peak. Scale: +2.30 fills the plot height.
    plot_h = h - 46
    bars = [("DEC 2023", 1.78, (110, 150, 195)), ("NOV 2026", 2.05, (240, 130, 45)),
            ("28 NOV PEAK", 2.30, (232, 70, 52))]
    bw = (w - 120) / len(bars)
    for i, (lab, v, col) in enumerate(bars):
        bh = v / 2.30 * plot_h
        bx = x + 18 + i * bw
        rect(bx, base - bh, bw - 16, bh, fill=col)
        txt(bx + (bw - 16) / 2, base - bh + 4, "+%.2f°" % v, F(SANB, 9.5), (255, 255, 255), anchor="ma")
        txt(bx + (bw - 16) / 2, base + 3, lab, F(SANB, 7.5), (190, 205, 225), anchor="ma")
    line_y = base - 2.00 / 2.30 * plot_h
    for sx in range(int(x + 12), int(x + w - 52), 9):
        rect(sx, line_y, 5, 1.6, fill=(255, 120, 90))
    txt(x + w - 56, line_y - 11, "THE 2°C LINE", F(SANB, 8.5), (255, 150, 120), anchor="ra")
    # thermometer
    tx_ = x + w - 44
    rr(tx_, y + 14, 12, h - 40, 6, fill=(230, 235, 240))
    rr(tx_ + 2, y + 20, 8, h - 52, 4, fill=(235, 70, 50))
    d.ellipse([(tx_ - 5)*SS, (y + h - 34)*SS, (tx_ + 17)*SS, (y + h - 12)*SS], fill=(235, 70, 50))

def sc_india(x, y, w, h):
    scene_box(x, y, w, h, (250, 226, 178))
    d.polygon([(x + 30)*SS, (y + 52)*SS, (x + w - 30)*SS, (y + 52)*SS, (x + w/2)*SS, (y + 16)*SS], fill=(196, 120, 52))
    rect(x + 44, y + 52, w - 88, 8, fill=(150, 84, 34))
    for i in range(7):
        rect(x + 52 + i * ((w - 110) / 6), y + 60, 7, h - 84, fill=(214, 150, 84))
    rect(x + 40, y + h - 27, w - 80, 8, fill=(150, 84, 34))
    # rows of seats inside the hall
    for r_ in range(3):
        for i in range(12):
            px = x + 62 + i * ((w - 130) / 11); py = y + 66 + r_ * 9
            d.ellipse([(px - 2.2)*SS, (py - 2.2)*SS, (px + 2.2)*SS, (py + 2.2)*SS], fill=(30, 110, 70) if i < 8 else (190, 90, 40))
    # the vote itself, drawn to scale along the scene's foot: 177 for, 65 against
    bar_y = y + h - 10; bar_w = w - 28
    fw = bar_w * 177 / 242
    txt(x + 14, bar_y - 9.5, "VOTE 177 FOR", F(SANB, 7), (30, 110, 70), anchor="la")
    txt(x + 14 + bar_w, bar_y - 9.5, "65 AGAINST", F(SANB, 7), (178, 60, 40), anchor="ra")
    rect(x + 14, bar_y, fw, 6, fill=(30, 110, 70))
    rect(x + 14 + fw, bar_y, bar_w - fw, 6, fill=(178, 60, 40))

def hero(x, y, w, n, scene, chip, chipcol, kick, head, body, why, src, kind):
    scene(x, y, w, 118)
    num_badge(x + 8, y + 8, n); chip_rt(x + w - 8, y + 8, chip, chipcol)
    txt(x + 2, y + 125, kick, F(SANB, 10), RED)
    yy = lines(x + 2, y + 139, head, F(SERB, 19.5), w - 4, 23, INK, 2)
    yy = lines(x + 2, yy + 1, body, F(SAN, 11), w - 4, 14.5, INK, 2)
    lines(x + 2, yy + 3, "WHY IT MATTERS — " + why, F(SAN, 9.5), w - 4, 12.5, (52, 56, 62), 2)
    txt(x + 2, y + 240, src, F(SAN, 9), MUT)
    status(x + w - 2, y + 234, kind, kind)

HX = [24, 352, 680]; HW = 320
hero(HX[0], 196, HW, 1, sc_mall, "4 KILLED", RED, "UKRAINE · WAR",
     "Russian strike hits Kyiv shopping mall, killing four",
     "A daytime strike hit the Oasis mall in Obolon minutes after an all-clear; a fifth person died elsewhere in the capital.",
     "Third straight day of daytime strikes on Kyiv, above a busy metro hub.",
     "Reuters · Kyiv Post", "CONFIRMED")
hero(HX[1], 196, HW, 2, sc_climate, "+2.05°C", RED, "GLOBAL · CLIMATE",
     "November crosses the 2°C heat mark for the first time",
     "Preliminary Copernicus data puts November 2.05°C above pre-industrial levels — a first for any month, 0.27° past the December 2023 record.",
     "One hot month is not the Paris long-term breach, but the margin keeps shrinking.",
     "Copernicus · WMO · The Guardian", "CONFIRMED")
hero(HX[2], 196, HW, 3, sc_india, "550 → 850", NAVY, "INDIA · PARLIAMENT",
     "India's upper house backs bill to enlarge parliament",
     "Lawmakers voted 177–65 to let the lower house grow toward 850 seats, a third of them reserved for women.",
     "At least 14 state legislatures must still ratify it before it becomes law.",
     "The Hindu · Bar and Bench", "CONFIRMED")
rect(0, 446, 1024, 1.5, fill=LINE)

# ---------------- tile scenes ----------------
def sc_claims(x, y, w, h):
    scene_box(x, y, w, h, (226, 238, 226))
    pts = [(x + 12 + i * (w - 30) / 6, y + h - 14 - v) for i, v in enumerate([58, 50, 52, 44, 38, 30, 22])]
    for i in range(len(pts) - 1):
        d.line([pts[i][0]*SS, pts[i][1]*SS, pts[i+1][0]*SS, pts[i+1][1]*SS], fill=(22, 110, 62), width=3*SS)
    for px, py in pts: d.ellipse([(px-3)*SS, (py-3)*SS, (px+3)*SS, (py+3)*SS], fill=(22, 110, 62))
    d.line([(x + 10)*SS, (y + 16)*SS, (x + w - 40)*SS, (y + h - 30)*SS], fill=(178, 34, 44), width=2*SS)

def sc_eu(x, y, w, h):
    scene_box(x, y, w, h, (24, 52, 110))
    for i in range(12):
        a = math.radians(i * 30 - 90)
        px, py = x + 52 + 30 * math.cos(a), y + h/2 + 30 * math.sin(a)
        d.polygon([(px)*SS, (py - 5)*SS, (px + 1.6)*SS, (py - 1.6)*SS, (px + 5)*SS, (py)*SS, (px + 1.6)*SS, (py + 1.6)*SS, (px)*SS, (py + 5)*SS, (px - 1.6)*SS, (py + 1.6)*SS, (px - 5)*SS, (py)*SS, (px - 1.6)*SS, (py - 1.6)*SS], fill=(245, 200, 60))
    rr(x + w - 74, y + 14, 56, h - 28, 3, fill=(240, 240, 244))
    rect(x + w - 74, y + 14, 56, 12, fill=(178, 34, 44))
    for i in range(4): rect(x + w - 66, y + 34 + i * 10, 40, 4, fill=(150, 156, 166))
    d.line([(x + w - 70)*SS, (y + h - 16)*SS, (x + w - 22)*SS, (y + 30)*SS], fill=(235, 70, 50), width=3*SS)

def sc_gaza(x, y, w, h):
    scene_box(x, y, w, h, (104, 128, 148))
    for i in range(14):
        rx = x + 8 + (i * 37) % (w - 16); ry = y + 6 + (i * 23) % 26
        d.line([(rx)*SS, (ry)*SS, (rx - 4)*SS, (ry + 10)*SS], fill=(210, 228, 240), width=2*SS)
    rect(x, y + h - 16, w, 16, fill=(70, 110, 140))
    for i, tx_ in enumerate(range(int(x + 10), int(x + w - 40), 52)):
        ty = y + h - 44
        d.polygon([(tx_)*SS, (ty + 28)*SS, (tx_ + 20)*SS, (ty)*SS, (tx_ + 40)*SS, (ty + 28)*SS], fill=(216, 206, 188) if i % 2 else (198, 188, 168))
        rect(tx_, ty + 28, 40, 4, fill=(120, 110, 96))

def sc_nepal(x, y, w, h):
    scene_box(x, y, w, h, (206, 224, 238))
    d.polygon([(x)*SS, (y + h)*SS, (x + 62)*SS, (y + 12)*SS, (x + 118)*SS, (y + h)*SS], fill=(240, 244, 248), outline=(140, 160, 180))
    d.polygon([(x + 60)*SS, (y + h)*SS, (x + 128)*SS, (y + 22)*SS, (x + w)*SS, (y + h)*SS], fill=(226, 234, 242), outline=(140, 160, 180))
    d.polygon([(x + 40)*SS, (y + h)*SS, (x + 92)*SS, (y + 40)*SS, (x + 150)*SS, (y + h)*SS], fill=(120, 140, 120))
    rect(x, y + h - 12, w, 12, fill=(96, 130, 160))

def sc_kim(x, y, w, h):
    scene_box(x, y, w, h, (214, 226, 214))
    rect(x, y + h - 20, w, 6, fill=(110, 110, 110))
    rr(x + 14, y + 20, w - 60, 34, 4, fill=(30, 84, 52))
    rect(x + 14, y + 44, w - 60, 10, fill=(178, 34, 44))
    for i in range(7): rect(x + 24 + i * 22, y + 27, 14, 10, fill=(240, 230, 170))
    rr(x + w - 44, y + 26, 30, 28, 3, fill=(24, 70, 44))
    for wx in (x + 30, x + 58, x + 96, x + 130):
        d.ellipse([(wx)*SS, (y + h - 22)*SS, (wx + 11)*SS, (y + h - 11)*SS], fill=(35, 35, 35))

def sc_srilanka(x, y, w, h):
    scene_box(x, y, w, h, (150, 190, 210))
    d.ellipse([(x + w/2 - 34)*SS, (y + 8)*SS, (x + w/2 + 26)*SS, (y + h - 8)*SS], fill=(96, 150, 96))
    d.ellipse([(x + w/2 - 34)*SS, (y + h - 34)*SS, (x + w/2 + 26)*SS, (y + h - 2)*SS], fill=(70, 110, 160))
    for i in range(9):
        rx = x + 8 + (i * 41) % (w - 16); ry = y + 5 + (i * 19) % 20
        d.line([(rx)*SS, (ry)*SS, (rx - 4)*SS, (ry + 10)*SS], fill=(225, 240, 250), width=2*SS)
    rr(x + 12, y + h - 30, 30, 14, 2, fill=(220, 220, 216))
    rect(x + 22, y + h - 38, 10, 8, fill=(178, 34, 44))

def sc_brazil(x, y, w, h):
    scene_box(x, y, w, h, (30, 110, 62))
    d.ellipse([(x + w/2 - 30)*SS, (y + h/2 - 30)*SS, (x + w/2 + 30)*SS, (y + h/2 + 30)*SS], fill=(250, 205, 40))
    d.ellipse([(x + w/2 - 19)*SS, (y + h/2 - 19)*SS, (x + w/2 + 19)*SS, (y + h/2 + 19)*SS], fill=(40, 80, 160))
    for i in range(6):
        px, py = x + w/2 - 14 + i * 5, y + h/2 - 8 + (i % 3) * 6
        d.ellipse([(px - 1.4)*SS, (py - 1.4)*SS, (px + 1.4)*SS, (py + 1.4)*SS], fill=(255, 255, 255))
    d.arc([(x + w/2 - 19)*SS, (y + h/2 - 19)*SS, (x + w/2 + 19)*SS, (y + h/2 + 19)*SS], start=200, end=320, fill=(255, 255, 255), width=2*SS)

def sc_quake(x, y, w, h):
    scene_box(x, y, w, h, (238, 240, 244))
    mid = y + h/2
    pts = []
    for i in range(41):
        px = x + 8 + i * (w - 16) / 40
        amp = 3 if i < 14 or i > 30 else (26 if 19 <= i <= 22 else 14)
        pts.append((px, mid + (amp if i % 2 else -amp) * (0.5 + (i * 7 % 10) / 14)))
    for i in range(len(pts) - 1):
        d.line([pts[i][0]*SS, pts[i][1]*SS, pts[i+1][0]*SS, pts[i+1][1]*SS], fill=(178, 34, 44), width=2*SS)
    rr(x + 10, y + h - 26, 34, 18, 2, fill=(120, 128, 138))
    rect(x + 20, y + h - 34, 14, 8, fill=(96, 104, 114))

def sc_clipper(x, y, w, h):
    scene_box(x, y, w, h, (8, 14, 34))
    random.seed(7)
    for _ in range(46):
        px, py = x + random.random() * w, y + random.random() * h
        d.ellipse([(px)*SS, (py)*SS, (px + 1.8)*SS, (py + 1.8)*SS], fill=(230, 236, 250))
    d.ellipse([(x + 6)*SS, (y + h - 52)*SS, (x + 54)*SS, (y + h - 4)*SS], fill=(52, 110, 190))
    d.ellipse([(x + 18)*SS, (y + h - 42)*SS, (x + 40)*SS, (y + h - 20)*SS], fill=(90, 160, 90))
    sx, sy = x + w - 74, y + 26
    rect(sx, sy, 26, 14, fill=(220, 224, 230))
    rect(sx - 26, sy + 2, 22, 10, fill=(60, 90, 170)); rect(sx + 30, sy + 2, 22, 10, fill=(60, 90, 170))
    d.line([(sx - 30)*SS, (sy + 20)*SS, (x + 34)*SS, (y + h - 26)*SS], fill=(240, 190, 90), width=2*SS)

def sc_chess(x, y, w, h):
    scene_box(x, y, w, h, (238, 230, 214))
    bx, by, cs = x + 16, y + 10, (h - 20) / 8
    for r_ in range(8):
        for c_ in range(8):
            rect(bx + c_ * cs, by + r_ * cs, cs, cs, fill=(240, 224, 190) if (r_ + c_) % 2 == 0 else (150, 100, 62))
    rect(bx, by, cs * 8, cs * 8, outline=(90, 60, 30), width=SS)
    kx, ky = bx + cs * 4.5, by + cs * 3.5
    d.polygon([(kx - 6)*SS, (ky + 9)*SS, (kx + 6)*SS, (ky + 9)*SS, (kx + 3.4)*SS, (ky - 4)*SS, (kx - 3.4)*SS, (ky - 4)*SS], fill=(30, 30, 34))
    rect(kx - 1.2, ky - 10, 2.4, 7, fill=(30, 30, 34)); rect(kx - 3.6, ky - 8.4, 7.2, 2.4, fill=(30, 30, 34))
    qx, qy = bx + cs * 2.5, by + cs * 4.5
    d.polygon([(qx - 6)*SS, (qy + 9)*SS, (qx + 6)*SS, (qy + 9)*SS, (qx + 4)*SS, (qy - 2)*SS, (qx)*SS, (qy - 8)*SS, (qx - 4)*SS, (qy - 2)*SS], fill=(245, 245, 248), outline=(120, 120, 128))
    txt(x + w - 58, y + 24, "5 – 3", F(SERB, 19), NAVY)
    txt(x + w - 58, y + 50, "Sindarov leads", F(SANB, 8.5), INK)

def tile(x, y, w, n, scene, chip, chipcol, kick, head, body, src, kind):
    scene(x, y, w, 64)
    num_badge(x + 6, y + 6, n); chip_rt(x + w - 6, y + 6, chip, chipcol)
    txt(x + 1, y + 70, kick, F(SANB, 9), RED)
    yy = lines(x + 1, y + 82, head, F(SERB, 14), w - 2, 17, INK, 2)
    lines(x + 1, yy + 1, body, F(SAN, 9.5), w - 2, 12.5, INK, 3)
    txt(x + 1, y + 156, src, F(SAN, 8), MUT)
    status(x + w - 1, y + 150, kind, kind)

TY = 458; TW5 = 187.2; TXS = [24 + i * (TW5 + 10.4) for i in range(5)]
tile(TXS[0], TY, TW5, 4, sc_claims, "SINCE 1969", GREEN, "US · ECONOMY",
     "US jobless claims fall to lowest since 1969",
     "Weekly filings dropped 10,000 to 181,000, the lowest since May 1969, in a holiday-shortened week.",
     "US Labor · Bus. Times", "OFFICIAL")
tile(TXS[1], TY, TW5, 5, sc_eu, "8 STEPS", NAVY, "EUROPE · DIPLOMACY",
     "EU ministers agree to curb Russian visas",
     "Eight-step plan cuts non-essential travel to a minimum and speeds bans on Russian combatants.",
     "EU Council · Kyiv Ind.", "OFFICIAL")
tile(TXS[2], TY, TW5, 6, sc_gaza, "4,902 FAMILIES", AMBER, "GAZA · HUMANITARIAN",
     "Winter storm floods 67 Gaza tent camps",
     "Heavy rain swamped displaced shelters, hitting 4,902 families; 1.4 million live in tents.",
     "Anadolu · Save the Children", "REPORTED")
tile(TXS[3], TY, TW5, 7, sc_nepal, "3,915 DEAD", RED, "NEPAL · DISASTER",
     "Nepal lists 3,915 flood missing as dead",
     "Officials formally declare 3,292 Nepalis and 623 foreigners from the August glacier floods dead.",
     "CNN · AP", "CONFIRMED")
tile(TXS[4], TY, TW5, 8, sc_kim, "VISIT ENDS", NAVY, "CHINA · N. KOREA",
     "Kim Jong Un wraps three-day China visit",
     "Tours Tianjin port and a smart factory before boarding his armoured train home.",
     "AP · Korea Herald", "CONFIRMED")
TY2 = 626
tile(TXS[0], TY2, TW5, 9, sc_srilanka, "355 DEAD", AMBER, "SRI LANKA · DISASTER",
     "Sri Lanka flood toll passes 350",
     "355 dead, 366 missing; 1.1 million in shelters after Cyclone Ditwah crossed the island.",
     "DMC · Ada Derana", "REPORTED")
tile(TXS[1], TY2, TW5, 10, sc_brazil, "ENACTED", GREEN, "BRAZIL · POLITICS",
     "Brazil enacts sweeping security amendment",
     "Congress writes unified policing into the constitution; a new security ministry follows.",
     "Wash. Post · Prensa Latina", "CONFIRMED")
tile(TXS[2], TY2, TW5, 11, sc_quake, "M5.3 QUAKE", NAVY, "AUSTRALIA · DISASTER",
     "M5.3 quake shakes Queensland coast",
     "Shallow offshore tremor off Mackay rattled 1,100 km of coast; no tsunami threat.",
     "Geosci. Aust. · New Daily", "OFFICIAL")
tile(TXS[3], TY2, TW5, 12, sc_clipper, "20:14 UTC", NAVY, "SPACE · SCIENCE",
     "NASA Europa Clipper completes Earth flyby",
     "Passed 3,228 km above the Atlantic off Africa, calibrating nine instruments toward Jupiter.",
     "NASA · Wash. Post", "OFFICIAL")
tile(TXS[4], TY2, TW5, 13, sc_chess, "GAME 8 DRAWN", NAVY, "CHESS · TITLE MATCH",
     "Sindarov holds Gukesh as Game 8 is drawn",
     "A 41-move draw in Geneva leaves the challenger 5–3 up, 2½ points from the crown.",
     "FIDE · Chess.com", "CONFIRMED")
rect(0, 794, 1024, 1.5, fill=LINE)

# ---------------- bottom: map + briefs ----------------
txt(24, 804, "THE DAY ON THE MAP", F(SANB, 11), NAVY)
txt(196, 804, "· PINS 1–13", F(SANB, 9), MUT)
rr(24, 822, 292, 118, 5, fill=(222, 234, 240))
def blob(cx0, cy0, pts, col=(170, 196, 168)):
    d.polygon([( (cx0 + px) * SS, (cy0 + py) * SS) for px, py in pts], fill=col)
blob(40, 836, [(0, 18), (16, 6), (44, 4), (58, 14), (50, 30), (30, 34), (12, 30)], (176, 200, 170))
blob(88, 872, [(0, 4), (18, 0), (26, 10), (18, 26), (6, 24)], (186, 206, 178))
blob(150, 830, [(0, 10), (20, 2), (34, 10), (30, 22), (12, 24)], (176, 200, 170))
blob(196, 834, [(0, 6), (44, 0), (84, 8), (96, 24), (70, 36), (30, 32), (6, 20)], (172, 198, 168))
blob(232, 880, [(0, 0), (16, 6), (14, 22), (4, 26)], (186, 206, 178))
blob(268, 884, [(0, 4), (20, 0), (30, 10), (20, 22), (6, 18)], (182, 204, 174))
pins = {1: (228, 846), 2: (150, 872), 3: (252, 872), 4: (62, 852), 5: (196, 842), 6: (224, 862),
        7: (256, 862), 8: (268, 850), 9: (250, 884), 10: (104, 884), 11: (282, 908), 12: (206, 856), 13: (238, 852)}
for n, (px, py) in pins.items():
    d.ellipse([(px - 7)*SS, (py - 7)*SS, (px + 7)*SS, (py + 7)*SS], fill=RED)
    txt(px, py - 0.5, str(n), F(SANB, 8.5), (255, 255, 255), anchor="ma")
txt(28, 946, "Pins match stories 1–13. Pin 2 is global; pin 12 marks the Atlantic flyby.", F(SAN, 8.5), MUT)

txt(336, 804, "ALSO ON THURSDAY 3 DECEMBER", F(SANB, 11), NAVY)
txt(1000, 804, "20 MORE STORIES · ALL SOURCED", F(SANB, 9), MUT, anchor="ra")
briefs_l = [
    ("CLIMATE", "WMO: strongest El Niño since 1950", "WMO"),
    ("CONGO", "Thousands flee South Kivu fighting to Burundi", "UNICEF"),
    ("US · TECH", "Nvidia chief faces Senate chip questions", "WASH. POST"),
    ("VATICAN", "Pope Leo condemns West Bank church fires", "AP · CNN"),
    ("S. KOREA", "Court upholds Kim Keon Hee's 5-year term", "YONHAP"),
    ("US · WEATHER", "California storm eases; 10.3 in in a day", "AP · NWS"),
    ("LEBANON", "UN: war-crime grounds on both sides", "UN OHCHR"),
    ("MARKETS", "Dow posts 7th straight gain; Street mixed", "CNBC"),
    ("US · NFL", "Chiefs beat Rams 17–10 on Thursday night", "USA TODAY"),
    ("EARNINGS", "Snowflake revenue jumps 43% to $1.74B", "INVESTING"),
]
briefs_r = [
    ("OIL", "Brent falls 2.5% to $92.94 on US supply", "RIGZONE"),
    ("JAPAN", "Yen breaches 161/dollar; FX talks held", "TREASURY"),
    ("MALAYSIA", "Court acquits ex-PM Muhyiddin of sedition", "THE STAR"),
    ("FOOTBALL", "Haaland's 178th City goal passes record", "AP"),
    ("IRAN", "Guards allege Hormuz mine; US unmoved", "CBS"),
    ("ARGENTINA", "BHP & Lundin OK $8.7B copper-gold mine", "BHP"),
    ("ETHIOPIA", "Parliament ratifies presidency overhaul", "WASH. POST"),
    ("US · AIR", "Watchdog faults air-traffic system", "FAA"),
    ("CHILE", "M5.6 quake strikes off Easter Island", "USGS · QNA"),
    ("CYBER", "SentinelOne jumps 13% on raised outlook", "INVESTING"),
]
def brief_col(x, items, y0=822):
    y = y0
    for tag, s, src in items:
        txt(x, y, tag, F(SANB, 8.5), RED)
        txt(x + 74, y, s, F(SAN, 8.8), INK)
        txt(x + 318, y, src, F(SAN, 7.5), MUT, anchor="ra")
        y += 12.6
    return y
brief_col(336, briefs_l)
brief_col(680, briefs_r)
rect(0, 956, 1024, 1.5, fill=LINE)

# ---------------- date check + footer ----------------
rr(24, 964, 976, 26, 4, outline=RED, width=SS)
txt(36, 970, "EXCLUDED · NOT 3 DEC", F(SANB, 9.5), RED)
txt(196, 970, "Mauritania boat capsize, 1 Dec · China space-weapon test reported 1 Dec · Buffett died 1 Dec · Estonia border closure, 30 Nov · India lower-house vote, 1 Dec", F(SAN, 9.5), INK)
txt(24, 996, "All 33 stories occurred or broke on Thursday 3 December 2026 (any time zone). Illustrations are drawn editorial artwork.", F(SAN, 9), MUT)
txt(1000, 996, "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED aid/local tally · CLAIM unverified", F(SANB, 8), MUT, anchor="ra")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
