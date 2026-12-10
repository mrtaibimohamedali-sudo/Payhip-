"""Find digital-product niches likely to sell in the first days after publishing.

Signals, per keyword:
  demand    - Google autocomplete: does the long-tail phrase still get completions (people type it)
  momentum  - Google Trends: last 4 weeks vs the 12 weeks before (rising now?)
  season    - Google Trends 5y: is the next 6 weeks a yearly peak for this keyword? (Pinterest users plan ahead)
  supply    - Etsy official API: number of active listings (less = easier to rank fast). Optional, needs ETSY_API_KEY
  intent    - phrase contains a buyer word (printable, template, planner...)

Usage:
  python niche.py seeds.txt -o niches.csv [--top 30] [--pinterest]
"""
import argparse, csv, math, os, statistics, string, sys, time
from datetime import date, timedelta

import requests
from concurrent.futures import ThreadPoolExecutor

BUYER_WORDS = ("printable", "template", "planner", "tracker", "checklist", "worksheet", "bundle",
               "editable", "canva", "svg", "png", "clipart", "kit", "journal", "workbook", "guide",
               "coloring", "invitation", "calendar", "sticker", "notion", "spreadsheet", "pdf", "digital")
# searchers who won't pay, or aren't looking for a product
NOT_BUYERS = ("free", "reddit", " app", "meaning", "how to", "what is", "near me", "amazon", "walmart",
              "target", "dollar tree", "staples", "michaels", "hobby lobby", "costco", "ideas")
UA = {"User-Agent": "Mozilla/5.0"}


def google_suggest(q):
    r = requests.get("https://suggestqueries.google.com/complete/search",
                     params={"client": "firefox", "q": q, "hl": "en", "gl": "us"}, headers=UA, timeout=15)
    r.raise_for_status()
    return r.json()[1]


def expand(seed, suggest=google_suggest):
    """Alphabet-soup expansion: 'seed', 'seed a' ... 'seed z' -> unique long-tail phrases."""
    out = []
    for suffix in [""] + [" " + c for c in string.ascii_lowercase]:
        try:
            for s in suggest(seed + suffix):
                if s not in out:
                    out.append(s)
        except Exception as e:  # one failed letter must not kill the run
            print(f"  suggest failed for {seed + suffix!r}: {e}", file=sys.stderr)
        time.sleep(0.3)
    return out


def trends(keywords):
    """{kw: (momentum_ratio, season_lift)} from Google Trends 5-year weekly data. Missing kw -> no data."""
    try:
        from trendspy import Trends
    except ImportError:
        print("  trendspy not installed: momentum/season neutral", file=sys.stderr)
        return {}
    tr, out = Trends(request_delay=4), {}
    for i in range(0, len(keywords), 5):  # Trends takes 5 terms per request
        batch = keywords[i:i + 5]
        for attempt in range(3):
            try:
                df = tr.interest_over_time(batch, timeframe="today 5-y", geo="US")
                break
            except Exception as e:
                print(f"  trends failed for {batch}: {e}, retrying in 60s", file=sys.stderr)
                time.sleep(60)
        else:
            continue
        if not hasattr(df.index, "date"):  # Trends sometimes answers with an empty table: no data for this batch
            print(f"  trends gave no data for {batch}", file=sys.stderr)
            continue
        for kw in batch:
            if kw in df:
                out[kw] = trend_signals(list(zip(df.index.date, df[kw].tolist())), date.today())
    return out


def trend_signals(series, today):
    """series: [(date, interest)] weekly. Returns (momentum, season_lift); None where data is too thin."""
    vals = [v for _, v in series]
    recent, before = vals[-4:], vals[-16:-4]
    momentum = statistics.mean(recent) / max(statistics.mean(before), 1) if before else None  # max: rising from 0
    # season: same 6-week window in previous years vs those years' average
    lifts = []
    for back in range(1, 5):
        start = today.replace(year=today.year - back)
        year = [v for d, v in series if start - timedelta(days=365) < d <= start]
        window = [v for d, v in series if start <= d < start + timedelta(weeks=6)]
        if year and window and statistics.mean(year):
            lifts.append(statistics.mean(window) / statistics.mean(year))
    return momentum, (statistics.mean(lifts) if lifts else None)


