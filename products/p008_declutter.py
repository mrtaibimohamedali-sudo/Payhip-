"""Product #8: ADHD Declutter Planner (30 day declutter challenge + decluttering checklist by room).
Builds 4 PDFs: Letter/A4 x color/low-ink.   python products/p008_declutter.py
"""
import zipfile
from pathlib import Path

from engine import Doc
from p002_cleaning import ticklist
from p007_kids import pic

OUT = Path(__file__).parent / "out" / "p008"
NAME = "ADHD-Declutter-Planner"

CHALLENGE = ["Expired food", "Junk drawer", "Lonely socks", "Extra mugs", "Unused bathroom stuff",
             "Old medicine (safely)", "The mail pile", "Lids without boxes", "Clothes that don't fit", "Shoes",
             "Bags and purses", "Old chargers + cables", "Kitchen gadgets", "Towels + sheets", "Books",
             "Toys (with kids)", "The car", "Under the bed", "Nightstand", "Makeup + skincare",
             "Cleaning supplies", "Spices", "Paperwork (shred)", "Hobby supplies", "Entryway",
             "100 phone photos", "Unsubscribe 10 emails", "Coats + jackets", "Your biggest pile", "Drop off donations"]
ROOMS = {
    "Kitchen": ("🍽️", ["Counters: only daily items", "Expired food + spices", "Mugs + glasses", "Tupperware + lids",
                       "Gadgets I never use", "Under the sink", "Junk drawer", "Fridge door"]),
    "Bathroom": ("🛁", ["Old products + samples", "Expired medicine", "Towels", "Makeup + skincare",
                        "Hair tools", "Under the sink", "Shower shelf", "Cabinet / mirror"]),
    "Bedroom": ("🛏️", ["Nightstand", "Under the bed", "Dresser top", "The chair pile",
                       "Bedding + spare sheets", "Books + magazines", "Chargers + cables", "Decor I don't love"]),
    "Closet": ("👕", ["Doesn't fit", "Haven't worn in a year", "Worn out or stained", "Shoes",
                      "Bags + purses", "Socks + underwear", "Coats + jackets", "Hangers"]),
    "Living room": ("🛋️", ["Coffee table", "Remotes + cables", "Throws + pillows", "Books + DVDs",
                           "Shelves + decor", "Games", "Under the sofa", "Plants (dead ones)"]),
    "Kids + toys": ("🧸", ["Broken toys", "Missing pieces", "Outgrown clothes", "Art + school papers",
                           "Books outgrown", "Bath toys", "Party favors", "Duplicates"]),
    "Paper + entry": ("📬", ["Mail pile", "Old receipts", "Manuals (they're online)", "Keys + key hooks",
                             "Shoes by the door", "Bags by the door", "Coupons + flyers", "Shred pile"]),
    "Digital": ("📱", ["Phone photos", "Screenshots", "Apps I don't use", "Email newsletters",
                       "Downloads folder", "Desktop icons", "Subscriptions I pay for", "Old group chats"]),
}


def start_here(d):
    y = d.page("Start here", "Declutter in 15-minute bites. No weekend marathons, no guilt.")
    M, w = d.M, d.W - 2 * d.M
    steps = [
        ("1. Print it or use it on your iPad", "Letter (US) or A4. Print at \"Actual size\" or \"100%\". "
         "Low-ink file for everyday copies. On an iPad, open the PDF in GoodNotes or Notability."),
        ("2. Grab 3 bags: keep, donate, toss", "And one Maybe box. That's all the gear you need."),
        ("3. Stuck on an item? Use the flowchart", "Three questions, ten seconds. No more holding things for 5 minutes."),
        ("4. Do the 30-day challenge", "One tiny area a day, 15 minutes max. Skipped a day? Just do today's."),
        ("5. Then go room by room", "Tick each spot on the decluttering checklist. Color the room on the progress map."),
        ("6. Get it out of the house", "Donate and sell lists, with a drop-off date. Bags in the car don't count."),
    ]
    for head, body in steps:
        d.text(M, y, head, 14, 600, "accent")
        y = d.wrap(M, y + 24, w, body, 11.5) + 12
    d.box(M, y + 4, w, 70, "What's inside", fill="fill", field=False)
    d.text(M + 14, y + 42, "Flowchart · 30-day challenge · 8 room checklists · 15-min sessions · Maybe box · Donate/sell · Hotspots · Progress map", 8.2)
    y += 90
    d.box(M, y, w, d.H - 70 - y, "Make it easier", fill="warm", field=False)
    tips = ["Set a timer. Stop when it rings, even mid-drawer.",
            "Start with trash: easy wins first, hard choices later.",
            "Sentimental stuff last. Your decision muscles need practice."]
    for i, tip in enumerate(tips):
        d.check(M + 16, y + 44 + i * 28)
        d.text(M + 42, y + 45 + i * 28, tip, 10.5)
    d.end()


