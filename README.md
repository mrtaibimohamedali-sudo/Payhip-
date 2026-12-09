# Payhip-

Find digital-product niches that can sell in the first days after you publish them, then push each product on Pinterest with SEO pins.

## Workflow

```
seeds.txt --niche.py--> niches.csv --(you build the product, list it on Payhip)--> products.csv --pins.py--> pins_<account>.csv --> Pinterest bulk upload
```

### 1. Find niches
```
pip install -r requirements.txt
python niche.py seeds.txt -o niches.csv --top 30
```
Each seed is expanded into long-tail phrases with Google autocomplete, then the best 30 are scored 0-100:

| Signal | Source | Why it matters for fast sales |
|---|---|---|
| demand | Google autocomplete | people really type this phrase |
| momentum | Google Trends, last 4 weeks vs 12 before | rising right now |
| season_lift | Google Trends, same 6 weeks in past years | a yearly peak is starting (Pinterest users plan 1-2 months ahead) |
| etsy_listings | Etsy Open API (optional) | few listings = you can rank in days |
| intent | buyer words (printable, template...) | searchers want to buy, not read |

Optional keys (environment variables):
- `ETSY_API_KEY`: free key from https://www.etsy.com/developers. Without it, supply is neutral.
- `PINTEREST_TOKEN` + `--pinterest`: adds Pinterest's top growing searches as seeds. The Trends API is only open to approved business apps.

Google Trends rate-limits hard. If you see `trends failed`, wait and rerun, or lower `--top`.

How to pick: score above about 65, `momentum` ≥ 1 or `season_lift` ≥ 1.2, and fewer Etsy listings than similar phrases.

### 2. Make the pins
Fill `products.csv` (see `products.example.csv`). Put the niche's `keyword` and `related` phrases in `keywords`, and give each product 3-10 different pin images.
```
python pins.py products.csv --accounts shop_main,shop_planners --per-day 5 --start 2027-01-02
```
Upload each `pins_<account>.csv` from that account: Create > Create Pin > Bulk create (200 rows max per file).

Every pin variant goes to a single account, with its own title, description and hashtags, and posts are spread over the days.

### Tests
```
python test_system.py
```
