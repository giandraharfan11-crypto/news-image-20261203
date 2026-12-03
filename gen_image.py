#!/usr/bin/env python3
"""Draw 'The Meridian Gazette - 3 December 2026': a one-page newspaper
front page summing up the world news of Thursday 3 December 2026.

All facts were verified against 2+ trusted sources on the morning of
3 December 2026. The image is drawn entirely in code (Pillow) - no
photographs, no downloads. Every scene is clipped to its own box, so no
artwork can ever cover the text.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 58, 95)
GREY = (110, 108, 100)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(d, y, text, f, fill=INK, x0=0, x1=W):
    w = d.textlength(text, font=f)
    d.text(((x0 + x1 - w) / 2, y), text, font=f, fill=fill)
    return d.textbbox((0, y), text, font=f)[3]


def para(d, x, y, text, f, width, fill=INK, leading=1.25):
    h = f.size
    for ln in wrap(d, text, f, width):
        d.text((x, y), ln, font=f, fill=fill)
        y += int(h * leading)
    return y


def rule(d, x0, x1, y, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------------------------------------------------------------- Kyiv scene
def kyiv_scene(d, x0, y0, x1, y1):
    top, bot = (214, 164, 110), (122, 96, 84)
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, y1 - y0)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(x0, yy), (x1, yy)], fill=c)
    cx, cy = x0 + (x1 - x0) * 0.72, y0 + 44
    for r in range(52, 0, -6):
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  fill=(255, 190, 90) if r < 24 else (238, 170, 95))
    # smoke plumes, kept inside the box
    for sx, sy, s in [(x0 + 150, y0 + 44, 34), (x0 + 330, y0 + 36, 40),
                      (x0 + 620, y0 + 42, 38), (x0 + 800, y0 + 52, 30)]:
        for i, (ox, oy, r) in enumerate([(0, 0, s), (-s * 0.5, -s * 0.45, s * 0.7),
                                         (s * 0.5, -s * 0.5, s * 0.6)]):
            d.ellipse([sx + ox - r, sy + oy - r, sx + ox + r, sy + oy + r],
                      fill=(96, 88, 84) if i == 0 else (120, 112, 104))
    base = y1 - 36
    d.rectangle([x0, base, x1, y1], fill=(58, 50, 46))
    # opera house (left) with small dome
    d.rectangle([x0 + 60, base - 64, x0 + 300, base], fill=(40, 34, 30))
    d.polygon([(x0 + 110, base - 64), (x0 + 250, base - 64),
               (x0 + 180, base - 96)], fill=(40, 34, 30))
    d.ellipse([x0 + 156, base - 118, x0 + 204, base - 70],
              fill=(52, 44, 38))
    # bell tower (centre)
    d.rectangle([x0 + 380, base - 118, x0 + 436, base], fill=(36, 30, 28))
    d.polygon([(x0 + 374, base - 118), (x0 + 442, base - 118),
               (x0 + 408, base - 148)], fill=(36, 30, 28))
    # embassy block (right) with flag pole
    d.rectangle([x0 + 560, base - 76, x0 + 860, base], fill=(44, 38, 34))
    for i in range(4):
        d.rectangle([x0 + 590 + i * 62, base - 58, x0 + 622 + i * 62,
                     base - 32], fill=(214, 164, 110))
    d.line([(x0 + 700, base - 76), (x0 + 700, base - 122)], fill=INK, width=4)
    for j, col in enumerate([(0, 0, 0), (221, 0, 0), (255, 206, 0)]):
        d.rectangle([x0 + 704, base - 122 + j * 9, x0 + 748,
                     base - 113 + j * 9], fill=col)
    # burning cars glow at street level
    for gx in (x0 + 120, x0 + 500, x0 + 900):
        d.polygon([(gx - 30, y1 - 6), (gx - 10, y1 - 36), (gx + 4, y1 - 10),
                   (gx + 20, y1 - 34), (gx + 32, y1 - 6)],
                  fill=(255, 122, 26))
        d.polygon([(gx - 14, y1 - 6), (gx - 4, y1 - 24), (gx + 10, y1 - 6)],
                  fill=(255, 214, 90))
    # drones: small dark crosses with trails
    for dx, dy in [(x0 + 240, y0 + 20), (x0 + 480, y0 + 12),
                   (x0 + 700, y0 + 24), (x0 + 880, y0 + 16)]:
        d.line([(dx - 11, dy), (dx + 11, dy)], fill=(30, 26, 24), width=3)
        d.line([(dx, dy - 7), (dx, dy + 7)], fill=(30, 26, 24), width=3)
        d.line([(dx - 28, dy + 12), (dx - 11, dy + 2)], fill=(90, 80, 74),
               width=2)


# ------------------------------------------------------------- panel scenes
def beijing_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(178, 34, 34))
    d.rectangle([x0 + 14, y1 - 44, x1 - 14, y1 - 14], fill=(122, 18, 18))
    for i in range(6):
        cx = x0 + 30 + i * ((x1 - x0 - 60) / 5)
        d.rectangle([cx - 5, y1 - 74, cx + 5, y1 - 44], fill=(255, 214, 130))
    d.polygon([(x0 + 8, y1 - 74), (x1 - 8, y1 - 74),
               (x0 + (x1 - x0) / 2, y1 - 96)], fill=(255, 214, 130))
    for fx, col in [(x0 + 22, (222, 0, 0)), (x1 - 48, (0, 74, 173))]:
        d.line([(fx, y0 + 6), (fx, y0 + 40)], fill=(255, 255, 255), width=3)
        d.rectangle([fx + 3, y0 + 6, fx + 27, y0 + 26], fill=col)
        d.ellipse([fx + 7, y0 + 11, fx + 13, y0 + 17], fill=(255, 235, 59))
    d.rectangle([x0, y1 - 14, x1, y1], fill=(90, 12, 12))
    for i in range(5):
        d.rectangle([x0 + 12 + i * 34, y1 - 11, x0 + 34 + i * 34, y1 - 4],
                    fill=(255, 214, 130))


def hormuz_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(16, 42, 66))
    for i, yy in enumerate(range(y0 + 62, y1 - 6, 12)):
        d.line([(x0 + 8 + (i % 2) * 18, yy), (x1 - 8, yy)],
               fill=(46, 92, 128), width=2)
    d.polygon([(x0 + 18, y1 - 42), (x0 + 150, y1 - 42), (x0 + 138, y1 - 22),
               (x0 + 30, y1 - 22)], fill=(30, 30, 32))
    d.rectangle([x0 + 96, y1 - 60, x0 + 132, y1 - 42], fill=(40, 40, 44))
    for i, col in enumerate([(200, 60, 40), (60, 140, 90), (220, 170, 40)]):
        d.rectangle([x0 + 34 + i * 26, y1 - 56, x0 + 56 + i * 26, y1 - 42],
                    fill=col)
    mx, my = x1 - 46, y0 + 38
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line([(mx, my), (mx + 22 * math.cos(r), my + 22 * math.sin(r))],
               fill=(200, 200, 200), width=3)
    d.ellipse([mx - 12, my - 12, mx + 12, my + 12], fill=(60, 60, 64))
    ex, ey = x0 + 56, y0 + 32
    for r, col in [(24, (255, 122, 26)), (14, (255, 190, 60)),
                   (7, (255, 240, 160))]:
        pts = []
        for k in range(12):
            a = math.radians(k * 30)
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((ex + rr * math.cos(a), ey + rr * math.sin(a)))
        d.polygon(pts, fill=col)
    bx, by = x1 - 40, y1 - 56
    d.rectangle([bx, by, bx + 28, by + 30], fill=(24, 24, 26))
    d.rectangle([bx, by + 7, bx + 28, by + 11], fill=(120, 120, 120))
    d.rectangle([bx, by + 19, bx + 28, by + 23], fill=(120, 120, 120))


def nvidia_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(18, 26, 20))
    d.rectangle([x0 + 10, y1 - 32, x1 - 10, y1 - 12], fill=(52, 60, 56))
    d.ellipse([x0 + (x1 - x0) / 2 - 22, y1 - 64, x0 + (x1 - x0) / 2 + 22,
               y1 - 26], fill=(52, 60, 56))
    d.rectangle([x0 + (x1 - x0) / 2 - 3, y1 - 80, x0 + (x1 - x0) / 2 + 3,
                 y1 - 64], fill=(52, 60, 56))
    cx0, cy0 = x0 + 20, y0 + 10
    d.rectangle([cx0, cy0, cx0 + 52, cy0 + 52], fill=(118, 185, 0))
    d.rectangle([cx0 + 12, cy0 + 12, cx0 + 40, cy0 + 40], fill=(24, 60, 0))
    for i in range(4):
        d.line([(cx0 + 7 + i * 12, cy0 - 7), (cx0 + 7 + i * 12, cy0)],
               fill=(200, 200, 200), width=3)
        d.line([(cx0 + 7 + i * 12, cy0 + 52), (cx0 + 7 + i * 12, cy0 + 59)],
               fill=(200, 200, 200), width=3)
    kx, ky, kr = x1 - 42, y0 + 32, 22
    d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=(247, 242, 231))
    d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], outline=INK, width=3)
    d.line([(kx, ky), (kx, ky - kr + 5)], fill=INK, width=3)
    d.line([(kx, ky), (kx + 10, ky + 7)], fill=INK, width=3)
    d.text((kx - 6, ky + kr + 3), "12h", font=font(SANS_B, 12),
           fill=(247, 242, 231))


def gaza_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(74, 88, 104))
    for i in range(24):
        rx = x0 + 8 + (i * 37) % (x1 - x0 - 16)
        ry = y0 + 4 + (i * 21) % (y1 - y0 - 46)
        d.line([(rx, ry), (rx - 4, ry + 10)], fill=(180, 196, 214), width=2)
    for tx in (x0 + 22, x0 + 108, x0 + 194):
        d.polygon([(tx, y1 - 44), (tx + 34, y1 - 74), (tx + 68, y1 - 44)],
                  fill=(226, 214, 186))
        d.line([(tx + 34, y1 - 74), (tx + 34, y1 - 44)], fill=(140, 120, 90),
               width=2)
        d.polygon([(tx + 6, y1 - 44), (tx + 34, y1 - 60), (tx + 62, y1 - 44)],
                  fill=(176, 158, 122))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(38, 64, 92))
    for yy in (y1 - 19, y1 - 9):
        for xx in range(x0 + 6, x1 - 6, 26):
            d.line([(xx, yy), (xx + 14, yy)], fill=(120, 160, 200), width=2)
    for sx in (x0 + 30, x0 + 66, x0 + 102):
        d.ellipse([sx, y1 - 40, sx + 30, y1 - 30], fill=(150, 128, 92))


def space_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(8, 10, 26))
    for i, (sx, sy) in enumerate([(x0 + 20, y0 + 12), (x0 + 70, y0 + 26),
                                  (x0 + 130, y0 + 8), (x0 + 180, y0 + 22),
                                  (x0 + 230, y0 + 10), (x0 + 40, y0 + 48),
                                  (x0 + 160, y0 + 52), (x0 + 250, y0 + 44)]):
        r = 2 if i % 3 else 3
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    d.ellipse([x0 + 16, y0 + 14, x1 - 16, y1 + 30], outline=(120, 160, 220),
              width=2)
    sx, sy = x0 + 150, y0 + 30
    d.rectangle([sx - 26, sy - 4, sx - 8, sy + 4], fill=(90, 140, 200))
    d.rectangle([sx + 8, sy - 4, sx + 26, sy + 4], fill=(90, 140, 200))
    d.rectangle([sx - 8, sy - 8, sx + 8, sy + 8], fill=(200, 200, 210))
    for r, col in [(18, (255, 122, 26)), (10, (255, 200, 90))]:
        pts = []
        for k in range(10):
            a = math.radians(k * 36)
            rr = r if k % 2 == 0 else r * 0.5
            pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
        d.polygon(pts, fill=col)
    d.ellipse([x0 - 60, y1 - 30, x1 + 60, y1 + 110], fill=(34, 90, 140))
    d.ellipse([x0 + 30, y1 - 18, x0 + 110, y1 + 16], fill=(52, 130, 90))
    d.ellipse([x0 + 190, y1 - 12, x0 + 250, y1 + 18], fill=(52, 130, 90))


# ------------------------------------------------------------------- page
def scene_box(img, x0, y0, x1, y1, scene):
    """Draw a scene clipped to its own box, so art never covers text."""
    w, h = x1 - x0, y1 - y0
    tmp = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(tmp)
    scene(d, 0, 0, w, h)
    img.paste(tmp, (x0, y0))


def panel(img, d, x0, y0, x1, y1, kick, title, body, scene):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=INK, width=2)
    y = y0 + 10
    d.text((x0 + 12, y), kick, font=font(SANS_B, 15), fill=RED)
    y += 23
    y = para(d, x0 + 12, y, title, font(SANS_B, 19), x1 - x0 - 24,
             leading=1.15)
    y += 6
    scene_box(img, x0 + 12, y, x1 - 12, y1 - 58, scene)
    para(d, x0 + 12, y1 - 52, body, font(SANS, 14), x1 - x0 - 24,
         leading=1.2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28
    # ---- masthead
    y = 30
    y = center(d, y, "THE MERIDIAN GAZETTE", font(SERIF_B, 62))
    rule(d, m, W - m, y + 8, 3)
    rule(d, m, W - m, y + 14, 1)
    y = y + 24
    d.text((m, y), "THURSDAY, 3 DECEMBER 2026", font=font(SANS_B, 16),
           fill=INK)
    rt = "WORLD NEWS IN ONE PAGE"
    d.text((W - m - d.textlength(rt, font=font(SANS_B, 16)), y), rt,
           font=font(SANS_B, 16), fill=INK)
    y += 26
    rule(d, m, W - m, y, 1)
    # ---- lead headline
    y += 12
    y = center(d, y, "KYIV UNDER FIRE", font(SERIF_B, 74), fill=RED)
    y += 6
    sub = ("Russian drones strike the heart of the capital \u2014 the German "
           "embassy is damaged and at least 19 people are killed across "
           "Ukraine")
    y = para(d, m + 40, y, sub, font(SERIF, 22), W - 2 * (m + 40),
             fill=INK, leading=1.25)
    y += 10
    kyiv_top = y
    scene_box(img, m, kyiv_top, W - m, kyiv_top + 170, kyiv_scene)
    y = kyiv_top + 178
    cap = ("Cars burn outside the National Opera in central Kyiv, across from "
           "the German embassy. A strike on Kharkiv\u2019s bus station killed six.")
    y = para(d, m, y, cap, font(SANS, 14), W - 2 * m, fill=GREY, leading=1.2)
    y += 12
    rule(d, m, W - m, y, 2)
    # ---- row 2: three panels
    y += 10
    row_h = 232
    pw = (W - 2 * m - 20) // 3
    panel(img, d, m, y, m + pw, y + row_h, "BEIJING",
          "Kim\u2019s first state visit to China in 44 years",
          "Kim Jong Un ends a three-day visit \u2014 the first by a North "
          "Korean leader since 1982 \u2014 after talks with Xi Jinping.",
          beijing_scene)
    panel(img, d, m + pw + 10, y, m + 2 * pw + 10, y + row_h,
          "STRAIT OF HORMUZ", "Tankers hit by mines as oil jumps",
          "Iran says three tankers struck mines leaving the strait. Brent "
          "crude settled near $95 a barrel.", hormuz_scene)
    panel(img, d, m + 2 * pw + 20, y, W - m, y + row_h, "WASHINGTON",
          "Huang grilled for 12 hours",
          "Nvidia chief Jensen Huang faces Congress over chip exports to "
          "China \u2014 and concedes some chips were diverted.",
          nvidia_scene)
    y += row_h + 10
    # ---- row 3: two panels
    pw2 = (W - 2 * m - 10) // 2
    panel(img, d, m, y, m + pw2, y + row_h, "GAZA",
          "Floods swamp tents as Guterres warns on peace",
          "Heavy rain floods thousands of shelters. The UN chief says Gaza "
          "peace progress remains difficult as his term nears its end.",
          gaza_scene)
    panel(img, d, m + pw2 + 10, y, W - m, y + row_h, "ORBIT",
          "Pentagon: China tested a space weapon",
          "The US says Beijing tested a weapon in low Earth orbit able to "
          "strike satellites.", space_scene)
    y += row_h + 10
    rule(d, m, W - m, y, 2)
    y += 8
    foot = ("THE MERIDIAN GAZETTE \u2014 3 DECEMBER 2026  \u2022  SIX STORIES, "
            "ONE PAGE")
    center(d, y, foot, font(SANS_B, 15), fill=GREY)
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
