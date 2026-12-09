"""2026-12-09 尼崎2日目: 機歴トップ5のモーターと乗り手の級別、初日12/8の成績、今日の出番。
機歴の順位は motors.json(尼崎)の並び順(乗り手補正後の展示偏差の t 値の昇順)。展示順位はレース内昇順、同タイムは上位扱い。
選手名は番組表が4文字で切れるため、競走成績の名前を選手番号で引く。
"""
import csv, json, collections
from pathlib import Path
V = "尼崎"; DAY1 = "2026-12-08"; TODAY = "2026-12-09"
F = Path("handoff/slides/2026-12-09-amagasaki-b2-top-motors")
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
ms = m["motors"]
rank = {str(x["motor"]): i + 1 for i, x in enumerate(ms)}
res = [r for r in csv.DictReader(open(f"data/results/{DAY1}.csv", encoding="utf-8")) if r["venue"] == V]
full = {r["racer_number"]: r["racer_name"] for r in res}
progs = {d: [r for r in csv.DictReader(open(f"data/program/{d}.csv", encoding="utf-8")) if r["venue"] == V] for d in (DAY1, TODAY)}
rider = {}
for d in (DAY1, TODAY):
    for r in progs[d]:
        rider[r["motor"]] = {"racer_number": r["racer_number"], "name": full.get(r["racer_number"], r["racer_name"]),
                             "class": r["racer_class"], "motor_2r": r["motor_2r"]}
top = [str(x["motor"]) for x in ms[:10]]
out = {"venue": V, "period_start": m["start"], "n_motors": len(ms), "motor_2r_median": m["motor_2r_median"],
       "top10": [dict(rank=rank[k], motor=k, **rider[k]) for k in top if k in rider],
       "class_counts_today": dict(collections.Counter(r["racer_class"] for r in {r["racer_number"]: r for r in progs[TODAY]}.values())),
       "n_racers_today": len({r["racer_number"] for r in progs[TODAY]}), "day1": [], "today": []}
by = collections.defaultdict(list)
for r in res: by[r["race"]].append(r)
pay = {}
for r in csv.DictReader(open(f"data/payouts/{DAY1}.csv", encoding="utf-8")):
    if r["venue"] == V and r["ticket_type"] in ("tansho", "sanrensho"):
        pay[(r["race_number"], r["ticket_type"])] = (r["winning_combination"], int(r["payout"]))
for rn, es in sorted(by.items(), key=lambda x: int(x[0])):
    ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
    for e in es:
        if e["motor"] in top[:5]:
            t = float(e["exhibition"])
            out["day1"].append({"race": int(rn), "boat": int(e["boat"]), "entrance": e["entrance"], "name": e["racer_name"],
                                "motor": e["motor"], "rank": rank[e["motor"]], "class": rider[e["motor"]]["class"],
                                "ex": t, "ex_rank": 1 + sum(1 for x in ex if x < t), "n_ex": len(ex), "pos": e["position"],
                                "sanrentan": pay.get((rn, "sanrensho"))})
for r in progs[TODAY]:
    if r["motor"] in top[:5]:
        out["today"].append({"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]),
                             "class": r["racer_class"], "motor": r["motor"], "rank": rank[r["motor"]]})
def summ(rows):
    return {"rides": len(rows), "ex_top2": sum(x["ex_rank"] <= 2 for x in rows),
            "top2": sum(x["pos"] in ("1", "2") for x in rows), "wins": sum(x["pos"] == "1" for x in rows)}
out["summary"] = {"top5": summ(out["day1"]), "b2": summ([x for x in out["day1"] if x["class"] == "B2"]),
                  "others_all": None}
# 比較: 初日の全走
allr = []
for rn, es in by.items():
    ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
    for e in es:
        t = float(e["exhibition"]) if e["exhibition"] else 99
        allr.append({"ex_rank": 1 + sum(1 for x in ex if x < t), "pos": e["position"]})
out["summary"]["others_all"] = summ(allr)
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out["top10"], ensure_ascii=False, indent=0)); print(out["class_counts_today"], out["n_racers_today"])
for x in out["day1"]: print(x)
print(out["summary"])
for x in out["today"]: print(x)
