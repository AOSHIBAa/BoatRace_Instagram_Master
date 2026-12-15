"""2026-12-15 びわこ5日目: 12/11の投稿で取り上げた機歴トップ10のうち今節の6機(40・57・17・58・51・21号機)の
12/11〜12/14の4日間の成績と、14走すべて展示1〜2位だった17号機・58号機がそろう今日の10R。
機歴順位 = 節の前(4/8〜12/7の開催分)に計算した順位(handoff/slides/2026-12-11-biwako-top10-motors/data.json と同じ ex_adj 順)。
10Rの6機の順位も同じ時点の motors.json(12/11のコミット)から取る。
展示1〜2位 = 各レース内の展示タイムの順(同タイムは上位扱い)。2連対 = 着順1か2。着順のない走は走数に含める。3連単は100円あたり。
"""
import collections, csv, glob, json, subprocess, sys
from pathlib import Path
V, TODAY = "びわこ", "2026-12-15"
DAYS = ["2026-12-11", "2026-12-12", "2026-12-13", "2026-12-14"]
F = Path("handoff/slides/2026-12-15-biwako-two-motors")
COMMIT = sys.argv[1]  # 12/11 に motors.json を更新したコミット
rd = lambda p: [r for r in csv.DictReader(open(p, encoding="utf-8")) if r["venue"] == V]
m = json.loads(subprocess.check_output(["git", "show", f"{COMMIT}:data/analysis/motors.json"]))[V]
rank = {x["motor"]: i + 1 for i, x in enumerate(sorted(m["motors"], key=lambda x: x["ex_adj"]))}
old = {x["motor"]: x["rank"] for x in json.load(open("handoff/slides/2026-12-11-biwako-top10-motors/data.json", encoding="utf-8"))["top10"] if x["rides"]}
assert all(rank[k] == v for k, v in old.items()) and len(old) == 6, (old, {k: rank[k] for k in old})
full = {}
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        full[r["racer_number"]] = r["racer_name"]
rows = []
for d in DAYS:
    pay = {int(r["race_number"]): int(float(r["payout"])) for r in rd(f"data/payouts/{d}.csv") if r["ticket_type"] == "sanrensho"}
    cls = {(r["race"], r["boat"]): r["racer_class"] for r in rd(f"data/program/{d}.csv")}
    by = collections.defaultdict(list)
    for r in rd(f"data/results/{d}.csv"):
        by[r["race"]].append(r)
    for race, rs in by.items():
        ex = {}
        for r in rs:
            try: ex[r["boat"]] = float(r["exhibition"])
            except ValueError: pass
        for r in rs:
            e = ex.get(r["boat"]); pos = int(r["position"]) if r["position"].isdigit() else None
            rows.append({"date": d, "race": int(race), "boat": int(r["boat"]), "entrance": r["entrance"], "name": full[r["racer_number"]],
                         "class": cls.get((race, r["boat"])), "motor": int(r["motor"]), "ex": e,
                         "ex_rank": None if not e else 1 + sum(v < e for v in ex.values()), "ex_tie": sum(v == e for v in ex.values()) > 1,
                         "pos": pos, "sanrentan": pay.get(int(race)) if pos == 1 else None})
def agg(rs):
    return {"n": len(rs), "ex12": sum(bool(r["ex_rank"]) and r["ex_rank"] <= 2 for r in rs), "r2": sum(r["pos"] in (1, 2) for r in rs),
            "win": sum(r["pos"] == 1 for r in rs), "nopos": sum(r["pos"] is None for r in rs), "noex": sum(r["ex_rank"] is None for r in rs),
            "a1": sum(r["class"] == "A1" for r in rs), "lane1": sum(r["boat"] == 1 for r in rs)}
six = [r for r in rows if r["motor"] in old]; two = [r for r in rows if r["motor"] in (17, 58)]
allm = {k: agg([r for r in rows if r["motor"] == k]) for k in {r["motor"] for r in rows}}
prog = rd(f"data/program/{TODAY}.csv")
fmt = lambda r: {"race": int(r["race"]), "boat": int(r["boat"]), "name": full[r["racer_number"]], "class": r["racer_class"], "motor": int(r["motor"]),
                 "rank": rank[int(r["motor"])], "motor_2r": r["motor_2r"], "series": allm.get(int(r["motor"]))}
out = {"period": [m["start"], "2026-12-07"], "n_motors": len(rank), "median_2r_motorsjson": m["motor_2r_median"],
       "races": {d: len({r["race"] for r in rows if r["date"] == d}) for d in DAYS},
       "old_rank": old, "six": agg(six), "others": agg([r for r in rows if r["motor"] not in old]), "two": agg(two),
       "per_motor": {k: allm[k] for k in old}, "all_ex12_100pct": [k for k, v in allm.items() if v["ex12"] == v["n"]],
       "two_runs": sorted(two, key=lambda r: (r["motor"], r["date"], r["race"])),
       "r10": sorted([fmt(r) for r in prog if r["race"] == "10"], key=lambda r: r["boat"]),
       "six_today": sorted([fmt(r) for r in prog if int(r["motor"]) in old], key=lambda r: (r["race"], r["boat"])),
       "other_riders_check": {k: sorted({r["name"] for r in rows if r["motor"] == k} | {full[r["racer_number"]] for r in prog if int(r["motor"]) == k}) for k in old}}
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k != "two_runs"}, ensure_ascii=False))
for r in out["two_runs"]: print(r)
