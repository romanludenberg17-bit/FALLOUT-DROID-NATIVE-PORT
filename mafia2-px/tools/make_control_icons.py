# Draws the on-screen control glyphs (white on transparent; the overlay tints them gold / ink).
# Output: <assets>/inputcontrols/icons/<id>.png for ids 40..; ids are referenced by make_profiles.py.
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

out = sys.argv[1]
S = 512          # drawing canvas
O = 160          # output size
W = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)

ICONS = {}

def icon(i):
    def deco(f):
        ICONS[i] = f
        return f
    return deco

def rr(d, box, r, fill=W, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def ring(d, c, r, w):
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=W, width=w)

def arrow_head(d, tip, ang, size):
    a = math.radians(ang)
    p1 = (tip[0] - size * math.cos(a - 0.5), tip[1] - size * math.sin(a - 0.5))
    p2 = (tip[0] - size * math.cos(a + 0.5), tip[1] - size * math.sin(a + 0.5))
    d.polygon([tip, p1, p2], fill=W)

def thick_line(d, pts, w):
    d.line(pts, fill=W, width=w, joint="curve")
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=W)

def pistol(d, ox=0, oy=0, k=1.0):
    P = lambda x, y: (ox + x * k, oy + y * k)
    # slide + barrel
    d.polygon([P(70, 150), P(440, 150), P(452, 168), P(452, 222), P(70, 222)], fill=W)
    # grip
    d.polygon([P(110, 222), P(215, 222), P(190, 400), P(80, 400), P(62, 380)], fill=W)
    # trigger guard
    d.arc([*P(185, 190), *P(285, 300)], 0, 180, fill=W, width=int(22 * k))
    # front sight / hammer
    d.rectangle([*P(420, 132), *P(440, 150)], fill=W)
    d.polygon([P(60, 150), P(70, 128), P(100, 128), P(100, 150)], fill=W)

@icon(40)   # fire: bullet
def _(d):
    cx = 256
    d.polygon([(cx - 70, 200), (cx - 40, 110), (cx, 70), (cx + 40, 110), (cx + 70, 200)], fill=W)
    d.ellipse([cx - 70, 150, cx + 70, 250], fill=W)
    rr(d, [cx - 70, 214, cx + 70, 400], 10)
    d.rectangle([cx - 82, 236, cx + 82, 250], fill=CLEAR)
    rr(d, [cx - 86, 400, cx + 86, 446], 12)
    d.rectangle([cx - 86, 380, cx + 86, 394], fill=CLEAR)

@icon(41)   # aim: scope reticle
def _(d):
    ring(d, (256, 256), 170, 30)
    ring(d, (256, 256), 70, 22)
    for a in range(4):
        ang = math.radians(a * 90)
        x1, y1 = 256 + math.cos(ang) * 110, 256 + math.sin(ang) * 110
        x2, y2 = 256 + math.cos(ang) * 230, 256 + math.sin(ang) * 230
        thick_line(d, [(x1, y1), (x2, y2)], 28)
    d.ellipse([240, 240, 272, 272], fill=W)

@icon(42)   # jump: chevrons up over the ground
def _(d):
    for i, y in enumerate((120, 230)):
        thick_line(d, [(130, y + 110), (256, y - 10), (382, y + 110)], 44)
    rr(d, [110, 420, 402, 452], 16)

@icon(43)   # cover: brick wall
def _(d):
    top = 170
    rows = 4
    h = 62
    for r in range(rows):
        y = top + r * (h + 12)
        off = 0 if r % 2 == 0 else 60
        x = 70 - off
        while x < 442:
            x2 = min(x + 112, 442)
            x1 = max(x, 70)
            if x2 - x1 > 30:
                rr(d, [x1, y, x2, y + h], 8)
            x += 124
    # a figure ducking behind
    d.ellipse([300, 70, 380, 150], fill=W)

