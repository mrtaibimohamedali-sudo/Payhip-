"""Write a product's pin rotation file and add it to the Payhip copy kit.
    python products/kit.py p006     (reads products/out/p006/kit.json, description.html, download.html)
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
RAW = "https://raw.githubusercontent.com/mrtaibimohamedali-sudo/Payhip-/main/products/out/{}/images/{}.png"
BOARD, ACCOUNT = "286612032475065206", "scatteredtosortedshop"
NOTE = "Post 2 pins a day, in order. After the last one, start again at 1. Never mention a sale or a price: pins stay up long after a sale ends."


def pins_file(pid, k):
    imgs = [p["image"] for p in k["pins"]]
    data = {"product": k["pin_product"], "link": "", "board_id": BOARD, "account": ACCOUNT, "note": NOTE,
            "images": {i: RAW.format(pid, i) for i in dict.fromkeys(imgs)},
            "pins": [{"n": n, **p} for n, p in enumerate(k["pins"], 1)]}
    for p in k["pins"]:  # never mention a price or sale on a pin
        assert not re.search(r"\$|sale|% off|discount", p["title"] + p["description"], re.I), p["title"]
    (ROOT / "pins" / f"{k['slug_pins']}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def row(lab, val, small=""):
    s = f"<small>{small}</small>" if small else ""
    return f'<div class="row"><div class="lab">{lab}{s}</div><div class="val plain">{html.escape(val)}</div><button>Copy</button></div>'


def copy_kit(pid, k):
    out = ROOT / "products" / "out" / pid
    n = k["n"]
    tags = "".join(f'<span class="tag"><span class="val plain">{html.escape(t)}</span><button>Copy</button></span>' for t in k["tags"])
    sec = (f'<section id="product-{n}"><h1>Product {n}</h1>\n<ol class="steps">\n'
           f'<li><b>Product tab</b>: name, price, description, images ({", ".join(k["images"])}), SEO.</li>\n'
           f'<li><b>Contents tab</b>: tap <b>Upload File</b> and add <code>{k["zip"]}</code>, then paste the download page text under it.</li>\n'
           f'<li>Marketplace category + tags, then publish and add it to the 30% sale.</li></ol>\n'
           + row("Product name", k["name"]) + row("Price", k["price"]) + "\n"
           f'<div class="row rich"><div class="lab">Description<small>Product tab</small></div><div class="val doc">{(out / "description.html").read_text().strip()}\n</div><button>Copy formatted</button></div>\n'
           f'<div class="row rich"><div class="lab">Download page<small>Contents tab, under the zip</small></div><div class="val doc">{(out / "download.html").read_text().strip()}</div><button>Copy formatted</button></div>\n'
           f'<div class="row"><div class="lab">Marketplace tags<small>one at a time</small></div><div class="tags">{tags}</div></div>\n'
           + row("SEO page title", k["seo_title"], "if shown") + row("URL slug", k["url_slug"], "if shown") + "\n</section>")
    p = ROOT / "store" / "copy-kit.html"
    s = p.read_text()
    s = re.sub(rf'<section id="product-{n}">.*?</section>', "", s, flags=re.S)  # rebuild = replace
    s = s.replace('<section id="product-', sec + '<section id="product-', 1)
    s = re.sub(r"<nav>.*?</nav>", "<nav>" + "".join(f'<a href="#product-{i}">Product {i}</a>'
               for i in sorted(map(int, set(re.findall(r'<section id="product-(\d+)"', s))), reverse=True)) + "</nav>", s, flags=re.S)
    p.write_text(s)


if __name__ == "__main__":
    pid = sys.argv[1]
    k = json.loads((ROOT / "products" / "out" / pid / "kit.json").read_text())
    pins_file(pid, k)
    copy_kit(pid, k)
    print("pins + copy kit updated for", pid)
