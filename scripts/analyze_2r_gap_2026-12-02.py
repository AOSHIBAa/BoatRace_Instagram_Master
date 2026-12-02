"""2026-12-02 住之江 2連対率は中央値超えでも機歴40位以下のモーター: data.json を作る。"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, "scripts")
import analyze_motors as am

V, VC, TODAY, PREV = "住之江", "12", "2026-12-02", "2026-12-01"
F = Path("handoff/slides/2026-12-02-suminoe-2r-vs-kireki")
mj = json.loads(Path("data/analysis/motors.json").read_text(encoding="utf-8"))[V]
ms = mj["motors"]; N = len(ms); med = mj["motor_2r_median"]
rank = {m["motor"]: i + 1 for i, m in enumerate(ms)}
info = {m["motor"]: m for m in ms}
r2sorted = sorted((m["motor_2r"] for m in ms), reverse=True)
r2rank = {m["motor"]: r2sorted.index(m["motor_2r"]) + 1 for m in ms}
gap = sorted([m["motor"] for m in ms if m["motor_2r"] > med and rank[m["motor"]] >= 40], key=lambda m: -info[m]["motor_2r"])
top10 = [m["motor"] for m in ms[:10]]
allm = [m["motor"] for m in ms]

results, program = am.load("data/results"), am.load("data/program")
prog = {(r["date"], r["race"], r["racer_number"]): r for r in program if r["venue_code"] == VC}
diffs = [d for d in am.race_diffs(results) if d["vc"] == VC and d["date"] >= mj["start"]]
races = {(d["date"], d["race"]) for d in diffs}

def pool(motors):
    s = set(str(m) for m in motors)
    ds = [d for d in diffs if d["motor"] in s]
    n = len(ds); t2 = sum(d["top2"] for d in ds)
    fin = [d for d in ds if d["pos"]]
    r2 = sum(1 for d in fin if d["pos"] in ("1", "2"))
    a1 = sum(1 for d in ds if prog.get((d["date"], d["race"], d["racer"]), {}).get("racer_class") == "A1")
    return {"n": n, "ex_top2": t2, "ex_top2_pct": round(t2 / n * 100, 1), "fin": len(fin), "r2": r2,
            "r2_pct": round(r2 / len(fin) * 100, 1), "a1": a1, "a1_pct": round(a1 / n * 100, 1)}

out = {"venue": V, "period_start": mj["start"], "first_day": min(d["date"] for d in diffs), "last_day": max(d["date"] for d in diffs),
       "races": len(races), "n_motors": N, "motor_2r_median": med,
       "gap": [{"motor": m, "motor_2r": info[m]["motor_2r"], "r2_rank": r2rank[m], "kireki": rank[m], "starts": info[m]["starts"],
                "ex_top2_pct": round(info[m]["ex_top2"] * 100, 1)} for m in gap],
       "groups": {"top10": pool(top10), "gap": pool(gap), "all": pool(allm)}}
today = [r for r in program if r["venue_code"] == VC and r["date"] == TODAY]
out["today"] = [{"race": int(r["race"]), "boat": int(r["boat"]), "motor": int(r["motor"]), "racer": r["racer_name"], "class": r["racer_class"]}
                for r in today if int(r["motor"]) in gap]
out["today"].sort(key=lambda x: (x["race"], x["boat"]))
# 初日(前日)の8機
ex_rank = defaultdict(list)
for d in diffs:
    if d["date"] == PREV and int(d["motor"]) in gap:
        ex_rank["rows"].append(d)
rows = ex_rank["rows"]
out["prev_day"] = {"n": len(rows), "ex_top2": sum(d["top2"] for d in rows), "win": sum(d["pos"] == "1" for d in rows),
                   "r2": sum(d["pos"] in ("1", "2") for d in rows)}
F.mkdir(parents=True, exist_ok=True)
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