@icon(44)   # reload: circular arrows around a magazine
def _(d):
    d.arc([86, 86, 426, 426], 200, 340, fill=W, width=36)
    d.arc([86, 86, 426, 426], 20, 160, fill=W, width=36)
    arrow_head(d, (428, 248), 80, 80)
    arrow_head(d, (84, 264), 260, 80)
    d.polygon([(220, 170), (300, 170), (312, 350), (232, 350)], fill=W)

@icon(45)   # interact: hand
def _(d):
    # palm
    rr(d, [150, 250, 370, 450], 70)
    # fingers
    for i, (x, top) in enumerate(((152, 130), (208, 80), (264, 92), (320, 140))):
        rr(d, [x, top, x + 48, 320], 24)
    # thumb
    d.polygon([(150, 330), (80, 250), (110, 222), (190, 300)], fill=W)
    d.ellipse([72, 214, 122, 264], fill=W)

@icon(46)   # sprint: double chevron + speed lines
def _(d):
    for x in (190, 300):
        thick_line(d, [(x - 70, 120), (x + 60, 256), (x - 70, 392)], 46)
    for y, l in ((176, 90), (256, 120), (336, 90)):
        thick_line(d, [(40, y), (40 + l, y)], 26)

@icon(47)   # melee: fist
def _(d):
    rr(d, [120, 190, 400, 400], 60)
    for i in range(4):
        x = 130 + i * 66
        rr(d, [x, 140, x + 62, 250], 30)
    rr(d, [120, 270, 300, 330], 28)        # thumb across
    d.rectangle([150, 400, 360, 450], fill=W)  # wrist
    for i in range(3):
        x = 192 + i * 66
        d.line([(x, 150), (x, 230)], fill=CLEAR, width=8)

@icon(48)   # next weapon
def _(d):
    pistol(d, 30, 0, 0.8)
    thick_line(d, [(230, 410), (400, 410)], 44)
    arrow_head(d, (480, 410), 0, 110)

@icon(49)   # previous weapon
def _(d):
    pistol(d, 110, 0, 0.8)
    thick_line(d, [(112, 410), (282, 410)], 44)
    arrow_head(d, (32, 410), 180, 110)

@icon(50)   # map: folded map with a pin
def _(d):
    d.polygon([(60, 150), (190, 110), (322, 150), (452, 110), (452, 400), (322, 440), (190, 400), (60, 440)], fill=W)
    d.line([(190, 110), (190, 400)], fill=CLEAR, width=14)
    d.line([(322, 150), (322, 440)], fill=CLEAR, width=14)
    d.ellipse([220, 190, 300, 270], fill=CLEAR)
    d.polygon([(226, 246), (294, 246), (260, 320)], fill=CLEAR)
    d.ellipse([246, 216, 274, 244], fill=W)

@icon(51)   # pause / menu
def _(d):
    rr(d, [150, 110, 225, 402], 22)
    rr(d, [287, 110, 362, 402], 22)

@icon(52)   # more: three dots
def _(d):
    for x in (130, 256, 382):
        d.ellipse([x - 44, 212, x + 44, 300], fill=W)

def pedal(d, x1, x2, up):
    rr(d, [x1, 90, x2, 420], 40)
    for y in range(140, 400, 54):
        d.rectangle([x1 + 26, y, x2 - 26, y + 18], fill=CLEAR)

@icon(53)   # gas pedal
def _(d):
    pedal(d, 176, 336, True)

@icon(54)   # brake pedal (wide)
def _(d):
    rr(d, [96, 170, 416, 400], 46)
    for y in range(214, 370, 50):
        d.rectangle([130, y, 382, y + 18], fill=CLEAR)

@icon(55)   # handbrake: (P)
def _(d):
    ring(d, (256, 256), 130, 30)
    d.arc([40, 80, 200, 432], 120, 240, fill=W, width=30)
    d.arc([312, 80, 472, 432], -60, 60, fill=W, width=30)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 190)
    d.text((256, 262), "P", font=f, fill=W, anchor="mm")

