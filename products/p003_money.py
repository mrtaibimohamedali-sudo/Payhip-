"""Product #3: ADHD Budget Planner & Debt Payoff Tracker (undated money reset kit). Builds 4 PDFs: Letter/A4 x color/low-ink.
    python products/p003_money.py   -> products/out/p003/*.pdf + images
"""
import zipfile
from pathlib import Path

from engine import Doc
from p002_cleaning import ticklist

OUT = Path(__file__).parent / "out" / "p003"
NAME = "ADHD-Budget-Planner"


def start_here(d):
    y = d.page("Start here", "Money in small pieces. No spreadsheets, no shame.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Short on ink? Use the low-ink file. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Fill the money map once a month", "Four buckets: bills, everyday, fun, future. "
         "One number per bucket. You don't have to log every coffee."),
        ("3. Tick bills, don't track them", "The bill tracker is one tick per bill per month. Paid? Tick. Done."),
        ("4. Color in your debt", "Every time a debt drops 10%, color one block. Watching the bar fill is the reward."),
        ("5. Pause before you buy", "Want something? Write it on the 48-hour list. Still want it in 2 days? Then decide."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 14
    d.box(M, y + 6, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 44, "Money map  ·  Bill tracker  ·  Debt payoff  ·  No-spend month  ·  48-hour list  ·  Weekly check-in", 10)
    y += 92
    d.box(M, y, w, 170, "Make it easier", fill="warm", field=False)
    tips = ["Pick one money day a week. Same day, same 10 minutes.",
            "Round numbers. $47.83 is \"about 50\". Close enough counts.",
            "Missed a week? Skip it. Start with today. Nothing to catch up on.",
            "Leave some fun money in the plan. A plan with zero fun won't last."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 30)
        d.text(M + 42, y + 45 + i * 30, tip, 10.5)
    d.end()


def money_map(d):
    W, M = d.W, d.M
    y = d.page("Monthly money map", "Four buckets. One number each.")
    d.text(W - M - 190, M + 44, "Month", 10, 600)  # under the title: the long title leaves no room beside it
    d.line(W - M - 146, M + 58, 146)
    w = W - 2 * M
    d.box(M, y, w, 112, "Money in this month", fill="fill", field=False)
    cw = (w - 28 - 24) / 3
    for i in range(3):
        x = M + 14 + i * (cw + 12)
        d.text(x, y + 42, "From", 9, 400, "muted")
        d.line(x + 34, y + 54, cw - 34)
        d.text(x, y + 72, "$", 10, 600)
        d.line(x + 14, y + 84, cw - 14)
    y += 126
    buckets = [("Bills", "Rent, phone, insurance: must pay", "fill"), ("Everyday", "Food, gas, kids, pets", "warm"),
               ("Fun", "Guilt-free. Spend it, it's planned", "lav"), ("Future", "Savings + extra debt payments", "fill")]
    cw, bh = (w - 16) / 2, (d.H - 70 - y - 16 - 120) / 2
    for i, (lab, hint, fill) in enumerate(buckets):
        r, c = divmod(i, 2)
        x, by = M + c * (cw + 16), y + r * (bh + 16)
        d.box(x, by, cw, bh, lab, fill=fill, field=False, hint=hint)
        for j, cap in enumerate(("Planned  $", "Spent so far  $", "Left  $")):
            ly = by + 62 + j * ((bh - 74) / 3)
            d.text(x + 14, ly, cap, 10)
            d.line(x + 120, ly + 13, cw - 140)
    y += 2 * bh + 32
    d.box(M, y, w, d.H - 70 - y, "Payday plan", field=False)
    ticklist(d, M + 14, y + 40, (w - 28) / 2, ["Bills money moved", "Future money moved first"], gap=28)
    ticklist(d, M + 14 + (w - 28) / 2, y + 40, (w - 28) / 2, ["Fun money set aside", "Looked at the bill list"], gap=28)
    d.end()


def bills(d):
    W, M = d.W, d.M
    y = d.page("Bill tracker", "One tick per bill per month. Paid? Tick. That's it.")
    d.text(W - M - 190, M + 2, "Year", 10, 600)
    d.line(W - M - 156, M + 16, 156)
    w = W - 2 * M
    name_w, due_w = 150, 40
    gx = M + name_w + due_w
    cell = (w - name_w - due_w - 10) / 12
    rows = 15
    rh = (d.H - 70 - y - 40 - 100) / rows
    d.box(M, y, w, 40 + rows * rh, None, fill="fill", field=False)
    d.text(M + 14, y + 12, "Bill", 8, 600, "muted")
    d.text(M + name_w + due_w / 2, y + 12, "Due", 8, 600, "muted", "center")
    for i, mo in enumerate("JFMAMJJASOND"):
        d.text(gx + i * cell + cell / 2, y + 12, mo, 8, 600, "muted", "center")
    for r in range(rows):
        ry = y + 32 + r * rh
        d.line(M + 14, ry + 18, name_w - 24)
        d.line(M + name_w + 4, ry + 18, due_w - 10)
        for i in range(12):
            d.check(gx + i * cell + (cell - 13) / 2, ry + 4, 13)
    y += 40 + rows * rh + 16
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Autopay is on for", fill="warm", hint="Less to remember.")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "Bill reminders set on my phone", fill="lav")
    d.end()


def debt(d):
    W, M = d.W, d.M
    y = d.page("Debt payoff tracker", "Color one block each time a debt drops by 10%.")
    w = W - 2 * M
    d.text(M, y - 6, "Order: smallest balance first (snowball) or highest interest first (avalanche). Pay the minimum on the rest.", 9, 400, "muted")
    y += 14
    n, gap = 5, 12
    bh = (d.H - 70 - y - 100 - (n - 1) * gap) / n
    for i in range(n):
        by = y + i * (bh + gap)
        d.box(M, by, w, bh, None, fill="fill" if i % 2 == 0 else None, field=False, r=10)
        d.text(M + 14, by + 12, f"{i + 1}.", 13, 700, "accent")
        fields = [("Debt", 116), ("Start $", 66), ("Min $", 56), ("Rate %", 40)]
        x = M + 40
        for lab, fw in fields:
            d.text(x, by + 14, lab, 9, 400, "muted")
            lw = pdfwidth(lab)
            d.line(x + lw + 4, by + 26, fw)
            x += lw + 4 + fw + 12
        cells, bx, bw = 10, M + 40, w - 54
        cw = bw / cells
        bar_y = by + 40
        bar_h = bh - 52
        for j in range(cells):
            d.c.setStrokeColor(d.t["line"]); d.c.setLineWidth(1)
            d.c.roundRect(bx + j * cw + 2, d.Y(bar_y + bar_h), cw - 4, bar_h, 4, stroke=1, fill=0)
            d.text(bx + j * cw + cw / 2, bar_y + bar_h / 2 - 4, f"{(j + 1) * 10}%", 8, 500, "muted", "center")
    y += n * (bh + gap) + 4
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "When debt #1 is gone, I'll celebrate with", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "Debt-free date I'm aiming for", fill="lav")
    d.end()


