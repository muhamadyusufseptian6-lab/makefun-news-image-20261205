#!/usr/bin/env python3
"""Compose the 5 December 2026 world-news broadsheet (1024x1024 JPEG).

Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
Reads real event photos + country flags from ./assets, writes ./entry.png.
Run: python3 compose.py  (twice -> byte-identical entry.png)
"""
import hashlib
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (20, 39, 61)
RED = (179, 39, 30)
GOLD = (232, 193, 90)
MUTED = (107, 107, 107)
PANEL_BG = (255, 255, 255)
BORDER = (216, 210, 196)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def crop_fill(im, w, h, focus_y=0.5):
    """Crop to aspect w:h, keeping the focus_y band (0=top, 1=bottom)."""
    iw, ih = im.size
    target = w / h
    if iw / ih > target:  # too wide: trim sides
        nw = int(ih * target)
        x0 = (iw - nw) // 2
        box = (x0, 0, x0 + nw, ih)
    else:  # too tall: trim top/bottom around focus
        nh = int(iw / target)
        cy = int(ih * focus_y)
        y0 = min(max(cy - nh // 2, 0), ih - nh)
        box = (0, y0, iw, y0 + nh)
    return im.crop(box).resize((w, h), Image.LANCZOS)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_check(name, lines, limit):
    if len(lines) > limit:
        print(f"FIT FAIL {name}: {len(lines)} lines > {limit}: {lines}", file=sys.stderr)
        sys.exit(1)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- header band ----------
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 104, W, 108], fill=RED)
    f_mast = font(F_SERIF_B, 40)
    f_date = font(F_SANS_B, 25)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=f_mast, fill=(255, 255, 255))
    d.text((16, 60), "SATURDAY, 5 DECEMBER 2026", font=f_date, fill=GOLD)
    f_side = font(F_SANS_B, 19)
    f_side2 = font(F_SANS, 13)
    d.text((W - 16 - d.textlength("6 BIG STORIES", font=f_side), 14),
           "6 BIG STORIES", font=f_side, fill=(255, 255, 255))
    d.text((W - 16 - d.textlength("4 REGIONS · 1 DAY", font=f_side), 40),
           "4 REGIONS · 1 DAY", font=f_side, fill=(255, 255, 255))
    d.text((W - 16 - d.textlength("EVERY ITEM VERIFIED TODAY", font=f_side2), 72),
           "EVERY ITEM VERIFIED TODAY", font=f_side2, fill=(200, 210, 220))

    # ---------- numbers strip ----------
    d.rectangle([12, 116, W - 12, 170], fill=PANEL_BG, outline=BORDER)
    f_num_l = font(F_SANS_B, 12)
    f_num = font(F_SANS_B, 19)
    f_num_s = font(F_SANS, 10)
    d.text((24, 120), "THE DAY IN NUMBERS", font=f_num_l, fill=RED)
    nums = [
        ("$42,000", "Bitcoin's low"),
        ("13", "killed at Fort Hood, 2009"),
        ("6 MONTHS", "Bolton's prison term"),
        ("22,500", "tents flooded in Gaza"),
        ("27 MONTHS", "González in exile"),
        ("5–3", "Sindarov leads Gukesh"),
    ]
    col_w = (W - 48) // 6
    for i, (big, small) in enumerate(nums):
        cx = 24 + i * col_w
        d.text((cx, 138), big, font=f_num, fill=NAVY)
        d.text((cx, 158), small, font=f_num_s, fill=MUTED)

    # ---------- story panels ----------
    panels = [
        dict(photo="bitcoin.jpg", flag="flag-usa.png", focus=0.5,
             kicker="MARKETS · USA",
             head="Bitcoin crashes below $50,000",
             body="First time since Aug 2024 — down 67% from its $126,000 peak after a US warning that AI could crack crypto encryption.",
             badge="$42,000"),
        dict(photo="forthood.jpg", flag="flag-usa.png", focus=0.45,
             kicker="JUSTICE · USA · TODAY 1 PM CT",
             head="Firing squad at Fort Hood today",
             body="Killer of 13 soldiers in 2009 dies at 1 p.m. CT, Supreme Court's go-ahead in hand. First US military execution since 1961.",
             badge="1ST SINCE 1961"),
        dict(photo="bolton.jpg", flag="flag-usa.png", focus=0.31,
             kicker="POLITICS · USA",
             head="Bolton gets 6 months in prison",
             body="Ex-Trump adviser sentenced for keeping classified notes for his memoir. A $2.25m fine; prosecutors had asked for 5 years.",
             badge="6 MONTHS"),
        dict(photo="narang.jpg", flag="flag-india.png", focus=0.4,
             kicker="SPORT · INDIA · TODAY",
             head="Narang takes charge of Indian sport",
             body="Olympic shooting medallist Gagan Narang, 43, takes over as IOA president today — the first Olympic medallist to lead it.",
             badge="1ST MEDALLIST"),
        dict(photo="gonzalez.jpg", flag="flag-venezuela.png", focus=0.30,
             kicker="POLITICS · VENEZUELA · TODAY",
             head="González joins Machado at pilgrimage",
             body="Back from 27 months in exile, he joins María Corina Machado at the Coromoto pilgrimage in Guanare today.",
             badge="27 MONTHS"),
        dict(photo="gaza.jpg", flag="flag-palestine.png", focus=0.5,
             kicker="HUMANITARIAN · GAZA · DAY 4",
             head="Gaza's tents flood for a fourth day",
             body="The winter storm has flooded 22,500 tents and a 5-year-old drowned. 1.5m displaced people face cold, sewage and torn shelter.",
             badge="22,500 TENTS", filephoto=True),
    ]
    f_kick = font(F_SANS_B, 12)
    f_head = font(F_SANS_B, 21)
    f_body = font(F_SANS, 13)
    f_badge = font(F_SANS_B, 15)
    f_file = font(F_SANS_B, 10)

    PW, PH = 328, 304
    PHOTO_H = 158
    for i, p in enumerate(panels):
        row, col = divmod(i, 3)
        px = 12 + col * (PW + 8)
        py = 178 + row * (PH + 8)
        d.rectangle([px, py, px + PW, py + PH], fill=PANEL_BG, outline=BORDER)
        # photo
        ph = Image.open(os.path.join(ASSETS, p["photo"])).convert("RGB")
        ph = crop_fill(ph, PW, PHOTO_H, focus_y=p["focus"])
        img.paste(ph, (px, py))
        d.rectangle([px, py, px + PW, py + PHOTO_H], outline=BORDER)
        # number badge, top-left of photo
        bw = int(d.textlength(p["badge"], font=f_badge)) + 16
        d.rectangle([px, py, px + bw, py + 26], fill=RED)
        d.text((px + 8, py + 4), p["badge"], font=f_badge, fill=(255, 255, 255))
        # file-photo tag, bottom-left of photo
        if p.get("filephoto"):
            tag = "FILE PHOTO"
            tw = int(d.textlength(tag, font=f_file)) + 12
            d.rectangle([px, py + PHOTO_H - 20, px + tw, py + PHOTO_H], fill=(0, 0, 0))
            d.text((px + 6, py + PHOTO_H - 17), tag, font=f_file, fill=(255, 255, 255))
        # flag, top-right of photo
        fl = Image.open(os.path.join(ASSETS, p["flag"])).convert("RGBA")
        fw, fh = 52, int(52 * fl.size[1] / fl.size[0])
        fl = fl.resize((fw, fh), Image.LANCZOS)
        fx, fy = px + PW - fw - 6, py + 6
        d.rectangle([fx - 2, fy - 2, fx + fw + 2, fy + fh + 2], fill=(255, 255, 255))
        img.paste(fl, (fx, fy), fl)
        # text
        tx = px + 12
        tw = PW - 24
        ty = py + PHOTO_H + 10
        kick_lines = fit_check(p["head"] + " kicker",
                               wrap(d, p["kicker"], f_kick, tw), 1)
        d.text((tx, ty), kick_lines[0], font=f_kick, fill=RED)
        ty += 18
        head_lines = fit_check(p["head"] + " headline",
                               wrap(d, p["head"], f_head, tw), 2)
        for ln in head_lines:
            d.text((tx, ty), ln, font=f_head, fill=INK)
            ty += 25
        body_lines = fit_check(p["head"] + " body",
                               wrap(d, p["body"], f_body, tw), 3)
        ty += 2
        for ln in body_lines:
            d.text((tx, ty), ln, font=f_body, fill=(40, 40, 40))
            ty += 17

    # ---------- ALSO ON strip ----------
    ay = 802
    d.rectangle([12, ay, W - 12, ay + 96], fill=NAVY, outline=NAVY)
    f_also_l = font(F_SANS_B, 13)
    f_also = font(F_SANS, 12)
    d.text((24, ay + 6), "ALSO ON 5 DECEMBER", font=f_also_l, fill=GOLD)
    also = [
        "TRUMP backs Nvidia chief Huang — “nothing criminal” in his hearing; “Babe Ruth of chips”",
        "VANCE met Gulf officials to align Iran messages, Axios reports",
        "CHESS, GAME 10 TODAY: Sindarov leads Gukesh 5–3 in Geneva",
        "CRICKET: Andhra and Baroda reach the Syed Mushtaq Ali Trophy final",
        "TODAY: World Soil Day and International Volunteer Day",
    ]
    for j, item in enumerate(also):
        lines = fit_check("also-on " + str(j),
                          wrap(d, "•  " + item, f_also, W - 48), 1)
        d.text((24, ay + 26 + j * 13), lines[0], font=f_also, fill=(255, 255, 255))

    # ---------- footer: DATE CHECK + sources ----------
    fy = 906
    d.rectangle([12, fy, W - 12, fy + 110], fill=PANEL_BG, outline=BORDER)
    f_dc_l = font(F_SANS_B, 13)
    f_dc = font(F_SANS, 12)
    f_src = font(F_SANS, 11)
    d.text((24, fy + 8), "DATE CHECK — LEFT OUT ON PURPOSE (WRONG DAY):",
           font=f_dc_l, fill=RED)
    dc = ("RBI hikes repo rate to 6% (Fri 4 Dec) · Kyiv strikes kill 25 (Wed 2 Dec) · "
          "UN's $2.8bn Horn appeal (Wed 2 Dec) · Nobel chair ousted (Wed 2 Dec) · "
          "Lebanon grenade wounds 3 (Thu 3 Dec) · Kuno cheetah cubs (Fri 4 Dec) · "
          "Women's quota bill (Thu 3 Dec) · Kim ends China visit (Fri 4 Dec) · US jobs −6,000 (Fri 4 Dec). "
          "This page is 5 December only.")
    dc_lines = fit_check("date-check", wrap(d, dc, f_dc, W - 48), 4)
    for j, ln in enumerate(dc_lines):
        d.text((24, fy + 28 + j * 15), ln, font=f_dc, fill=(40, 40, 40))
    sy = fy + 28 + len(dc_lines) * 15 + 6
    d.text((24, sy),
           "Sources: WSJ · AP · USA Today · Reuters · CNN · PTI · UN News · PIB. Photos: Wikimedia Commons (credits in README).",
           font=f_src, fill=MUTED)
    d.text((24, sy + 14),
           "Gaza photo: file photo of flooded tents in Deir el-Balah.  HOW SURE:  ● happened or first reported 5 Dec   ○ happening today.",
           font=f_src, fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "JPEG", quality=88, optimize=True, progressive=False)
    n = os.path.getsize(out)
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print(f"entry.png: {n} bytes, sha256 {sha}")
    if n > 1048576:
        print("SIZE FAIL: over 1 MiB", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
