"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

One-page newspaper: masthead, dateline, one lead story and four more
stories, each with a small hand-drawn illustration. Pure Pillow, no
network, no randomness, so repeated runs are byte-identical.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 241, 229)
NAVY = (31, 51, 80)
NAVY_DARK = (22, 38, 62)
RED = (178, 34, 34)
INK = (26, 26, 26)
GREY = (90, 90, 90)
GOLD = (201, 162, 39)
SKY = (120, 150, 190)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def burst(draw, cx, cy, r, color):
    """Starburst: lines radiating from a centre point."""
    import math

    for k in range(12):
        a = math.pi * k / 6
        x2 = cx + r * math.cos(a)
        y2 = cy + r * math.sin(a)
        draw.line([(cx, cy), (x2, y2)], fill=color, width=4)
    draw.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3], fill=color)


def draw_lead_illustration(draw, x0, y0, x1, y1):
    """Kyiv skyline under attack: dark sky, drone, explosion, embassy."""
    draw.rectangle([x0, y0, x1, y1], fill=(38, 52, 74))
    # stars
    for sx, sy in [(x0 + 20, y0 + 18), (x0 + 90, y0 + 40), (x0 + 170, y0 + 14),
                   (x0 + 240, y0 + 46), (x0 + 290, y0 + 22)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 220, 220))
    # explosion burst
    burst(draw, x0 + 210, y0 + 60, 34, (255, 170, 40))
    # drone silhouette
    dx, dy = x0 + 70, y0 + 55
    draw.ellipse([dx - 16, dy - 8, dx + 16, dy + 8], fill=(20, 20, 20))
    for ox in (-22, 22):
        draw.line([(dx + ox - 8, dy - 6), (dx + ox + 8, dy - 6)], fill=(20, 20, 20), width=3)
        draw.line([(dx + ox - 8, dy + 6), (dx + ox + 8, dy + 6)], fill=(20, 20, 20), width=3)
    # embassy building with columns
    bx0, by1 = x0 + 30, y1 - 14
    bw, bh = 200, 120
    draw.rectangle([bx0, by1 - bh, bx0 + bw, by1], fill=(214, 200, 168))
    draw.polygon([(bx0 - 8, by1 - bh), (bx0 + bw // 2, by1 - bh - 34),
                  (bx0 + bw + 8, by1 - bh)], fill=(190, 170, 130))
    for i in range(5):
        cx = bx0 + 18 + i * 38
        draw.rectangle([cx, by1 - bh + 16, cx + 14, by1 - 14], fill=(150, 130, 95))
    # cracked window marks
    draw.line([(bx0 + 60, by1 - 70), (bx0 + 78, by1 - 52)], fill=RED, width=3)
    draw.line([(bx0 + 60, by1 - 52), (bx0 + 78, by1 - 70)], fill=RED, width=3)
    # opera house dome silhouette on the right
    ox0 = x1 - 90
    draw.rectangle([ox0, y1 - 70, x1 - 16, y1 - 14], fill=(120, 110, 140))
    draw.pieslice([ox0 + 8, y1 - 108, x1 - 24, y1 - 62], 180, 360, fill=(120, 110, 140))


def draw_capitol(draw, x0, y0, x1, y1):
    """US Capitol dome, navy and gold (fits an ~84px-tall box)."""
    cx = (x0 + x1) // 2
    draw.rectangle([x0, y1 - 20, x1, y1], fill=NAVY)
    draw.rectangle([cx - 44, y1 - 44, cx + 44, y1 - 20], fill=(230, 225, 205))
    for i in range(5):
        px = cx - 36 + i * 16
        draw.rectangle([px, y1 - 40, px + 8, y1 - 20], fill=NAVY)
    draw.pieslice([cx - 28, y1 - 70, cx + 28, y1 - 40], 180, 360, fill=GOLD)
    draw.rectangle([cx - 2, y1 - 80, cx + 2, y1 - 68], fill=GOLD)
    draw.ellipse([cx - 4, y1 - 88, cx + 4, y1 - 80], fill=GOLD)


def draw_flags(draw, x0, y0, x1, y1):
    """Two red flags: China (yellow stars) and North Korea (star in disc)."""
    # flag poles
    draw.line([(x0 + 26, y0 + 8), (x0 + 26, y1 - 6)], fill=(90, 60, 20), width=4)
    draw.line([(x1 - 26, y0 + 8), (x1 - 26, y1 - 6)], fill=(90, 60, 20), width=4)
    # China flag
    draw.rectangle([x0 + 26, y0 + 8, x0 + 96, y0 + 52], fill=(222, 41, 16))
    burst(draw, x0 + 44, y0 + 22, 8, (255, 222, 0))
    # North Korea flag
    draw.rectangle([x1 - 96, y0 + 8, x1 - 26, y0 + 52], fill=(200, 30, 30))
    draw.rectangle([x1 - 96, y0 + 24, x1 - 26, y0 + 36], fill=(255, 255, 255))
    draw.ellipse([x1 - 66, y0 + 16, x1 - 46, y0 + 36], fill=(255, 255, 255))
    burst(draw, x1 - 56, y0 + 26, 6, (200, 30, 30))
    # handshake arc below
    draw.arc([x0 + 40, y1 - 44, x1 - 40, y1 + 6], 200, 340, fill=GOLD, width=5)


def draw_compass(draw, x0, y0, x1, y1):
    """NATO-style compass star in a blue disc, with a podium."""
    cx, cy = (x0 + x1) // 2, y0 + 42
    draw.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=(40, 90, 160))
    draw.polygon([(cx, cy - 36), (cx + 9, cy), (cx, cy + 36), (cx - 9, cy)],
                 fill=(255, 255, 255))
    draw.polygon([(cx - 36, cy), (cx, cy - 9), (cx + 36, cy), (cx, cy + 9)],
                 fill=(255, 255, 255))
    draw.rectangle([cx - 52, y1 - 18, cx + 52, y1 - 6], fill=NAVY)
    draw.rectangle([cx - 8, y1 - 34, cx + 8, y1 - 18], fill=NAVY)


