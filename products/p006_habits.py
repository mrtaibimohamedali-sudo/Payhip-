"""Product #6: ADHD Habit Tracker (no-streak-shame habit system). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p006_habits.py   -> products/out/p006/*.pdf + images
"""
import zipfile
from pathlib import Path

from engine import Doc
from p002_cleaning import ticklist

OUT = Path(__file__).parent / "out" / "p006"
NAME = "ADHD-Habit-Tracker"


def start_here(d):
    y = d.page("Start here", "Habits for brains that forget, get bored and restart. That's built in.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Short on ink? Use the low-ink file. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Pick 1 to 3 habits, not 10", "Use the habit picker. Write a tiny, a normal and a stretch version of each."),
        ("3. Stack it on something you already do", "\"After I pour my coffee, I take my meds.\" The stacking map does this."),
        ("4. Track the level, not a streak", "Tiny counts. Color a third, two thirds or the whole box. No red X's."),
        ("5. Missed a few days? Use the restart page", "Never miss twice is the only rule. Restarting is part of the plan."),
        ("6. End of month: review", "Keep it, make it smaller, or drop it. Then pick a reward from your menu."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 12
    d.box(M, y + 4, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 42, "Picker  ·  Stacking map  ·  Monthly  ·  Weekly  ·  30-day  ·  Daily routines  ·  Restart  ·  Rewards  ·  Review", 8.6)
    y += 90
    d.box(M, y, w, d.H - 70 - y, "Make it easier", fill="warm", field=False)
    tips = ["Keep the tracker where the habit happens: fridge, desk, mirror.",
            "Make the tiny version so small it feels silly. 1 push-up counts.",
            "Bored of it after 2 weeks? Normal. Change the reward, not yourself."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 28)
        d.text(M + 42, y + 45 + i * 28, tip, 10.5)
    d.end()


def picker(d):
    W, M = d.W, d.M
    y = d.page("Habit picker", "1 to 3 habits. Each one gets three sizes.")
    w = W - 2 * M
    bh = (d.H - 70 - y - 2 * 14) / 3
    for i in range(3):
        by = y + i * (bh + 14)
        d.box(M, by, w, bh, None, fill="fill" if i % 2 == 0 else "lav", field=False)
        d.text(M + 14, by + 12, f"Habit {i + 1}", 12, 700, "accent")
        d.line(M + 84, by + 27, w - 98)
        d.text(M + 14, by + 42, "Why I want it", 9.5, 600, "muted")
        d.line(M + 120, by + 56, w - 134)
        cw = (w - 28 - 24) / 3
        for k, (lab, hint) in enumerate([("Tiny", "bad day, 2 min"), ("Normal", "most days"), ("Stretch", "great day")]):
            x = M + 14 + k * (cw + 12)
            d.box(x, by + 70, cw, bh - 84, lab, fill="warm" if k == 0 else None, hint=hint, r=10)
    d.end()


def stacking(d):
    W, M = d.W, d.M
    y = d.page("Habit stacking map", "Glue each new habit to something you already do.")
    w = W - 2 * M
    d.text(M, y, "After I...  (something I already do)", 10, 600, "muted")
    d.text(M + w * 0.55, y, "...I will  (new habit, tiny version)", 10, 600, "muted")
    y += 22
    rh = 52
    c = d.c
    for i in range(6):
        ry = y + i * rh
        if i % 2 == 0 and d.t["fill"]:
            c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + rh - 6), w, rh - 6, 8, stroke=0, fill=1)
        d.line(M + 10, ry + 30, w * 0.48 - 20)
        c.setStrokeColor(d.t["accent"]); c.setLineWidth(1.8)
        ax = M + w * 0.5
        c.line(ax - 8, d.Y(ry + 24), ax + 14, d.Y(ry + 24))
        c.line(ax + 8, d.Y(ry + 19), ax + 14, d.Y(ry + 24)); c.line(ax + 8, d.Y(ry + 29), ax + 14, d.Y(ry + 24))
        d.line(M + w * 0.55, ry + 30, w * 0.45 - 10)
    y += 6 * rh + 10
    d.box(M, y, w, 92, "Anchors that work (pick one)", fill="warm", field=False)
    d.wrap(M + 14, y + 36, w - 28, "Waking up · Coffee or tea · Brushing teeth · Sitting at my desk · Lunch · "
           "Getting home · Putting keys down · Dinner · Phone on charger · Getting into bed", 10.5)
    y += 106
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Where I'll put a reminder", fill="lav", hint="Sticky note, alarm, item in sight")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "What could get in the way", fill="fill", hint="And what I'll do then")
    d.end()


