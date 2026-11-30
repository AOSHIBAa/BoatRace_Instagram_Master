"""2026-11-30 尼崎4日目: 4〜6号艇(枠)の1着と機歴。

機歴は analyze_motors.py と同じ計算(乗り手補正後の展示偏差の t 値、15走以上)を、
各レース日 D について「D の前日までのデータだけ」で計算し直した順位(後から知った情報を使わない)。
機歴が出せるモーターが50機未満の日は使わない。
4〜6号艇の出走を、その日の機歴順位で 1〜20位 / 21〜40位 / 41位以下 / 順位なし に分け、1着・2連対・3連対を数える。
着順が数字でない出走(欠場・失格・F など)は分母から除く。
今節(11/27〜11/29)の4〜6号艇の1着一覧と3連単、今日11/30の4〜6号艇で機歴20位以内の出番も出す。
"""
import csv, json, statistics as st, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, "scripts")
import analyze_motors as am

VC, V = "13", "尼崎"
TODAY = "2026-11-30"
SERIES = ["2026-11-27", "2026-11-28", "2026-11-29"]
F = Path("handoff/slides/2026-11-30-amagasaki-outer-wins")

results, program = am.load("data/results"), am.load("data/program")
diffs = am.race_diffs(results)
starts = {vc: am.period_start(program, vc) for vc in am.VENUES}
START = starts[VC]


def ranking(day):
    past = [d for d in diffs if d["date"] < day]
    racer_by = defaultdict(lambda: defaultdict(list))
    for d in past:
        racer_by[d["racer"]][(d["vc"], d["motor"], d["date"] >= (starts[d["vc"]] or ""))].append(d["diff"])
    motors = defaultdict(list)
    for d in past:
        if d["vc"] == VC and d["date"] >= START:
            motors[d["motor"]].append(d)
    tab = {}
    for m, ds in motors.items():
        if len(ds) < am.MIN_STARTS:
            continue
        adj = []
        for d in ds:
            other = [x for key, v in racer_by[d["racer"]].items() if key != (VC, m, True) for x in v]
            base = st.mean(other) if len(other) >= 6 else 0.0
            adj.append(d["diff"] - base)
        sd = st.pstdev(adj)
        se = sd / len(adj) ** 0.5 if sd else 1.0
        tab[m] = st.mean(adj) / se
    order = sorted(tab, key=lambda m: tab[m])
    return {m: i + 1 for i, m in enumerate(order)}, len(order)


pay = {}
for p in sorted(Path("data/payouts").glob("*.csv")):
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["venue_code"] == VC and r["ticket_type"] == "sanrensho":
            pay[(r["date"], int(r["race_number"]))] = (r["winning_combination"], int(r["payout"] or 0))

by_day = defaultdict(list)
for r in results:
    if r["venue_code"] == VC and r["date"] >= START:
        by_day[r["date"]].append(r)

def tier(rk):
    if rk is None:
        return "none"
    return "t1_20" if rk <= 20 else ("t21_40" if rk <= 40 else "t41")

cls = {}
for r in program:
    if r["venue_code"] == VC:
        cls[(r["date"], r["race"], r["boat"])] = r["racer_class"]
agg = defaultdict(lambda: {"n": 0, "win": 0, "top2": 0, "top3": 0, "a1": 0})
by_class = defaultdict(lambda: {"n": 0, "win": 0, "top2": 0})
agg_boat = defaultdict(lambda: {"n": 0, "win": 0, "top2": 0})
series_wins, series_agg = [], defaultdict(lambda: {"n": 0, "win": 0, "top2": 0})
days_used, races_used = [], set()
nmin = None
for day in sorted(by_day):
    if day >= TODAY:
        continue
    rk, n = ranking(day)
    if n < 50:
        continue
    days_used.append(day)
    nmin = n if nmin is None else min(nmin, n)
    for e in by_day[day]:
        races_used.add((day, e["race"]))
        if int(e["boat"]) < 4 or e["position"] not in ("1", "2", "3", "4", "5", "6"):
            continue
        r = rk.get(e["motor"])
        t = tier(r)
        p = int(e["position"])
        for key in (t, "all", "top" if t == "t1_20" else "rest"):
            a = agg[key]; a["n"] += 1; a["win"] += p == 1; a["top2"] += p <= 2; a["top3"] += p <= 3
            a["a1"] += cls.get((day, e["race"], e["boat"])) == "A1"
        c = by_class[("A1" if cls.get((day, e["race"], e["boat"])) == "A1" else "notA1") + "_" + ("top" if t == "t1_20" else "rest")]
        c["n"] += 1; c["win"] += p == 1; c["top2"] += p <= 2
        b = agg_boat[(e["boat"], "top" if t == "t1_20" else "rest")]
        b["n"] += 1; b["win"] += p == 1; b["top2"] += p <= 2
        if day in SERIES:
            s = series_agg["top" if t == "t1_20" else "rest"]; s["n"] += 1; s["win"] += p == 1; s["top2"] += p <= 2
            if p == 1:
                series_wins.append({"date": day, "race": int(e["race"]), "boat": int(e["boat"]), "entrance": e["entrance"],
                                    "name": e["racer_name"], "motor": e["motor"], "kireki": r, "n_ranked": n,
                                    "exhibition": e["exhibition"], "st": e["st"], "sanrentan": pay.get((day, int(e["race"])))})

rk_today, n_today = ranking(TODAY)
today = []
for r in program:
    if r["venue_code"] == VC and r["date"] == TODAY and int(r["boat"]) >= 4:
        k = rk_today.get(r["motor"])
        if k is not None and k <= 20:
            today.append({"race": int(r["race"]), "boat": int(r["boat"]), "name": r["racer_name"], "class": r["racer_class"],
                          "motor": r["motor"], "kireki": k, "motor_2r": r["motor_2r"]})
today.sort(key=lambda x: (x["race"], x["boat"]))
pct = lambda a, k: round(100 * a[k] / a["n"], 1) if a["n"] else None
out = {"venue": V, "period_start": START, "first_day": days_used[0], "last_day": days_used[-1], "days": len(days_used),
       "races": len(races_used), "n_ranked_min": nmin, "n_ranked_today": n_today,
       "tiers": {k: {**v, "win_pct": pct(v, "win"), "top2_pct": pct(v, "top2"), "top3_pct": pct(v, "top3"), "a1_pct": pct(v, "a1")} for k, v in agg.items()},
       "by_boat": {f"{b}_{g}": {**v, "win_pct": pct(v, "win"), "top2_pct": pct(v, "top2")} for (b, g), v in sorted(agg_boat.items())},
       "by_class": {k: {**v, "win_pct": pct(v, "win"), "top2_pct": pct(v, "top2")} for k, v in sorted(by_class.items())},
       "series": {k: v for k, v in series_agg.items()}, "series_wins": series_wins, "today": today}
F.mkdir(parents=True, exist_ok=True)
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items()}, ensure_ascii=False, indent=1))
