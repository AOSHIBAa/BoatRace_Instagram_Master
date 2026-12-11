"""data.json から expected.json を作る(2026-12-11 びわこ 新節初日 機歴トップ10のモーターは誰の手に)。"""
import json
from pathlib import Path

F = Path("handoff/slides/2026-12-11-biwako-top10-motors")
d = json.load(open(F / "data.json", encoding="utf-8"))
assert d["n_motors"] == 62 and d["period"] == "2026-04-08〜2026-12-07"
assert d["new_series_check"]["overlap_riders"] == 0
med = round(d["motor_2r_median"], 2); assert med == 32.72
T = [t for t in d["top10"] if t["rides"]]
assert [t["rank"] for t in T] == [1, 4, 6, 7, 8, 10]
absent = [t for t in d["top10"] if not t["rides"]]
assert [(t["rank"], t["motor"]) for t in absent] == [(2, 11), (3, 25), (5, 18), (9, 37)]
assert all(len(t["names"]) == 1 and len(t["classes"]) == 1 and t["motor_2r_program"] == [t["motor_2r_motors_json"]] for t in T)
below = [t for t in T if t["motor_2r_program"][0] < med]
assert [(t["rank"], t["motor"]) for t in below] == [(7, 58), (8, 51)]
R = d["top10_today"]; assert len(R) == 10
first, second = [r for r in R if r["race"] <= 5], [r for r in R if r["race"] >= 6]
assert len(first) == 5 and len(second) == 5
assert sorted(r["rank"] for r in R if r["race"] == 1) == [1, 8]
assert sorted(r["rank"] for r in R if r["race"] == 8) == [7, 8]
assert {r["race"] for r in R if [x["race"] for x in R].count(r["race"]) == 2} == {1, 8}
a1 = d["class_count_today"]["A1"]; a1_top = [t for t in T if t["classes"] == ["A1"]]
assert a1 == 8 and len(a1_top) == 2

DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
N = 5
e = {}
e["s1"] = {"T1": "びわこ初日|12/11", "T2": "機歴トップ10の", "T3": "モーターは誰の手に",
           "T4": f"トップ10中{len(T)}機が出走、今日{len(R)}走", "T5": "データで読むボートレース"}
s2 = {"T1": "機歴トップ10|びわこ", "T2": f"2/{N}", "T3": f"今日乗る{len(T)}機と選手",
      "T4": "機歴", "T5": "号機", "T6": "今節の選手", "T7": "級別", "T8": "2連対率"}
k = 9
for t in T:
    for v in (f'{t["rank"]}位', f'{t["motor"]}号機', t["names"][0], t["classes"][0], f'{t["motor_2r_program"][0]:.2f}%'):
        s2[f"T{k}"] = v; k += 1
assert k == 39
s2["T39"] = f"62機の中央値は{med:.2f}%"
s2["T40"] = "7位58号機と8位51号機は中央値未満"
s2["T41"] = ("BOAT RACE公式の競走成績と番組表を独自に集計。機歴はびわこの2026/4/8〜12/7の開催分で、乗り手のクセを除いた展示タイムの速さを"
             "62機で並べた順位。2連対率は12/11の番組表の値。機歴2位11号機、3位25号機、5位18号機、9位37号機は今日の出走表になし")
e["s2"] = s2
FOOT = "BOAT RACE公式の番組表を独自に集計。号艇は12/11の番組表の枠番で、進入は変わることがある"
for sn, rows, label, note in (("s3", first, "1R〜5R", "1Rには機歴1位と8位がそろう"),
                              ("s4", second, "6R〜11R", "8Rには機歴7位と8位がそろう")):
    s = {"T1": "今日の出番|びわこ", "T2": f"{sn[1]}/{N}", "T3": f"今日12/11の出番、{label}",
         "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
    k = 9
    for r in rows:
        for v in (f'{r["race"]}R', f'{r["boat"]}号艇', r["name"], f'{r["motor"]}号機', f'{r["rank"]}位'):
            s[f"T{k}"] = v; k += 1
    assert k == 34
    s["T34"] = note
    s["T35"] = FOOT
    e[sn] = s
e["s5"] = {"T1": "まとめ|びわこ", "T2": f"5/{N}", "T3": "まとめ",
           "T4": "機歴1位の40号機は、今節B1級の高田綾選手",
           "T5": f"トップ10の{len(T)}機が今日{len(R)}走、1Rと8Rに2機ずつ",
           "T6": "7位58号機と8位51号機は2連対率が中央値未満",
           "T7": f"A1級{a1}人のうち、トップ10を引いたのは{len(a1_top)}人",
           "T8": "着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。",
           "T9": DIS}
assert T[0]["motor"] == 40 and T[0]["names"] == ["高田綾"] and T[0]["classes"] == ["B1"]
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
for s, items in e.items():
    print("##", s)
    for k2, v in items.items():
        print(f"- {k2}: {v}")
