"""Listing images + Pinterest pins from a product's PDF, in the brand style.
Text on images matters: Pinterest reads it (OCR), so each pin carries a search keyword.

    make_all(pdf, outdir, title="ADHD Daily Planner", pins=[("ADHD Daily Planner", "Printable · undated"), ...])
"""
import subprocess, tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = Path(__file__).parent / "fonts"
INK, MOSS, SAGE, CREAM, GOLD, LAV = "#241f2b", "#2f6b4f", "#dce8de", "#f7f4ec", "#f4b63f", "#e7defa"


def font(size, w=700):
    return ImageFont.truetype(str(FONTS / f"Lexend-{w}.ttf"), size)


def pages(pdf, dpi=110):
    """Render every PDF page to a PIL image."""
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(tmp / "p")], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(tmp.glob("p-*.png"))]


def paper(img, width, angle=0):
    """Page as a sheet of paper with a soft shadow, scaled to width, optionally tilted."""
    img = img.resize((width, int(img.height * width / img.width)), Image.LANCZOS)
    pad = 40
    sheet = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    shadow = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((pad + 6, pad + 10, pad + img.width + 6, pad + img.height + 10), fill=(36, 31, 43, 70))
    sheet = Image.alpha_composite(sheet, shadow.filter(ImageFilter.GaussianBlur(14)))
    sheet.paste(img, (pad, pad))
    return sheet.rotate(angle, expand=True, resample=Image.BICUBIC) if angle else sheet


def text_block(draw, xy, lines, max_w):
    """lines: [(text, size, weight, color)] stacked; wraps words to max_w. Returns bottom y."""
    x, y = xy
    for text, size, w, color in lines:
        f, words, line = font(size, w), text.split(), ""
        for word in words + [None]:
            test = f"{line} {word}".strip() if word else line
            if word is None or draw.textlength(test, font=f) > max_w:
                draw.text((x, y), line, font=f, fill=color)
                y += int(size * 1.18)
                line = word or ""
            else:
                line = test
        y += int(size * 0.35)
    return y


def cover(pg, title, sub, size=(1000, 1250), bg=SAGE):
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    y = text_block(d, (70, 70), [(title, 76, 700, INK), (sub, 34, 500, MOSS)], size[0] - 140)
    sheet = paper(pg, int(size[0] * 0.62), angle=-4)
    im.paste(sheet, ((size[0] - sheet.width) // 2, max(y + 10, size[1] - sheet.height + 120)), sheet)
    return im


def inside(pgs, labels, title="What's inside", size=(1000, 1250)):
    im = Image.new("RGB", size, CREAM)
    d = ImageDraw.Draw(im)
    d.text((70, 60), title, font=font(64), fill=INK)
    cols, gap, top = 3, 30, 190
    cw = (size[0] - 140 - gap * (cols - 1)) // cols
    for i, (pg, lab) in enumerate(zip(pgs, labels)):
        r, c = divmod(i, cols)
        sheet = paper(pg, cw - 20)
        x, y = 70 + c * (cw + gap) - 30, top + r * (sheet.height + 10)
        im.paste(sheet, (x, y), sheet)
        d.text((x + 40, y + sheet.height - 34), lab, font=font(24, 600), fill=MOSS)
    return im


def closeup(pg, label, size=(1000, 1250), bg=LAV):
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    d.text((70, 60), label, font=font(52), fill=INK)
    sheet = paper(pg, size[0] - 120)
    im.paste(sheet, (20, 150), sheet)
    return im


def features(items, title, size=(1000, 1250), sheets=()):
    im = Image.new("RGB", size, "#ffffff")
    d = ImageDraw.Draw(im)
    y = text_block(d, (70, 70), [(title, 64, 700, INK)], size[0] - 140) + 30
    for head, body in items:
        d.rounded_rectangle((70, y + 6, 106, y + 42), 9, fill=MOSS)
        d.line((79, y + 25, 87, y + 33, 98, y + 16), fill="#ffffff", width=5, joint="curve")
        y = text_block(d, (130, y), [(head, 36, 600, INK), (body, 26, 400, "#5b5563")], size[0] - 200) + 26
    for i, pg in enumerate(sheets):  # fill the space below with page previews, side by side
        sh = paper(pg, 400, (-3, 3)[i % 2])
        im.paste(sh, (70 + i * 450, y + 10), sh)
    return im


def pin(pg, keyword, sub, bg, size=(1000, 1500), angle=0):
    """Pinterest pin 2:3. Keyword big at the top (pins are read by people and by OCR)."""
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    y = text_block(d, (70, 80), [(keyword, 84, 700, INK), (sub, 38, 500, MOSS)], size[0] - 140)
    sheet = paper(pg, int(size[0] * 0.78), angle)
    im.paste(sheet, ((size[0] - sheet.width) // 2, y + 20), sheet)
    d.rounded_rectangle((0, size[1] - 110, size[0], size[1]), 0, fill=MOSS)
    d.text((size[0] // 2, size[1] - 55), "Instant download  ·  Scattered to Sorted", font=font(32, 600), fill="#ffffff", anchor="mm")
    return im