def draw_storm(draw, x0, y0, x1, y1):
    """Storm cloud, rain, flooded street with a stranded car roof."""
    cx = (x0 + x1) // 2
    draw.ellipse([x0 + 14, y0 + 6, x0 + 74, y0 + 44], fill=(70, 80, 95))
    draw.ellipse([x0 + 44, y0 - 2, x0 + 110, y0 + 40], fill=(70, 80, 95))
    draw.ellipse([x0 + 88, y0 + 8, x0 + 140, y0 + 44], fill=(70, 80, 95))
    draw.rectangle([x0 + 14, y0 + 30, x0 + 140, y0 + 46], fill=(70, 80, 95))
    for i in range(6):
        rx = x0 + 22 + i * 22
        draw.line([(rx, y0 + 54), (rx - 8, y0 + 76)], fill=(60, 120, 190), width=4)
    # flood water
    draw.rectangle([x0, y1 - 30, x1, y1], fill=(70, 130, 180))
    for wx in range(x0 + 10, x1 - 10, 34):
        draw.arc([wx, y1 - 26, wx + 24, y1 - 12], 0, 180, fill=(200, 225, 245), width=3)
    # stranded car roof
    draw.pieslice([cx - 46, y1 - 58, cx + 46, y1 - 24], 180, 360, fill=(180, 40, 40))
    draw.rectangle([cx - 46, y1 - 34, cx + 46, y1 - 28], fill=(180, 40, 40))


