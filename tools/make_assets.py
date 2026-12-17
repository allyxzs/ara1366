#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#38bdf8"; ACCENT2 = "#f0b429"; BG = (7, 19, 29)
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(BG[i] + (26 - BG[i]) * k) for i in range(3)))
    d.ellipse([-190, -230, 430, 330], fill=hx(ACCENT) + (52,))
    d.ellipse([810, 420, 1370, 910], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 34, 620, 92], 28, fill=(255,255,255,18), outline=(255,255,255,48))
    d.text((72, 49), "ARA 1366 · Popular Festivals Guide", font=font(25, True), fill=(242,246,255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,22))
        d.text((x+16, 50), lab, font=font(20, True), fill=(18,12,2) if i == 0 else (225,235,250))
    d.text((52, 116), "Festival calendar · route", font=font(31, True), fill=(244,248,255))
    d.rounded_rectangle([48, 176, 716, 696], 32, fill=(255,255,255,15), outline=(255,255,255,52), width=2)
    # June calendar grid with highlighted festival days + route line
    hits = {7: "Divino", 23: "São João", 27: "Boi"}
    for day in range(1, 31):
        col, row = (day - 1) % 7, (day - 1) // 7
        x, y = 96 + col * 84, 214 + row * 88
        hit = day in hits
        d.rounded_rectangle([x, y, x+74, y+78], 14,
                            fill=(56,189,248,90) if hit else (255,255,255,14),
                            outline=hx(ACCENT) if hit else (255,255,255,45), width=2 if hit else 1)
        d.text((x+10, y+8), str(day), font=font(20, True),
               fill=hx(ACCENT2) if hit else (180,215,240))
        if hit:
            d.text((x+8, y+40), hits[day], font=font(15, True), fill=(255,255,255))
    pts = [(96 + (d0 - 1) % 7 * 84 + 37, 214 + (d0 - 1) // 7 * 88 + 39) for d0 in (7, 23, 27)]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i+1]], fill=hx(ACCENT2) + (200,), width=4)
    for i, (x, y) in enumerate(pts):
        r = 9 + int(3 * math.sin(t * 6 + i * 2))
        d.ellipse([x-r, y-r, x+r, y+r], fill=hx(ACCENT2), outline=(255,255,255), width=2)

    cards = [('ROUTE STOPS', '3'), ('DAYS USED', '7 / 7'), ('EST. COST', 'R$ 1.060')]
    for i, (lab, val) in enumerate(cards):
        y = 176 + i * 138
        d.rounded_rectangle([742, y, 1152, y+118], 28, fill=(255,255,255,18), outline=(255,255,255,48))
        d.text((772, y+18), lab, font=font(18, True), fill=hx(ACCENT))
        d.text((772, y+50), val, font=font(37, True), fill=(255,255,255))
        bw = int(320 * (0.35 + 0.6 * ((i + 1) / len(cards))) * (0.82 + 0.18 * t))
        d.rounded_rectangle([772, y+98, 772+bw, y+108], 5, fill=hx(ACCENT2))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
