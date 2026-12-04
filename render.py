#!/usr/bin/env python3
"""Render the 4 December 2026 world-news image (make.fun news-image-20261204).

NEW layout, deliberately different from the 3 December entry (dark navy,
headline + strait schematic + list): a light newspaper front page on cream
paper — black serif masthead, a wireframe globe with numbered story dots,
a lead feature, and a grid of story cards. Pillow + DejaVu only, offline,
deterministic. Run once, then main.py (stdlib only) copies the result.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)      # cream
INK = (26, 26, 26)           # near black
RED = (179, 38, 30)          # accent red
CARD = (255, 255, 255)       # card white
BORDER = (216, 210, 196)     # card border
MUTED = (90, 84, 72)         # secondary text

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

STORIES = [
    # (number, tag, headline, body)
    (2, "INDONESIA", "At least 62 killed in Papua riots",
     "Riots in Indonesia's Papua region over the past few days; police confirm 62 dead. (Reuters)"),
    (3, "TECHNOLOGY", "Nvidia chief grilled by Senate",
     "Jensen Huang faces the Senate Banking Committee over alleged AI chip diversion to China. (Reuters)"),
    (4, "KOREA", "Kim returns home after China visit",
     "Kim Jong Un back at dawn Friday by private train, ending his first China state visit. (KCNA)"),
    (5, "SOUTH KOREA", "Yoon's sentence cut to 23 years",
     "Appeals court reduces ex-president Yoon Suk Yeol's term in the North Korea drone case. (Reuters / Yonhap)"),
    (6, "ITALY", "General strike stops trains",
     "Six unions stage a 24-hour Friday strike, halting most trains and flights across Italy. (newsbyagents)"),
]

LEAD = ("UKRAINE — LEAD",
        "Kyiv mourns 13 killed in two days",
        "Day of mourning Friday for 13 killed in strikes on 2–3 December, "
        "flags at half-mast. Zelenskyy presses allies for air defences as "
        "daytime strikes hit daily life. (newsbyagents / Al Jazeera)")

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin
    rx = W - mx

    # ---- Masthead ----
    f_mast = font(SERIF_B, 66)
    d.text((W // 2, 30), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    f_date = font(SANS_B, 21)
    d.text((W // 2, 104), "F R I D A Y ,  4  D E C E M B E R  2 0 2 6",
           font=f_date, fill=INK, anchor="ma")
    d.line([(mx, 138), (rx, 138)], fill=RED, width=4)
    d.line([(mx, 146), (rx, 146)], fill=INK, width=2)

    # ---- Globe (left) + lead story (right) ----
    # Wireframe globe
    cx, cy, r = 258, 322, 148
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    # meridians (vertical ellipses)
    for k in (0.45, 0.85):
        w = int(r * k)
        d.ellipse([cx - w, cy - r, cx + w, cy + r], outline=INK, width=1)
    d.line([(cx, cy - r), (cx, cy + r)], fill=INK, width=1)
    # latitude chords
    for fy in (-0.55, 0.0, 0.55):
        y = cy + int(r * fy)
        half = int((r * r - (r * fy) ** 2) ** 0.5)
        d.line([(cx - half, y), (cx + half, y)], fill=INK, width=1)
    # numbered dots: (angle deg, radius frac, label)
    # positions chosen to roughly match geography on the wireframe
    import math
    dots = [
        (1, -120, 0.55, "Kyiv"),       # Europe, upper left
        (2, -15, 0.80, "Papua"),       # SE Asia, right
        (3, -170, 0.65, "Washington"), # US, left
        (4, -60, 0.55, "Pyongyang"),   # East Asia, right
        (5, -35, 0.70, "Seoul"),       # Korea, right
        (6, -105, 0.80, "Rome"),       # S. Europe, upper left
    ]
    f_dot = font(SANS_B, 15)
    for num, ang, frac, _name in dots:
        a = math.radians(ang)
        x = cx + int(r * frac * math.cos(a))
        y = cy + int(r * frac * math.sin(a))
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=RED)
        d.text((x, y), str(num), font=f_dot, fill=(255, 255, 255), anchor="mm")
    d.text((cx, cy + r + 16), "WHERE IT HAPPENED — 1 TO 6",
           font=font(SANS_B, 15), fill=MUTED, anchor="ma")

    # Lead story (right of globe)
    lx = 500
    lw = rx - lx
    y = 168
    d.text((lx, y), LEAD[0], font=font(SANS_B, 17), fill=RED)
    y += 30
    f_lead_h = font(SANS_B, 36)
    y = draw_lines(d, wrap(d, LEAD[1], f_lead_h, lw), lx, y, f_lead_h, INK, 44)
    y += 10
    d.line([(lx, y), (lx + 64, y)], fill=RED, width=3)
    y += 16
    f_lead_b = font(SANS, 20)
    y = draw_lines(d, wrap(d, LEAD[2], f_lead_b, lw), lx, y, f_lead_b, INK, 28)

    # ---- Divider ----
    d.line([(mx, 512), (rx, 512)], fill=INK, width=2)

    # ---- Story cards grid ----
    # Row 1: three cards (stories 2,3,4). Row 2: two wide cards (stories 5,6).
    def card(x0, y0, x1, y1, num, tag, head, body):
        d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=CARD,
                            outline=BORDER, width=1)
        # number chip
        d.ellipse([x0 + 14, y0 + 14, x0 + 40, y0 + 40], fill=RED)
        d.text((x0 + 27, y0 + 27), str(num), font=font(SANS_B, 15),
               fill=(255, 255, 255), anchor="mm")
        d.text((x0 + 50, y0 + 16), tag, font=font(SANS_B, 15), fill=RED)
        fh = font(SANS_B, 23)
        yy = draw_lines(d, wrap(d, head, fh, x1 - x0 - 28), x0 + 14, y0 + 48,
                        fh, INK, 29)
        fb = font(SANS, 17)
        draw_lines(d, wrap(d, body, fb, x1 - x0 - 28), x0 + 14, yy + 6,
                   fb, INK, 23)

    y1, y2 = 528, 736
    y3, y4 = 752, 958
    w3 = (rx - mx - 2 * 12) // 3
    card(mx, y1, mx + w3, y2, *STORIES[0])
    card(mx + w3 + 12, y1, mx + 2 * w3 + 12, y2, *STORIES[1])
    card(mx + 2 * w3 + 24, y1, rx, y2, *STORIES[2])
    w2 = (rx - mx - 12) // 2
    card(mx, y3, mx + w2, y4, *STORIES[3])
    card(mx + w2 + 12, y3, rx, y4, *STORIES[4])

    # ---- Footer ----
    f_foot = font(SANS, 15)
    d.text((W // 2, 976),
           "Sources: Reuters · Yonhap · KCNA · Al Jazeera · newsbyagents.com  —  One-day summary, Friday 4 December 2026",
           font=f_foot, fill=MUTED, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "assets", "entry.png")
    img.save(out, "PNG")
    print(f"Wrote {out} ({os.path.getsize(out)} bytes)")

if __name__ == "__main__":
    main()
