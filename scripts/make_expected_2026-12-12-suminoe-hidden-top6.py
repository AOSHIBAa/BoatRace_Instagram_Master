"""data.json から expected.json を作る(2026-12-12 住之江 新節初日 出走47機の機歴上位6機は、2連対率では47機中すべて16番手以下)。"""
import json
from pathlib import Path

F = Path("handoff/slides/2026-12-12-suminoe-hidden-top6")
d = json.load(open(F / "data.json", encoding="utf-8"))
assert d["n_motors"] == 65 and d["period"] == ["2026-04-03", "2026-12-05"] and d["n_used_today"] == 47
med = round(d["median47"], 2); assert med == 31.41
T = d["top6"]; assert [t["rank"] for t in T] == [8, 9, 11, 13, 14, 15]
assert min(t["r2_rank47"] for t in T) == 16 and [t["motor"] for t in T if t["motor_2r"] < med] == [30, 13, 36]
assert d["absent_ranks_top15"][:7] == [1, 2, 3, 4, 5, 6, 7] and d["unknown_class_rows"] == 0
allp = d["a1_all"]["pct"]; assert allp == 29.8
assert sum(t["a1"]["pct"] < allp for t in T) == 5
R = d["today"]; assert len(R) == 11
first, second = [r for r in R if r["race"] <= 5], [r for r in R if r["race"] >= 6]
assert len(first) == 6 and len(second) == 5
from collections import Counter
c = Counter(r["race"] for r in R); assert sorted(k for k, v in c.items() if v == 2) == [2, 5, 9, 11]

DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
e = {}
e["s1"] = {"T1": "住之江初日|12/12", "T2": "出走47機の機歴上位6機は", "T3": "2連対率では16番手以下",
           "T4": "機歴1〜7位は今日の出走表になし", "T5": "データで読むボートレース"}
s2 = {"T1": "機歴上位6機|住之江", "T2": "2/5", "T3": "今日の47機で機歴上位の6機",
      "T4": "機歴", "T5": "号機", "T6": "2連対率", "T7": "47機中", "T8": "A1級騎乗"}
i = 9
for t in T:
    for v in (f"{t['rank']}位", f"{t['motor']}号機", f"{t['motor_2r']:.2f}%", f"{t['r2_rank47']}番手", f"{t['a1']['pct']:.1f}%"):
        s2[f"T{i}"] = v; i += 1
s2[f"T{i}"] = f"今日の47機の中央値は{med:.2f}%"; i += 1
s2[f"T{i}"] = f"A1級騎乗は65機全体で{allp:.1f}%"; i += 1
s2[f"T{i}"] = ("BOAT RACE公式の競走成績と番組表を独自に集計。機歴は住之江の2026/4/3〜12/5の開催分で、"
               "乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して65機で並べた順位。"
               "2連対率は12/12の番組表の値で、47機中は今日出走する47機の中の順位、同率は上の順位。"
               "A1級騎乗は同じ期間にA1級の選手が乗った出走の割合")
e["s2"] = s2
FOOT = "BOAT RACE公式の番組表を独自に集計。号艇は12/12の番組表の枠番で、進入は変わることがある"
def slots(page, rows, rng, note):
    s = {"T1": "今日の出番|住之江", "T2": f"{page}/5", "T3": f"今日12/12の出番、{rng}",
         "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
    i = 9
    for r in rows:
        for v in (f"{r['race']}R", f"{r['boat']}号艇", r["name"], f"{r['motor']}号機", f"{r['rank']}位"):
            s[f"T{i}"] = v; i += 1
    s[f"T{i}"] = note; s[f"T{i+1}"] = FOOT
    return s
e["s3"] = slots(3, first, "1R〜5R", "2Rと5Rには2機ずつ")
e["s4"] = slots(4, second, "9R〜11R", "9Rと11Rにも2機ずつ")
e["s5"] = {"T1": "まとめ|住之江", "T2": "5/5", "T3": "まとめ",
           "T4": "今日の47機で機歴上位6機は、2連対率ではすべて16番手以下",
           "T5": "機歴1〜7位の7機は今日の出走表になし",
           "T6": f"6機中5機は、A1級騎乗が全体の{allp:.1f}%より低い",
           "T7": "6機で今日11走、2R、5R、9R、11Rに2機ずつ",
           "T8": "着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。",
           "T9": DIS}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in e.items():
    print(f"## {k}"); [print(f"- {a}: {b}") for a, b in v.items()]
