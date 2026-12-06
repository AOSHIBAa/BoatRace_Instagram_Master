"""2026-12-06 三国 新節初日: 前節(11/21〜11/26)の前の機歴トップ10(11/20までのデータで計算。
handoff/slides/2026-12-06-mikuni-top10-review/motors_before_prev_series.json)の前節の成績と、
最新(12/5まで)の機歴トップ10の今日12/6の出番。展示順位はレース内昇順、同タイムは上位扱い。
"""
import csv, json, collections
from pathlib import Path
V = "三国"; DAYS = ["2026-11-21", "2026-11-22", "2026-11-23", "2026-11-24", "2026-11-25", "2026-11-26"]; TODAY = "2026-12-06"
F = Path("handoff/slides/2026-12-06-mikuni-top10-review")
pre = json.load(open(F / "motors_before_prev_series.json", encoding="utf-8"))[V]
cur = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
pre_rank = {str(x["motor"]): i + 1 for i, x in enumerate(pre["motors"])}
cur_rank = {str(x["motor"]): i + 1 for i, x in enumerate(cur["motors"])}
pre_top = [str(x["motor"]) for x in pre["motors"][:10]]
rides = []; nraces = 0
for d in DAYS:
    pay = {}
    for r in csv.DictReader(open(f"data/payouts/{d}.csv", encoding="utf-8")):
        if r["venue"] == V and r["ticket_type"] in ("tansho", "sanrensho"):
            pay[(r["race_number"], r["ticket_type"])] = (r["winning_combination"], int(r["payout"]))
    prog = {(r["race"], r["boat"]): r for r in csv.DictReader(open(f"data/program/{d}.csv", encoding="utf-8")) if r["venue"] == V}
    by = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/results/{d}.csv", encoding="utf-8")):
        if r["venue"] == V:
            by[r["race"]].append(r)
    nraces += len(by)
    for rn, es in sorted(by.items(), key=lambda x: int(x[0])):
        ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
        for e in es:
            t = float(e["exhibition"]) if e["exhibition"] else 0
            p = prog.get((rn, e["boat"]), {})
            rides.append({"date": d, "race": int(rn), "boat": int(e["boat"]), "entrance": e["entrance"], "name": e["racer_name"],
                          "class": p.get("racer_class"), "motor": e["motor"], "ex": t,
                          "ex_rank": 1 + sum(1 for x in ex if x < t) if t > 0 else None,
                          "pos": e["position"], "top10": e["motor"] in pre_top,
                          "sanrentan": pay.get((rn, "sanrensho"))})
def summ(rs):
    n = len(rs)
    a = {"rides": n, "ex_top2": sum(1 for r in rs if r["ex_rank"] and r["ex_rank"] <= 2),
         "top2": sum(r["pos"] in ("1", "2") for r in rs), "wins": sum(r["pos"] == "1" for r in rs),
         "a1": sum(r["class"] == "A1" for r in rs), "boat1": sum(r["boat"] == 1 for r in rs)}
    for k in ("ex_top2", "top2", "wins", "a1", "boat1"):
        a[k + "_pct"] = round(100 * a[k] / n, 1) if n else None
    return a
out = {"venue": V, "pre_period": f'{pre["start"]}〜2026-11-20', "pre_races": pre["races"], "cur_races": cur["races"],
       "cur_period_start": cur["start"], "n_motors": len(cur["motors"]), "motor_2r_median_cur": cur["motor_2r_median"],
       "days": DAYS, "races_prev_series": nraces, "pre_top10": [], "summary": {}, "today_top10": [], "cur_top10": []}
for k in pre_top:
    rs = [r for r in rides if r["motor"] == k]
    out["pre_top10"].append({"pre_rank": pre_rank[k], "cur_rank": cur_rank.get(k), "motor": k,
        "names": sorted({r["name"] for r in rs}), "classes": sorted({r["class"] for r in rs if r["class"]}),
        "ride_list": [{kk: r[kk] for kk in ("date", "race", "boat", "entrance", "ex_rank", "pos", "sanrentan")} for r in rs], **summ(rs)})
out["summary"]["top10"] = summ([r for r in rides if r["top10"]])
out["summary"]["others"] = summ([r for r in rides if not r["top10"]])
out["summary"]["all"] = summ(rides)
full = {}
for p in sorted(Path("data/results").glob("*.csv")):
    for r in csv.DictReader(p.open(encoding="utf-8")):
        full[r["racer_number"]] = r["racer_name"]
prog = [r for r in csv.DictReader(open(f"data/program/{TODAY}.csv", encoding="utf-8")) if r["venue"] == V]
used = {r["motor"] for r in prog}
for x in cur["motors"][:10]:
    k = str(x["motor"])
    out["cur_top10"].append({"rank": cur_rank[k], "motor": k, "pre_rank": pre_rank.get(k), "in_use": k in used,
                             "motor_2r": x["motor_2r"], "hidden": x["hidden"], "ex_top2": x["ex_top2"], "starts": x["starts"]})
for r in prog:
    if cur_rank.get(r["motor"], 99) <= 10:
        out["today_top10"].append({"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]), "class": r["racer_class"],
                                   "motor": r["motor"], "rank": cur_rank[r["motor"]], "motor_2r": r["motor_2r"]})
out["today_top10"].sort(key=lambda r: (r["race"], r["boat"]))
out["n_motors_used_today"] = len(used)
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for t in out["pre_top10"]:
    print(t["pre_rank"], t["cur_rank"], t["motor"], t["names"], t["classes"], t["rides"], t["ex_top2"], t["top2"], t["wins"],
          [(r["date"][-2:], r["race"], r["boat"], r["ex_rank"], r["pos"], r["sanrentan"]) for r in t["ride_list"]])
print(out["summary"]); print(nraces, out["pre_period"], out["pre_races"])
for x in out["cur_top10"]: print(x)
for r in out["today_top10"]: print(r)
print("used", len(used))
