"""2026-12-11 びわこ 新節初日:機歴トップ10のモーターは誰の手に(今日の出番と2連対率とのズレ)。

使い方: python3 scripts/analyze_top10_2026-12-11.py > handoff/slides/2026-12-11-biwako-top10-motors/data.json
"""
import csv
import json
import subprocess
from collections import defaultdict
from pathlib import Path

DAY, VENUE = "2026-12-11", "びわこ"
lineup = json.loads(subprocess.check_output(
    ["python3", "scripts/analyze_lineup_motors.py", DAY, VENUE] + [str(i) for i in range(1, 13)]))
m = json.load(open("data/analysis/motors.json", encoding="utf-8"))[VENUE]
ranked = sorted(m["motors"], key=lambda x: x["ex_adj"])
rank = {x["motor"]: i + 1 for i, x in enumerate(ranked)}
prog_all = [r for r in csv.DictReader(open(f"data/program/{DAY}.csv", encoding="utf-8")) if r["venue"] == VENUE]
prog = {(r["race"], r["boat"]): r for r in prog_all}
last = max(p.stem for p in Path("data/results").glob("*.csv")
           if any(r["venue"] == VENUE for r in csv.DictReader(p.open(encoding="utf-8"))))
# 今節初日の確認:今日の選手が前日までの最終開催日(last)に走っていないこと
last_riders = {r["racer_number"] for r in csv.DictReader(open(f"data/results/{last}.csv", encoding="utf-8"))
               if r["venue"] == VENUE}
today_riders = {r["racer_number"] for r in prog_all}

entries = []
for e in lineup["entries"]:
    p = prog[(str(e["race"]), str(e["boat"]))]
    e["class"] = p["racer_class"]
    e["racer_number"] = p["racer_number"]
    e["program_name"] = p["racer_name"]
    e["motor_2r_motors_json"] = next(x["motor_2r"] for x in m["motors"] if x["motor"] == e["motor"])
    entries.append(e)

top = {}
for x in ranked[:10]:
    k = x["motor"]
    rides = sorted([e for e in entries if e["motor"] == k], key=lambda e: e["race"])
    top[k] = {
        "rank": rank[k], "motor": k, "motor_2r_motors_json": x["motor_2r"], "hidden": x["hidden"],
        "ex_adj": x["ex_adj"], "ex_top2": x["ex_top2"], "starts": x["starts"],
        "names": sorted({e["name"] for e in rides}), "classes": sorted({e["class"] for e in rides}),
        "motor_2r_program": sorted({e["motor_2r_program"] for e in rides}),
        "rides": [{"race": e["race"], "boat": e["boat"]} for e in rides],
    }
out = {
    "venue": VENUE, "day": DAY, "period": f'{m["start"]}〜{last}', "races": m["races"], "n_motors": len(m["motors"]),
    "motor_2r_median": m["motor_2r_median"],
    "new_series_check": {"last_day": last, "overlap_riders": len(last_riders & today_riders),
                         "today_riders": len(today_riders), "today_races": len({r["race"] for r in prog_all})},
    "class_count_today": {c: len({r["racer_number"] for r in prog_all if r["racer_class"] == c}) for c in ("A1", "A2", "B1", "B2")},
    "top10": [top[x["motor"]] for x in ranked[:10]],
    "top10_today": sorted([{"race": e["race"], "boat": e["boat"], "name": e["name"], "class": e["class"],
                            "motor": e["motor"], "rank": e["rank"]} for e in entries if e["rank"] <= 10],
                          key=lambda t: (t["race"], t["boat"])),
}
print(json.dumps(out, ensure_ascii=False, indent=1))
