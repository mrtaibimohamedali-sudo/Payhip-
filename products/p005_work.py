"""Product #5: ADHD Work Planner for Adults (undated workday system). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p005_work.py   -> products/out/p005/*.pdf + images
"""
import zipfile
from pathlib import Path

from engine import Doc
from p002_cleaning import ticklist

OUT = Path(__file__).parent / "out" / "p005"
NAME = "ADHD-Work-Planner"


def start_here(d):
    y = d.page("Start here", "A workday plan for brains that hate plans. Use one page at a time.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Short on ink? Use the low-ink file. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Monday: fill the weekly work plan", "Deadlines first, then what you're waiting on. Five minutes."),
        ("3. Every morning: the workday plan", "Pick 3 must-dos. Guess how long each takes, then write what it really took. "
         "That's how you beat time blindness."),
        ("4. Stuck on a big task? Break it down", "Cut it into tiny steps until the first one takes 2 minutes."),
        ("5. Interrupted? Use a re-entry card", "Write where you were before you switch. Getting back takes seconds, not 20 minutes."),
        ("6. End of day: shut down", "Five ticks and tomorrow's first task. Then you're off, for real."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 12
    d.box(M, y + 4, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 42, "Weekly plan  ·  Workday plan  ·  Task breakdown  ·  Focus sprints  ·  Meetings  ·  Re-entry cards  ·  Shutdown  ·  Projects", 8.6)
    y += 90
    d.box(M, y, w, d.H - 70 - y, "Make it easier", fill="warm", field=False)
    tips = ["Keep today's page open on your desk, not in a drawer.",
            "Three must-dos is the limit. Extra stuff goes on the parking lot.",
            "Bad focus day? One 10-minute sprint still counts."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 28)
        d.text(M + 42, y + 45 + i * 28, tip, 10.5)
    d.end()


def weekly(d):
    W, M = d.W, d.M
    y = d.page("Weekly work plan", "Monday, 5 minutes. Deadlines first.")
    d.text(W - M - 190, M + 2, "Week of", 10, 600)
    d.line(W - M - 130, M + 16, 130)
    w = W - 2 * M
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    rh = 96
    for i, day in enumerate(days):
        ry = y + i * (rh + 8)
        d.box(M, ry, 64, rh, None, fill="lav", field=False)
        d.text(M + 32, ry + rh / 2 - 8, day, 13, 700, "accent", "center")
        d.box(M + 72, ry, w * 0.48 - 72, rh, "Main work", fill="fill")
        d.box(M + w * 0.48 + 8, ry, w * 0.52 - 8, rh, "Due today / meetings")
    y += 5 * (rh + 8) + 4
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Waiting on (who / what)", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "If I only finish one thing this week", fill="warm")
    d.end()


def workday(d):
    W, M = d.W, d.M
    y = d.page("Workday plan", "3 must-dos. Guess the time, then write the real time.")
    d.text(W - M - 160, M + 2, "Date", 10, 600)
    d.line(W - M - 120, M + 16, 120)
    w = W - 2 * M
    d.text(M, y, "Today's 3 must-dos", 11.5, 600)
    d.text(M + w - 150, y, "Guess", 9, 600, "muted")
    d.text(M + w - 70, y, "Real", 9, 600, "muted")
    y += 24
    for i in range(3):
        ry = y + i * 34
        d.check(M, ry, 16)
        d.line(M + 28, ry + 16, w - 200)
        d.line(M + w - 150, ry + 16, 60)
        d.line(M + w - 70, ry + 16, 60)
    y += 3 * 34 + 8
    d.text(M, y, "My energy right now", 10, 600)
    d.circles(M + 130, y - 1, ["Low", "Okay", "High"])
    y += 28
    tw, gap = w * 0.58, 16
    d.text(M, y, "Time blocks", 11.5, 600)
    y += 22
    rh = (d.H - 70 - y) / 11
    for i in range(11):
        ry = y + i * rh
        if i % 2 == 0 and d.t["fill"]:
            d.c.setFillColor(d.t["fill"]); d.c.roundRect(M, d.Y(ry + rh - 2), tw, rh - 2, 6, stroke=0, fill=1)
        hr = 8 + i
        d.text(M + 8, ry + rh / 2 - 6, f"{(hr - 1) % 12 + 1}{'am' if hr < 12 else 'pm'}", 9, 600, "accent")
        d.line(M + 50, ry + rh / 2 + 6, tw - 60)
    x2, w2 = M + tw + gap, w - tw - gap
    hb = (d.H - 70 - y - 16) / 2
    d.box(x2, y, w2, hb, "Parking lot", fill="lav", hint="Thoughts that pop up. Not now.")
    d.box(x2, y + hb + 16, w2, hb, "Small tasks if I have time", fill="warm")
    d.end()


def breakdown(d):
    W, M = d.W, d.M
    y = d.page("Task breakdown", "Too big to start? Cut it until step 1 takes 2 minutes.")
    w = W - 2 * M
    d.box(M, y, w, 62, "The big task", fill="warm", multiline=False)
    y += 76
    cw = (w - 16) / 2
    d.box(M, y, cw, 70, "Done looks like...", fill="lav", hint="What will I hand in or send?")
    d.box(M + cw + 16, y, cw, 70, "Deadline", fill="lav", multiline=False)
    y += 86
    d.text(M + 34, y, "Tiny step", 9, 600, "muted")
    d.text(M + w - 160, y, "Minutes", 9, 600, "muted")
    d.text(M + w - 70, y, "Done", 9, 600, "muted")
    y += 20
    rh = 40
    for i in range(8):
        ry = y + i * rh
        if i == 0 and d.t["warm"]:
            d.c.setFillColor(d.t["warm"]); d.c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 8, stroke=0, fill=1)
        d.text(M + 8, ry + 10, str(i + 1), 12, 700, "accent")
        d.line(M + 34, ry + 26, w - 210)
        d.line(M + w - 160, ry + 26, 60)
        d.check(M + w - 62, ry + 10, 16)
    d.text(M + 34, y + 8 * rh + 2, "Step 1 is highlighted: make it silly-small (open the file, write the title).", 9, 400, "muted")
    y += 8 * rh + 26
    d.box(M, y, w, d.H - 70 - y, "What I need open / who I need to ask", fill="fill")
    d.end()


