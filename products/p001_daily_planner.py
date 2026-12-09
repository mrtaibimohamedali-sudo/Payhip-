"""Product #1: The One-Page ADHD Daily Planner (undated). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p001_daily_planner.py   -> products/out/p001/*.pdf
"""
from pathlib import Path

from engine import Doc, CLEAR

OUT = Path(__file__).parent / "out" / "p001"
DAYS = ["M", "T", "W", "T", "F", "S", "S"]


def start_here(d):
    y = d.page("Start here", "Two minutes to read. Then you're done reading.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it", "Choose the file for your paper: Letter (US) or A4. In the print window pick "
         "\"Actual size\" or \"100%\", not \"Fit\". Short on ink? Use the low-ink file."),
        ("2. Or use it on your iPad", "Open the PDF, tap Share, then choose GoodNotes or Notability. "
         "Write with your pencil. On a computer you can also click any box and type."),
        ("3. How to use the daily page", "Brain dump first: get everything out of your head. "
         "Then pick only 3 things for Top 3. Tick them, write one win, and pick tomorrow's first step."),
        ("4. Skip days without guilt", "Every page is undated. Missed a day, a week, a month? "
         "Print a fresh page and start again. Nothing to catch up on."),
        ("5. Print as many as you want", "Print the daily page every day and the weekly reset once a week. "
         "For your own personal use."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 14
    d.box(M, y + 6, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 44, "Daily page  ·  Morning + evening routines  ·  Weekly reset  ·  Habit tracker", 11)
    y += 92
    d.box(M, y, w, 170, "Make it stick", fill="warm", field=False)
    tips = ["Keep today's page where you can see it: desk, fridge, next to the coffee.",
            "Pair it with something you already do every day, like your first coffee.",
            "Two-minute rule: if filling it in takes longer, you're writing too much.",
            "Bad day? Fill in only Top 3. That still counts."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 30)
        d.text(M + 42, y + 45 + i * 30, tip, 10.5)
    d.end()


def daily(d):
    W, M = d.W, d.M
    y = d.page("Today", "One page. Start anywhere.")
    d.text(W - M - 222, M + 2, "Date", 10, 600)
    d.line(W - M - 186, M + 16, 186)
    d.circles(W - M - 222, M + 30, DAYS, d=13, gap=6, size=8.5)

    cw = (W - 2 * M - 16) / 2
    d.text(M, y, "Energy", 11.5, 600)
    d.circles(M + 58, y + 1, ["low", "okay", "good"])
    d.text(M + cw + 16, y, "Water", 11.5, 600)
    d.circles(M + cw + 70, y + 1, [""] * 8, gap=1)
    y += 30

    d.box(M, y, W - 2 * M, 150, "Top 3", fill="fill", field=False, hint="If you do just these, today counts.")
    for i in range(3):
        ry = y + 58 + i * 30
        d.check(M + 16, ry)
        d.line(M + 42, ry + 15, W - 2 * M - 60)
    y += 166

    bottom = d.H - 70 - 92
    h = bottom - 16 - y
    d.box(M, y, cw, h, "Brain dump", fill="warm", hint="Empty your head here first. Sort later.")
    d.box(M + cw + 16, y, cw, h, "Time anchors", field=False, hint="Rough is fine. No hour-by-hour.")
    part = (h - 50) / 3
    for i, lab in enumerate(["Morning", "Afternoon", "Evening"]):
        ty = y + 50 + i * part
        d.text(M + cw + 30, ty, lab, 10, 600, "accent")
        for j in range(1, 3):
            d.line(M + cw + 30, ty + 6 + j * (part - 14) / 2.2, cw - 30)
    y = bottom
    d.box(M, y, cw, 92, "Today's win", fill="lav", hint="Tiny counts.")
    d.box(M + cw + 16, y, cw, 92, "Tomorrow, start with", hint="One small first step.")
    d.end()


def routines(d):
    W, M = d.W, d.M
    y = d.page("Routines", "Same steps, every day, until they run on autopilot.")
    w, rows, rh = W - 2 * M, 7, 26
    gx = M + w - 7 * 26 - 14  # day columns start
    for title in ["Morning routine", "Evening routine"]:
        h = 66 + rows * rh
        d.box(M, y, w, h, title, fill="fill" if "Morning" in title else "lav", field=False)
        for i, day in enumerate(DAYS):
            d.text(gx + i * 26 + 7, y + 14, day, 9, 600, "muted", "center")
        for r in range(rows):
            ry = y + 48 + r * rh
            d.line(M + 16, ry + 16, gx - M - 30)
            for i in range(7):
                d.check(gx + i * 26, ry + 2, 14)
        y += h + 16
    d.box(M, y, w, 64, "Keep it small", field=False)
    d.text(M + 14, y + 36, "5 steps or fewer. Put the easiest step first, so starting feels like nothing.", 10.5, 400, "muted")
    d.end()


def weekly(d):
    W, M = d.W, d.M
    y = d.page("Weekly reset", "10 minutes, once a week. Sunday works for most people.")
    cw = (W - 2 * M - 16) / 2
    d.box(M, y, cw, 124, "Last week's wins", fill="lav")
    d.box(M + cw + 16, y, cw, 124, "One thing I'll let go of")
    y += 140
    d.box(M, y, W - 2 * M, 136, "This week's big 3", fill="fill", field=False)
    for i in range(3):
        ry = y + 44 + i * 29
        d.check(M + 16, ry)
        d.line(M + 42, ry + 15, W - 2 * M - 60)
    y += 152
    rows = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    rh = min(34, (d.H - 70 - y - 44) / 7)
    d.box(M, y, W - 2 * M, 44 + 7 * rh, "Week at a glance", field=False, hint="Appointments, deadlines, plans.")
    for i, day in enumerate(rows):
        ry = y + 50 + i * rh
        d.text(M + 16, ry + 2, day, 10, 600, "accent")
        d.line(M + 60, ry + 14, W - 2 * M - 76)
    d.end()


def habits(d):
    W, M = d.W, d.M
    y = d.page("Habit tracker", "Tick a box each day. Aim for most days, not every day.")
    d.text(W - M - 190, M + 2, "Month", 10, 600)
    d.line(W - M - 146, M + 16, 146)
    w, name_w, n = W - 2 * M, 136, 31
    cell = (w - name_w - 16) / n
    rows = 10
    rh = (d.H - y - 70 - 106 - 40) / rows
    d.box(M, y, w, 40 + rows * rh, None, fill="fill", field=False)
    gx = M + name_w
    for i in range(n):
        d.text(gx + i * cell + cell / 2, y + 12, str(i + 1), 7, 500, "muted", "center")
    c = d.c
    for r in range(rows):
        ry = y + 32 + r * rh
        d.line(M + 12, ry + 20, name_w - 24)
        for i in range(n):
            s = cell - 3
            c.setStrokeColor(d.t["line"]); c.setLineWidth(0.9)
            c.roundRect(gx + i * cell + 1.5, d.Y(ry + 6 + s), s, s, 2, stroke=1, fill=0)
            c.acroForm.checkbox(name=d._name(), x=gx + i * cell + 2, y=d.Y(ry + 6 + s) + 0.5, size=s - 1,
                                buttonStyle="check", borderColor=CLEAR, borderWidth=0, fillColor=CLEAR, textColor=d.t["accent"])
    y += 40 + rows * rh + 16
    cw = (w - 16) / 2
    d.box(M, y, cw, 90, "When I hit 20 days, I'll treat myself to", fill="warm")
    d.box(M + cw + 16, y, cw, 90, "What made it easier this month")
    d.end()


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []
    for size in ("letter", "a4"):
        for ink in ("color", "lowink"):
            path = OUT / f"ADHD-Daily-Planner-{size.upper() if size == 'a4' else 'Letter'}-{'Color' if ink == 'color' else 'Low-Ink'}.pdf"
            d = Doc(path, size, ink)
            for page in (start_here, daily, routines, weekly, habits):
                page(d)
            d.save()
            files.append(path)
    return files




def listing_images():
    """Payhip images (1000x1250) + 4 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pg = m.pages(OUT / "ADHD-Daily-Planner-Letter-Color.pdf")
    hd = m.pages(OUT / "ADHD-Daily-Planner-Letter-Color.pdf", dpi=200)  # sharp pages for the photo mockups
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    for old in img.glob("*.png"):  # image names changed; drop stale ones
        old.unlink()
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("clipboard", hd[1], "ADHD Daily Planner Printable", "Undated · one calm page a day", m.SAGE),
        "2-daily": m.scene_card("hand", hd[1], "Just 3 things a day", "Empty your head, pick your top 3, done."),
        "3-ipad": m.scene_card("ipad", hd[1], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-routines": m.scene_card("fridge", hd[2], "Morning + evening routines", "Stick it on the fridge. Tick and go.", m.SAGE),
        "5-inside": m.inside(pg, ["Start here", "Daily page", "Routines", "Weekly reset", "Habit tracker"]),
        "6-formats": m.features([
            ("Undated", "Start any day. Skip days without guilt."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for printing every day."),
            ("Made for busy brains", "Big boxes, calm colors, nothing tiny or busy."),
        ], "Print it or use it on your iPad", sheets=(pg[1], m.pages(OUT / "ADHD-Daily-Planner-Letter-Low-Ink.pdf")[1])),
        "pin-1": m.scene_card("clipboard", hd[1], "ADHD Daily Planner Printable", "One page a day. Undated.", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("hand", hd[1], "ADHD Planner for Adults", "Brain dump, top 3, done.", m.LAV, PIN, FOOT),
        "pin-3": m.scene_card("fridge", hd[2], "ADHD Morning Routine Checklist", "Plus an evening routine tracker", m.CREAM, PIN, FOOT),
        "pin-4": m.scene_card("pin-desk", hd[4], "ADHD Habit Tracker Printable", "Part of the daily planner kit", m.SAGE, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
