"""Post one pin per product per day to Tumblr (same images/texts as pins/*.json).
Env: TUMBLR_CONSUMER_KEY, TUMBLR_CONSUMER_SECRET, TUMBLR_TOKEN, TUMBLR_TOKEN_SECRET, TUMBLR_BLOG.
Usage: python tumblr.py [--dry-run] [--hour UTC_HOUR]. 10 posts a day: 5 runs (13,15,17,19,21 UTC) x 2 posts.
Stateless rotation: post number k of the day-count goes to product k % P, pin (k // P) % len(pins)."""
import glob, json, os, re, sys
from datetime import date

PER_DAY, PER_RUN, FIRST_HOUR = 10, 2, 13

def build(d, k, P):
    p = d["pins"][(k // P) % len(d["pins"])]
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
    base = (date.today() - date(2026, 1, 1)).days * PER_DAY + min(max(hour - FIRST_HOUR, 0) // 2, PER_DAY // PER_RUN - 1) * PER_RUN
    posts = [build(prods[k % len(prods)], k, len(prods)) for k in range(base, base + PER_RUN)]
    if "--dry-run" in sys.argv:
        print(json.dumps(posts, indent=1)); sys.exit()
    from requests_oauthlib import OAuth1Session
    e = os.environ
    s = OAuth1Session(e["TUMBLR_CONSUMER_KEY"], e["TUMBLR_CONSUMER_SECRET"], e["TUMBLR_TOKEN"], e["TUMBLR_TOKEN_SECRET"])
    for b in posts:
        r = s.post(f"https://api.tumblr.com/v2/blog/{e['TUMBLR_BLOG']}/posts", json=b)
        print(r.status_code, r.text[:200])
        r.raise_for_status()