def story_cell(draw, x0, y0, x1, y1, kicker, headline, body, illu):
    draw.rectangle([x0, y0, x1, y1], outline=NAVY, width=2)
    illu(draw, x0 + 10, y0 + 8, x1 - 10, y0 + 92)
    ky = y0 + 100
    draw.text((x0 + 14, ky), kicker, font=font(SANS_B, 17), fill=RED)
    hy = ky + 26
    hl = wrap(draw, headline, font(SERIF_B, 28), x1 - x0 - 28)
    for ln in hl[:2]:
        draw.text((x0 + 14, hy), ln, font=font(SERIF_B, 28), fill=INK)
        hy += 34
    by = hy + 6
    bl = wrap(draw, body, font(SANS, 17), x1 - x0 - 28)
    for ln in bl[:3]:
        draw.text((x0 + 14, by), ln, font=font(SANS, 17), fill=INK)
        by += 21


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([10, 10, W - 10, H - 10], outline=NAVY, width=4)
    d.rectangle([20, 20, W - 20, H - 20], outline=NAVY, width=1)

    # masthead
    d.rectangle([20, 20, W - 20, 122], fill=NAVY)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 38), title, font=tf, fill=(255, 255, 255))

    # dateline
    date = "Thursday, 3 December 2026"
    df = font(SANS, 26)
    d.text(((W - d.textlength(date, font=df)) / 2, 134), date, font=df, fill=INK)
    d.line([(40, 172), (W - 40, 172)], fill=NAVY, width=2)
    d.line([(40, 176), (W - 40, 176)], fill=NAVY, width=1)

    # lead story
    lx0, ly0, lx1, ly1 = 24, 188, W - 24, 428
    d.rectangle([lx0, ly0, lx1, ly1], outline=NAVY, width=2)
    d.text((lx0 + 16, ly0 + 12), "KYIV  ·  WAR", font=font(SANS_B, 20), fill=RED)
    hl = font(SERIF_B, 44)
    hy = ly0 + 44
    for ln in wrap(d, "RUSSIA STRIKES KILL 25 IN UKRAINE", hl, 600)[:2]:
        d.text((lx0 + 16, hy), ln, font=hl, fill=INK)
        hy += 50
    body = ("Russian drone strikes killed at least 25 people across "
            "Ukraine. The German embassy and the National Opera House "
            "were damaged in Kyiv.")
    bf = font(SANS, 20)
    by = ly0 + 152
    for ln in wrap(d, body, bf, 600)[:3]:
        d.text((lx0 + 16, by), ln, font=bf, fill=INK)
        by += 26
    draw_lead_illustration(d, 668, ly0 + 12, lx1 - 12, ly1 - 12)

    # four stories, 2 x 2
    gw, gh, gap = 480, 268, 16
    gy0 = 444
    cells = [
        ("WASHINGTON  ·  CONGRESS", "EPSTEIN FILES BILL PASSES SENATE",
         "The Senate unanimously passed a bill to force the release of "
         "more Epstein files. It now goes to President Trump to sign.",
         draw_capitol),
        ("BEIJING  ·  DIPLOMACY", "KIM AND XI PLEDGE CLOSER TIES",
         "Kim Jong Un wrapped up his first state visit to China. Xi "
         "Jinping pledged Beijing's 'steadfast support' and closer ties.",
         draw_flags),
        ("BRUSSELS  ·  NATO", "RUBIO WARNS UKRAINE WAR COULD SPREAD",
         "The US secretary of state warned at NATO talks in Brussels "
         "that the Ukraine war could 'metastasize' to other countries.",
         draw_compass),
        ("LOS ANGELES  ·  WEATHER", "RECORD STORM FLOODS SOUTHERN CALIFORNIA",
         "A record El Niño storm flooded Southern California. At least "
         "two people died, hundreds were rescued, and a state of "
         "emergency was declared.",
         draw_storm),
    ]
    for i, (kicker, headline, body, illu) in enumerate(cells):
        cx0 = 24 + (i % 2) * (gw + gap)
        cy0 = gy0 + (i // 2) * (gh + gap)
        story_cell(d, cx0, cy0, cx0 + gw, cy0 + gh, kicker, headline, body, illu)

    img.save("/home/hatch/workspace/news-image-20261203/entry.png")
    print("saved entry.png")


if __name__ == "__main__":
    main()