def sprints(d):
    W, M = d.W, d.M
    y = d.page("Focus sprints", "Work in short sprints. Color a circle for each one.")
    w = W - 2 * M
    d.text(M, y, "Sprint length", 10, 600)
    d.circles(M + 100, y - 1, ["10 min", "15 min", "25 min", "45 min"])
    y += 32
    rh = 46
    d.text(M + 8, y, "Working on", 9, 600, "muted")
    d.text(M + w * 0.5, y, "Sprints", 9, 600, "muted")
    d.text(M + w * 0.84, y, "Distractions", 9, 600, "muted")
    y += 20
    c = d.c
    for i in range(8):
        ry = y + i * rh
        if i % 2 == 0 and d.t["fill"]:
            c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 8, stroke=0, fill=1)
        d.line(M + 8, ry + 28, w * 0.5 - 24)
        for k in range(6):
            c.setStrokeColor(d.t["accent"]); c.setLineWidth(1.3)
            c.circle(M + w * 0.5 + 10 + k * 26, d.Y(ry + 20), 9, stroke=1, fill=0)
        d.line(M + w * 0.84, ry + 28, w * 0.16 - 8)
    y += 8 * rh + 8
    d.text(M, y, "Tally a mark under Distractions each time you drift. No judging, just noticing.", 9, 400, "muted")
    y += 26
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Break ideas (5 min)", fill="lav", hint="Water, stretch, one song, step outside")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "What helped me focus today", fill="warm")
    d.end()