def flowchart(d):
    W, M = d.W, d.M
    y = d.page("Keep, donate or toss?", "Stuck holding something? Answer 3 questions. Ten seconds.")
    w = W - 2 * M
    c = d.c
    qw, qh, aw = w * 0.56, 62, w * 0.34
    qs = [("Is it broken, expired or trash?", "Toss", "warm"),
          ("Did I use it in the last year?", "Donate", "lav"),
          ("Would I buy it again today?", "Donate", "lav")]
    for i, (q, ans, fill) in enumerate(qs):
        qy = y + i * (qh + 44)
        d.box(M, qy, qw, qh, None, fill="fill", field=False, r=14)
        d.text(M + qw / 2, qy + qh / 2 - 9, q, 12.5, 600, "ink", "center")
        ax = M + w - aw
        d.box(ax, qy + 6, aw, qh - 12, None, fill=fill, field=False, r=24)
        d.text(ax + aw / 2, qy + qh / 2 - 9, ans, 14, 700, "accent", "center")
        c.setStrokeColor(d.t["accent"]); c.setLineWidth(2)
        c.line(M + qw + 6, d.Y(qy + qh / 2), ax - 8, d.Y(qy + qh / 2))
        c.line(ax - 14, d.Y(qy + qh / 2 - 5), ax - 8, d.Y(qy + qh / 2)); c.line(ax - 14, d.Y(qy + qh / 2 + 5), ax - 8, d.Y(qy + qh / 2))
        d.text(M + qw + 18, qy + qh / 2 - 22, "Yes" if i == 0 else "No", 9.5, 700, "muted")
        c.line(M + qw / 2, d.Y(qy + qh + 4), M + qw / 2, d.Y(qy + qh + 40))
        d.text(M + qw / 2 + 8, qy + qh + 14, "No" if i == 0 else "Yes", 9.5, 700, "muted")
    ky = y + 3 * (qh + 44)
    d.box(M, ky, qw, qh, None, fill="warm", field=False, r=24)
    d.text(M + qw / 2, ky + qh / 2 - 10, "Keep it. Give it a home.", 14, 700, "accent", "center")
    d.box(M + w - aw, ky + 6, aw, qh - 12, None, fill="fill", field=False, r=24)
    d.text(M + w - aw / 2, ky + qh / 2 - 15, "Still unsure?", 10, 600, "ink", "center")
    d.text(M + w - aw / 2, ky + qh / 2 + 1, "Maybe box, 30 days", 10, 700, "accent", "center")
    y = ky + qh + 20
    d.box(M, y, w, d.H - 70 - y, "Things I keep getting stuck on", fill="lav", hint="Write them here and decide them all on one calm day")
    d.end()


def challenge(d):
    W, M = d.W, d.M
    y = d.page("30 day declutter challenge", "One small area a day. 15 minutes max. Tick it, done.")
    w = W - 2 * M
    cols, rows, gap = 5, 6, 8
    cw = (w - (cols - 1) * gap) / cols
    ch = (d.H - 70 - y - 40 - (rows - 1) * gap) / rows
    for i, task in enumerate(CHALLENGE):
        r, k = divmod(i, cols)
        x, cy = M + k * (cw + gap), y + r * (ch + gap)
        d.box(x, cy, cw, ch, None, fill=("fill", "lav", "warm")[(r + k) % 3] if i != 29 else "warm", field=False, r=10)
        d.text(x + 10, cy + 8, f"Day {i + 1}", 9, 700, "accent")
        d.check(x + cw - 24, cy + 8, 14)
        d.wrap(x + 10, cy + 28, cw - 20, task, 10, 600)
    y += rows * (ch + gap) + 6
    d.text(M, y, "Start date", 10, 600, "muted")
    d.line(M + 66, y + 14, 110)
    d.text(M + 200, y, "Bags out this month", 10, 600, "muted")
    d.line(M + 330, y + 14, w - 330)
    d.text(M, y + 22, "Missed a day? Skip it, don't double up.", 9, 400, "muted")
    d.end()


