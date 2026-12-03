"""2026-12-03 住之江3日目: 節が始まる前の機歴トップ10(commit 8ac3181 の motors.json=住之江は11/26までの1500レース。handoff/slides/2026-12-03-suminoe-top10-2days/motors_before_series.json に保存)のモーターの12/1〜12/2の成績と、今日12/3の出番。
展示順位はレース内昇順、同タイムは上位扱い。比較対象は同じ2日間の住之江のそれ以外の出走。
"""
import csv, json, collections
from pathlib import Path
V = "住之江"; DAYS = ["2026-12-01", "2026-12-02"]; TODAY = "2026-12-03"
F = Path("handoff/slides/2026-12-03-suminoe-top10-2days")
m = json.load(open(F / "motors_before_series.json", encoding="utf-8"))[V]
ms = m["motors"]
top = [str(x["motor"]) for x in ms[:10]]
rank = {str(x["motor"]): i + 1 for i, x in enumerate(ms)}
prog = [r for r in csv.DictReader(open(f"data/program/{TODAY}.csv", encoding="utf-8")) if r["venue"] == V]
ptoday = {r["motor"]: r for r in prog}
pprev = {}
for d in DAYS:
    for r in csv.DictReader(open(f"data/program/{d}.csv", encoding="utf-8")):
        if r["venue"] == V:
            pprev[r["motor"]] = r
rides = []; nraces = 0
for d in DAYS:
    pay = {}
    for r in csv.DictReader(open(f"data/payouts/{d}.csv", encoding="utf-8")):
        if r["venue"] == V and r["ticket_type"] in ("tansho", "sanrensho"):
            pay[(r["race_number"], r["ticket_type"])] = (r["winning_combination"], int(r["payout"]))
    by = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/results/{d}.csv", encoding="utf-8")):
        if r["venue"] == V:
            by[r["race"]].append(r)
    nraces += len(by)
    for rn, es in sorted(by.items(), key=lambda x: int(x[0])):
        ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
        for e in es:
            t = float(e["exhibition"]) if e["exhibition"] else 0
            rides.append({"date": d, "race": int(rn), "boat": int(e["boat"]), "entrance": e["entrance"], "name": e["racer_name"],
                          "motor": e["motor"], "ex": t, "ex_rank": 1 + sum(1 for x in ex if x < t) if t > 0 else None,
                          "pos": e["position"], "top10": e["motor"] in top,
                          "tansho": pay.get((rn, "tansho")), "sanrentan": pay.get((rn, "sanrensho"))})
def summ(rs):
    n = len(rs)
    a = {"rides": n, "ex_top2": sum(1 for r in rs if r["ex_rank"] and r["ex_rank"] <= 2),
         "top2": sum(r["pos"] in ("1", "2") for r in rs), "wins": sum(r["pos"] == "1" for r in rs)}
    for k in ("ex_top2", "top2", "wins"):
        a[k + "_pct"] = round(100 * a[k] / n, 1) if n else None
    return a
out = {"venue": V, "period_start": m["start"], "races_total": m["races"], "n_motors": len(ms), "motor_2r_median": m["motor_2r_median"],
       "days": DAYS, "races_2days": nraces, "top10": [], "today": [], "summary": {}}
for k in top:
    x = ms[rank[k] - 1]
    rs = [r for r in rides if r["motor"] == k]
    info = ptoday.get(k) or pprev.get(k) or {}
    out["top10"].append({"rank": rank[k], "motor": k, "motor_2r_today": ptoday.get(k, {}).get("motor_2r"),
        "motor_2r_json": x["motor_2r"], "hidden": x["hidden"], "name": info.get("racer_name"), "class": info.get("racer_class"),
        "ride_list": [{kk: r[kk] for kk in ("date", "race", "boat", "entrance", "ex", "ex_rank", "pos", "sanrentan")} for r in rs],
        **summ(rs)})
out["summary"]["top10"] = summ([r for r in rides if r["top10"]])
out["summary"]["others"] = summ([r for r in rides if not r["top10"]])
out["summary"]["all"] = summ(rides)
for r in prog:
    if r["motor"] in top:
        out["today"].append({"race": int(r["race"]), "boat": int(r["boat"]), "name": r["racer_name"], "class": r["racer_class"],
                             "motor": r["motor"], "rank": rank[r["motor"]], "motor_2r": r["motor_2r"]})
out["today"].sort(key=lambda r: (r["race"], r["boat"]))
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for t in out["top10"]:
    print(t["rank"], t["motor"], t["name"], t["class"], t["motor_2r_today"], t["hidden"], [(r["date"][-2:], r["race"], r["boat"], r["ex_rank"], r["pos"], r["sanrentan"]) for r in t["ride_list"]])
print(out["summary"]); print(out["races_2days"], out["period_start"], out["races_total"], out["motor_2r_median"])
for r in out["today"]: print(r)
