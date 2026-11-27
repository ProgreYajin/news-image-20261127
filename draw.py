#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page for Friday 27 November 2026."""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 240, 226)
INK = (24, 22, 20)
GREY = (70, 66, 60)
RED = (178, 34, 34)
RULE = (40, 36, 32)

FD = "/usr/share/fonts/truetype/"
SERIF_BLACK = FD + "noto/NotoSerif-Black.ttf"
SERIF_BOLD = FD + "noto/NotoSerif-Bold.ttf"
SANS_BOLD = FD + "noto/NotoSans-Bold.ttf"
SANS_REG = FD + "noto/NotoSans-Regular.ttf"

M = 28  # page margin
FOOTER = "All stories from Friday 27 November 2026."
FOOT_SIZE = 17

LEAD = {
    "icon": "tanker",
    "head": "Fuel tanker crash near Cairo kills at least 31",
    "sum": "It crashed on an Egyptian highway; the driver was detained.",
}
STORIES = [
    {"icon": "globe", "head": "Trump proposes 25% tariff on India",
     "sum": "Plan follows Section 301 investigations."},
    {"icon": "flag", "head": "EU weighs $49bn loan to Ukraine",
     "sum": "Trump and Rutte warn Russia not to widen the war."},
    {"icon": "flame", "head": "Major fire at Bangkok oil refinery",
     "sum": "Bangchak units shut; several hurt; residents told to evacuate."},
    {"icon": "rocket", "head": "Pakistani joins Chinese space mission",
     "sum": "First foreigner; Shenzhou-24 crew reaches Tiangong."},
    {"icon": "satellite", "head": "Musk: 2 SpaceX shares for every US child",
     "sum": "About $18bn; US clears up to 1m satellites."},
    {"icon": "balloon", "head": "Storm postpones Macy's parade",
     "sum": "First time in 100 years; rain and floods hit US."},
]


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, s, f, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(d, t, f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(d, s, path, size, width, max_lines, min_size=14):
    """Largest size <= size where s wraps into <= max_lines lines that all fit width."""
    while size >= min_size:
        f = font(path, size)
        lines = wrap(d, s, f, width)
        if len(lines) <= max_lines and all(text_w(d, l, f) <= width for l in lines):
            return f, lines
        size -= 1
    sys.exit(f"text does not fit: {s!r}")


def uniform_size(d, texts, path, size, width, max_lines, min_size):
    """Largest size <= size at which every text wraps into <= max_lines lines within width."""
    while size >= min_size:
        f = font(path, size)
        if all(len(wrap(d, s, f, width)) <= max_lines and all(text_w(d, l, f) <= width for l in wrap(d, s, f, width))
               for s in texts):
            return size
        size -= 1
    sys.exit(f"texts do not fit at {min_size}px")


def draw_lines(d, x, y, lines, f, fill, gap):
    lh = int(f.size * 1.22) + gap
    for l in lines:
        d.text((x, y), l, font=f, fill=fill)
        y += lh
    return y


def block_h(lines, f, gap):
    return len(lines) * (int(f.size * 1.22) + gap) + int(f.size * .2)


# ---------------- icons (basic shapes only) ----------------

def icon_tanker(d, cx, cy, s):
    # tank body, cab, wheels
    d.rounded_rectangle([cx - s * .95, cy - s * .45, cx + s * .35, cy + s * .2], radius=s * .3, fill=(200, 200, 200), outline=INK, width=3)
    d.rectangle([cx + s * .4, cy - s * .35, cx + s * .95, cy + s * .2], fill=RED, outline=INK, width=3)
    d.rectangle([cx + s * .55, cy - s * .25, cx + s * .85, cy - s * .05], fill=(190, 220, 240), outline=INK, width=2)
    d.rectangle([cx - s * .95, cy + s * .2, cx + s * .95, cy + s * .3], fill=INK)
    for wx in (-.7, -.3, .65):
        r = s * .17
        d.ellipse([cx + s * wx - r, cy + s * .32 - r, cx + s * wx + r, cy + s * .32 + r], fill=INK)
        d.ellipse([cx + s * wx - r * .4, cy + s * .32 - r * .4, cx + s * wx + r * .4, cy + s * .32 + r * .4], fill=(150, 150, 150))
    d.text((cx - s * .3, cy - s * .12), "FUEL", font=font(SANS_BOLD, int(s * .22)), fill=INK, anchor="mm")


def icon_flame(d, cx, cy, s):
    def flame(k, col):
        # teardrop: round base circle plus a pointed tip
        base_y = cy + s * .45
        r = s * .5 * k
        d.ellipse([cx - r, base_y - r, cx + r, base_y + r], fill=col)
        d.polygon([(cx - r * .98, base_y - r * .2), (cx + r * .98, base_y - r * .2),
                   (cx + r * .25, base_y - r * 2.6), (cx - r * .15, base_y - r * 1.7)], fill=col)
    flame(1.0, (226, 88, 34))
    flame(0.66, (250, 170, 40))
    flame(0.34, (255, 236, 150))
    d.rectangle([cx - s * .8, cy + s * .92, cx + s * .8, cy + s * 1.0], fill=INK)


def icon_globe(d, cx, cy, s):
    r = s * .85
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 170, 210), outline=INK, width=3)
    for k in (.35, .7):
        d.ellipse([cx - r * k, cy - r, cx + r * k, cy + r], outline=INK, width=2)
    d.line([cx, cy - r, cx, cy + r], fill=INK, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=INK, width=2)
    for yy in (-.5, .5):
        hw = r * math.sqrt(1 - yy * yy)
        d.line([cx - hw, cy + r * yy, cx + hw, cy + r * yy], fill=INK, width=2)


