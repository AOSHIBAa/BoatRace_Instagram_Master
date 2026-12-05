"""2026-12-05 びわこ5日目: 機歴1位の40号機(62機中)の抜け方と、今節(12/1〜12/4)の成績、今日の出番。
機歴の順位は motors.json(びわこ)の並び順。展示順位はレース内昇順、同タイムは上位扱い。
回数(展示1〜2位、乗り手補正で速かった人数)は motors.json の割合×走数(人数)から整数に戻す。
"""
import csv, json, collections
from pathlib import Path
V = "びわこ"; M = "40"; DAYS = ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"]; TODAY = "2026-12-05"
F = Path("handoff/slides/2026-12-05-biwako-top-motor40")
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
ms = m["motors"]
top = []
for i, x in enumerate(ms[:5]):
    top.append({"rank": i + 1, "motor": x["motor"], "starts": x["starts"], "ex_adj": x["ex_adj"], "t": x["t"],
                "ex_top2": x["ex_top2"], "ex_top2_n": round(x["ex_top2"] * x["starts"]),
                "riders": x["riders"], "fast_n": round(x["fast_riders"] * x["riders"]), "motor_2r": x["motor_2r"],
                "result_2r": x["result_2r"]})
out = {"venue": V, "period_start": m["start"], "n_motors": len(ms), "motor_2r_median": m["motor_2r_median"],
       "top5": top, "ex_adj_rank2to5": [min(-x["ex_adj"] for x in ms[1:5]), max(-x["ex_adj"] for x in ms[1:5])],
       "rides": [], "today": []}
pay = {}
for d in DAYS:
    p = Path(f"data/payouts/{d}.csv")
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if r["venue"] == V and r["date"] == d and r["ticket_type"] in ("tansho", "sanrentan", "sanrensho"):
                pay[(d, r["race_number"], r["ticket_type"])] = (r["winning_combination"], int(r["payout"]))
    by = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/results/{d}.csv", encoding="utf-8")):
        if r["venue"] == V:
            by[r["race"]].append(r)
    for rn, es in sorted(by.items(), key=lambda x: int(x[0])):
        ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
        for e in es:
            if e["motor"] == M:
                t = float(e["exhibition"])
                out["rides"].append({"date": d, "race": int(rn), "boat": int(e["boat"]), "entrance": e["entrance"],
                    "name": e["racer_name"], "ex": t, "ex_rank": 1 + sum(1 for x in ex if x < t), "n_ex": len(ex),
                    "st": e["st"], "pos": e["position"],
                    "tansho": pay.get((d, rn, "tansho")),
                    "sanrentan": pay.get((d, rn, "sanrentan")) or pay.get((d, rn, "sanrensho"))})
rs = out["rides"]
out["summary"] = {"rides": len(rs), "ex_top2": sum(r["ex_rank"] <= 2 for r in rs), "ex_top1": sum(r["ex_rank"] == 1 for r in rs),
                  "top2": sum(r["pos"] in ("1", "2") for r in rs), "wins": sum(r["pos"] == "1" for r in rs)}
for r in csv.DictReader(open(f"data/program/{TODAY}.csv", encoding="utf-8")):
    if r["venue"] == V and r["motor"] == M:
        out["today"].append({"race": int(r["race"]), "boat": int(r["boat"]), "name": r["racer_name"], "class": r["racer_class"],
                             "nat_win": r["nat_win"], "motor_2r": r["motor_2r"]})
# 展示1〜2位の回数を、今節の表と同じ「同タイムは上位扱い」で数え直す(motors.json の ex_top2 は同タイムを並び順で切る)
races = collections.defaultdict(list)
for p in sorted(Path("data/results").glob("*.csv")):
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["venue"] == V and r["date"] >= m["start"]:
            races[(r["date"], r["race"])].append(r)
for x in out["top5"]:
    n = k = 0
    for es in races.values():
        ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
        if len(ex) < 5:
            continue
        for e in es:
            if e["motor"] == str(x["motor"]) and e["exhibition"] and float(e["exhibition"]) > 0:
                t = float(e["exhibition"]); n += 1; k += (1 + sum(1 for y in ex if y < t)) <= 2
    x["ex_top2_tie_upper"] = [k, n, round(100 * k / n, 1)]
# 機歴2〜5位の乗り手補正後の展示偏差(motors.json は4桁に丸めているため、3桁表示は丸める前の値で決めた: 18号機0.01865、11号機0.01946、17号機0.01634、57号機0.01898)
out["ex_adj_rank2to5_display"] = ["0.016", "0.019"]
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
