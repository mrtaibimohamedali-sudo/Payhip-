"""Listing images + Pinterest pins from a product's PDF, in the brand style.
Text on images matters: Pinterest reads it (OCR), so each pin carries a search keyword.

    make_all(pdf, outdir, title="ADHD Daily Planner", pins=[("ADHD Daily Planner", "Printable · undated"), ...])
"""
import subprocess, tempfile
import numpy as np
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


# --- Real-photo mockups: put a real page onto the blank paper in a generated scene ---
SCENES = Path(__file__).parent / "scenes"
# Paper corners (TL, TR, BR, BL) measured on each scene image.
QUADS = {
    "clipboard": [(470, 103), (1068, 101), (1100, 924), (441, 927)],
    "ipad": [(466, 123), (1069, 122), (1088, 892), (452, 895)],
    "pin-desk": [(240, 563), (793, 564), (805, 1364), (228, 1365)],
    "fridge": [(523, 114), (1059, 114), (1061, 873), (523, 873)],
    "hand": [(480, 111), (1061, 107), (1100, 911), (458, 915)],
}


def _coeffs(dst, src):
    """Perspective coefficients mapping scene points (dst) back to page points (src), for Image.transform."""
    rows, rhs = [], []
    for (x, y), (u, v) in zip(dst, src):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    return np.linalg.solve(np.array(rows, float), np.array(rhs, float))


def place(scene, pg):
    """Scene photo with the page warped onto its paper. Keeps the photo's light and shadows,
    and anything lying on the paper (hand, pen, magnet) stays on top."""
    im = Image.open(SCENES / f"{scene}.png").convert("RGB")
    quad, (w, h) = QUADS[scene], pg.size
    warped = pg.convert("RGB").transform(im.size, Image.PERSPECTIVE,
                                         tuple(_coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)])), Image.BICUBIC)
    inside = Image.new("L", im.size, 0)
    ImageDraw.Draw(inside).polygon(quad, fill=255)
    a = np.asarray(im).astype(float)
    sat = a.max(2) - a.min(2)
    light = np.clip(a.max(2, keepdims=True) / np.percentile(a.max(2)[np.asarray(inside) > 0], 95), 0, 1)
    out = np.asarray(warped).astype(float) * light  # multiply by the paper's own shading
    paper = (np.asarray(inside) > 0) & (sat < 28)  # colorful pixels on the paper = objects on top
    mask = Image.fromarray((paper * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    return Image.composite(Image.fromarray(out.clip(0, 255).astype(np.uint8)), im, mask)


def scene_card(scene, pg, title, sub, bg=CREAM, size=(1000, 1250), footer=None):
    """Title band on top, real-photo mockup below, cropped around the paper."""
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    y = text_block(d, (60, 56), [(title, 66 if size[1] < 1400 else 80, 700, INK), (sub, 34, 500, MOSS)], size[0] - 120) + 10
    bottom = size[1] - (100 if footer else 0)
    photo = place(scene, pg)
    q = QUADS[scene]
    cx, cy = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
    bw, bh = size[0], bottom - y
    s = max(bw / photo.width, bh / photo.height)
    photo = photo.resize((round(photo.width * s), round(photo.height * s)), Image.LANCZOS)
    left = int(min(max(cx * s - bw / 2, 0), photo.width - bw))
    top = int(min(max(cy * s - bh / 2, 0), photo.height - bh))
    im.paste(photo.crop((left, top, left + bw, top + bh)), (0, y))
    if footer:
        d.rectangle((0, bottom, size[0], size[1]), fill=MOSS)
        d.text((size[0] // 2, bottom + 50), footer, font=font(32, 600), fill="#ffffff", anchor="mm")
    return im