def monthly(d):
    W, M = d.W, d.M
    y = d.page("Monthly habit tracker", "Color a third for tiny, two thirds for normal, full for stretch.")
    d.text(W - M - 170, M + 2, "Month", 10, 600)
    d.line(W - M - 120, M + 16, 120)
    w = W - 2 * M
    c = d.c
    names_w = 110
    cell = (w - names_w) / 31
    d.text(M, y + 4, "Habit", 9, 600, "muted")
    for k in range(31):
        d.text(M + names_w + k * cell + cell / 2, y + 4, str(k + 1), 6.8, 600, "muted", "center")
    y += 20
    rows = 8
    rh = 34
    for r in range(rows):
        ry = y + r * rh
        if r % 2 == 0 and d.t["fill"]:
            c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + rh - 3), w, rh - 3, 6, stroke=0, fill=1)
        d.line(M + 4, ry + 22, names_w - 12)
        c.setStrokeColor(d.t["line"]); c.setLineWidth(0.8)
        for k in range(31):
            x = M + names_w + k * cell + 1.2
            c.rect(x, d.Y(ry + 26), cell - 2.4, 20, stroke=1, fill=0)
            c.setDash(1, 1.6)
            for t in (1, 2):
                c.line(x, d.Y(ry + 26 - t * 20 / 3), x + cell - 2.4, d.Y(ry + 26 - t * 20 / 3))
            c.setDash()
    y += rows * rh + 10
    d.text(M, y, "Each box has 3 parts: fill from the bottom. Empty days are just empty. No X's.", 9, 400, "muted")
    y += 24
    cw = (w - 32) / 3
    d.box(M, y, cw, d.H - 70 - y, "Tiny days", fill="warm", hint="Count them. They kept it alive.")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "What made it easy", fill="lav")
    d.box(M + 2 * (cw + 16), y, cw, d.H - 70 - y, "Next month I'll...", fill="fill")
    d.end()


def weekly(d):
    W, M = d.W, d.M
    y = d.page("Weekly habit tracker", "Aim for a number per week, not every day. 3 out of 7 is a win.")
    d.text(W - M - 190, M + 2, "Week of", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    c = d.c
    names_w, goal_w = w * 0.34, 60
    days = ["M", "T", "W", "T", "F", "S", "S"]
    dw = (w - names_w - goal_w * 2) / 7
    d.text(M, y, "Habit", 9, 600, "muted")
    for k, day in enumerate(days):
        d.text(M + names_w + k * dw + dw / 2, y, day, 10, 700, "accent", "center")
    d.text(M + w - goal_w * 2 + goal_w / 2, y, "Goal", 9, 600, "muted", "center")
    d.text(M + w - goal_w / 2, y, "Did", 9, 600, "muted", "center")
    y += 22
    rh = 46
    for r in range(8):
        ry = y + r * rh
        if r % 2 == 0 and d.t["fill"]:
            c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 8, stroke=0, fill=1)
        d.line(M + 8, ry + 28, names_w - 20)
        for k in range(7):
            d.check(M + names_w + k * dw + dw / 2 - 9, ry + 11, 18)
        d.line(M + w - goal_w * 2 + 10, ry + 28, goal_w - 20)
        d.line(M + w - goal_w + 10, ry + 28, goal_w - 20)
    y += 8 * rh + 12
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Best moment this week", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "Make it easier next week by...", fill="lav")
    d.end()


