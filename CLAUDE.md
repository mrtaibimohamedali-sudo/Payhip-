# Payhip-

This project is independent. It has nothing to do with the YouTube channel Brain Rush Quiz or its repo (brq). Do not mix them or mention that channel here.

## Product workflow (one product at a time)
Never plan a list of future products. Choose each next product only when it is time to make it:
1. Fresh research: run `niche.py` with seeds for what is trending now, plus web research (Pinterest trends, Etsy, upcoming events 4-8 weeks out).
2. Compare the top 3-5 candidates: demand, momentum, season timing, competition, fit with the store's niche and past results.
3. Pick ONE, write down the evidence, then design and build it.
4. Launch on Payhip, then pins (1 account, 5-10 pins/day, max 2 pins of one link per day, a fresh image per pin).
5. After 3-7 days record views, clicks and sales in `results.md`, and use them in the next pick.

Rule (decided 2026-12-09): every next product must be better than the one before it: upgraded SEO (title, tags, description keywords), upgraded research and planning, upgraded design, content and pins. Before building, review the last product and its results, write down what will be better this time, and log that in `results.md`.

## Pricing rules (decided 2026-12-09)
- Each product gets its own price: pick it from competitor prices (Etsy/Payhip) and how much is inside. No fixed store price.
- One store-wide sale: 30% off ALL products, as one Payhip coupon/sale covering every product, with an end date. When it ends, start a new one for all products. New products get added to the running sale.
- Keep the sale honest: the list price must be a real price the product sells at when no sale runs, and the sale must end (put an end date on the Payhip coupon). A permanent "sale" from a price never charged counts as a fake discount under US FTC and EU rules.
- Log every price and sale in `results.md`.

## Payhip listing
- Payhip has no image alt text and no meta description fields: leave them out of listings.
- Every listing gets a marketplace category and marketplace tags (shared store tags + product tags). Put them in `listing.md`. (Decided 2026-12-09: products #1-5 had none.)
- Copy kit (decided 2026-12-09): for every new product, add it to `store/copy-kit.html` and republish the artifact https://claude.ai/artifact/1ks81AiYytudLF3poVx5aY (slug 061fdebf-bc4b-4415-b2f6-2a20622e6201). Each field has a Copy button; the description (Product tab) and the download page text (Contents tab, under the zip) copy formatted, to paste into Payhip's beta content editor as normal text. Never paste HTML into the editor's Code block: buyers would see raw code.
- Each product folder keeps `description.html` (formatted description) next to `listing.md`.

## Pinterest + Tumblr (decided 2026-12-09)
- Every product: 2 Pinterest pins a day AND 2 Tumblr posts a day.
- Applies to every future product too. Launch checklist when the user sends the Payhip link:
  1. Put the link in `pins/<product>.json`, push to main (Tumblr picks it up by itself).
  2. Post pin 1 now (Windsor, pinterest_organic, create_pin).
  3. Create the product's scheduled task (2 pins a day) with the same prompt as the existing ones (e.g. "Pinterest: ADHD work planner pins (2/day)"): read the file from `main`, pin number = ((2*d + slot) mod N) + 1, double check counts ONLY this product's pin titles in the last 5 hours. Pick two New York times not used by another product.
  4. Create a stats reminder 3 days later, log links, pin 1 and times in `results.md`.
- Tumblr: `tumblr.py` (GitHub Action, 5 runs a day) gives every product with a link in `pins/*.json` 2 posts a day automatically. A new product joins once its link is filled.
- Every product: 2 pins a day, from its own rotation file `pins/<product>.json` (one scheduled task per product, posting through Windsor).
- Pin images: raw GitHub links to `main` (repo is public). Never mention a price or sale on a pin.

## Memory between chats
- Every decision, rule or result the user tells you goes into this file (rules) or `results.md` (decisions, sales, stats) and gets committed, so the next chat knows it.
- Git (user approved 2026-12-09): push finished work straight to `main` (fast-forward, no force-push), so pin image links work without the user merging. Also keep the session branch pushed.
- Work can sit on several branches. At the start, run `git fetch --all` and `git log --all --oneline -15` and merge in the newest work before doing anything.