def etsy_count(keyword, key=os.environ.get("ETSY_API_KEY")):
    """Active Etsy listings for the phrase (official Open API v3). None without a key."""
    if not key:
        return None
    try:
        r = requests.get("https://openapi.etsy.com/v3/application/listings/active",
                         params={"keywords": keyword, "limit": 1}, headers={"x-api-key": key}, timeout=15)
        r.raise_for_status()
        return r.json()["count"]
    except Exception as e:
        print(f"  etsy failed for {keyword!r}: {e}", file=sys.stderr)
        return None


def pinterest_growing(token=os.environ.get("PINTEREST_TOKEN"), region="US"):
    """Top growing Pinterest searches (official API v5, needs an approved business app token)."""
    r = requests.get(f"https://api.pinterest.com/v5/trends/keywords/{region}/top/growing",
                     params={"limit": 50}, headers={"Authorization": f"Bearer {token}"}, timeout=15)
    r.raise_for_status()
    return [t["keyword"] for t in r.json().get("trends", [])]


def clamp(x):
    return max(0.0, min(1.0, x))


def score(demand, momentum, season, listings, keyword):
    """0-100. Unknown signals (None) count as neutral 0.5 so a missing source never zeroes a niche."""
    d = clamp(demand / 10)                                        # 0-10 autocomplete hits
    m = 0.5 if momentum is None else clamp((momentum - 0.5) / 1.5)  # 0.5x -> 0, 2x -> 1
    s = 0.5 if season is None else clamp((season - 0.8) / 0.8)      # 0.8x -> 0, 1.6x -> 1
    c = 0.5 if listings is None else clamp(math.log10(listings + 1) / 5)  # 100k listings -> fully saturated
    i = 1.0 if any(w in keyword.lower() for w in BUYER_WORDS) else 0.0
    return round(100 * (0.25 * d + 0.25 * m + 0.2 * s + 0.2 * (1 - c) + 0.1 * i), 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seeds", help="text file, one seed keyword per line")
    ap.add_argument("-o", "--out", default="niches.csv")
    ap.add_argument("--top", type=int, default=50, help="keywords to check on Trends/Etsy (slow sources)")
    ap.add_argument("--pinterest", action="store_true", help="add Pinterest growing searches as seeds")
    a = ap.parse_args()

    seeds = [l.strip() for l in open(a.seeds, encoding="utf-8") if l.strip() and not l.startswith("#")]
    if a.pinterest:
        seeds += pinterest_growing()

    def safe_suggest(q):
        try:
            return google_suggest(q)
        except Exception:
            return []

    by_seed = {}
    related = {}  # candidate -> its own suggestions (reused later as SEO keywords)
    with ThreadPoolExecutor(6) as pool:  # 6 parallel lookups: ~6x faster, still gentle on Google
        for seed in seeds:
            print(f"expanding {seed!r}", file=sys.stderr)
            by_seed[seed] = list(dict.fromkeys(expand(seed, suggest=safe_suggest)))
            new = [kw for kw in by_seed[seed] if kw not in related]
            related.update(zip(new, pool.map(safe_suggest, new)))

    # Google lists suggestions most-popular first, so expand() order is a popularity rank.
    # Take the best few per seed so one seed can't fill the whole shortlist.
    per_seed = max(1, a.top // len(seeds))
    shortlist = []
    for seed in seeds:
        picks = [kw for kw in by_seed[seed] if kw not in shortlist and len(related[kw]) >= 5
                 and not any(n in f" {kw.lower()}" for n in NOT_BUYERS)]
        shortlist += picks[:per_seed]
    tr = trends(shortlist)

    rows = []
    for kw in shortlist:
        momentum, season = tr.get(kw, (None, None))
        listings = etsy_count(kw)
        rows.append({"score": score(len(related[kw]), momentum, season, listings, kw), "keyword": kw,
                     "demand": len(related[kw]),
                     "momentum": None if momentum is None else round(momentum, 2),
                     "season_lift": None if season is None else round(season, 2),
                     "etsy_listings": listings, "related": " | ".join(related[kw])})
    if not rows:
        sys.exit("no keywords found: check your network / seeds")
    rows.sort(key=lambda r: r["score"], reverse=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} niches to {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
