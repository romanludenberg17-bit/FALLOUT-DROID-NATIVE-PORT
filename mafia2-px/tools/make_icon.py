# Generates the ReMaf2 X launcher icon set (adaptive + legacy) into <res dir>.
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
res = sys.argv[1]
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
GOLD = (214, 172, 92); GOLD_D = (150, 112, 50); BG1 = (24, 20, 18); BG2 = (58, 40, 30)

def background(n):
    im = Image.new("RGB", (n, n), BG1)
    d = ImageDraw.Draw(im)
    for r in range(n // 2, 0, -1):
        t = r / (n / 2)
        c = tuple(int(BG2[i] * (1 - t) + BG1[i] * t) for i in range(3))
        d.ellipse([n/2 - r, n/2 - r*1.05, n/2 + r, n/2 + r*0.95], fill=c)
    return im

def foreground(n, mono=False):
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    gold = (255, 255, 255, 255) if mono else GOLD + (255,)
    dark = (255, 255, 255, 160) if mono else GOLD_D + (255,)
    c = n / 2; R = n * 0.30
    d.ellipse([c - R, c - R, c + R, c + R], outline=gold, width=max(2, n // 70))
    d.ellipse([c - R*0.9, c - R*0.9, c + R*0.9, c + R*0.9], outline=dark, width=max(1, n // 200))
    f = ImageFont.truetype(SERIF, int(n * 0.26))
    d.text((c, c - n*0.015), "II", font=f, fill=gold, anchor="mm")
    fx = ImageFont.truetype(SERIF, int(n * 0.085))
    d.text((c, c + R*0.70), "X", font=fx, fill=dark, anchor="mm")
    for s in (-1, 1):
        d.line([c + s*R*0.35, c - R*0.62, c + s*R*0.62, c - R*0.62], fill=dark, width=max(1, n//160))
    return im

sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for dpi, s in sizes.items():
    a = s * 108 // 48 * 1  # adaptive layer = 108dp
    a = int(s * 108 / 48)
    dd = os.path.join(res, "mipmap-" + dpi); os.makedirs(dd, exist_ok=True)
    background(a).save(os.path.join(dd, "ic_launcher_background.png"))
    foreground(a).save(os.path.join(dd, "ic_launcher_foreground.png"))
    foreground(a, True).save(os.path.join(dd, "ic_launcher_monochrome.png"))
    big = background(a * 4).convert("RGBA"); big.alpha_composite(foreground(a * 4))
    crop = (a*4 - s*4*66//48) // 2  # visible 72dp → legacy
    leg = big.crop((crop, crop, a*4 - crop, a*4 - crop)).resize((s, s), Image.LANCZOS)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, s-1, s-1], s//5, fill=255)
    out = Image.new("RGBA", (s, s)); out.paste(leg, (0, 0), m); out.save(os.path.join(dd, "ic_launcher.png"))
    m2 = Image.new("L", (s, s), 0); ImageDraw.Draw(m2).ellipse([0, 0, s-1, s-1], fill=255)
    out2 = Image.new("RGBA", (s, s)); out2.paste(leg, (0, 0), m2); out2.save(os.path.join(dd, "ic_launcher_round.png"))
