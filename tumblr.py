"""Post one pin per product per day to Tumblr (same images/texts as pins/*.json).
Env: TUMBLR_CONSUMER_KEY, TUMBLR_CONSUMER_SECRET, TUMBLR_TOKEN, TUMBLR_TOKEN_SECRET, TUMBLR_BLOG.
Usage: python tumblr.py [--dry-run]. Rotation is stateless: pin index = days since 2026-01-01 mod number of pins."""
import glob, json, os, re, sys
from datetime import date

def build(f, today):
    d = json.load(open(f, encoding="utf-8"))
    if not d.get("link"):  # product not live on Payhip yet
        return None
    p = d["pins"][(today - date(2026, 1, 1)).days % len(d["pins"])]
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
    posts = [b for f in sorted(glob.glob("pins/*.json")) if (b := build(f, date.today()))]
    if "--dry-run" in sys.argv:
        print(json.dumps(posts, indent=1)); sys.exit()
    from requests_oauthlib import OAuth1Session
    e = os.environ
    s = OAuth1Session(e["TUMBLR_CONSUMER_KEY"], e["TUMBLR_CONSUMER_SECRET"], e["TUMBLR_TOKEN"], e["TUMBLR_TOKEN_SECRET"])
    for b in posts:
        r = s.post(f"https://api.tumblr.com/v2/blog/{e['TUMBLR_BLOG']}/posts", json=b)
        print(r.status_code, r.text[:200])
        r.raise_for_status()