def pdfwidth(s, size=9):
    from reportlab.pdfbase.pdfmetrics import stringWidth
    return stringWidth(s, "Lexend-400", size)


def no_spend(d):
    W, M = d.W, d.M
    y = d.page("No-spend month", "Tick each day you buy nothing extra. Streaks are optional.")
    d.text(W - M - 190, M + 2, "Month", 10, 600)
    d.line(W - M - 146, M + 16, 146)
    w = W - 2 * M
    cols, rows = 7, 5
    cw = (w - 28) / cols
    ch = min(62, (d.H - 70 - y - 60 - 240) / rows)
    gh = 40 + rows * ch + 10
    d.box(M, y, w, gh, None, fill="fill", field=False)
    for n in range(31):
        r, c = divmod(n, cols)
        x, cy = M + 14 + c * cw, y + 16 + r * ch
        d.c.setStrokeColor(d.t["line"]); d.c.setLineWidth(1)
        d.c.roundRect(x + 3, d.Y(cy + ch - 6), cw - 6, ch - 6, 8, stroke=1, fill=0)
        d.text(x + 12, cy + 8, str(n + 1), 10, 600, "accent")
        d.check(x + cw - 28, cy + ch - 30, 15)
    y += gh + 14
    cw2 = (w - 16) / 2
    bh = 150
    d.box(M, y, cw2, bh, "Still allowed", fill="warm", field=False, hint="Planned needs don't break the streak.")
    ticklist(d, M + 14, y + 52, cw2 - 28, ["Bills + rent", "Groceries on my list", "Gas + transport"], blanks=1, gap=23)
    d.box(M + cw2 + 16, y, cw2, bh, "Instead of buying, I'll", fill="lav", hint="Free things that feel good.")
    y += bh + 14
    d.box(M, y, w, d.H - 70 - y, "Money kept this month  $", field=True, multiline=False)
    d.end()


