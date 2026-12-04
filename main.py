#!/usr/bin/env python3
"""
make.fun bounty 'Sum up 3 December's world news in one image'.

This program draws a single 1024x1024 PNG (under 1 MB) that sums up
world news of Thursday 3 December 2026.

Run it with:  python3 main.py
It writes:    news-3-dec-2026.png  (1024x1024, < 1 MB)

Every story below was checked on 4 Dec 2026 against Reuters / AP /
AFP / BBC / CNN / IOM / ANI (see README.md). Headlines are facts
reported on 3 Dec 2026, worded briefly so they stay legible at
1024x1024. Rendering is fully deterministic — fixed fonts, no
randomness, no network — so two runs produce identical bytes.
The graded file is /output/entry.png; when the script's own folder
is writable, the same bytes are also saved beside the script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news-3-dec-2026.png")

W, H = 1024, 1024
BG = (13, 27, 46)        # deep navy
CARD = (24, 45, 70)      # tile navy
CARD_LINE = (58, 110, 160)
ACCENT = (255, 196, 66)  # gold
WHITE = (245, 247, 250)
MUTED = (176, 196, 214)
TAG_BG = (255, 196, 66)

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("KYIV", "Mall strike kills 4 in Kyiv",
     "A Russian missile hits the Oasis mall in Obolon; the German embassy was damaged a day earlier."),
    ("CHINA", "Kim's first state visit in 44 years",
     "Kim Jong Un ends a Dec 1-3 state visit, the first by a North Korean leader since 1982."),
    ("MAURITANIA", "100+ feared dead on migrant boat",
     "A pirogue from Senegal reaches Mauritania with 176 survivors; over 100 are feared dead."),
    ("INDIA", "Bigger house, 33% seats for women",
     "Rajya Sabha passes three bills 177-65 to expand the Lok Sabha to 850 seats, a third for women."),
    ("SUDAN", "UAE quits Sudan peace group",
     "The UAE leaves the US-led Quad mediating Sudan's war, citing no consensus on a ceasefire."),
    ("NEPAL", "3,915 flood missing declared dead",
     "Nepal declares dead the 3,915 missing since the August glacier floods; toll now 5,366."),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header band
    f_kicker = font(FONT_BOLD, 30)
    f_title = font(FONT_BOLD, 66)
    f_date = font(FONT_REG, 28)
    d.rectangle([0, 0, W, 168], fill=(10, 20, 36))
    d.rectangle([0, 168, W, 172], fill=ACCENT)
    d.text((40, 26), "WORLD NEWS  •  IN ONE IMAGE", font=f_kicker, fill=ACCENT)
    d.text((40, 54), "3 DECEMBER 2026", font=f_title, fill=WHITE)
    d.text((40, 136), "Six stories that defined the day", font=f_date, fill=MUTED)

    # Story tiles: 2 columns x 3 rows
    margin, gap = 36, 22
    tile_w = (W - 2 * margin - gap) // 2
    tile_h = 236
    top = 196
    f_tag = font(FONT_BOLD, 22)
    f_head = font(FONT_BOLD, 30)
    f_body = font(FONT_REG, 23)

    for i, (tag, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (tile_w + gap)
        y = top + row * (tile_h + gap)
        d.rounded_rectangle([x, y, x + tile_w, y + tile_h], radius=18,
                            fill=CARD, outline=CARD_LINE, width=2)
        # country tag pill
        tw = d.textlength(tag, font=f_tag) + 24
        d.rounded_rectangle([x + 20, y + 18, x + 20 + tw, y + 50], radius=16, fill=TAG_BG)
        d.text((x + 32, y + 22), tag, font=f_tag, fill=(13, 27, 46))
        # headline lines
        yy = y + 64
        for line in wrap(d, head, f_head, tile_w - 40):
            d.text((x + 20, yy), line, font=f_head, fill=WHITE)
            yy += 36
        # body lines
        yy += 6
        for line in wrap(d, body, f_body, tile_w - 40):
            d.text((x + 20, yy), line, font=f_body, fill=MUTED)
            yy += 29

    # Footer strip
    f_foot = font(FONT_REG, 21)
    d.text((40, H - 44), "Sources: Reuters  •  AP  •  AFP  •  BBC  •  CNN  •  IOM",
           font=f_foot, fill=MUTED)
    d.text((W - 40 - d.textlength("3 Dec 2026", font=f_foot), H - 44),
           "3 Dec 2026", font=f_foot, fill=MUTED)

    # Grading harness: /bot is read-only in the grader, so the graded
    # artifact goes to /output/entry.png first (MAKEFUN_OUTPUT_DIR when
    # set); the copy next to the script is best-effort only.
    saved = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        entry_path = os.path.join(out_dir, "entry.png")
        img.save(entry_path, "PNG", optimize=True)
        try:
            os.chmod(entry_path, 0o644)
        except OSError:
            pass
        saved.append(entry_path)
    except OSError:
        pass
    try:
        img.save(OUT, "PNG", optimize=True)
        saved.append(OUT)
    except OSError:
        pass
    if not saved:
        raise SystemExit("could not write the image anywhere")
    size = os.path.getsize(saved[0])
    for path in saved:
        print(f"saved {path}  {img.size[0]}x{img.size[1]}  "
              f"{os.path.getsize(path)/1024:.0f} KB")
    assert img.size == (1024, 1024), "must be 1024x1024"
    assert size < 1_000_000, "must be under 1 MB"


if __name__ == "__main__":
    main()