def thirty(d):
    W, M = d.W, d.M
    y = d.page("30-day habit tracker", "One habit. Color a circle each day you do any version of it.")
    w = W - 2 * M
    d.box(M, y, w, 58, "My one habit", fill="warm", multiline=False)
    y += 74
    c = d.c
    cols, rows = 6, 5
    gap = 10
    dia = min((w - (cols - 1) * gap) / cols, 56)
    gx = M + (w - (cols * dia + (cols - 1) * gap)) / 2
    for i in range(30):
        r, k = divmod(i, cols)
        cx, cy = gx + k * (dia + gap) + dia / 2, y + r * (dia + gap) + dia / 2
        if d.t["fill"] and i in (6, 13, 20, 27):
            c.setFillColor(d.t["lav"]); c.circle(cx, d.Y(cy), dia / 2, stroke=0, fill=1)
        c.setStrokeColor(d.t["accent"]); c.setLineWidth(1.5)
        c.circle(cx, d.Y(cy), dia / 2, stroke=1, fill=0)
        d.text(cx, cy - 7, str(i + 1), 12, 600, "accent", "center")
        c.acroForm.checkbox(name=d._name(), x=cx - 9, y=d.Y(cy) - 18, size=14, buttonStyle="check",
                            borderWidth=0, borderColor=None, fillColor=None, textColor=d.t["accent"])
    y += rows * (dia + gap) + 4
    d.text(M, y, "Shaded circles = check-in days. Look back, adjust, keep going.", 9, 400, "muted")
    y += 24
    d.box(M, y, w, 64, "The only rule: never miss twice", fill="fill", field=False)
    d.text(M + 14, y + 38, "Missed today? Fine. Tomorrow, do the tiny version, even if it takes 1 minute.", 10.5)
    y += 78
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Day 30 reward", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "How I feel now vs day 1", fill="lav")
    d.end()


def routines(d):
    W, M = d.W, d.M
    y = d.page("Daily habit checklist", "Morning and evening habits for one week. Tick what you did.")
    w = W - 2 * M
    c = d.c
    names_w = w * 0.38
    dw = (w - names_w) / 7
    for title, n in (("Morning", 6), ("Evening", 6)):
        d.text(M, y, title, 13, 700, "accent")
        for k, day in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
            d.text(M + names_w + k * dw + dw / 2, y + 2, day, 9, 600, "muted", "center")
        y += 24
        for r in range(n):
            ry = y + r * 30
            if r % 2 == 0 and d.t["fill"]:
                c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + 28), w, 28, 6, stroke=0, fill=1)
            d.line(M + 8, ry + 20, names_w - 18)
            for k in range(7):
                d.check(M + names_w + k * dw + dw / 2 - 8, ry + 6, 16)
        y += n * 30 + 18
    d.box(M, y, w, d.H - 70 - y, "Low-energy version (the bare minimum that still counts)", fill="warm")
    d.end()


def restart(d):
    W, M = d.W, d.M
    y = d.page("Restart page", "Fell off? Everyone does. This page gets you back in 5 minutes.")
    w = W - 2 * M
    cw = (w - 16) / 2
    d.box(M, y, cw, 58, "Habit", fill="lav", multiline=False)
    d.box(M + cw + 16, y, cw, 58, "I stopped around", fill="lav", multiline=False)
    y += 74
    d.text(M, y, "What got in the way? (tick any)", 11.5, 600)
    y += 26
    ticklist(d, M + 4, y, cw, ["Forgot (no reminder)", "Too big on a bad day", "Got bored"], gap=28)
    ticklist(d, M + cw + 20, y, cw, ["Routine changed (trip, sick)", "Lost the tracker", ""], gap=28)
    y += 3 * 28 + 14
    d.box(M, y, w, 90, "Make it smaller: my new tiny version", fill="warm", hint="So small I can do it on my worst day")
    y += 104
    d.box(M, y, w, 80, "New anchor or reminder", fill="fill", hint="After I ___, I will ___")
    y += 94
    d.box(M, y, cw, 70, "Restart date", fill="lav", multiline=False)
    d.box(M + cw + 16, y, cw, 70, "First check-in reward", fill="lav", multiline=False)
    y += 86
    d.box(M, y, w, d.H - 70 - y, "Note to future me (for the next time I fall off)", fill="fill")
    d.end()


