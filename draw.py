#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024, deterministic).

Pure PIL vector/text drawing - no AI-generated pixels, no network, no random
state. Every string on the page was verified against real reporting on
2026-12-06 (see SOURCES.md in the work dir / README sources section).
Run: python3 draw.py  -> writes repo/entry.png

Copy was locked by measure.py before this file was written: lead deck 4 lines,
each column deck 4 lines, ALSO TODAY 2 + 1 lines, stack ends at y=948 with the
footer rule fixed at y=960. Column source lines carry their dates so every
story names its source and its date on the page itself.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (20, 33, 61)           # navy ink
RED = (185, 28, 28)          # accent red
GREY = (90, 90, 86)
LIGHT_LINE = (200, 192, 175)
GOLD = (176, 141, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, max_size, max_w, min_size=10):
    """Largest font size (<= max_size) at which text fits max_w."""
    size = max_size
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, min_size)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, f, max_w, fill, leading=None):
    lines = wrap(draw, text, f, max_w)
    lh = leading or int(f.size * 1.35)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def hline(draw, x0, x1, y, fill, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- icons
def icon_burst(d, x, y, s, c):
    """Blast burst: radiating spikes around a solid core."""
    cx, cy = x + s // 2, y + s // 2
    for k in range(8):
        ang = math.pi * k / 4
        x1 = cx + int(8 * math.cos(ang))
        y1 = cy + int(8 * math.sin(ang))
        x2 = cx + int((s // 2) * math.cos(ang))
        y2 = cy + int((s // 2) * math.sin(ang))
        d.line([(x1, y1), (x2, y2)], fill=c, width=3)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=c)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=PAPER)


def icon_scales(d, x, y, s, c):
    """Scales of justice: centre post, crossbar, two hanging pans, base."""
    cx = x + s // 2
    d.line([(cx, y + 5), (cx, y + s - 6)], fill=INK, width=3)
    d.line([(x + 4, y + 8), (x + s - 4, y + 8)], fill=INK, width=3)
    for px in (x + 8, x + s - 8):
        d.line([(px, y + 8), (px - 7, y + 22)], fill=INK, width=2)
        d.line([(px, y + 8), (px + 7, y + 22)], fill=INK, width=2)
        d.line([(px - 9, y + 22), (px + 9, y + 22)], fill=c, width=3)
    d.line([(x + 6, y + s - 3), (x + s - 6, y + s - 3)], fill=INK, width=4)


def icon_shield(d, x, y, s, c):
    """Shield with a check mark (security / intelligence)."""
    d.polygon([(x + 4, y + 5), (x + s - 4, y + 5), (x + s - 4, y + 20),
               (x + s // 2, y + s - 3), (x + 4, y + 20)],
              outline=INK, width=3)
    d.line([(x + 12, y + 19), (x + 17, y + 25), (x + 28, y + 13)],
           fill=c, width=3)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36                      # margin
    CW = W - 2 * M              # content width

    # ---- masthead (y-flow mirrors measure.py, which proved the stack fits)
    y = 28
    hline(d, M, W - M, y, RED, 5)
    y += 12
    f_title = fit_font(d, "THE WORLD IN ONE DAY", SERIF, 66, CW)
    d.text((M, y), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    y += f_title.size + 8
    f_date = fit_font(d, "SUNDAY  ·  6 DECEMBER 2026", SANS_BOLD, 28, CW)
    d.text((M, y), "SUNDAY  ·  6 DECEMBER 2026", font=f_date, fill=RED)
    y += f_date.size + 8
    f_sub = font(SANS, 21)
    d.text((M, y), "The stories that defined the day — as reported 5–6 December 2026",
           font=f_sub, fill=GREY)
    y += f_sub.size + 22
    hline(d, M, W - M, y, INK, 3)
    y += 12

    # ---- lead story: Ukraine hits the Redkino plant (overnight, 6 Dec)
    lead_top = y
    lx, lw = M, 600
    f_kick = font(SANS_BOLD, 22)
    d.text((lx, lead_top), "TOP STORY  ·  WAR", font=f_kick, fill=RED)
    y = lead_top + 24 + 8
    f_head = fit_font(d, "REDKINO PLANT", SERIF, 76, lw)
    for ln in ["UKRAINE HITS", "REDKINO PLANT"]:
        d.text((lx, y), ln, font=f_head, fill=INK)
        y += int(f_head.size * 1.05)
    y += 6
    f_deck = font(SANS, 26)
    y = draw_wrapped(d, lx, y,
                     "Missiles and drones hit the sanctioned Redkino chemical "
                     "plant overnight; monitors report at least 10 blasts at "
                     "the site that makes cruise-missile fuel.",
                     f_deck, lw, INK, leading=34)
    y += 6
    d.text((lx, y), "Source: The Kyiv Independent, 6 Dec 2026",
           font=font(SANS, 19), fill=GREY)
    y += 22
    # right visual: big "10+" over "BLASTS" (blast count at the plant).
    # Box is taller than the text block so the two small lines end well
    # inside the border (R2 fix: the first render clipped "OVERNIGHT, 6 DEC"
    # on the bottom edge because PIL text ink extends below its y + size).
    rx, rw = 668, W - M - 668
    box_bot = lead_top + 250
    d.rectangle([rx, lead_top - 6, W - M, box_bot], outline=LIGHT_LINE, width=2)
    f_10 = fit_font(d, "10+", SERIF, 100, rw - 24)
    d.text((rx + 12, lead_top + 6), "10+", font=f_10, fill=RED)
    f_bl = fit_font(d, "BLASTS", SERIF, 56, rw - 24)
    d.text((rx + 12, lead_top + 6 + f_10.size + 2), "BLASTS", font=f_bl, fill=INK)
    hline(d, rx + 14, W - M - 14, box_bot - 62, GOLD, 3)
    d.text((rx + 14, box_bot - 52), "AT THE PLANT", font=font(SANS_BOLD, 19), fill=GREY)
    d.text((rx + 14, box_bot - 30), "OVERNIGHT, 6 DEC", font=font(SANS, 19), fill=GREY)

    y = max(y, box_bot + 6)
    hline(d, M, W - M, y, INK, 3)
    y += 14

    # ---- three stories
    stories = [
        ("USA  ·  JUSTICE", ["FIRING SQUAD", "AT FORT HOOD"],
         "Nidal Hasan is executed on Saturday: first US military execution "
         "since 1961, first firing squad since 1945.",
         "Source: AP / CNN, 5 Dec 2026", icon_scales, (INK,)),
        ("PAKISTAN  ·  ATTACK", ["EIGHT KILLED", "AT REKO DIQ"],
         "Gunmen storm Barrick's Reko Diq mine on Saturday, killing eight "
         "hostages, one Australian and two South Africans.",
         "Source: AP / Reuters, 5 Dec 2026", icon_burst, (RED,)),
        ("UK  ·  SECURITY", ["MI6 WARNS", "OF 'UNPEACE'"],
         "MI6 chief Metreweli warns Russia is stepping up sabotage, "
         "assassinations and cyber attacks across Europe.",
         "Source: BBC / Reuters, 5 Dec 2026", icon_shield, (RED,)),
    ]
    col_w = (CW - 2 * 28) // 3
    cx = M
    col_bottom = y
    for i, (kicker, head_lines, deck, src, icon, colors) in enumerate(stories):
        f_k = font(SANS_BOLD, 19)
        d.text((cx, y), kicker, font=f_k, fill=RED)
        iy = y + 26
        icon(d, cx, iy, 40, *colors)
        hy = iy + 46
        f_h = font(SERIF, 30)
        for ln in head_lines:
            d.text((cx, hy), ln, font=f_h, fill=INK)
            hy += int(f_h.size * 1.12)
        hy += 4
        f_d = font(SANS, 19)
        end_y = draw_wrapped(d, cx, hy, deck, f_d, col_w, INK, leading=25)
        sy = end_y + 6
        d.text((cx, sy), src, font=font(SANS, 17), fill=GREY)
        col_bottom = max(col_bottom, sy + 18)
        # divider only between columns, never at the right edge
        if i < 2:
            d.line([(cx + col_w + 14, y), (cx + col_w + 14, col_bottom)],
                   fill=LIGHT_LINE, width=2)
        cx += col_w + 28

    # ---- also-today strip (header, then two full-width rows)
    y = col_bottom + 12
    hline(d, M, W - M, y, LIGHT_LINE, 2)
    y += 10
    f_a = font(SANS_BOLD, 21)
    d.text((M, y), "ALSO TODAY", font=f_a, fill=RED)
    y += f_a.size + 4
    f_at = font(SANS, 20)
    y = draw_wrapped(d, M, y,
                     "•  Russia fires 25 cruise missiles and 123 drones at Ukraine "
                     "from Friday night into Saturday; at least 12 killed across "
                     "the two days. (Voice from Ukraine, 6 Dec)",
                     f_at, CW, INK, leading=26)
    y += 4
    y = draw_wrapped(d, M, y,
                     "•  Truck fire traps a bus in Fujian's Jikeng Tunnel late "
                     "Friday; 26 killed. (CCTV, 5 Dec)",
                     f_at, CW, INK, leading=26)
    assert y <= 955, f"ALSO TODAY ends at y={y}, collides with footer"

    # ---- footer
    fy = H - 64  # fixed: rule + 2 lines end at 1015 < 1024
    hline(d, M, W - M, fy, INK, 2)
    f_f = font(SANS, 19)
    d.text((M, fy + 12),
           "Sources: Kyiv Independent · AP · CNN · Reuters · BBC · CCTV — reported 5–6 Dec 2026.",
           font=f_f, fill=GREY)
    d.text((M, fy + 36), "make.fun daily news image — one image, one day.",
           font=f_f, fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