def room_page(d, names):
    W, M = d.W, d.M
    y = d.page("Decluttering checklist by room", "Tick each spot when it's done. 15 minutes a spot.")
    w = W - 2 * M
    bh = (d.H - 70 - y - 16) / 2
    for i, nm in enumerate(names):
        e, items = ROOMS[nm]
        by = y + i * (bh + 16)
        d.box(M, by, w, bh, None, fill="fill" if i == 0 else "lav", field=False)
        pic(d, e, M + 14, by + 12, 34)
        d.text(M + 58, by + 18, nm, 16, 700, "accent")
        cw = (w - 40) / 2
        ticklist(d, M + 18, by + 60, cw, items[:4] + [""], gap=(bh - 76) / 5)
        ticklist(d, M + 26 + cw, by + 60, cw, items[4:] + [""], gap=(bh - 76) / 5)
    d.end()


def sessions(d):
    W, M = d.W, d.M
    y = d.page("15-minute declutter sessions", "Set a timer. Stop when it rings. Count the bags.")
    w = W - 2 * M
    c = d.c
    cols = [("Date", 0.14), ("Spot", 0.40), ("Keep", 0.10), ("Donate", 0.12), ("Toss", 0.10), ("Felt", 0.14)]
    x = M
    for lab, f in cols:
        d.text(x + 6, y, lab, 9, 600, "muted")
        x += w * f
    y += 20
    rh = 34
    rows = 14
    for r in range(rows):
        ry = y + r * rh
        if r % 2 == 0 and d.t["fill"]:
            c.setFillColor(d.t["fill"]); c.roundRect(M, d.Y(ry + rh - 3), w, rh - 3, 6, stroke=0, fill=1)
        x = M
        for lab, f in cols:
            d.line(x + 6, ry + 22, w * f - 12)
            x += w * f
    y += rows * rh + 12
    cw = (w - 16) / 2
    d.box(M, y, cw, d.H - 70 - y, "Best spot to start next time", fill="warm")
    d.box(M + cw + 16, y, cw, d.H - 70 - y, "Music / podcast that helps", fill="lav")
    d.end()


def maybe(d):
    W, M = d.W, d.M
    y = d.page("Maybe box", "Can't decide? Box it, date it. Not missed in 30 days? It goes.")
    w = W - 2 * M
    d.text(M, y, "Item", 9, 600, "muted")
    d.text(M + w * 0.55, y, "Boxed on", 9, 600, "muted")
    d.text(M + w * 0.75, y, "Open by", 9, 600, "muted")
    d.text(M + w - 40, y, "Gone", 9, 600, "muted")
    y += 20
    for r in range(12):
        ry = y + r * 30
        d.line(M, ry + 18, w * 0.52)
        d.line(M + w * 0.55, ry + 18, w * 0.17)
        d.line(M + w * 0.75, ry + 18, w * 0.17)
        d.check(M + w - 34, ry + 4, 15)
    y += 12 * 30 + 14
    d.box(M, y, w, 70, "Box open date (30 days from today)", fill="warm", multiline=False)
    y += 86
    d.box(M, y, w, d.H - 70 - y, "Sentimental things: keep the best one, photo the rest", fill="lav", hint="Write what you photographed so you know it's saved")
    d.end()


