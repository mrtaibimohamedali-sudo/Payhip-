"""Product #2: ADHD Cleaning Checklist & Schedule (undated home reset kit). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p002_cleaning.py   -> products/out/p002/*.pdf + images
"""
import zipfile
from pathlib import Path

from engine import Doc

OUT = Path(__file__).parent / "out" / "p002"
DAYS = ["M", "T", "W", "T", "F", "S", "S"]


def ticklist(d, x, y, w, items, blanks=0, gap=27):
    """Pre-written tasks with a checkbox each, then blank lines to add your own. Returns bottom y."""
    for i, it in enumerate(items + [None] * blanks):
        ry = y + i * gap
        d.check(x, ry, 14)
        if it:
            d.text(x + 24, ry + 1, it, 10)
        else:
            d.line(x + 24, ry + 14, w - 24)
    return y + (len(items) + blanks) * gap


def start_here(d):
    y = d.page("Start here", "Clean in small pieces. Never all at once.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Short on ink? Use the low-ink file. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Do the 15-minute reset every day", "Same few steps, same time. This is what stops the mess from piling up."),
        ("3. One zone a day", "The weekly schedule gives each day one area. Monday is not \"clean the house\", "
         "it's \"kitchen\". Done in 20 minutes or less."),
        ("4. Use the room lists so you don't have to think", "Every task is already written for you. "
         "Pick the room, tick down the list, stop when the timer rings."),
        ("5. Bad day? Use the rescue page", "Five tiny tasks for low-energy days. Doing those still counts."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 14
    d.box(M, y + 6, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 44, "Weekly schedule  ·  15-min daily reset  ·  Room-by-room lists  ·  Monthly deep clean  ·  Rescue day", 10)
    y += 92
    d.box(M, y, w, 170, "Make it easier", fill="warm", field=False)
    tips = ["Set a timer. You only have to clean until it rings.",
            "Put on music, a podcast, or call a friend while you clean.",
            "Carry a basket: everything that lives in another room goes in it.",
            "Missed a day? Skip it. Just do today's zone. Nothing to catch up on."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 30)
        d.text(M + 42, y + 45 + i * 30, tip, 10.5)
    d.end()


def weekly(d):
    W, M = d.W, d.M
    y = d.page("Weekly cleaning schedule", "One zone a day, 20 minutes max. Write your own or keep ours.")
    zones = [("Mon", "Kitchen"), ("Tue", "Bathroom"), ("Wed", "Floors + vacuum"), ("Thu", "Bedroom + laundry"),
             ("Fri", "Living room"), ("Sat", "Errands + trash out"), ("Sun", "Rest + plan the week")]
    w = W - 2 * M
    rh = (d.H - 70 - 100 - y) / 7
    for i, (day, zone) in enumerate(zones):
        ry = y + i * rh
        d.box(M, ry, w, rh - 8, None, fill="fill" if i % 2 == 0 else None, field=False, r=10)
        d.text(M + 16, ry + 12, day, 13, 700, "accent")
        d.text(M + 70, ry + 13, zone, 11.5, 600)
        d.line(M + 220, ry + 26, w - 300)
        for j in range(3):  # tick up to 3 small tasks done
            d.check(W - M - 70 + j * 20, ry + 12, 14)
    y += 7 * rh + 4
    d.box(M, y, w, 84, "This week, I'm skipping (and that's okay)", fill="lav")
    d.end()


def daily_reset(d):
    W, M = d.W, d.M
    y = d.page("15-minute daily reset", "Same steps every day. Tick and go.")
    w, rh = W - 2 * M, 30
    steps = ["Dishes in the dishwasher (or soaking)", "Wipe the kitchen counters", "Clear one surface",
             "5 things back where they live", "Trash out if full", "Laundry: one load moved forward",
             "Tomorrow's clothes + bag ready", ""]
    gx = M + w - 7 * 26 - 14
    h = 66 + len(steps) * rh
    d.box(M, y, w, h, "Every evening", fill="fill", field=False)
    for i, day in enumerate(DAYS):
        d.text(gx + i * 26 + 7, y + 14, day, 9, 600, "muted", "center")
    for r, s in enumerate(steps):
        ry = y + 48 + r * rh
        if s:
            d.text(M + 16, ry + 2, s, 10.5)
        else:
            d.line(M + 16, ry + 16, gx - M - 30)
        for i in range(7):
            d.check(gx + i * 26, ry + 2, 14)
    y += h + 16
    cw = (w - 16) / 2
    h2 = d.H - 70 - y
    d.box(M, y, cw, h2, "My reset time", fill="warm", hint="Pair it with something you already do.")
    d.box(M + cw + 16, y, cw, h2, "Reward when the week is done", fill="lav", hint="Small and fun.")
    d.end()


ROOMS = {
    "Kitchen": ["Dishes done + put away", "Counters + stovetop wiped", "Sink scrubbed", "Fridge: toss old food", "Floor swept"],
    "Bathroom": ["Toilet cleaned", "Sink + mirror wiped", "Shower or tub rinsed", "Towels swapped", "Trash emptied"],
    "Bedroom": ["Bed made (roughly counts)", "Clothes off the floor", "Nightstand cleared", "Cups + plates out", "Sheets washed"],
    "Living room": ["Pick up: basket method", "Cushions + blankets fixed", "Surfaces dusted", "Remotes + cables tidied", "Floor vacuumed"],
    "Entryway": ["Shoes paired + away", "Keys + bags on hooks", "Mail sorted (toss, act, file)", "Floor swept", "Coats hung up"],
    "Laundry": ["Wash one load", "Dry it", "Fold or hang (same day)", "Put it away", "Lint trap cleaned"],
}


def rooms(d):
    W, M = d.W, d.M
    y = d.page("Room-by-room checklist", "Pick a room. Tick down the list. Stop when the timer rings.")
    cw = (W - 2 * M - 16) / 2
    bh = (d.H - 70 - y - 2 * 14) / 3
    for i, (room, tasks) in enumerate(ROOMS.items()):
        r, c = divmod(i, 2)
        x, ry = M + c * (cw + 16), y + r * (bh + 14)
        d.box(x, ry, cw, bh, room, fill=("fill", "warm", "lav")[r] if c == r % 2 else None, field=False)
        ticklist(d, x + 14, ry + 40, cw - 28, tasks, blanks=1, gap=min(26, (bh - 50) / 6))
    d.end()


def deep_clean(d):
    W, M = d.W, d.M
    y = d.page("Monthly deep clean", "One task a week is plenty. Tick the month when it's done.")
    d.text(W - M - 190, M + 2, "Year", 10, 600)
    d.line(W - M - 156, M + 16, 156)
    tasks = ["Clean inside the fridge", "Clean the microwave + oven", "Wash bins + trash cans", "Change bed sheets + pillowcases",
             "Dust high places + fans", "Wipe light switches + handles", "Declutter one drawer", "Clean under the bed + sofa",
             "Wash shower curtain + bath mats", "Clean windows + mirrors", "", ""]
    w, name_w = W - 2 * M, 190
    cell = (w - name_w - 16) / 12
    rh = (d.H - 70 - y - 40 - 106) / len(tasks)
    d.box(M, y, w, 40 + len(tasks) * rh, None, fill="fill", field=False)
    gx = M + name_w
    for i, mo in enumerate("JFMAMJJASOND"):
        d.text(gx + i * cell + cell / 2, y + 12, mo, 8, 600, "muted", "center")
    for r, t in enumerate(tasks):
        ry = y + 32 + r * rh
        if t:
            d.text(M + 14, ry + 6, t, 9.5)
        else:
            d.line(M + 14, ry + 20, name_w - 26)
        for i in range(12):
            d.check(gx + i * cell + (cell - 14) / 2, ry + 4, 14)
    y += 40 + len(tasks) * rh + 16
    d.box(M, y, w, d.H - 70 - y, "Next big job (just write it down, no pressure)", fill="warm")
    d.end()


def rescue(d):
    W, M = d.W, d.M
    y = d.page("Rescue day", "Low energy? Do only these. It still counts.")
    w = W - 2 * M
    d.box(M, y, w, 200, "The 10-minute minimum", fill="fill", field=False)
    ticklist(d, M + 16, y + 44, w - 32, ["Open a window, let fresh air in", "Trash in one bag", "Dishes in the sink to soak",
                                          "Clear a spot to sit", "Drink a glass of water"], gap=29)
    y += 216
    d.box(M, y, w, 200, "Doom pile sort", field=False, hint="Grab one pile. Put each thing in one of 4 groups. Don't decide twice.")
    cw = (w - 28 - 3 * 12) / 4
    for i, (lab, fill) in enumerate([("Trash", "warm"), ("Put away", "fill"), ("Do / reply", "lav"), ("Donate", "warm")]):
        d.box(M + 14 + i * (cw + 12), y + 64, cw, 120, lab, fill=fill, r=10)
    y += 216
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Ask for help with", fill="lav", hint="Who could take one task?")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "What I did today", hint="Write it, even if it's tiny.")
    d.end()


PAGES = (start_here, weekly, daily_reset, rooms, deep_clean, rescue)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []
    for size in ("letter", "a4"):
        for ink in ("color", "lowink"):
            path = OUT / f"ADHD-Cleaning-Checklist-{'Letter' if size == 'letter' else 'A4'}-{'Color' if ink == 'color' else 'Low-Ink'}.pdf"
            d = Doc(path, size, ink)
            for page in PAGES:
                page(d)
            d.save()
            files.append(path)
    with zipfile.ZipFile(OUT / "ADHD-Cleaning-Checklist-Scattered-to-Sorted.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    return files


def listing_images():
    """Payhip images (1000x1250) + 4 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / "ADHD-Cleaning-Checklist-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("fridge", hd[1], "ADHD Cleaning Schedule Printable", "One zone a day · 20 minutes max", m.SAGE),
        "2-rooms": m.scene_card("clipboard", hd[3], "Every task already written", "Room-by-room lists. No deciding.", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[2], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-rescue": m.scene_card("hand", hd[5], "Bad day? 10-minute rescue", "Five tiny tasks. It still counts.", m.SAGE),
        "5-inside": m.inside(pg, ["Start here", "Weekly", "15-min reset", "Room by room", "Deep clean", "Rescue day"]),
        "6-formats": m.features([
            ("Undated", "Start any week. Skip days without guilt."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for printing every week."),
            ("No overwhelm", "Small zones, short timers, tasks already written."),
        ], "Print it or use it on your iPad", sheets=(pg[1], m.pages(OUT / "ADHD-Cleaning-Checklist-Letter-Low-Ink.pdf")[3])),
        "pin-1": m.scene_card("fridge", hd[1], "ADHD Cleaning Schedule", "One zone a day. 20 minutes max.", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("clipboard", hd[3], "ADHD Cleaning Checklist by Room", "Every task already written for you", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("pin-desk", hd[2], "15-Minute Daily Reset Checklist", "The habit that stops the mess piling up", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("hand", hd[5], "Low Energy Cleaning Checklist", "A 10-minute rescue for bad days", m.SAGE, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