@icon(56)   # horn: speaker with waves
def _(d):
    d.polygon([(70, 200), (150, 200), (250, 110), (250, 402), (150, 312), (70, 312)], fill=W)
    d.arc([200, 160, 360, 352], -50, 50, fill=W, width=30)
    d.arc([220, 90, 460, 422], -50, 50, fill=W, width=30)

@icon(57)   # headlights
def _(d):
    d.chord([80, 110, 330, 402], 90, 270, fill=W)
    d.rectangle([205, 110, 250, 402], fill=W)
    for y in (150, 225, 300, 375):
        thick_line(d, [(300, y - 18), (450, y - 6)], 28)

@icon(58)   # exit car: car + arrow up
def _(d):
    d.polygon([(70, 330), (110, 250), (170, 250), (220, 180), (350, 180), (400, 250), (450, 270), (450, 330)], fill=W)
    d.ellipse([110, 290, 200, 380], fill=CLEAR); d.ellipse([125, 305, 185, 365], fill=W)
    d.ellipse([340, 290, 430, 380], fill=CLEAR); d.ellipse([355, 305, 415, 365], fill=W)
    d.polygon([(240, 200), (330, 200), (360, 250), (240, 250)], fill=CLEAR)
    thick_line(d, [(285, 160), (285, 40)], 28)
    arrow_head(d, (285, 20), -90, 60)

@icon(59)   # steer left
def _(d):
    d.polygon([(70, 256), (260, 90), (260, 190), (440, 190), (440, 322), (260, 322), (260, 422)], fill=W)

@icon(60)   # steer right
def _(d):
    d.polygon([(442, 256), (252, 90), (252, 190), (72, 190), (72, 322), (252, 322), (252, 422)], fill=W)

@icon(61)   # keyboard
def _(d):
    rr(d, [50, 140, 462, 380], 34)
    for r, y in enumerate((180, 238)):
        for c in range(7):
            x = 88 + c * 50
            rr(d, [x, y, x + 34, y + 38], 6, fill=CLEAR)
    rr(d, [140, 300, 372, 338], 8, fill=CLEAR)

@icon(62)   # enter / confirm (return arrow)
def _(d):
    thick_line(d, [(420, 90), (420, 300), (150, 300)], 46)
    arrow_head(d, (70, 300), 180, 120)

@icon(63)   # speed limiter: gauge
def _(d):
    d.arc([60, 90, 452, 482], 180, 360, fill=W, width=40)
    for a in (200, 235, 270, 305, 340):
        r = math.radians(a)
        thick_line(d, [(256 + math.cos(r) * 150, 286 + math.sin(r) * 150), (256 + math.cos(r) * 175, 286 + math.sin(r) * 175)], 20)
    thick_line(d, [(256, 286), (360, 190)], 30)
    d.ellipse([220, 250, 292, 322], fill=W)
    rr(d, [150, 360, 362, 410], 20)

@icon(64)   # look back / camera: eye
def _(d):
    d.chord([40, 130, 472, 382], 180, 360, fill=W)
    d.chord([40, 130, 472, 382], 0, 180, fill=W)
    d.ellipse([170, 170, 342, 342], fill=CLEAR)
    d.ellipse([210, 210, 302, 302], fill=W)

@icon(65)   # crouch: chevron down to the ground
def _(d):
    for y in (100, 210):
        thick_line(d, [(130, y), (256, y + 120), (382, y)], 44)
    rr(d, [110, 420, 402, 452], 16)

@icon(66)   # ESC key
def _(d):
    rr(d, [40, 150, 472, 362], 60, fill=None, outline=W, width=30)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 150)
    d.text((256, 258), "ESC", font=f, fill=W, anchor="mm")

os.makedirs(out, exist_ok=True)
for i, f in sorted(ICONS.items()):
    im = Image.new("RGBA", (S, S), CLEAR)
    f(ImageDraw.Draw(im))
    im.resize((O, O), Image.LANCZOS).save(os.path.join(out, "%d.png" % i))
print("icons:", len(ICONS))