def pause(d):
    W, M = d.W, d.M
    y = d.page("48-hour list", "Want it? Write it here. Still want it in 2 days? Then decide.")
    w = W - 2 * M
    rows = 9
    rh = 30
    cols = [("Thing I want", 0), ("Price", 0.46), ("Wait until", 0.62), ("Still want it?", 0.8)]
    h = 40 + rows * rh
    d.box(M, y, w, h, None, fill="fill", field=False)
    for lab, f in cols:
        d.text(M + 14 + f * (w - 28), y + 12, lab, 8, 600, "muted")
    for r in range(rows):
        ry = y + 32 + r * rh
        for k, (_, f) in enumerate(cols[:3]):
            nxt = cols[k + 1][1]
            d.line(M + 14 + f * (w - 28), ry + 20, (nxt - f) * (w - 28) - 12)
        d.circles(M + 14 + 0.8 * (w - 28), ry + 6, ["Yes", "No"], d=12, gap=10, size=9)
    y += h + 16
    d.text(M, y, "Subscriptions", 14, 600, "accent")
    y += 26
    rows = 7
    h = 40 + rows * rh
    h = min(h, d.H - 70 - y)
    rows = int((h - 40) / rh)
    cols = [("Service", 0), ("Cost / month", 0.4), ("Renews on", 0.6), ("Keep or cancel", 0.8)]
    d.box(M, y, w, h, None, fill="warm", field=False)
    for lab, f in cols:
        d.text(M + 14 + f * (w - 28), y + 12, lab, 8, 600, "muted")
    for r in range(rows):
        ry = y + 32 + r * rh
        for k, (_, f) in enumerate(cols[:3]):
            nxt = cols[k + 1][1]
            d.line(M + 14 + f * (w - 28), ry + 20, (nxt - f) * (w - 28) - 12)
        d.circles(M + 14 + 0.8 * (w - 28), ry + 6, ["Keep", "Cut"], d=12, gap=8, size=9)
    d.end()


def checkin(d):
    W, M = d.W, d.M
    y = d.page("Weekly money check-in", "10 minutes, once a week. Tick and go.")
    w = W - 2 * M
    steps = ["Look at my bank balance (just look)", "Tick bills paid this week", "Update the bucket \"spent so far\"",
             "Check the 48-hour list", "Note any debt that dropped", "Move a little to Future (any amount)", ""]
    rh = 32
    gx = M + w - 5 * 34 - 10
    h = 60 + len(steps) * rh
    d.box(M, y, w, h, "Every week", fill="fill", field=False)
    for i in range(5):
        d.text(gx + i * 34 + 7, y + 14, f"W{i + 1}", 9, 600, "muted", "center")
    for r, s in enumerate(steps):
        ry = y + 46 + r * rh
        if s:
            d.text(M + 16, ry + 2, s, 10.5)
        else:
            d.line(M + 16, ry + 16, gx - M - 30)
        for i in range(5):
            d.check(gx + i * 34, ry + 2, 14)
    y += h + 16
    d.text(M, y, "How do I feel about money this week?", 11.5, 600)
    d.circles(M, y + 26, ["Calm", "Okay", "Worried", "Avoiding it"])
    y += 60
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "One money win (any size)", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "Bills due next week", fill="lav")
    d.end()


PAGES = (start_here, money_map, bills, debt, no_spend, pause, checkin)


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
    """Payhip images (1000x1250) + 4 Pinterest pins (1000x1500) from the Letter color PDF."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("clipboard", hd[1], "ADHD Budget Planner Printable", "Four buckets · one number each", m.SAGE),
        "2-debt": m.scene_card("fridge", hd[3], "Color in your debt payoff", "One block every 10% paid off", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[2], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-pause": m.scene_card("hand", hd[5], "Stop impulse buys", "The 48-hour list + subscription check", m.SAGE),
        "5-inside": m.inside(pg[1:], ["Money map", "Bill tracker", "Debt payoff", "No-spend", "48-hour list", "Check-in"]),
        "6-formats": m.features([
            ("Undated", "Start any month. Skip weeks without guilt."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for printing every month."),
            ("No spreadsheets", "One number per bucket, one tick per bill."),
        ], "Print it or use it on your iPad", sheets=(pg[1], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[3])),
        "pin-1": m.scene_card("clipboard", hd[1], "ADHD Budget Planner", "Four buckets. One number each.", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("fridge", hd[3], "Debt Payoff Tracker Printable", "Color one block every 10% paid", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("pin-desk", hd[4], "No Spend Month Tracker", "Tick each day. Count what you kept.", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("hand", hd[5], "Stop Impulse Spending", "The 48-hour list for ADHD brains", m.SAGE, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
