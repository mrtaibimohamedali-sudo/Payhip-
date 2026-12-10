"""Product #7: ADHD Kids Routine & Chore Chart with pictures. Builds 4 PDFs: Letter/A4 x color/low-ink.
Pictures are Noto Color Emoji (Apache 2.0 / OFL: fine for commercial use), drawn as images.
    python products/p007_kids.py   -> products/out/p007/*.pdf + images
"""
import zipfile
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps
from reportlab.lib.utils import ImageReader

from engine import Doc
from p002_cleaning import ticklist

OUT = Path(__file__).parent / "out" / "p007"
NAME = "ADHD-Kids-Routine-Chart"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

MORNING = [("⏰", "Wake up"), ("🚽", "Toilet"), ("🪥", "Brush teeth"), ("👕", "Get dressed"),
           ("🥣", "Eat breakfast"), ("🎒", "Pack my bag"), ("👟", "Shoes on")]
AFTER = [("🎒", "Unpack my bag"), ("🍎", "Snack"), ("✏️", "Homework"), ("⚽", "Play outside"),
         ("🧸", "Tidy toys"), ("📚", "Read")]
BEDTIME = [("🛁", "Bath"), ("👚", "Pajamas"), ("🪥", "Brush teeth"), ("👕", "Clothes for tomorrow"),
           ("📖", "Story"), ("🌙", "Lights out")]
CHORES = [("🛏️", "Make bed"), ("🐶", "Feed pet"), ("🍽️", "Set table"), ("🧺", "Laundry in basket"),
          ("🧸", "Tidy room"), ("🪴", "Water plants"), ("🗑️", "Take out trash")]
EXTRA = [("🚿", "Shower"), ("💊", "Medicine"), ("🧴", "Wash hands"), ("🍳", "Help cook"), ("🎨", "Craft time"),
         ("🎹", "Practice music"), ("🚲", "Ride bike"), ("📺", "Screen time"), ("🧘", "Calm breaths"), ("🤗", "Hug")]