def donate_sell(d):
    W, M = d.W, d.M
    y = d.page("Donate + sell tracker", "Out of the house, not in the car trunk.")
    w = W - 2 * M
    c = d.c
    d.text(M, y, "Donate", 13, 700, "accent")
    d.text(M + w * 0.55, y + 2, "Where", 9, 600, "muted")
    d.text(M + w - 70, y + 2, "Dropped", 9, 600, "muted")
    y += 24
    for r in range(8):
        ry = y + r * 28
        d.line(M, ry + 18, w * 0.52)
        d.line(M + w * 0.55, ry + 18, w * 0.3)
        d.check(M + w - 50, ry + 4, 15)
    y += 8 * 28 + 18
    d.text(M, y, "Sell", 13, 700, "accent")
    for lab, fx in (("Where listed", 0.45), ("Price", 0.68), ("Sell by", 0.8)):
        d.text(M + w * fx, y + 2, lab, 9, 600, "muted")
    d.text(M + w - 40, y + 2, "Sold", 9, 600, "muted")
    y += 24
    for r in range(8):
        ry = y + r * 28
        d.line(M, ry + 18, w * 0.42)
        d.line(M + w * 0.45, ry + 18, w * 0.2)
        d.line(M + w * 0.68, ry + 18, w * 0.1)
        d.line(M + w * 0.8, ry + 18, w * 0.1)
        d.check(M + w - 34, ry + 4, 15)
    y += 8 * 28 + 14
    d.box(M, y, w, d.H - 70 - y, "Not sold by the sell-by date? Donate it. Money made:", fill="warm", multiline=False)
    d.end()


def hotspots(d):
    W, M = d.W, d.M
    y = d.page("Clutter hotspots", "Piles grow where things have no home. Find the spot, give it a home.")
    w = W - 2 * M
    c = d.c
    cols = [("Hotspot (chair, counter, floor...)", 0.32), ("What piles up", 0.30), ("Its new home", 0.38)]
    x = M
    for lab, f in cols:
        d.text(x + 6, y, lab, 9, 600, "muted")
        x += w * f
    y += 20
    rh = 44
    for r in range(8):
        ry = y + r * rh
        if r % 2 == 0 and d.t["lav"]:
            c.setFillColor(d.t["lav"]); c.roundRect(M, d.Y(ry + rh - 4), w, rh - 4, 8, stroke=0, fill=1)
        x = M
        for lab, f in cols:
            d.line(x + 8, ry + 28, w * f - 16)
            x += w * f
    y += 8 * rh + 12
    d.box(M, y, w, 64, "The one-touch rule", fill="fill", field=False)
    d.text(M + 14, y + 38, "Put it in its home the first time you touch it. Not \"for now\" on the chair.", 10.5)
    y += 78
    d.box(M, y, w, d.H - 70 - y, "Landing zone plan (keys, bag, mail, shoes)", fill="warm")
    d.end()


def progress(d):
    W, M = d.W, d.M
    y = d.page("Progress map", "Color a room when it's done. Watch your home get lighter.")
    w = W - 2 * M
    names = list(ROOMS)
    cols, gap = 4, 10
    cw = (w - (cols - 1) * gap) / cols
    ch = 130
    for i, nm in enumerate(names):
        r, k = divmod(i, cols)
        x, cy = M + k * (cw + gap), y + r * (ch + gap)
        d.box(x, cy, cw, ch, None, field=False, r=12)
        pic(d, ROOMS[nm][0], x + cw / 2 - 24, cy + 14, 48)
        d.text(x + cw / 2, cy + 72, nm, 11, 700, "accent", "center")
        d.circles(x + 12, cy + 100, ["½", "Done"], size=9, gap=10)
    y += 2 * (ch + gap) + 10
    cw2 = (w - 16) / 2
    d.box(M, y, cw2, 170, "Before: how it felt", fill="lav")
    d.box(M + cw2 + 16, y, cw2, 170, "After: how it feels", fill="fill")
    y += 186
    d.box(M, y, w, d.H - 70 - y, "My reward when every room is colored", fill="warm", multiline=False)
    d.end()