def icon_flag(d, cx, cy, s):
    d.rectangle([cx - s * .75, cy - s * .9, cx - s * .65, cy + s * .9], fill=INK)
    top, h, w = cy - s * .85, s * 1.0, s * 1.4
    left = cx - s * .65
    pts_top = [(left + w * i / 20, top + math.sin(i / 20 * 2 * math.pi) * s * .08) for i in range(21)]
    pts_bot = [(x, y + h) for x, y in reversed(pts_top)]
    d.polygon(pts_top + pts_bot, fill=(0, 51, 153), outline=INK)
    # ring of stars as small dots (EU style circle)
    fx, fy = left + w / 2, top + h / 2
    for i in range(12):
        a = i / 12 * 2 * math.pi
        x, y = fx + math.cos(a) * s * .3, fy + math.sin(a) * s * .3
        d.ellipse([x - s * .05, y - s * .05, x + s * .05, y + s * .05], fill=(255, 204, 0))


def icon_rocket(d, cx, cy, s):
    d.polygon([(cx - s * .55, cy + s * .5), (cx - s * .25, cy + s * .05), (cx - s * .25, cy + s * .55)], fill=RED, outline=INK)
    d.polygon([(cx + s * .55, cy + s * .5), (cx + s * .25, cy + s * .05), (cx + s * .25, cy + s * .55)], fill=RED, outline=INK)
    d.polygon([(cx - s * .15, cy + s * .6), (cx + s * .15, cy + s * .6), (cx, cy + s * .95)], fill=(250, 170, 40))
    d.rounded_rectangle([cx - s * .27, cy - s * .45, cx + s * .27, cy + s * .62], radius=s * .1, fill=(235, 235, 235), outline=INK, width=3)
    d.polygon([(cx - s * .27, cy - s * .43), (cx + s * .27, cy - s * .43), (cx, cy - s * .95)], fill=RED, outline=INK)
    r = s * .12
    d.ellipse([cx - r, cy - s * .15 - r, cx + r, cy - s * .15 + r], fill=(120, 170, 210), outline=INK, width=2)


def icon_satellite(d, cx, cy, s):
    d.rectangle([cx - s * .22, cy - s * .22, cx + s * .22, cy + s * .22], fill=(210, 180, 60), outline=INK, width=3)
    for sx in (-1, 1):
        x0 = cx + sx * s * .3
        x1 = cx + sx * s * .95
        d.rectangle([min(x0, x1), cy - s * .2, max(x0, x1), cy + s * .2], fill=(40, 70, 140), outline=INK, width=2)
        for k in range(1, 3):
            xx = x0 + (x1 - x0) * k / 3
            d.line([xx, cy - s * .2, xx, cy + s * .2], fill=(200, 210, 230), width=2)
        d.line([cx + sx * s * .22, cy, x0, cy], fill=INK, width=3)
    d.line([cx, cy - s * .22, cx, cy - s * .5], fill=INK, width=3)
    d.pieslice([cx - s * .28, cy - s * .8, cx + s * .28, cy - s * .3], 180, 360, fill=(220, 220, 220), outline=INK)


def icon_balloon(d, cx, cy, s):
    # stylised parade balloon (generic round character) with tether lines
    d.ellipse([cx - s * .6, cy - s * .95, cx + s * .6, cy + s * .25], fill=(240, 120, 60), outline=INK, width=3)
    d.ellipse([cx - s * .28, cy - s * .62, cx - s * .1, cy - s * .44], fill=INK)
    d.ellipse([cx + s * .1, cy - s * .62, cx + s * .28, cy - s * .44], fill=INK)
    d.arc([cx - s * .3, cy - s * .5, cx + s * .3, cy - s * .05], 20, 160, fill=INK, width=3)
    for gx in (-.55, 0, .55):
        d.line([cx + gx * s * .5, cy + s * .22, cx + gx * s, cy + s * .9], fill=INK, width=2)
    # rain drops
    for rx, ry in ((-.85, -.7), (.85, -.4), (-.8, .2), (.8, .55)):
        x, y = cx + rx * s, cy + ry * s
        d.polygon([(x, y - s * .1), (x - s * .06, y + s * .04), (x + s * .06, y + s * .04)], fill=(60, 110, 200))
        d.ellipse([x - s * .06, y - s * .02, x + s * .06, y + s * .1], fill=(60, 110, 200))


