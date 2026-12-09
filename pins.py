"""Turn Payhip products into SEO Pinterest pins, one bulk-upload CSV per Pinterest account.

products.csv columns:
  name        product name, e.g. "Budget Planner 2027"
  link        your Payhip product URL
  images      pin image URLs, separated by |  (one pin variant per image)
  board       Pinterest board name the pins go to
  keywords    SEO phrases separated by | (copy the "keyword" + "related" columns from niches.csv)

Each pin variant goes to exactly ONE account (no duplicate pins across accounts) and the
pins are spread over days, so accounts don't post the same thing at the same time.

Usage:
  python pins.py products.csv --accounts shop_main,shop_planners,shop_art --per-day 5 --start 2027-01-02
Upload each pins_<account>.csv in Pinterest: Create > Create Pin > Bulk create (max 200 rows per file).
"""
import argparse, csv, itertools
from datetime import date, datetime, timedelta

TITLE_MAX, DESC_MAX, ROWS_MAX = 100, 500, 200
TITLES = ["{k1} | {name}", "{name} - {k1}", "{k1} - Instant Download", "{k2} | {name}"]
DESCS = [
    "{K1}: {name} is an instant digital download you can use today. Perfect if you're looking for {k2} or {k3}. "
    "Download from Payhip, print or use digitally, done in minutes.",
    "Looking for {k2}? {name} makes it simple. {K1} you get instantly after purchase, ready to use. "
    "Great for {k3}. Save this pin for later!",
]
TIMES = ["09:00:00", "13:00:00", "20:00:00", "11:00:00", "17:00:00", "22:00:00"]  # spread posting hours


def cut(text, n):
    """Trim to n chars on a word boundary."""
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0].rstrip(" |-,:")


def tag(phrase):
    return "#" + "".join(w.capitalize() for w in phrase.split() if w.isalnum())


def variants(p):
    kws = [k.strip() for k in p["keywords"].split("|") if k.strip()] or [p["name"]]
    imgs = [u.strip() for u in p["images"].split("|") if u.strip()]
    for n, img in enumerate(imgs):
        k = [kws[(n + j) % len(kws)] for j in range(3)]  # rotate keywords so every variant is different
        fill = dict(name=p["name"], k1=k[0].title(), k2=k[1], k3=k[2], K1=k[0].capitalize())
        tags = " ".join(dict.fromkeys(tag(x) for x in k))
        desc = cut(DESCS[n % len(DESCS)].format(**fill), DESC_MAX - len(tags) - 1) + " " + tags
        yield {"Title": cut(TITLES[n % len(TITLES)].format(**fill), TITLE_MAX), "Media URL": img,
               "Pinterest board": p["board"], "Thumbnail": "", "Description": desc, "Link": p["link"],
               "Keywords": ", ".join(kws[:10])}


def schedule(pins, accounts, per_day, start, per_link=2):
    """Round-robin pins over accounts; each account posts at most per_day pins a day and at most
    per_link pins of the same product link a day (same URL many times a day gets flagged as spam)."""
    plan = {a: [] for a in accounts}
    used = {}  # (account, day) -> [links posted that day]
    for pin, acc in zip(pins, itertools.cycle(accounts)):
        day = 0
        while len(used.get((acc, day), [])) >= per_day or used.get((acc, day), []).count(pin["Link"]) >= per_link:
            day += 1
        slot = used.setdefault((acc, day), [])
        slot.append(pin["Link"])
        plan[acc].append({**pin, "Publish date": f"{(start + timedelta(days=day)).isoformat()}T{TIMES[(len(slot) - 1) % len(TIMES)]}"})
    for rows in plan.values():
        rows.sort(key=lambda r: r["Publish date"])
    return plan


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("products")
    ap.add_argument("--accounts", required=True, help="comma-separated account names")
    ap.add_argument("--per-day", type=int, default=5)
    ap.add_argument("--per-link", type=int, default=2, help="max pins of one product per account per day")
    ap.add_argument("--start", default=(date.today() + timedelta(days=1)).isoformat())
    a = ap.parse_args()

    with open(a.products, encoding="utf-8") as f:
        pins = [v for p in csv.DictReader(f) for v in variants(p)]
    plan = schedule(pins, a.accounts.split(","), a.per_day, datetime.strptime(a.start, "%Y-%m-%d").date(), a.per_link)
    for acc, rows in plan.items():
        for part in range(0, max(len(rows), 1), ROWS_MAX):
            name = f"pins_{acc}.csv" if part == 0 else f"pins_{acc}_{part // ROWS_MAX + 1}.csv"
            with open(name, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=["Title", "Media URL", "Pinterest board", "Thumbnail",
                                                  "Description", "Link", "Publish date", "Keywords"])
                w.writeheader()
                w.writerows(rows[part:part + ROWS_MAX])
            print(f"{name}: {len(rows[part:part + ROWS_MAX])} pins")


if __name__ == "__main__":
    main()