PAGES = (start_here, flowchart, challenge,
         lambda d: room_page(d, ["Kitchen", "Bathroom"]), lambda d: room_page(d, ["Bedroom", "Closet"]),
         lambda d: room_page(d, ["Living room", "Kids + toys"]), lambda d: room_page(d, ["Paper + entry", "Digital"]),
         sessions, maybe, donate_sell, hotspots, progress)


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
    """Payhip images (1000x1250) + 14 Pinterest pins (1000x1500). Scenes chosen so no clip or magnet covers a title."""
    import mockups as m
    pdf = OUT / f"{NAME}-Letter-Color.pdf"
    pg, hd = m.pages(pdf), m.pages(pdf, dpi=200)
    img = OUT / "images"
    img.mkdir(exist_ok=True)
    PIN, FOOT = (1000, 1500), "Instant download  ·  Scattered to Sorted"
    shots = {
        "1-cover": m.scene_card("pin-desk", hd[2], "ADHD Declutter Planner", "30 day challenge · checklist by room", m.SAGE),
        "2-flowchart": m.scene_card("hand", hd[1], "Keep, donate or toss?", "Decide in 10 seconds, not 5 minutes", m.CREAM),
        "3-ipad": m.scene_card("ipad", hd[3], "Print it or use it on your iPad", "GoodNotes · Notability · fillable PDF", m.LAV),
        "4-rooms": m.scene_card("hand", hd[4], "8 rooms, 64 spots to tick", "Kitchen to closet to your phone", m.SAGE),
        "5-inside": m.inside(pg[1:7], ["Flowchart", "30-day challenge", "Kitchen + bath", "Bedroom + closet", "Living + kids", "Paper + digital"]),
        "6-formats": m.features([
            ("15 minutes at a time", "No weekend marathons. Stop when the timer rings."),
            ("Print or iPad", "Letter + A4 PDFs. Works in GoodNotes and Notability. Fillable on a computer."),
            ("Color + low-ink", "A low-ink version for your home printer."),
            ("No decision freeze", "A 3-question flowchart and a Maybe box for the hard ones."),
        ], "Made for ADHD brains", sheets=(pg[2], m.pages(OUT / f"{NAME}-Letter-Low-Ink.pdf")[1])),
        "pin-1": m.scene_card("pin-desk", hd[2], "30 Day Declutter Challenge", "15 minutes a day, ADHD friendly", m.SAGE, PIN, FOOT),
        "pin-2": m.scene_card("hand", hd[3], "Decluttering Checklist by Room", "Kitchen and bathroom, spot by spot", m.CREAM, PIN, FOOT),
        "pin-3": m.scene_card("ipad", hd[1], "Keep, Donate or Toss?", "A 10-second decluttering flowchart", m.LAV, PIN, FOOT),
        "pin-4": m.scene_card("pin-desk", hd[4], "Closet Declutter Checklist", "What to let go, spot by spot", m.SAGE, PIN, FOOT),
        "pin-5": m.scene_card("hand", hd[6], "Digital Declutter Checklist", "Photos, apps, emails, subscriptions", m.CREAM, PIN, FOOT),
        "pin-6": m.scene_card("ipad", hd[2], "New Year Declutter Challenge", "One small spot a day for 30 days", m.LAV, PIN, FOOT),
        "pin-7": m.scene_card("pin-desk", hd[10], "Why Clutter Piles Up (ADHD)", "Find the hotspot, give it a home", m.SAGE, PIN, FOOT),
        "pin-8": m.scene_card("hand", hd[8], "Can't Decide What to Let Go?", "Use a Maybe box for 30 days", m.CREAM, PIN, FOOT),
        "pin-9": m.scene_card("ipad", hd[7], "How to Declutter with ADHD", "15-minute sessions, count the bags", m.LAV, PIN, FOOT),
        "pin-10": m.scene_card("pin-desk", hd[5], "Kids Toy Declutter Checklist", "Broken, outgrown, missing pieces", m.SAGE, PIN, FOOT),
        "pin-11": m.scene_card("hand", hd[9], "Donate and Sell Tracker", "Out of the house, not in the trunk", m.CREAM, PIN, FOOT),
        "pin-12": m.scene_card("ipad", hd[11], "Declutter Progress Map", "Color each room when it's done", m.LAV, PIN, FOOT),
        "pin-13": m.scene_card("pin-desk", hd[3], "Kitchen Declutter Checklist", "Counters, mugs, lids, gadgets", m.CREAM, PIN, FOOT),
        "pin-14": m.scene_card("hand", hd[2], "Decluttering for Beginners", "Start with trash, finish with photos", m.SAGE, PIN, FOOT),
    }
    for name, im in shots.items():
        im.save(img / f"{name}.png", optimize=True)
    return img


if __name__ == "__main__":
    for f in build():
        print(f)
    print(listing_images())
