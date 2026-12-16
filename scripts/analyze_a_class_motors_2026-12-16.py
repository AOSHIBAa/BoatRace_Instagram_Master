"""2026-12-16 尼崎新節初日: 機歴トップ5の乗り手が前節(12/8〜12/13)はA1級1人とB2級4人、今節は全員A級。
機歴の順位は motors.json(尼崎、12/13までの開催分)の並び順(乗り手補正後の展示偏差の t 値)。12/9の投稿と同じ方法。
級別の比較は 4/17〜12/13 の全出走を、その日の番組表の級別で分ける。展示1〜2位は同タイム上位扱い。2連対は着順1か2。着順のない走は走数に含める。
"""
import collections, csv, glob, json
from pathlib import Path
V, TODAY, PREV = "尼崎", "2026-12-16", ("2026-12-08", "2026-12-13")
F = Path("handoff/slides/2026-12-16-amagasaki-a-class-motors")
rd = lambda p: [r for r in csv.DictReader(open(p, encoding="utf-8")) if r["venue"] == V]
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
rank = {x["motor"]: i + 1 for i, x in enumerate(m["motors"])}
top5 = [x["motor"] for x in m["motors"][:5]]
full = {}
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")): full[r["racer_number"]] = r["racer_name"]
rows, miss = [], 0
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
            e = ex.get(r["boat"]); c = cls.get((race, r["racer_number"]))
            miss += c is None
            rows.append({"date": d, "race": int(race), "boat": int(r["boat"]), "name": full[r["racer_number"]], "class": c, "motor": int(r["motor"]),
                         "ex_rank": None if e is None else 1 + sum(v < e for v in ex.values()), "pos": int(r["position"]) if r["position"].isdigit() else None})
def agg(rs):
    n = len(rs); g = lambda k: round(100 * k / n, 1) if n else None
    e, t, w = sum(bool(r["ex_rank"]) and r["ex_rank"] <= 2 for r in rs), sum(r["pos"] in (1, 2) for r in rs), sum(r["pos"] == 1 for r in rs)
    return {"n": n, "ex12": e, "r2": t, "win": w, "ex12_pct": g(e), "r2_pct": g(t), "win_pct": g(w), "lane1_pct": g(sum(r["boat"] == 1 for r in rs)),
            "nopos": sum(r["pos"] is None for r in rs)}
prog = rd(f"data/program/{TODAY}.csv"); prev = [r for r in rows if PREV[0] <= r["date"] <= PREV[1]]
now = {int(r["motor"]): r for r in prog}
tab = []
for k in top5:
    p = [r for r in prev if r["motor"] == k]; assert len({r["name"] for r in p}) == 1, k
    tab.append({"rank": rank[k], "motor": k, "prev_name": p[0]["name"], "prev_class": p[0]["class"], "prev": agg(p), "now_name": full.get(now[k]["racer_number"], now[k]["racer_name"]),
                "now_class": now[k]["racer_class"], "motor_2r": now[k]["motor_2r"]})
b2 = [t["motor"] for t in tab if t["prev_class"] == "B2"]
G = {"top5": lambda r: r["motor"] in top5, "others": lambda r: r["motor"] not in top5}
out = {"start": m["start"], "end": max(r["date"] for r in rows), "races": len({(r["date"], r["race"]) for r in rows}), "races_json": m["races"], "n_motors": len(rank),
       "median_2r": m["motor_2r_median"], "no_class": miss, "table": tab, "prev_b2": agg([r for r in prev if r["motor"] in b2]), "prev_b2_lanes": dict(collections.Counter(r["boat"] for r in prev if r["motor"] in b2)),
       "prev_all": agg(prev), "by_class": {g: {c: agg([r for r in rows if f(r) and r["class"] in c.split("+")]) for c in ("A1", "A2", "B1", "B2", "A1+A2", "B1+B2")} for g, f in G.items()},
       "top5_per_motor": {k: {c: agg([r for r in rows if r["motor"] == k and r["class"] in c.split("+")]) for c in ("A1+A2", "B1+B2")} for k in top5},
       "entry_class": dict(collections.Counter(r["racer_class"] for r in {r["racer_number"]: r for r in prog}.values())),
       "today": sorted([{"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]), "class": r["racer_class"], "motor": int(r["motor"]), "rank": rank[int(r["motor"])]}
                        for r in prog if int(r["motor"]) in top5], key=lambda r: (r["race"], r["boat"]))}
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    if isinstance(v, list): print(k); [print("  ", x) for x in v]
    elif k in ("by_class", "top5_per_motor"): print(k); [print("  ", a, b, c) for a, x in v.items() for b, c in x.items()]
    else: print(k, v)
