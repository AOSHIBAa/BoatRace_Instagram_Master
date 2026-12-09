"""data.json から expected.json を作る(2026-12-09 尼崎2日目 機歴トップ5とB2級)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-09-amagasaki-b2-top-motors")
d = json.load(open(F / "data.json", encoding="utf-8"))
T5 = d["top10"][:5]
assert [t["rank"] for t in T5] == [1, 2, 3, 4, 5]
assert [t["class"] for t in T5] == ["A1", "B2", "B2", "B2", "B2"]
assert d["n_motors"] == 63 and d["n_racers_today"] == 46 and d["class_counts_today"]["B2"] == 12
ms = json.load(open("data/analysis/motors.json", encoding="utf-8"))["尼崎"]["motors"]
top2r = max(ms, key=lambda m: m["motor_2r"])
assert str(top2r["motor"]) == "61" and sum(m["motor_2r"] >= top2r["motor_2r"] for m in ms) == 1
b2 = d["summary"]["b2"]
assert (b2["rides"], b2["ex_top2"], b2["top2"], b2["wins"]) == (7, 3, 1, 0)
today_b2 = [t for t in d["today"] if t["class"] == "B2"]
assert len(today_b2) == 5 and all(t["boat"] >= 3 for t in today_b2)
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
N = 5
e = {}
e["s1"] = {"T1": "尼崎2日目|12/9", "T2": "機歴トップ5のうち", "T3": "4機はB2級の手に",
           "T4": "機歴2位〜5位の乗り手はすべてB2級", "T5": "データで読むボートレース"}
s2 = {"T1": "機歴トップ5|尼崎", "T2": f"2/{N}", "T3": "上位5機の乗り手と級別",
      "T4": "機歴", "T5": "号機", "T6": "選手", "T7": "級別", "T8": "2連対率"}
k = 9
for t in T5:
    for v in (f'{t["rank"]}位', f'{t["motor"]}号機', t["name"], t["class"], f'{t["motor_2r"]}%'):
        s2[f"T{k}"] = v; k += 1
s2["T34"] = f'今節の{d["n_racers_today"]}人のうちB2級は{d["class_counts_today"]["B2"]}人'
s2["T35"] = ("BOAT RACE公式の競走成績と番組表を独自に集計。機歴は尼崎の2026/4/17から今節初日12/8までの開催分で、乗り手のクセを除いた"
             "展示タイムの速さを、走数とばらつきも加味して63機で並べた順位。級別と2連対率は12/9の番組表で、今節出走のない機の2連対率は最新の番組表の値")
e["s2"] = s2
s3 = {"T1": "初日の成績|尼崎", "T2": f"3/{N}", "T3": "初日12/8の上位5機",
      "T4": "選手", "T5": "機歴", "T6": "展示1〜2位", "T7": "着順"}
k = 8
for t in T5:
    rides = sorted([x for x in d["day1"] if x["motor"] == t["motor"]], key=lambda x: x["race"])
    for v in (t["name"], f'{t["rank"]}位', f'{sum(x["ex_rank"] <= 2 for x in rides)}/{len(rides)}',
              "、".join(f'{x["pos"]}着' for x in rides)):
        s3[f"T{k}"] = v; k += 1
s3["T28"] = f'B2級の4機は7走で展示1〜2位{b2["ex_top2"]}回、2連対{b2["top2"]}回'
s3["T29"] = "1日だけの結果で、数字は大きく振れる"
s3["T30"] = ("BOAT RACE公式の競走成績を独自に集計。尼崎12/8の12レース。数字は回数/走数、着順はレース順。"
             "展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい")
e["s3"] = s3
s4 = {"T1": "今日の出番|尼崎", "T2": f"4/{N}", "T3": "今日12/9の出番",
      "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
k = 9
for t in sorted(d["today"], key=lambda x: (x["race"], x["boat"])):
    for v in (f'{t["race"]}R', f'{t["boat"]}号艇', t["name"], f'{t["motor"]}号機', f'{t["rank"]}位'):
        s4[f"T{k}"] = v; k += 1
assert k == 44
s4["T44"] = "B2級の4機は今日5走、すべて3〜6号艇"
s4["T45"] = "BOAT RACE公式の番組表を独自に集計。号艇は12/9の番組表の枠番で、進入は変わることがある"
e["s4"] = s4
e["s5"] = {"T1": "まとめ|尼崎", "T2": f"5/{N}", "T3": "まとめ",
           "T4": "機歴トップ5のうち2位〜5位の4機はB2級が乗る",
           "T5": "61号機は2連対率48.11%で63機中1位、乗るのはB2級の宮城那菜",
           "T6": "初日はB2級の4機が7走で展示1〜2位3回、2連対1回",
           "T7": "今日はB2級の4機が5走、すべて3〜6号艇",
           "T8": "着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。",
           "T9": DIS}
assert top2r["motor_2r"] == 48.11 and [t for t in T5 if t["motor"] == "61"][0]["name"] == "宮城那菜"
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
for s, items in e.items():
    print("##", s)
    for k2, v in items.items(): print(f"- {k2}: {v}")
