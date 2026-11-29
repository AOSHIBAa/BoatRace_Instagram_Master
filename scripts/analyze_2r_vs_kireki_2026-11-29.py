"""2026-11-29 尼崎3日目: 同じレースの「公式2連対率トップのモーター」と「機歴トップのモーター」。

機歴は analyze_motors.py と同じ計算(乗り手補正後の展示偏差の t 値、15走以上)を、
各レース日 D について「D の前日までのデータだけ」で計算し直す(後から知った情報を使わない)。
2連対率は D の番組表の値。各レースで 6艇の中で 2連対率が最も高いモーター(同率1位はそのレースを除外)と、
機歴が最も上(t が最小)のモーターを比べ、別のモーターだったレースで実際の着順を数える。
今日 11/29 の各レースも同じ方法で並べる(機歴は 11/28 までのデータ = motors.json と同じ)。
"""
import csv, json, statistics as st, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, "scripts")
import analyze_motors as am

VC, V = "13", "尼崎"
TODAY = "2026-11-29"
F = Path("handoff/slides/2026-11-29-amagasaki-2r-vs-kireki")

results, program = am.load("data/results"), am.load("data/program")
diffs = am.race_diffs(results)
starts = {vc: am.period_start(program, vc) for vc in am.VENUES}
START = starts[VC]
diffs.sort(key=lambda d: d["date"])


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


prog_by = defaultdict(lambda: defaultdict(list))
for r in program:
    if r["venue_code"] == VC and r["date"] >= START:
        prog_by[r["date"]][int(r["race"])].append(r)
res = {}
for r in results:
    if r["venue_code"] == VC:
        res[(r["date"], int(r["race"]), r["boat"])] = r

ex_rank = {}
races = defaultdict(list)
for r in results:
    if r["venue_code"] == VC:
        races[(r["date"], int(r["race"]))].append(r)
for k, es in races.items():
    ts = [am.fnum(e["exhibition"]) for e in es]
    ts = [t for t in ts if t]
    for e in es:
        t = am.fnum(e["exhibition"])
        ex_rank[(k[0], k[1], e["boat"])] = 1 + sum(1 for x in ts if x < t) if t else None

rows = []
today_rows = []
for day in sorted(prog_by):
    rk, n = ranking(day)
    if n < 50:  # 機歴が出せるモーターが50機未満の日は使わない
        continue
    for rn, es in sorted(prog_by[day].items()):
        if len(es) != 6:
            continue
        v2 = [(am.fnum(e["motor_2r"]) or 0.0) for e in es]
        best2 = max(v2)
        if v2.count(best2) > 1:
            continue
        a = es[v2.index(best2)]
        ranked = [e for e in es if e["motor"] in rk]
        if len(ranked) < 6:
            continue
        b = min(ranked, key=lambda e: rk[e["motor"]])
        rec = {"date": day, "race": rn, "same": a is b,
               "r2": {"boat": int(a["boat"]), "motor": a["motor"], "motor_2r": a["motor_2r"], "kireki": rk[a["motor"]], "name": a["racer_name"]},
               "kk": {"boat": int(b["boat"]), "motor": b["motor"], "motor_2r": b["motor_2r"], "kireki": rk[b["motor"]], "name": b["racer_name"]},
               "n_ranked": n}
        if day == TODAY:
            today_rows.append(rec)
            continue
        ok = True
        for side, e in (("r2", a), ("kk", b)):
            x = res.get((day, rn, e["boat"]))
            if not x or x["position"] not in ("1", "2", "3", "4", "5", "6"):
                ok = False
                break
            rec[side]["pos"] = int(x["position"])
            rec[side]["ex_rank"] = ex_rank.get((day, rn, e["boat"]))
        if ok:
            rows.append(rec)


def summ(rs, side):
    n = len(rs)
    return {"n": n,
            "win": sum(r[side]["pos"] == 1 for r in rs),
            "top2": sum(r[side]["pos"] <= 2 for r in rs),
            "top3": sum(r[side]["pos"] <= 3 for r in rs),
            "ex_top2": sum(1 for r in rs if r[side]["ex_rank"] and r[side]["ex_rank"] <= 2),
            "boat1": sum(r[side]["boat"] == 1 for r in rs),
            "boat_mean": round(st.mean(r[side]["boat"] for r in rs), 2) if rs else None}


diff = [r for r in rows if not r["same"]]
same = [r for r in rows if r["same"]]
both_out = [r for r in diff if r["r2"]["boat"] != 1 and r["kk"]["boat"] != 1]
better = {"kk": sum(r["kk"]["pos"] < r["r2"]["pos"] for r in diff), "r2": sum(r["r2"]["pos"] < r["kk"]["pos"] for r in diff)}
out = {"venue": V, "period_start": START, "first_day": rows[0]["date"], "last_day": rows[-1]["date"],
       "days": len({r["date"] for r in rows}), "races": len(rows), "same_n": len(same), "diff_n": len(diff),
       "same": summ(same, "r2"), "diff_r2": summ(diff, "r2"), "diff_kk": summ(diff, "kk"),
       "diff_better": better,
       "both_not_boat1_r2": summ(both_out, "r2"), "both_not_boat1_kk": summ(both_out, "kk"),
       "today": today_rows}
F.mkdir(parents=True, exist_ok=True)
late = [r for r in diff if r["date"] >= "2026-08-01"]
(F / "late.json").write_text(json.dumps({"from": "2026-08-01", "kk": summ(late, "kk"), "r2": summ(late, "r2")}, ensure_ascii=False, indent=1), encoding="utf-8")
(F / "data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: v for k, v in out.items() if k != "today"})
for r in today_rows:
    print(r)
