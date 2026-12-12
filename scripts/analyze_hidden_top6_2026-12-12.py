"""2026-12-12 住之江新節初日: 今日の出走表(47機)で機歴が上位の6機は、12/12の公式2連対率では47機中すべて16番手以下。
2連対率の比較は、日付をそろえるため今日の番組表(12/12)の47機の値だけで行う(motors.json の中央値は出走しない機の古い値を含むため使わない)。
機歴の順位は motors.json(住之江)の並び順(乗り手補正後の展示偏差の t 値の昇順)。
A1級騎乗割合 = 現行モーター期間(4/3〜)の競走成績の各走で、その日の番組表の級別が A1 だった割合。
"""
import csv, json, glob, collections
from pathlib import Path
V = "住之江"; TODAY = "2026-12-12"
F = Path("handoff/slides/2026-12-12-suminoe-hidden-top6")
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[V]
ms = m["motors"]
rank = {x["motor"]: (i + 1, x) for i, x in enumerate(ms)}
prog = [r for r in csv.DictReader(open(f"data/program/{TODAY}.csv", encoding="utf-8")) if r["venue"] == V]
used = {int(r["motor"]) for r in prog}
top_used = sorted(used, key=lambda k: rank[k][0])[:6]
absent_top15 = [i + 1 for i, x in enumerate(ms[:15]) if x["motor"] not in used]
by2r = sorted(ms, key=lambda x: -x["motor_2r"])
r2rank = {x["motor"]: i + 1 for i, x in enumerate(by2r)}
cls = {}
for f in glob.glob("data/program/*.csv"):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["venue"] == V:
            cls[(r["date"], r["race"], r["racer_number"])] = r["racer_class"]
res = [r for f in sorted(glob.glob("data/results/*.csv")) for r in csv.DictReader(open(f, encoding="utf-8"))
       if r["venue"] == V and r["date"] >= m["start"] and r["date"] < TODAY]
cnt = collections.defaultdict(collections.Counter)
for r in res:
    cnt[int(r["motor"])][cls.get((r["date"], r["race"], r["racer_number"]), "?")] += 1
tot = collections.Counter()
for c in cnt.values():
    tot += c
def share(c):
    n = sum(c.values()); return {"a1": c["A1"], "n": n, "pct": round(100 * c["A1"] / n, 1)}
import statistics
today2r = {int(r["motor"]): float(r["motor_2r"]) for r in prog}
order47 = sorted(today2r, key=lambda k: -today2r[k])
full = {}
for f in sorted(glob.glob("data/results/*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        full[r["racer_number"]] = r["racer_name"]
out = {"venue": V, "period": [m["start"], max(r["date"] for r in res)], "races": m["races"], "n_motors": len(ms),
       "motor_2r_median_65_mixed": m["motor_2r_median"], "median47": statistics.median(today2r.values()), "n_used_today": len(used), "absent_ranks_top15": absent_top15,
       "unknown_class_rows": tot["?"], "a1_all": share(tot),
       "top6": [{"rank": rank[k][0], "motor": k, "motor_2r": today2r[k], "r2_rank47": 1 + sum(1 for x in today2r.values() if x > today2r[k]), "r2_ties": sum(1 for x in today2r.values() if x == today2r[k]),
                 "hidden": rank[k][1]["hidden"], "t": rank[k][1]["t"], "starts": rank[k][1]["starts"],
                 "a1": share(cnt[k])} for k in top_used],
       "today": [{"race": int(r["race"]), "boat": int(r["boat"]), "name": full.get(r["racer_number"], r["racer_name"]),
                  "class": r["racer_class"], "motor": int(r["motor"]), "rank": rank[int(r["motor"])][0]}
                 for r in sorted(prog, key=lambda r: (int(r["race"]), int(r["boat"]))) if int(r["motor"]) in top_used],
       "today_classes": dict(collections.Counter({r["racer_number"]: r["racer_class"] for r in prog}.values()))}
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