def rewards(d):
    W, M = d.W, d.M
    y = d.page("Reward menu", "Your brain runs on rewards. Pick them now, enjoy them later.")
    w = W - 2 * M
    tiers = [("Small: every 7 check-ins", "A fancy coffee, a new song, an episode"),
             ("Medium: every 14 check-ins", "A book, a takeaway, a long bath"),
             ("Big: 30 check-ins", "Something you've wanted for a while")]
    bh = 132
    for i, (lab, hint) in enumerate(tiers):
        by = y + i * (bh + 14)
        d.box(M, by, w, bh, lab, fill=("fill", "lav", "warm")[i], field=False, hint=hint)
        for r in range(3):
            d.check(M + 16, by + 62 + r * 28)
            d.line(M + 42, by + 76 + r * 28, w - 60)
    y += 3 * (bh + 14)
    d.text(M, y, "Rewards I've earned", 11.5, 600)
    y += 24
    rows = int((d.H - 70 - y) // 28)
    for r in range(rows):
        d.check(M, y + r * 28, 15)
        d.line(M + 24, y + r * 28 + 15, w * 0.62)
        d.line(M + w * 0.7, y + r * 28 + 15, w * 0.3)
    d.end()


def review(d):
    W, M = d.W, d.M
    y = d.page("Monthly habit review", "Keep it, shrink it or drop it. Then pick the next one.")
    d.text(W - M - 170, M + 2, "Month", 10, 600)
    d.line(W - M - 120, M + 16, 120)
    w = W - 2 * M
    d.text(M, y, "Habit", 9, 600, "muted")
    d.text(M + w * 0.42, y, "Days done", 9, 600, "muted")
    d.text(M + w * 0.6, y, "Next month", 9, 600, "muted")
    y += 20
    for r in range(4):
        ry = y + r * 40
        d.line(M, ry + 22, w * 0.38)
        d.line(M + w * 0.42, ry + 22, w * 0.14)
        d.circles(M + w * 0.6, ry + 9, ["Keep", "Shrink", "Drop"], size=9, gap=10)
    y += 4 * 40 + 10
    cw = (w - 16) / 2
    d.box(M, y, cw, 150, "What worked", fill="fill")
    d.box(M + cw + 16, y, cw, 150, "What didn't (no blame)", fill="lav")
    y += 166
    d.text(M, y, "This month felt", 11.5, 600)
    d.circles(M, y + 26, ["Hard", "Okay", "Good", "Proud"])
    y += 60
    d.box(M, y, w, d.H - 70 - y, "Next habit I'll add (only if one is on autopilot)", fill="warm")
    d.end()


PAGES = (start_here, picker, stacking, monthly, weekly, thirty, routines, restart, rewards, review)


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
    """Payhip images (1000x1250) + 10 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("clipboard", hd[3], "ADHD Habit Tracker Printable", "No streaks to break · tiny days count", m.SAGE),
        "2-stacking": m.scene_card("pin-desk", hd[2], "Habit stacking, made easy", "Glue new habits to things you already do", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[4], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-restart": m.scene_card("hand", hd[7], "Fell off? Restart in 5 minutes", "The page every habit tracker forgets", m.SAGE),
        "5-inside": m.inside(pg[1:7], ["Habit picker", "Stacking map", "Monthly tracker", "Weekly tracker", "30-day tracker", "Daily checklist"]),
        "6-formats": m.features([
            ("Undated", "Start any day of any month. Print the trackers again and again."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for your home printer."),
            ("No streak shame", "Tiny, normal or stretch: every version counts. Never miss twice."),
        ], "Made for ADHD brains", sheets=(pg[3], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[5])),
        "pin-1": m.scene_card("ipad", hd[3], "ADHD Habit Tracker", "That doesn't punish missed days", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("clipboard", hd[3], "Monthly Habit Tracker Printable", "Tiny, normal, stretch: color the level", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("pin-desk", hd[2], "Habit Stacking Template", "After I ___, I will ___", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("hand", hd[7], "Fell Off Your Habits Again?", "A restart page for ADHD brains", m.SAGE, PIN, FOOT),
        "pin-5": m.scene_card("fridge", hd[5], "30 Day Habit Tracker", "One habit, one circle a day", m.CREAM, PIN, FOOT),
        "pin-6": m.scene_card("ipad", hd[4], "Weekly Habit Tracker", "3 out of 7 is a win", m.LAV, PIN, FOOT),
        "pin-7": m.scene_card("clipboard", hd[1], "How to Build Habits with ADHD", "Pick 1 to 3, give each a tiny version", m.SAGE, PIN, FOOT),
        "pin-8": m.scene_card("pin-desk", hd[8], "Dopamine Reward Menu", "Rewards for 7, 14 and 30 check-ins", m.CREAM, PIN, FOOT),
        "pin-9": m.scene_card("hand", hd[6], "Morning and Evening Habit Checklist", "Plus a low-energy version that counts", m.LAV, PIN, FOOT),
        "pin-10": m.scene_card("ipad", hd[9], "New Year Habits That Stick", "Monthly review: keep, shrink or drop", m.SAGE, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
