"""2026-12-14 住之江3日目: 12/12の投稿で取り上げた「今日の47機で機歴上位の6機」(30・13・12・52・61・36号機、
順位は12/12時点=4/3〜12/5の開催分)の、今節12/12〜12/13の答え合わせと今日12/14の出番。
展示1〜2位 = 各レース内の展示タイムの順(同タイムは上位扱い)。2連対 = 着順1か2。着順のない走(欠場・失格等)は走数に含め、2連対・1着に数えない。
3連単は payouts の sanrensho(100円あたり)。今日の機歴順位は最新の motors.json(4/3〜12/13)。
"""
import csv, json, glob, collections
from pathlib import Path
V = "住之江"; TODAY = "2026-12-14"; DAYS = ["2026-12-12", "2026-12-13"]
F = Path("handoff/slides/2026-12-14-suminoe-top6-review")
OLD = {30: 8, 13: 9, 12: 11, 52: 13, 61: 14, 36: 15}  # 12/12の投稿の機歴順位
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
rank = {x["motor"]: i + 1 for i, x in enumerate(m["motors"])}
full = {}
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        full[r["racer_number"]] = r["racer_name"]
pay = {}
for d in DAYS:
    for r in csv.DictReader(open(f"data/payouts/{d}.csv", encoding="utf-8")):
        if r["venue"] == V and r["ticket_type"] == "sanrensho":
            pay.setdefault((d, int(r["race_number"])), []).append(r["payout"])
rows = []
for d in DAYS:
    res = [r for r in csv.DictReader(open(f"data/results/{d}.csv", encoding="utf-8")) if r["venue"] == V]
    byrace = collections.defaultdict(list)
    for r in res:
        byrace[int(r["race"])].append(r)
    for race, rs in byrace.items():
        ex = {}
        for r in rs:
            try: ex[r["boat"]] = float(r["exhibition"])
            except ValueError: pass
        for r in rs:
            e = ex.get(r["boat"])
            exr = None if e is None else 1 + sum(1 for v in ex.values() if v < e)
            pos = int(r["position"]) if r["position"].isdigit() else None
            rows.append({"date": d, "race": race, "boat": int(r["boat"]), "entrance": r["entrance"], "name": full.get(r["racer_number"], r["racer_name"]),
                         "motor": int(r["motor"]), "ex_rank": exr, "pos": pos, "pos_raw": r["position"],
                         "sanrentan": pay.get((d, race)) if pos == 1 else None})
def agg(rs):
    return {"n": len(rs), "ex12": sum(1 for r in rs if r["ex_rank"] and r["ex_rank"] <= 2), "r2": sum(1 for r in rs if r["pos"] in (1, 2)),
            "win": sum(1 for r in rs if r["pos"] == 1), "nopos": sum(1 for r in rs if r["pos"] is None), "noex": sum(1 for r in rs if r["ex_rank"] is None)}
six = [r for r in rows if r["motor"] in OLD]
oth = [r for r in rows if r["motor"] not in OLD]
prog = [r for r in csv.DictReader(open(f"data/program/{TODAY}.csv", encoding="utf-8")) if r["venue"] == V]
out = {"six_runs": sorted(six, key=lambda r: (r["date"], r["race"], r["boat"])), "six": agg(six), "others": agg(oth),
       "per_motor": {k: agg([r for r in six if r["motor"] == k]) for k in OLD},
       "races_per_day": {d: len({r["race"] for r in rows if r["date"] == d}) for d in DAYS},
       "a1_six_runs": None,
       "new_rank": {k: rank[k] for k in OLD}, "period_now": [m["start"], "2026-12-13"], "n_motors": len(m["motors"]),
       "today": [{"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]), "class": r["racer_class"],
                  "motor": int(r["motor"]), "old_rank": OLD[int(r["motor"])], "new_rank": rank[int(r["motor"])]}
                 for r in sorted(prog, key=lambda r: (int(r["race"]), int(r["boat"]))) if int(r["motor"]) in OLD]}
# 級別(番組表)
cls = {}
for d in DAYS:
    for r in csv.DictReader(open(f"data/program/{d}.csv", encoding="utf-8")):
        if r["venue"] == V: cls[(d, int(r["race"]), int(r["boat"]))] = r["racer_class"]
for grp, rs in (("six", six), ("others", oth)):
    out[f"a1_{grp}"] = sum(1 for r in rs if cls.get((r["date"], r["race"], r["boat"])) == "A1")
    out[f"lane1_{grp}"] = sum(1 for r in rs if r["boat"] == 1)
    out[f"lane1_entr_{grp}"] = sum(1 for r in rs if r["entrance"] == "1")
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
