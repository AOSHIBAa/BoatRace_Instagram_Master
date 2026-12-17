"""2026-12-17 三国2日目: 機歴1位40号機と2位45号機が、今日はどちらも6号艇。
枠ごとに、機歴トップ10とほかの50機の2連対・3連対を比べる(三国の現行モーター、2026/4/5〜12/16)。
機歴は motors.json の並び順。展示1〜2位は同タイム上位扱い。着順のない走は走数に含める。枠は艇番。"""
import collections, csv, glob, json
from pathlib import Path
V, TODAY = "三国", "2026-12-17"
F = Path("handoff/slides/2026-12-17-mikuni-lane6-motors")
rd = lambda p: [r for r in csv.DictReader(open(p, encoding="utf-8")) if r["venue"] == V]
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
rank = {x["motor"]: i + 1 for i, x in enumerate(m["motors"])}
info = {x["motor"]: x for x in m["motors"]}
full, rows, miss = {}, [], 0
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")): full[r["racer_number"]] = r["racer_name"]
for f in sorted(glob.glob("data/results/*.csv")):
    d = Path(f).stem
    if d < m["start"]: continue
    res = rd(f)
    if not res: continue
    cls = {(r["race"], r["racer_number"]): r["racer_class"] for r in rd(f"data/program/{d}.csv")}
    by = collections.defaultdict(list)
    for r in res: by[r["race"]].append(r)
    for race, rs in by.items():
        ex = {}
        for r in rs:
            try:
                if float(r["exhibition"]) > 0: ex[r["boat"]] = float(r["exhibition"])
            except ValueError: pass
        for r in rs:
            e = ex.get(r["boat"]); c = cls.get((race, r["racer_number"])); miss += c is None
            rows.append({"date": d, "race": int(race), "boat": int(r["boat"]), "name": full[r["racer_number"]], "class": c, "motor": int(r["motor"]), "entrance": r["entrance"],
                         "ex_rank": None if e is None else 1 + sum(v < e for v in ex.values()), "pos": int(r["position"]) if r["position"].isdigit() else None})
def agg(rs):
    n = len(rs); g = lambda k: round(100 * k / n, 1) if n else None
    e, w, t, h = (sum(bool(r["ex_rank"]) and r["ex_rank"] <= 2 for r in rs), sum(r["pos"] == 1 for r in rs), sum(r["pos"] in (1, 2) for r in rs), sum(r["pos"] in (1, 2, 3) for r in rs))
    return {"n": n, "ex12": e, "win": w, "r2": t, "r3": h, "ex12_pct": g(e), "win_pct": g(w), "r2_pct": g(t), "r3_pct": g(h), "a_pct": g(sum(r["class"] in ("A1", "A2") for r in rs)), "nopos": sum(r["pos"] is None for r in rs)}
top = [k for k in rank if rank[k] <= 10]
prog = rd(f"data/program/{TODAY}.csv")
L6 = [r for r in rows if r["boat"] == 6]
out = {"start": m["start"], "end": max(r["date"] for r in rows), "races": len({(r["date"], r["race"]) for r in rows}), "n_motors": len(rank), "median": m["motor_2r_median"], "no_class": miss, "lane6_no_class": sum(r["class"] is None for r in L6), "no_rank": sum(r["motor"] not in rank for r in rows),
 "lanes": {b: {"top10": agg([r for r in rows if r["boat"] == b and r["motor"] in top]), "others": agg([r for r in rows if r["boat"] == b and r["motor"] not in top]), "all": agg([r for r in rows if r["boat"] == b])} for b in range(1, 7)},
 "lane6_class": {c: {g: agg([r for r in L6 if (r["motor"] in top) == (g == "top10") and r["class"] in c.split("+")]) for g in ("top10", "others")} for c in ("A1+A2", "B1+B2", "A1", "A2", "B1", "B2")},
 "motors": {k: {"rank": rank[k], "motor_2r": info[k]["motor_2r"], "ex_top2": info[k]["ex_top2"], "all": agg([r for r in rows if r["motor"] == k]), "lane6": agg([r for r in L6 if r["motor"] == k]),
   "lane6_races": [[r["date"], r["race"], r["name"], r["class"], r["ex_rank"], r["entrance"], r["pos"]] for r in L6 if r["motor"] == k], "day1": [[r["race"], r["boat"], r["name"], r["ex_rank"], r["pos"]] for r in rows if r["motor"] == k and r["date"] == "2026-12-16"]} for k in top},
 "today": sorted([{"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]), "class": r["racer_class"], "motor": int(r["motor"]), "rank": rank.get(int(r["motor"])), "motor_2r": r["motor_2r"]} for r in prog if int(r["motor"]) in top], key=lambda r: (r["race"], r["boat"])),
 "field": {x: [[int(r["boat"]), full.get(r["racer_number"], r["racer_name"]), r["racer_class"], int(r["motor"]), rank.get(int(r["motor"]))] for r in prog if r["race"] == x] for x in ("8", "11")}}
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    if isinstance(v, dict): print(k); [print("  ", a, json.dumps(b, ensure_ascii=False)) for a, b in v.items()]
    elif isinstance(v, list): print(k); [print("  ", x) for x in v]
    else: print(k, v)