ICONS = {"tanker": icon_tanker, "flame": icon_flame, "globe": icon_globe, "flag": icon_flag,
         "rocket": icon_rocket, "satellite": icon_satellite, "balloon": icon_balloon}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    y = 18
    d.rectangle([M, y, W - M, y + 4], fill=RULE)
    y += 10
    mf, ml = fit(d, "THE WORLD TODAY", SERIF_BLACK, 92, W - 2 * M, 1)
    asc, desc = mf.getmetrics()
    d.text((W / 2, y), ml[0], font=mf, fill=INK, anchor="ma")
    y += asc + desc - 6
    d.rectangle([M, y, W - M, y + 2], fill=RULE)
    y += 8
    # date bar - large and prominent
    bar_h = 66
    d.rectangle([M, y, W - M, y + bar_h], fill=RED)
    df, dl = fit(d, "FRIDAY 27 NOVEMBER 2026", SANS_BOLD, 50, W - 2 * M - 40, 1)
    d.text((W / 2, y + bar_h / 2), dl[0], font=df, fill=(255, 255, 255), anchor="mm")
    y += bar_h + 6
    d.rectangle([M, y, W - M, y + 4], fill=RULE)
    y += 18

    # ---- lead story ----
    lead_top = y
    icon_box = 190
    ICONS[LEAD["icon"]](d, M + icon_box / 2, lead_top + 92, 88)
    tx = M + icon_box + 18
    tw = W - M - tx
    kf = font(SANS_BOLD, 22)
    d.text((tx, lead_top), "TOP STORY  ·  EGYPT", font=kf, fill=RED)
    hy = lead_top + 32
    hf, hl = fit(d, LEAD["head"], SERIF_BLACK, 52, tw, 2)
    hy = draw_lines(d, tx, hy, hl, hf, INK, -4)
    sf, sl = fit(d, LEAD["sum"], SANS_REG, 27, tw, 2)
    hy = draw_lines(d, tx, hy + 6, sl, sf, GREY, 2)
    y = max(hy, lead_top + 190) + 12
    d.rectangle([M, y, W - M, y + 3], fill=RULE)
    y += 3

    # ---- footer (reserved first so the grid ends cleanly above it) ----
    ff = font(SANS_REG, FOOT_SIZE)
    f_asc, f_desc = ff.getmetrics()
    foot_bot = H - M + 4            # text ends where the old bottom rule ended
    foot_top = foot_bot - (f_asc + f_desc)
    rule_y = foot_top - 8           # bottom rule sits just above the footer
    d.rectangle([M, rule_y, W - M, rule_y + 4], fill=RULE)
    d.text((W / 2, foot_bot), FOOTER, font=ff, fill=GREY, anchor="md")

    # ---- six smaller stories: 2 columns x 3 rows ----
    grid_top, grid_bot = y, rule_y - 4
    rows, cols = 3, 2
    cell_h = (grid_bot - grid_top) / rows
    col_w = (W - 2 * M) / cols
    gutter = 22
    text_off = 98                   # icon column width (icons span ~x0+4..x0+88)
    stw = col_w - gutter / 2 - text_off
    # one shared size for all six headlines and all six summaries, as large as fits
    head_sz = uniform_size(d, [s["head"] for s in STORIES], SERIF_BOLD, 40, stw, 2, 24)
    sum_sz = uniform_size(d, [s["sum"] for s in STORIES], SANS_REG, 30, stw, 2, 19)
    while True:
        hf, sf = font(SERIF_BOLD, head_sz), font(SANS_REG, sum_sz)
        tallest = max(block_h(wrap(d, s["head"], hf, stw), hf, -4) + 6 + block_h(wrap(d, s["sum"], sf, stw), sf, 0)
                      for s in STORIES)
        if tallest <= cell_h - 14:
            break
        if sum_sz > 19 and sum_sz >= head_sz - 6:
            sum_sz -= 1
        elif head_sz > 24:
            head_sz -= 1
        else:
            sys.exit(f"stories too tall: {tallest} vs {cell_h}")
    print(f"headline {head_sz}px, summary {sum_sz}px, cell {cell_h:.1f}px, tallest block {tallest}px")
    for i, st in enumerate(STORIES):
        r, c = divmod(i, cols)
        x0 = M + c * col_w + (gutter / 2 if c else 0)
        x1 = M + (c + 1) * col_w - (0 if c else gutter / 2)
        y0 = grid_top + r * cell_h
        if r:
            d.line([x0, y0, x1, y0], fill=(150, 140, 125), width=2)
        isz = 42
        ICONS[st["icon"]](d, x0 + 46, y0 + cell_h / 2, isz)
        stx = x0 + text_off
        hl = wrap(d, st["head"], hf, stw)
        sl = wrap(d, st["sum"], sf, stw)
        total = block_h(hl, hf, -4) + 6 + block_h(sl, sf, 0)
        ty = y0 + (cell_h - total) / 2
        ty = draw_lines(d, stx, ty, hl, hf, INK, -4)
        draw_lines(d, stx, ty + 6, sl, sf, GREY, 0)
    d.line([W / 2, grid_top + 10, W / 2, grid_bot - 10], fill=(150, 140, 125), width=2)

    img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