def meeting(d):
    W, M = d.W, d.M
    y = d.page("Meeting notes", "Write the actions, not everything.")
    w = W - 2 * M
    cw = (w - 16) / 2
    d.box(M, y, cw, 58, "Meeting", multiline=False, fill="lav")
    d.box(M + cw + 16, y, cw, 58, "Date / with", multiline=False, fill="lav")
    y += 72
    d.box(M, y, w, 100, "What I want out of it", hint="One question I need answered")
    y += 114
    d.box(M, y, w, 200, "Notes", fill="fill")
    y += 214
    d.text(M, y, "Action items", 11.5, 600)
    d.text(M + w * 0.62, y + 2, "Who", 9, 600, "muted")
    d.text(M + w * 0.82, y + 2, "By when", 9, 600, "muted")
    y += 24
    rows = int((d.H - 70 - y) // 30)
    for r in range(rows):
        ry = y + r * 30
        d.check(M, ry, 15)
        d.line(M + 24, ry + 15, w * 0.62 - 34)
        d.line(M + w * 0.62, ry + 15, w * 0.18 - 8)
        d.line(M + w * 0.82, ry + 15, w * 0.18)
    d.end()


def reentry(d):
    W, M = d.W, d.M
    y = d.page("Re-entry cards", "Interrupted? Fill a card before you switch. Cut them out.")
    w = W - 2 * M
    cw, ch = (w - 16) / 2, (d.H - 70 - y - 16) / 2
    c = d.c
    for i in range(4):
        r, k = divmod(i, 2)
        x, cy = M + k * (cw + 16), y + r * (ch + 16)
        c.setDash(4, 4)
        d.box(x, cy, cw, ch, None, fill="fill" if i in (0, 3) else "lav", field=False)
        c.setDash()
        d.text(x + 14, cy + 14, "I was working on...", 11, 600, "accent")
        d.line(x + 14, cy + 52, cw - 28)
        d.text(x + 14, cy + 66, "I stopped at...", 11, 600, "accent")
        d.line(x + 14, cy + 104, cw - 28)
        d.text(x + 14, cy + 118, "Next tiny step", 11, 600, "accent")
        d.line(x + 14, cy + 156, cw - 28)
        d.text(x + 14, cy + 170, "Have open:", 11, 600, "accent")
        d.line(x + 14, cy + 208, cw - 28)
        d.text(x + 14, cy + ch - 26, "Back by", 9.5, 600, "muted")
        d.line(x + 70, cy + ch - 14, cw - 84)
    d.end()


def shutdown(d):
    W, M = d.W, d.M
    y = d.page("End-of-day shutdown", "Five ticks, then you're off. Your brain can stop holding it all.")
    w = W - 2 * M
    cw = (w - 16) / 2
    d.text(M, y, "Shutdown list", 11.5, 600)
    y += 26
    ticklist(d, M + 4, y, cw, ["Checked email + messages", "Wrote down loose ends", "Moved unfinished tasks"], gap=30)
    ticklist(d, M + cw + 20, y, cw, ["Looked at tomorrow's calendar", "Cleared my desk (2 min)", ""], gap=30)
    y += 3 * 30 + 14
    d.box(M, y, w, 84, "Tomorrow's first task (start here, no deciding)", fill="warm", multiline=False)
    y += 100
    d.box(M, y, cw, 140, "Done today", fill="fill", hint="Small wins count. Write them all.")
    d.box(M + cw + 16, y, cw, 140, "Still open (it's on paper now)", fill="lav")
    y += 156
    d.text(M, y, "Today's workday was", 11.5, 600)
    d.circles(M, y + 26, ["Rough", "Okay", "Good", "Great"])
    y += 60
    d.box(M, y, w, d.H - 70 - y, "One thing I'll do differently tomorrow", fill="fill")
    d.end()


def projects(d):
    W, M = d.W, d.M
    y = d.page("Project tracker", "Every project, one page. Always know the next action.")
    w = W - 2 * M
    rh = (d.H - 70 - y - 3 * 12) / 4
    for i in range(4):
        ry = y + i * (rh + 12)
        d.box(M, ry, w, rh, None, fill="fill" if i % 2 == 0 else None, field=False)
        d.text(M + 14, ry + 12, f"Project {i + 1}", 11, 700, "accent")
        d.line(M + 100, ry + 26, w * 0.5 - 100)
        d.text(M + w * 0.55, ry + 12, "Deadline", 9.5, 600)
        d.line(M + w * 0.55 + 60, ry + 26, w * 0.45 - 74)
        d.circles(M + 14, ry + 42, ["Not started", "Started", "Stuck", "Almost", "Done"], size=9)
        d.text(M + 14, ry + 70, "Next action", 9.5, 600)
        d.line(M + 100, ry + 84, w - 114)
        d.text(M + 14, ry + 100, "Waiting on", 9.5, 600, "muted")
        d.line(M + 100, ry + 114, w - 114)
    d.end()


PAGES = (start_here, weekly, workday, breakdown, sprints, meeting, reentry, shutdown, projects)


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
    """Payhip images (1000x1250) + 8 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("clipboard", hd[2], "ADHD Work Planner Printable", "For adults · time blocks · 3 must-dos", m.SAGE),
        "2-reentry": m.scene_card("pin-desk", hd[6], "Interrupted? Get back in seconds", "Re-entry cards for ADHD brains at work", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[3], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-shutdown": m.scene_card("hand", hd[7], "End-of-day shutdown", "Stop thinking about work at night", m.SAGE),
        "5-inside": m.inside(pg[1:7], ["Weekly plan", "Workday plan", "Task breakdown", "Focus sprints", "Meeting notes", "Re-entry cards"]),
        "6-formats": m.features([
            ("Undated", "Start any Monday. Print the daily pages as often as you need."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for the office printer."),
            ("Beats time blindness", "Guess vs real time on every task, so your plans get realistic."),
        ], "Made for ADHD brains at work", sheets=(pg[2], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[3])),
        "pin-1": m.scene_card("clipboard", hd[2], "ADHD Work Planner", "For adults who get distracted at work", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("ipad", hd[2], "ADHD Daily Work Planner", "3 must-dos + time blocks", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("pin-desk", hd[3], "How to Start a Task You Keep Avoiding", "Break it down until step 1 takes 2 minutes", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("hand", hd[6], "Interrupted at Work Again?", "Re-entry cards for ADHD brains", m.SAGE, PIN, FOOT),
        "pin-5": m.scene_card("fridge", hd[4], "Focus Sprints for ADHD", "Short sprints you can color in", m.CREAM, PIN, FOOT),
        "pin-6": m.scene_card("clipboard", hd[7], "Can't Switch Off After Work?", "A 5-minute ADHD shutdown routine", m.LAV, PIN, FOOT),
        "pin-7": m.scene_card("ipad", hd[1], "ADHD Weekly Work Schedule", "Deadlines first, Monday in 5 minutes", m.SAGE, PIN, FOOT),
        "pin-8": m.scene_card("pin-desk", hd[5], "Meeting Notes Template", "Write the actions, not everything", m.CREAM, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