@lru_cache(None)
def _emoji(ch, gray):
    f = ImageFont.truetype(EMOJI_FONT, 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    if gray:  # low-ink: light grey line-art feel
        a = im.getchannel("A")
        g = ImageOps.autocontrast(ImageOps.grayscale(im)).point(lambda v: 110 + v * 0.55)
        im = Image.merge("RGBA", (g, g, g, a))
    return ImageReader(im)


def pic(d, ch, x, y, s):
    """Emoji picture in an s x s square, top-left at (x, y)."""
    d.c.drawImage(_emoji(ch, d.t["fill"] is None), x, d.Y(y + s), s, s, mask="auto", preserveAspectRatio=True, anchor="c")


def start_here(d):
    y = d.page("Start here", "For parents: routines your child can follow without 20 reminders.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it (or use it on a tablet)", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Low-ink file for everyday copies. Slip a chart into a sheet protector and use a dry-erase marker."),
        ("2. Start with ONE routine", "Mornings are usually the hardest. Use the morning chart for 2 weeks before adding more."),
        ("3. Let your child tick it", "Pictures mean no reading needed. They check, you cheer. Point at the chart instead of talking."),
        ("4. Use First / Then for hard moments", "\"First shoes, then tablet.\" One clear step beats a long list."),
        ("5. Reward effort, not perfection", "Stars for trying. 4 out of 7 mornings is a great week."),
        ("6. Sunday: 5-minute check-in", "The parent page shows what helped and what to change next week."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 12
    d.box(M, y + 4, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 42, "Morning · After school · Bedtime · Chores · 40 cut-out cards · First/Then · Reward chart · Calm-down · Parent page", 8.4)
    y += 90
    d.box(M, y, w, d.H - 70 - y, "Make it easier", fill="warm", field=False)
    tips = ["Hang it at eye level where the routine happens (bathroom, door).",
            "Swap any step with a picture card from the card pages.",
            "Bad morning? Just do the top 3 steps. That still counts."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 28)
        d.text(M + 42, y + 45 + i * 28, tip, 10.5)
    d.end()


def routine(d, title, sub, steps, fill):
    W, M = d.W, d.M
    y = d.page(title, sub)
    d.text(W - M - 170, M + 2, "Name", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    c = d.c
    lab_w = w * 0.40
    dw = (w - lab_w) / 7
    for k, day in enumerate(DAYS):
        d.text(M + lab_w + k * dw + dw / 2, y, day, 9.5, 700, "accent", "center")
    y += 20
    rows = steps + [("", "")]
    rh = min(70, (d.H - 120 - y) / len(rows))
    for r, (ch, lab) in enumerate(rows):
        ry = y + r * rh
        if d.t[fill] and r % 2 == 0:
            c.setFillColor(d.t[fill]); c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 10, stroke=0, fill=1)
        s = rh - 16
        c.setStrokeColor(d.t["line"]); c.setLineWidth(1)
        c.roundRect(M + 6, d.Y(ry + 6 + s), s, s, 8, stroke=1, fill=0)
        if ch:
            pic(d, ch, M + 10, ry + 10, s - 8)
            d.text(M + s + 18, ry + rh / 2 - 9, lab, 13, 600)
        else:
            d.text(M + 6 + s / 2, ry + rh / 2 - 8, "+", 14, 700, "muted", "center")
            d.line(M + s + 18, ry + rh / 2 + 6, lab_w - s - 30)
        for k in range(7):
            cx = M + lab_w + k * dw + dw / 2
            c.setStrokeColor(d.t["accent"]); c.setLineWidth(1.5)
            c.circle(cx, d.Y(ry + rh / 2 - 2), 11, stroke=1, fill=0)
            c.acroForm.checkbox(name=d._name(), x=cx - 8, y=d.Y(ry + rh / 2 - 2) - 8, size=16, buttonStyle="star",
                                borderWidth=0, borderColor=None, fillColor=None, textColor=d.t["gold"])
    y += len(rows) * rh + 12
    d.box(M, y, w, d.H - 70 - y, "When I finish, I get to...", fill="warm", multiline=False)
    d.end()


def chores(d):
    W, M = d.W, d.M
    y = d.page("Weekly chore chart", "Little jobs, big helper. Color a star for each one.")
    d.text(W - M - 170, M + 2, "Name", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    c = d.c
    lab_w = w * 0.40
    dw = (w - lab_w) / 7
    for k, day in enumerate(DAYS):
        d.text(M + lab_w + k * dw + dw / 2, y, day, 9.5, 700, "accent", "center")
    y += 20
    rows = CHORES + [("", "")]
    rh = 56
    for r, (ch, lab) in enumerate(rows):
        ry = y + r * rh
        if d.t["lav"] and r % 2 == 0:
            c.setFillColor(d.t["lav"]); c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 10, stroke=0, fill=1)
        s = rh - 16
        if ch:
            pic(d, ch, M + 8, ry + 8, s)
            d.text(M + s + 18, ry + rh / 2 - 9, lab, 12, 600)
        else:
            d.line(M + 12, ry + rh / 2 + 6, lab_w - 24)
        for k in range(7):
            d.check(M + lab_w + k * dw + dw / 2 - 9, ry + rh / 2 - 11, 18)
    y += len(rows) * rh + 12
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Stars this week", fill="warm", multiline=False)
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "My reward", fill="fill", multiline=False)
    d.end()


def cards(d, title, sub, items):
    W, M = d.W, d.M
    y = d.page(title, sub)
    w = W - 2 * M
    c = d.c
    cols, rows = 4, 5
    gap = 10
    cw = (w - (cols - 1) * gap) / cols
    ch_ = (d.H - 70 - y - (rows - 1) * gap) / rows
    for i in range(cols * rows):
        r, k = divmod(i, cols)
        x, cy = M + k * (cw + gap), y + r * (ch_ + gap)
        c.setDash(3, 3)
        d.box(x, cy, cw, ch_, None, fill="fill" if (r + k) % 2 == 0 else None, field=False, r=10)
        c.setDash()
        if i < len(items):
            e, lab = items[i]
            s = ch_ - 44
            pic(d, e, x + (cw - s) / 2, cy + 8, s)
            d.text(x + cw / 2, cy + ch_ - 28, lab, 10.5, 600, "ink", "center")
        else:
            d.line(x + 12, cy + ch_ - 16, cw - 24)
    d.end()


def first_then(d):
    W, M = d.W, d.M
    y = d.page("First / Then board", "One step, then the good part. Draw or stick a card in each box.")
    w = W - 2 * M
    cw = (w - 16) / 2
    bh = 300
    for k, (lab, fill) in enumerate((("First", "fill"), ("Then", "warm"))):
        x = M + k * (cw + 16)
        d.box(x, y, cw, bh, None, fill=fill, field=False, r=16)
        d.text(x + cw / 2, y + 18, lab, 30, 700, "accent", "center")
        d.line(x + 24, y + bh - 30, cw - 48)
    c = d.c
    c.setStrokeColor(d.t["accent"]); c.setLineWidth(3)
    ay = y + bh / 2
    c.line(M + cw - 4, d.Y(ay), M + cw + 20, d.Y(ay))
    y += bh + 24
    d.text(M, y, "Ideas", 11.5, 600)
    ideas = [("👟", "Shoes"), ("🪥", "Teeth"), ("✏️", "Homework"), ("🧸", "Tidy"), ("📺", "Screen"), ("⚽", "Play"), ("🍪", "Treat"), ("📖", "Story")]
    y += 22
    iw = w / 8
    for i, (e, lab) in enumerate(ideas):
        pic(d, e, M + i * iw + iw / 2 - 22, y, 44)
        d.text(M + i * iw + iw / 2, y + 50, lab, 9, 600, "muted", "center")
    y += 80
    d.box(M, y, w, d.H - 70 - y, "Our First / Then for today", fill="lav", hint="First ___, then ___. Say it once, point at the board.")
    d.end()


def reward(d):
    W, M = d.W, d.M
    y = d.page("Reward chart", "Color a star every time you try. 20 stars = a big reward!")
    d.text(W - M - 170, M + 2, "Name", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    c = d.c
    cols, rows = 5, 4
    sz = min((w - 4 * 14) / cols, 86)
    gx = M + (w - (cols * sz + (cols - 1) * 14)) / 2
    import math
    for i in range(20):
        r, k = divmod(i, cols)
        cx, cy = gx + k * (sz + 14) + sz / 2, y + r * (sz + 14) + sz / 2
        pts = []
        for j in range(10):
            rad = (sz / 2) if j % 2 == 0 else (sz / 4.4)
            a = math.pi / 2 + j * math.pi / 5
            pts.append((cx + rad * math.cos(a), d.Y(cy) + rad * math.sin(a)))
        p = c.beginPath(); p.moveTo(*pts[0])
        for pt in pts[1:]:
            p.lineTo(*pt)
        p.close()
        c.setStrokeColor(d.t["gold"]); c.setLineWidth(2)
        if d.t["warm"]:
            c.setFillColor(d.t["warm"])
        c.drawPath(p, stroke=1, fill=1 if d.t["warm"] else 0)
        d.text(cx, cy - 4, str(i + 1), 10, 700, "accent", "center")
    y += rows * (sz + 14) + 10
    cw = (w - 16) / 2
    d.box(M, y, cw, 90, "At 10 stars", fill="lav", multiline=False)
    d.box(M + cw + 16, y, cw, 90, "At 20 stars", fill="fill", multiline=False)
    y += 106
    d.box(M, y, w, d.H - 70 - y, "I'm working on...", fill="warm", hint="One thing: getting dressed on my own, calm bedtime...")
    d.end()


def calm(d):
    W, M = d.W, d.M
    y = d.page("Calm-down choices", "When feelings get big, pick one. Point to it.")
    w = W - 2 * M
    items = [("🧘", "Take 5 big breaths"), ("🤗", "Ask for a hug"), ("💧", "Drink water"), ("🎧", "Quiet music"),
             ("🧸", "Squeeze a toy"), ("🖍️", "Draw it"), ("🚶", "Walk with a grown-up"), ("🔢", "Count to 10")]
    cols = 2
    cw = (w - 16) / cols
    rh = 74
    for i, (e, lab) in enumerate(items):
        r, k = divmod(i, cols)
        x, ry = M + k * (cw + 16), y + r * (rh + 10)
        d.box(x, ry, cw, rh, None, fill=("fill", "lav", "warm")[i % 3], field=False, r=14)
        pic(d, e, x + 12, ry + 12, rh - 24)
        d.text(x + rh, ry + rh / 2 - 9, lab, 13, 600)
    y += 4 * (rh + 10) + 6
    d.text(M, y, "How big is my feeling?", 11.5, 600)
    y += 24
    d.circles(M, y, ["Tiny", "Small", "Medium", "Big", "Huge"], d=18, size=11, gap=22)
    y += 40
    d.box(M, y, w, d.H - 70 - y, "My own calm idea", fill="fill")
    d.end()


def parent(d):
    W, M = d.W, d.M
    y = d.page("Parent check-in", "Sunday, 5 minutes. Notice what worked, change one thing.")
    d.text(W - M - 190, M + 2, "Week of", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    d.text(M, y, "Routine", 9, 600, "muted")
    d.text(M + w * 0.42, y, "Days it worked", 9, 600, "muted")
    d.text(M + w * 0.66, y, "Next week", 9, 600, "muted")
    y += 20
    for r, lab in enumerate(["Morning", "After school", "Bedtime", "Chores"]):
        ry = y + r * 40
        d.text(M, ry + 6, lab, 11, 600)
        d.line(M + w * 0.42, ry + 22, w * 0.18)
        d.circles(M + w * 0.66, ry + 9, ["Keep", "Change"], size=9, gap=10)
    y += 4 * 40 + 10
    cw = (w - 16) / 2
    d.box(M, y, cw, 140, "What helped", fill="fill")
    d.box(M + cw + 16, y, cw, 140, "Hardest moment", fill="lav")
    y += 156
    d.text(M, y, "Little wins to celebrate", 11.5, 600)
    y = ticklist(d, M + 4, y + 26, w - 8, [], blanks=3, gap=28) + 10
    d.box(M, y, w, d.H - 70 - y, "One change for next week", fill="warm")
    d.end()


PAGES = (start_here,
         lambda d: routine(d, "Morning routine", "Get ready for school, one picture at a time.", MORNING, "fill"),
         lambda d: routine(d, "After-school routine", "Home, snack, homework, play.", AFTER, "lav"),
         lambda d: routine(d, "Bedtime routine", "Calm steps to sleepy time.", BEDTIME, "fill"),
         chores,
         lambda d: cards(d, "Picture cards: routines", "Cut out and swap into any chart. Laminate to reuse.",
                         MORNING + AFTER[1:] + BEDTIME[:2] + BEDTIME[4:]),
         lambda d: cards(d, "Picture cards: chores + extras", "Blank cards: draw your own.", CHORES + EXTRA),
         first_then, reward, calm, parent)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []
    for size in ("letter", "a4"):
        for ink in ("color", "lowink"):
            path = OUT / f"{NAME}-{'Letter' if size == 'letter' else 'A4'}-{'Color' if ink == 'color' else 'Low-Ink'}.pdf"
            d = Doc(path, size, ink)
            for page in PAGES:
                page(d)
            d.save()
            files.append(path)
    with zipfile.ZipFile(OUT / f"{NAME}-Scattered-to-Sorted.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    return files


def listing_images():
    """Payhip images (1000x1250) + 12 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("pin-desk", hd[1], "ADHD Kids Routine Chart", "With pictures · morning, after school, bedtime", m.SAGE),
        "2-chores": m.scene_card("hand", hd[4], "Chore chart kids can follow", "Pictures, so no reading needed", m.CREAM),
        "3-cards": m.scene_card("hand", hd[5], "40 cut-out picture cards", "33 pictures + 7 blank, swap into any chart", m.LAV),
        "4-firstthen": m.scene_card("ipad", hd[7], "First / Then board", "One step, then the good part", m.SAGE),
        "5-inside": m.inside(pg[1:7], ["Morning", "After school", "Bedtime", "Chores", "Routine cards", "Chore cards"]),
        "6-formats": m.features([
            ("Pictures, not words", "Kids who can't read yet can follow every step."),
            ("Print or tablet", "Letter + A4 PDFs. Fillable stars on a tablet or computer."),
            ("Color + low-ink", "A low-ink version for everyday copies."),
            ("Built for ADHD kids", "One routine at a time, First/Then, rewards for effort."),
        ], "Made for ADHD families", sheets=(pg[1], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[4])),
        "pin-1": m.scene_card("hand", hd[1], "Kids Morning Routine Chart", "With pictures, for ADHD kids", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("pin-desk", hd[4], "Kids Chore Chart Printable", "Picture chores + stars for the week", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("hand", hd[3], "Bedtime Routine Chart for Kids", "Calm steps to sleepy time", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("pin-desk", hd[2], "After School Routine Chart", "Home, snack, homework, play", m.SAGE, PIN, FOOT),
        "pin-5": m.scene_card("pin-desk", hd[7], "First Then Board Printable", "The easiest way to stop the battles", m.CREAM, PIN, FOOT),
        "pin-6": m.scene_card("pin-desk", hd[5], "Visual Schedule Picture Cards", "33 routine and chore pictures", m.LAV, PIN, FOOT),
        "pin-7": m.scene_card("ipad", hd[1], "Mornings with an ADHD Child?", "A picture chart they tick themselves", m.SAGE, PIN, FOOT),
        "pin-8": m.scene_card("hand", hd[8], "Kids Reward Chart Printable", "20 stars for trying, not perfection", m.CREAM, PIN, FOOT),
        "pin-9": m.scene_card("ipad", hd[9], "Calm Down Choices for Kids", "Point to one when feelings get big", m.LAV, PIN, FOOT),
        "pin-10": m.scene_card("ipad", hd[4], "ADHD Chore Chart for Kids", "Little jobs, big helper", m.SAGE, PIN, FOOT),
        "pin-11": m.scene_card("hand", hd[10], "How to Make Routines Stick", "Start with one, check in on Sunday", m.CREAM, PIN, FOOT),
        "pin-12": m.scene_card("pin-desk", hd[1], "Visual Morning Routine for Kids", "No more 20 reminders", m.LAV, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
