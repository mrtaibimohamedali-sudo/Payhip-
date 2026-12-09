"""Offline checks: python -m pytest test_system.py  (or python test_system.py)"""
from datetime import date, timedelta
import niche, pins


def test_score_rewards_rising_low_supply_buyer_phrases():
    hot = niche.score(10, 2.0, 1.6, 50, "budget planner printable")
    cold = niche.score(2, 0.6, 0.8, 200_000, "budget tips")
    unknown = niche.score(5, None, None, None, "budget planner")
    assert hot > unknown > cold and 0 <= cold and hot <= 100


def test_trend_signals_detects_rise_and_upcoming_peak():
    today = date(2026, 12, 9)
    series = []
    for w in range(260):  # 5 years weekly; peak every year in Dec-Jan, strong rise lately
        d = today - timedelta(weeks=259 - w)
        series.append((d, 80 if d.month in (12, 1) else 20))
    momentum, season = niche.trend_signals(series, today)
    assert momentum > 1.5 and season > 1.5


def test_expand_dedupes_and_survives_failures():
    def fake(q):
        if q.endswith(" x"):
            raise IOError("boom")
        return ["a b", "a c"]
    assert niche.expand("a", suggest=fake) == ["a b", "a c"]


def test_pins_limits_unique_and_schedule():
    p = {"name": "Budget Planner 2027 Ultimate Monthly Weekly Daily Finance Bundle With Trackers",
         "link": "https://payhip.com/b/x", "board": "Planners", "images": "u1|u2|u3|u4|u5",
         "keywords": "budget planner printable|monthly budget template|debt tracker"}
    vs = list(pins.variants(p))
    assert len(vs) == 5 and len({v["Title"] + v["Description"] for v in vs}) == 5
    assert all(len(v["Title"]) <= 100 and len(v["Description"]) <= 500 for v in vs)
    plan = pins.schedule(vs, ["a", "b"], per_day=2, start=date(2027, 1, 2))
    assert [len(plan["a"]), len(plan["b"])] == [3, 2]
    assert plan["a"][2]["Publish date"].startswith("2027-01-03")  # 3rd pin rolls to day 2
    solo = pins.schedule(vs, ["a"], per_day=5, start=date(2027, 1, 2), per_link=2)["a"]
    assert [r["Publish date"][:10] for r in solo] == ["2027-01-02"] * 2 + ["2027-01-03"] * 2 + ["2027-01-04"]


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)


def test_tumblr_two_posts_per_product_per_day():
    from collections import Counter
    from tumblr import plan
    prods = [{"n": n, "pins": list(range(14 - n))} for n in range(5)]
    for day in (0, 1, 7):
        posts = [(d["n"], i) for run in range(5) for d, i in plan(prods, day, run)]
        assert Counter(n for n, _ in posts) == {n: 2 for n in range(5)}
        assert len(set(posts)) == len(posts)  # two different pins per product
