#!/usr/bin/env python3
"""Draw the front page for Friday, 27 November 2026.

A newspaper front page summarising the day's world news, rendered with
Pillow from simple geometric pictograms (no photos, no copied artwork).
Run: python3 draw.py  -> writes entry.png (1024x1024) next to this file.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (18, 18, 22)
NAVY = (16, 42, 82)
RED = (178, 28, 28)
BLUE = (28, 90, 160)
GREY = (90, 88, 80)
LIGHT = (232, 226, 210)
GOLD = (212, 160, 32)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=4):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def storm_scene(d, x, y, w, h):
    """Nor'easter pictogram: dark cloud, rain, lightning, fallen balloon."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 52, 92))
    # skyline
    for i, bh in enumerate([46, 70, 54, 84, 60, 76]):
        bx = x + 12 + i * 52
        d.rectangle([bx, y + h - 18 - bh, bx + 40, y + h - 18], fill=(16, 32, 66))
        for wy in range(3):
            d.rectangle([bx + 8, y + h - 14 - bh + wy * 18, bx + 16,
                         y + h - 8 - bh + wy * 18], fill=(212, 160, 32))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(12, 24, 52))
    # storm cloud
    cx, cy = x + w // 2, y + 58
    for ox, oy, r in [(-70, 8, 42), (-30, -14, 52), (20, -10, 48), (62, 10, 40)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                  fill=(58, 66, 84))
    d.ellipse([cx - 96, cy - 6, cx + 96, cy + 34], fill=(58, 66, 84))
    # lightning bolt
    bolt = [(cx + 18, cy + 30), (cx - 6, cy + 78), (cx + 12, cy + 78),
            (cx - 14, cy + 128), (cx + 26, cy + 66), (cx + 6, cy + 66)]
    d.polygon(bolt, fill=(255, 214, 64))
    # rain streaks
    for rx in range(x + 14, x + w - 10, 26):
        d.line([(rx, y + 128), (rx - 10, y + 168)], fill=(140, 180, 230), width=4)
    # deflated parade balloon, sagging on the ground
    d.ellipse([x + 22, y + h - 96, x + 118, y + h - 44], fill=(214, 64, 64))
    d.ellipse([x + 40, y + h - 88, x + 66, y + h - 62], fill=(240, 120, 120))
    d.line([(x + 118, y + h - 66), (x + 150, y + h - 40)],
           fill=(240, 120, 120), width=4)
    d.text((x + w - 150, y + 12), "100th", font=font(SANS_B, 26),
           fill=(255, 255, 255))
    d.text((x + w - 150, y + 42), "PARADE", font=font(SANS_B, 22),
           fill=(255, 255, 255))
    # wind arrows
    for wy in (y + 150, y + 178):
        d.line([(x + w - 120, wy), (x + w - 30, wy)], fill=(255, 255, 255),
               width=5)
        d.polygon([(x + w - 30, wy), (x + w - 52, wy - 9),
                   (x + w - 52, wy + 9)], fill=(255, 255, 255))


