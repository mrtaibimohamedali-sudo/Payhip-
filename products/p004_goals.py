"""Product #4: ADHD Goal Planner & Vision Board (undated 90-day new year reset). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p004_goals.py   -> products/out/p004/*.pdf + images
"""
import zipfile
from pathlib import Path

from engine import Doc
from p002_cleaning import ticklist

OUT = Path(__file__).parent / "out" / "p004"
NAME = "ADHD-Goal-Planner"


def start_here(d):
    y = d.page("Start here", "One goal. 90 days. Tiny steps. Restart as often as you need.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Short on ink? Use the low-ink file. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Dream big on the vision board", "Words, pictures, stickers, doodles. Then pick one word for the year."),
        ("3. Dump every goal, then keep ONE", "ADHD brains want to do it all at once. The goal sorter helps you pick "
         "the one that matters most right now. The rest wait on the parking list."),
        ("4. Cut it into 12 weekly steps", "One small step a week. Small enough that you could do it on a bad day."),
        ("5. Color a square every day you did anything", "Any amount counts. Missed days are blank, not failures."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 14
    d.box(M, y + 6, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 44, "Vision board  ·  Goal sorter  ·  90-day map  ·  12 weekly steps  ·  90-day tracker  ·  Restart  ·  Review", 9.5)
    y += 92
    d.box(M, y, w, d.H - 70 - y, "Make it easier", fill="warm", field=False)
    tips = ["Put the vision board where you see it every day.",
            "Make the first step silly-small. Open the app. Find the shoes.",
            "Fell off? Use the restart page. Day 1 again is still progress.",
            "Pair the goal with something you already do (coffee, school run)."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 30)
        d.text(M + 42, y + 45 + i * 30, tip, 10.5)
    d.end()


def vision(d):
    W, M = d.W, d.M
    y = d.page("Vision board", "Words, pictures, doodles. How do you want this year to feel?")
    w = W - 2 * M
    d.box(M, y, w, 64, "My word for the year", fill="lav", multiline=False)
    y += 78
    areas = [("Home", "fill"), ("Health + energy", "warm"), ("Money", "lav"),
             ("Work / study", "warm"), ("People", "lav"), ("Just for me", "fill")]
    cw, rh = (w - 16) / 2, (d.H - 70 - y - 32) / 3
    for i, (lab, fill) in enumerate(areas):
        r, c = divmod(i, 2)
        d.box(M + c * (cw + 16), y + r * (rh + 16), cw, rh, lab, fill=fill)
    d.end()


def sorter(d):
    W, M = d.W, d.M
    y = d.page("Goal sorter", "Dump them all. Keep one. Park the rest, guilt-free.")
    w = W - 2 * M
    d.box(M, y, w, 150, "Goal dump: everything I want to do", hint="Write fast. Don't judge. Nothing here is a promise.")
    y += 166
    d.text(M, y, "Pick your top 3 and rate them", 11.5, 600)
    y += 24
    for i in range(3):
        ry = y + i * 56
        d.text(M, ry + 2, f"{i + 1}", 16, 700, "accent")
        d.line(M + 22, ry + 18, w * 0.42)
        d.circles(M + 30 + w * 0.42, ry + 2, ["Excites me", "Doable now", "Big impact"], d=12, gap=10, size=9)
        d.text(M + 30 + w * 0.42, ry + 24, "Tick what's true. Most ticks wins.", 8, 400, "muted")
    y += 3 * 56 + 6
    d.box(M, y, w, 74, "My ONE goal for the next 90 days", fill="warm", multiline=False)
    y += 90
    d.box(M, y, w, d.H - 70 - y, "Parking list: good ideas for later", fill="fill",
          hint="Parked, not dropped. Come back after 90 days.")
    d.end()


def goal_map(d):
    W, M = d.W, d.M
    y = d.page("90-day goal map", "From big goal to a first step you can do today.")
    d.text(W - M - 190, M + 2, "Start date", 10, 600)
    d.line(W - M - 120, M + 16, 120)
    w = W - 2 * M
    cw = (w - 16) / 2
    d.box(M, y, w, 62, "My goal", fill="warm", multiline=False)
    y += 76
    d.box(M, y, cw, 96, "Why it matters to me", fill="lav")
    d.box(M + cw + 16, y, cw, 96, "Done looks like...", fill="lav", hint="How will I know I made it?")
    y += 112
    d.text(M, y, "Three milestones", 11.5, 600)
    y += 22
    mw = (w - 32) / 3
    for i in range(3):
        x = M + i * (mw + 16)
        d.box(x, y, mw, 108, f"By day {30 * (i + 1)}", fill="fill")
    y += 124
    d.box(M, y, cw, 96, "What might get in the way", hint="Be honest. Busy weeks, low energy, forgetting.")
    d.box(M + cw + 16, y, cw, 96, "My plan when it does", hint="If ___ happens, I will ___.")
    y += 112
    d.box(M, y, w, d.H - 70 - y, "My silly-small first step (do it today)", fill="warm")
    d.end()


def weekly_steps(d):
    W, M = d.W, d.M
    y = d.page("12 weekly steps", "One small step a week. Tick it when it's done.")
    w = W - 2 * M
    rh = (d.H - 70 - y - 36) / 12
    d.text(M + 48, y, "This week's step", 9, 600, "muted")
    d.text(M + w * 0.72, y, "Done", 9, 600, "muted")
    d.text(M + w * 0.82, y, "How did it go?", 9, 600, "muted")
    y += 22
    for i in range(12):
        ry = y + i * rh
        if i % 2 == 0 and d.t["fill"]:
            d.c.setFillColor(d.t["fill"]); d.c.roundRect(M, d.Y(ry + rh - 2), w, rh - 2, 8, stroke=0, fill=1)
        d.text(M + 10, ry + rh / 2 - 7, f"W{i + 1}", 10, 600, "accent")
        d.line(M + 48, ry + rh / 2 + 6, w * 0.72 - 66)
        d.check(M + w * 0.72 + 6, ry + rh / 2 - 8, 15)
        d.circles(M + w * 0.82, ry + rh / 2 - 7, ["", "", ""], d=13, gap=2, size=1)
    d.text(M + w * 0.82, d.H - 82, "easy · okay · hard", 8, 400, "muted")
    d.end()


def tracker(d):
    W, M = d.W, d.M
    y = d.page("90-day color-in tracker", "Color a square on every day you did anything. Any amount counts.")
    w = W - 2 * M
    cols, gap = 10, 8
    s = (w - (cols - 1) * gap) / cols
    s = min(s, (d.H - 70 - y - 150 - 8 * gap) / 9)
    gx = M + (w - (cols * s + (cols - 1) * gap)) / 2
    c = d.c
    for i in range(90):
        r, k = divmod(i, cols)
        x, ry = gx + k * (s + gap), y + r * (s + gap)
        milestone = (i + 1) % 30 == 0
        c.setStrokeColor(d.t["accent"] if milestone else d.t["line"]); c.setLineWidth(2 if milestone else 1.1)
        fill = d.t["warm"] if milestone else None
        if fill:
            c.setFillColor(fill)
        c.roundRect(x, d.Y(ry + s), s, s, 6, stroke=1, fill=1 if fill else 0)
        d.text(x + 5, ry + 4, str(i + 1), 7.5, 600 if milestone else 400, "accent" if milestone else "muted")
    y += 9 * (s + gap) + 12
    d.text(M, y, "Day 30, 60 and 90 are marked. Give yourself a small reward there.", 9.5, 400, "muted")
    y += 24
    cw = (w - 32) / 3
    for i, lab in enumerate(("Day 30 reward", "Day 60 reward", "Day 90 reward")):
        d.box(M + i * (cw + 16), y, cw, d.H - 70 - y, lab, fill="lav")
    d.end()


def restart(d):
    W, M = d.W, d.M
    y = d.page("Fell off? Restart here", "Everyone stops. Starting again is the real skill.")
    w = W - 2 * M
    cw = (w - 16) / 2
    d.text(M, y, "What got in the way?", 11.5, 600)
    y += 26
    ticklist(d, M + 4, y, cw, ["Life got busy", "Forgot about it", "Step was too big"], gap=28)
    ticklist(d, M + cw + 20, y, cw, ["Low energy / bad week", "Got bored", "Something else:"], gap=28)
    y += 3 * 28 + 14
    d.box(M, y, w, 88, "A smaller version of my step", fill="warm", hint="Half it. Then half it again if you need to.")
    y += 104
    d.box(M, y, cw, 80, "Restart date", fill="fill", multiline=False)
    d.box(M + cw + 16, y, cw, 80, "Reminder I'll set", fill="fill", hint="Phone alarm, sticky note, a friend")
    y += 96
    d.text(M, y, "Restart log: every restart counts", 11.5, 600)
    d.text(M + 26, y + 22, "Date", 8, 600, "muted")
    d.text(M + 42 + w * 0.3, y + 22, "What I changed to make it easier", 8, 600, "muted")
    y += 40
    rows = int((d.H - 70 - y) // 30)
    for r in range(rows):
        ry = y + r * 30
        d.text(M, ry + 2, f"{r + 1}.", 10, 600, "accent")
        d.line(M + 26, ry + 16, w * 0.3)
        d.line(M + 26 + w * 0.3 + 16, ry + 16, w - w * 0.3 - 42)
    d.end()


def review(d):
    W, M = d.W, d.M
    y = d.page("Monthly goal review", "Once a month, 10 minutes. Keep, change or drop.")
    w = W - 2 * M
    mw = (w - 32) / 3
    rows = [("What went well", "fill"), ("What was hard", "lav"), ("Next month I'll...", "warm")]
    for i in range(3):
        d.text(M + i * (mw + 16) + 4, y, f"Month {i + 1}", 12, 700, "accent")
    y += 26
    rh = (d.H - 70 - y - 70 - 3 * 12) / 3
    for r, (lab, fill) in enumerate(rows):
        for i in range(3):
            d.box(M + i * (mw + 16), y + r * (rh + 12), mw, rh, lab, fill=fill)
    y += 3 * (rh + 12) + 6
    d.text(M, y, "This goal is...", 11.5, 600)
    d.circles(M, y + 26, ["Keep going", "Change it", "Done, pick the next one", "Park it"])
    d.end()


PAGES = (start_here, vision, sorter, goal_map, weekly_steps, tracker, restart, review)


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
    """Payhip images (1000x1250) + 6 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("clipboard", hd[3], "ADHD Goal Planner Printable", "One goal · 90 days · tiny steps", m.SAGE),
        "2-vision": m.scene_card("fridge", hd[1], "Vision board printable", "Six life areas + your word of the year", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[2], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-tracker": m.scene_card("pin-desk", hd[5], "Color in 90 days", "Any amount counts. Gold squares = rewards", m.SAGE),
        "5-inside": m.inside(pg[1:7], ["Vision board", "Goal sorter", "90-day map", "Weekly steps", "Tracker", "Restart"]),
        "6-formats": m.features([
            ("Undated", "Start in January or any month. No wasted pages."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version to print again every 90 days."),
            ("Built for restarts", "A page for when you fall off, so you start again instead of quitting."),
        ], "Print it or use it on your iPad", sheets=(pg[3], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[5])),
        "pin-1": m.scene_card("clipboard", hd[3], "ADHD Goal Planner", "One goal. 90 days. Tiny steps.", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("fridge", hd[1], "Vision Board Printable", "For your new year reset", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("pin-desk", hd[5], "90 Day Goal Tracker", "Color a square on every day you try", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("hand", hd[2], "How to Pick ONE Goal", "The goal sorter for ADHD brains", m.SAGE, PIN, FOOT),
        "pin-5": m.scene_card("ipad", hd[6], "Fell Off Your Goals?", "The restart page for ADHD brains", m.CREAM, PIN, FOOT),
        "pin-6": m.scene_card("clipboard", hd[4], "Weekly Goal Planner", "12 small steps to a big goal", m.LAV, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
