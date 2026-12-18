"""2026-12-18 尼崎3日目: 12/16に取り上げた機歴トップ5(56・23・63・54・61号機、4/17〜12/13の開催分の順位)の
今節12/16〜12/17の答え合わせと、今日12/18の出番。
展示1〜2位 = レース内の展示タイムの順(同タイムは上位扱い)。2連対 = 着順1か2。着順のない走は走数に含める。級別は各日の番組表。3連単は sanrensho(100円あたり)。
"""
import collections, csv, glob, json
from pathlib import Path
V, TODAY, DAYS = "尼崎", "2026-12-18", ["2026-12-16", "2026-12-17"]
OLD = {56: 1, 23: 2, 63: 3, 54: 4, 61: 5}
F = Path("handoff/slides/2026-12-18-amagasaki-top5-review")
rd = lambda p: [r for r in csv.DictReader(open(p, encoding="utf-8")) if r["venue"] == V]
full = {}
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")): full[r["racer_number"]] = r["racer_name"]
rows = []
for d in DAYS:
    pay = collections.defaultdict(list)
    for r in rd(f"data/payouts/{d}.csv"):
        if r["ticket_type"] == "sanrensho": pay[int(r["race_number"])].append(r["payout"])
    cls = {(r["race"], r["racer_number"]): r["racer_class"] for r in rd(f"data/program/{d}.csv")}
    by = collections.defaultdict(list)
    for r in rd(f"data/results/{d}.csv"): by[r["race"]].append(r)
    for race, rs in by.items():
        ex = {r["boat"]: float(r["exhibition"]) for r in rs if r["exhibition"] not in ("", "0.0")}
        for r in rs:
            e = ex.get(r["boat"]); pos = int(float(r["position"])) if r["position"] else None
            rows.append({"date": d, "race": int(race), "boat": int(r["boat"]), "entrance": r["entrance"], "name": r["racer_name"], "class": cls[(race, r["racer_number"])],
                         "motor": int(r["motor"]), "ex_rank": None if e is None else 1 + sum(v < e for v in ex.values()), "pos": pos,
                         "sanrentan": pay[int(race)] if pos == 1 else None})
def agg(rs):
    return {"n": len(rs), "ex12": sum(bool(r["ex_rank"]) and r["ex_rank"] <= 2 for r in rs), "r2": sum(r["pos"] in (1, 2) for r in rs), "win": sum(r["pos"] == 1 for r in rs),
            "nopos": sum(r["pos"] is None for r in rs), "lane1": sum(r["boat"] == 1 for r in rs), "A1": sum(r["class"] == "A1" for r in rs), "A": sum(r["class"] in ("A1", "A2") for r in rs)}
top = sorted([r for r in rows if r["motor"] in OLD], key=lambda r: (r["date"], r["race"], r["boat"]))
oth = [r for r in rows if r["motor"] not in OLD]
prog = rd(f"data/program/{TODAY}.csv")
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
new = {x["motor"]: i + 1 for i, x in enumerate(m["motors"])}
# 12/16の投稿の順位と同じことを確認
old = {t["motor"]: t["rank"] for t in json.load(open("handoff/slides/2026-12-16-amagasaki-a-class-motors/data.json", encoding="utf-8"))["table"]}
assert old == OLD, old
hist = lambda k: agg([r for r in top if r["motor"] == k])
out = {"races": {d: len({r["race"] for r in rows if r["date"] == d}) for d in DAYS}, "total": agg(rows), "top5": agg(top), "others": agg(oth), "others_A": agg([r for r in oth if r["class"][0] == "A"]),
       "per_motor": {k: hist(k) for k in OLD}, "runs": top, "new_rank": {k: new[k] for k in OLD},
       "today": sorted([{"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]), "class": r["racer_class"], "motor": int(r["motor"]), "rank": OLD[int(r["motor"])], "new": new[int(r["motor"])]}
                        for r in prog if int(r["motor"]) in OLD], key=lambda r: (r["race"], r["boat"])),
       "race4_5": [[r["race"], r["boat"], r["racer_name"], r["racer_class"], r["motor"], new[int(r["motor"])], r["motor_2r"]] for r in prog if r["race"] in ("4", "5")]}
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    if isinstance(v, list): print(k); [print("  ", x) for x in v]
    else: print(k, v)