def drone_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 96, 64))
    # radar station tower
    d.polygon([(x + w // 2 - 14, y + h - 34), (x + w // 2 + 14, y + h - 34),
               (x + w // 2 + 6, y + 44), (x + w // 2 - 6, y + 44)],
              fill=(70, 70, 78))
    d.ellipse([x + w // 2 - 26, y + 18, x + w // 2 + 26, y + 70],
              fill=(240, 240, 235), outline=(70, 70, 78), width=3)
    d.line([(x + w // 2, y + 44), (x + w // 2, y + 18)], fill=(70, 70, 78),
           width=3)
    # drone
    dx, dy = x + w - 66, y + 30
    d.ellipse([dx - 22, dy - 8, dx + 22, dy + 8], fill=(40, 40, 48))
    d.line([(dx - 34, dy - 12), (dx + 34, dy - 12)], fill=(40, 40, 48), width=4)
    d.ellipse([dx - 40, dy - 16, dx - 26, dy - 8], fill=(90, 90, 100))
    d.ellipse([dx + 26, dy - 16, dx + 40, dy - 8], fill=(90, 90, 100))
    # blast star
    bx, by = x + w // 2 + 52, y + h - 62
    d.polygon([(bx, by - 22), (bx + 7, by - 7), (bx + 22, by), (bx + 7, by + 7),
               (bx, by + 22), (bx - 7, by + 7), (bx - 22, by), (bx - 7, by - 7)],
              fill=(226, 96, 24))


def fire_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 36, 34))
    # refinery towers
    for i, th in enumerate([60, 78, 68]):
        tx = x + 18 + i * 56
        d.rectangle([tx, y + h - 20 - th, tx + 34, y + h - 20],
                    fill=(120, 118, 112))
        d.line([(tx + 6, y + h - 20 - th), (tx + 28, y + h - 20 - th)],
               fill=(70, 68, 64), width=3)
    # flames
    fx = x + w - 78
    d.polygon([(fx - 26, y + h - 20), (fx - 6, y + 34), (fx + 12, y + 58),
               (fx + 30, y + 30), (fx + 44, y + h - 20)], fill=(232, 92, 20))
    d.polygon([(fx - 10, y + h - 20), (fx + 4, y + 64), (fx + 22, y + 74),
               (fx + 30, y + h - 20)], fill=(255, 190, 40))
    # smoke
    for ox, oy, r in [(0, 0, 20), (26, -12, 22), (52, -4, 18)]:
        d.ellipse([fx + ox - r, y + 22 + oy - r, fx + ox + r, y + 22 + oy + r],
                  fill=(90, 88, 86))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(24, 22, 20))


def tanker_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    # road
    d.rectangle([x, y + h - 46, x + w, y + h - 20], fill=(60, 60, 64))
    for lx in range(x + 8, x + w - 8, 34):
        d.rectangle([lx, y + h - 36, lx + 18, y + h - 30], fill=(240, 200, 60))
    # overturned tanker
    d.ellipse([x + 30, y + 34, x + 150, y + 88], fill=(200, 200, 196),
              outline=(90, 90, 90), width=3)
    d.rectangle([x + 150, y + 46, x + 196, y + 78], fill=(178, 28, 28))
    d.ellipse([x + 52, y + 88, x + 84, y + 112], fill=(30, 30, 34))
    d.ellipse([x + 104, y + 88, x + 136, y + 112], fill=(30, 30, 34))
    # flames and smoke above
    d.polygon([(x + 60, y + 34), (x + 78, y + 6), (x + 96, y + 26),
               (x + 118, y + 4), (x + 132, y + 34)], fill=(232, 92, 20))
    d.ellipse([x + 150, y + 2, x + 196, y + 34], fill=(80, 78, 74))


def tariff_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 42, 82))
    # rising bars
    vals = [26, 44, 62, 80]
    for i, vh in enumerate(vals):
        bx = x + 22 + i * 52
        d.rectangle([bx, y + h - 24 - vh, bx + 36, y + h - 24],
                    fill=(212, 160, 32) if i == 3 else (90, 140, 210))
    d.line([(x + 16, y + h - 24), (x + w - 14, y + h - 24)],
           fill=(255, 255, 255), width=3)
    d.text((x + 22, y + 12), "40%", font=font(SANS_B, 34), fill=(255, 255, 255))
    d.text((x + 22, y + 52), "TOP RATE", font=font(SANS_B, 18),
           fill=(212, 160, 32))
    # arrow up
    d.line([(x + w - 52, y + 66), (x + w - 52, y + 22)], fill=(255, 255, 255),
           width=5)
    d.polygon([(x + w - 52, y + 12), (x + w - 66, y + 34),
               (x + w - 38, y + 34)], fill=(255, 255, 255))


def card(d, x, y, w, h, tag, headline, body, scene):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=(255, 255, 255))
    scene(d, x + 2, y + 2, w - 4, 120)
    d.text((x + 14, y + 128), tag, font=font(SANS_B, 18), fill=RED)
    para(d, x + 14, y + 150, headline, font(SANS_B, 22), w - 28, leading=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30
    # --- masthead ---
    d.rectangle([M, 22, W - M, 26], fill=INK)
    d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF, 66),
           fill=INK, anchor="ma")
    d.rectangle([M, 112, W - M, 116], fill=INK)
    d.text((W // 2, 124), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS_B, 34), fill=RED, anchor="ma")
    d.text((W // 2, 166), "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS",
           font=font(SANS, 18), fill=GREY, anchor="ma")
    d.rectangle([M, 196, W - M, 200], fill=INK)

    # --- lead story ---
    ly, lh = 214, 256
    d.rectangle([M, ly, W - M, ly + lh], outline=INK, width=3, fill=(255, 255, 255))
    storm_scene(d, W - M - 372, ly + 2, 370, lh - 4)
    d.text((M + 16, ly + 10), "LEAD  •  UNITED STATES", font=font(SANS_B, 20),
           fill=RED)
    para(d, M + 16, ly + 38, "STORM STOPS\nTHANKSGIVING",
         font(SERIF, 48), 540, leading=2)
    para(d, M + 16, ly + 148,
         "Macy's 100th parade postponed for the first time ever \u2014 moved to Saturday.",
         font(SANS_B, 23), 540, leading=4)
    para(d, M + 16, ly + 208,
         "800,000+ homes lose power. 400+ flights cancelled. New York and New Jersey declare emergencies.",
         font(SANS, 19), 540, fill=(52, 52, 56), leading=4)

    # --- four story cards, 2 x 2 ---
    gy, gh, gw = 482, 200, 472
    card(d, M, gy, gw, gh, "MIDDLE EAST",
         "Two Italians killed in Kuwait drone strike",
         "Rheinmetall technicians hit at an air-defence station. Italy and Kuwait blame Iran; Tehran denies it.",
         drone_scene)
    card(d, M + gw + 20, gy, gw, gh, "EGYPT",
         "Cairo tanker fire kills 31",
         "Fuel tanker overturns on the ring road and burns 27 vehicles. Driver detained; 26 injured.",
         tanker_scene)
    card(d, M, gy + gh + 14, gw, gh, "THAILAND",
         "Bangkok refinery blast: 9 hurt",
         "Explosion and fire at the Bangchak plant. Three in critical condition; all production halted.",
         fire_scene)
    card(d, M + gw + 20, gy + gh + 14, gw, gh, "TRADE  •  USA",
         "US tariffs proposed on 14 partners",
         "China faces up to 40% if the trade truce lapses; Japan, the EU and others also in line.",
         tariff_scene)

    # --- sport strip ---
    sy = 482 + 2 * gh + 24
    d.rectangle([M, sy, W - M, sy + 52], fill=NAVY)
    d.text((M + 16, sy + 13), "SPORT",
           font=font(SANS_B, 22), fill=GOLD)
    d.text((M + 108, sy + 13),
           "Chess: Gukesh\u2013Sindarov draw 1.5\u20131.5  •  Sinner out of Australian Open",
           font=font(SANS_B, 20), fill=(255, 255, 255))

    # --- footer ticker ---
    fy = sy + 62
    d.text((M, fy), "ALSO:",
           font=font(SANS_B, 18), fill=RED)
    para(d, M + 62, fy,
         "NZ final count due today  •  SpaceX cleared for 1m satellites  •  First Pakistani astronaut in orbit",
         font(SANS, 18), W - 2 * M - 62, leading=2)
    d.text((W // 2, H - 24), "Sources: Reuters, AP, BBC, Chess.com, NPR  •  Friday, 27 November 2026",
           font=font(SANS, 14), fill=GREY, anchor="ma")
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
