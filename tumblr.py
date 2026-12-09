"""Post one pin per product per day to Tumblr (same images/texts as pins/*.json).
Env: TUMBLR_CONSUMER_KEY, TUMBLR_CONSUMER_SECRET, TUMBLR_TOKEN, TUMBLR_TOKEN_SECRET, TUMBLR_BLOG.
Usage: python tumblr.py [--dry-run] [--hour UTC_HOUR]. 2 posts a day per live product, spread over 5 runs (13,15,17,19,21 UTC).
Stateless rotation: the day's posts k = 0..2P-1 go to product k % P, pin (2*day + k // P); run r posts the k with k % 5 == r."""
import glob, json, os, re, sys
from datetime import date

PER_PRODUCT, RUNS, FIRST_HOUR = 2, 5, 13

def plan(prods, day, run):
    """[(product, pin index)] for one run: every product gets PER_PRODUCT posts a day, next pins each day."""
    P = len(prods)
    return [(prods[k % P], (PER_PRODUCT * day + k // P) % len(prods[k % P]["pins"]))
            for k in range(PER_PRODUCT * P) if k % RUNS == run]

def build(d, i):
    p = d["pins"][i]
    text = re.sub(r"\s*#\w+", "", p["description"]).strip()
    tags = re.findall(r"#(\w+)", p["description"]) + ["adhd planner", "printable planner"]
    cta = " Get it here: " + d["link"]
    blocks = [
        {"type": "image", "media": [{"url": d["images"][p["image"]]}], "alt_text": p["alt"]},
        {"type": "text", "subtype": "heading1", "text": p["title"]},
        {"type": "text", "text": text + cta,
         "formatting": [{"type": "link", "start": len(text) + len(" Get it here: "),
                         "end": len(text + cta), "url": d["link"]}]},
    ]
    return {"content": blocks, "tags": ",".join(dict.fromkeys(tags)), "state": "published"}

if __name__ == "__main__":
    hour = int(sys.argv[sys.argv.index("--hour") + 1]) if "--hour" in sys.argv else FIRST_HOUR
    prods = [d for f in sorted(glob.glob("pins/*.json")) if (d := json.load(open(f, encoding="utf-8"))).get("link")]
    run = min(max(hour - FIRST_HOUR, 0) // 2, RUNS - 1)
    posts = [build(d, i) for d, i in plan(prods, (date.today() - date(2026, 1, 1)).days, run)]
    if "--dry-run" in sys.argv:
        print(json.dumps(posts, indent=1)); sys.exit()
    from requests_oauthlib import OAuth1Session
    e = os.environ
    s = OAuth1Session(e["TUMBLR_CONSUMER_KEY"], e["TUMBLR_CONSUMER_SECRET"], e["TUMBLR_TOKEN"], e["TUMBLR_TOKEN_SECRET"])
    for b in posts:
        r = s.post(f"https://api.tumblr.com/v2/blog/{e['TUMBLR_BLOG']}/posts", json=b)
        print(r.status_code, r.text[:200])
        r.raise_for_status()
