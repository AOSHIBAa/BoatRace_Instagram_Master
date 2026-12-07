"""data.json から expected.json を作る(2026-12-07 びわこ最終日 優勝戦の6機)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-07-biwako-final-motors")
d = json.load(open(F / "data.json", encoding="utf-8"))
P = {p["boat"]: p for p in d["final"]}
assert all(p["n"] == 9 and p["nopos"] == 0 for p in P.values())
ranks = [p["rank"] for p in P.values()]
lo, hi = min(ranks), max(ranks)
assert (lo, hi) == (1, 38) and P[1]["rank"] == 38 and P[2]["rank"] == 1 and P[4]["rank"] == 4
assert sorted(ranks)[:2] == [1, 4] and sorted(ranks)[2] > 10
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
N = 4
e = {}
e["s1"] = {"T1": "びわこ最終日|12/7", "T2": "優勝戦の6機を", "T3": "機歴で格付け",
           "T4": f'1号艇は機歴{P[1]["rank"]}位、2号艇は機歴{P[2]["rank"]}位', "T5": "データで読むボートレース"}
s2 = {"T1": "優勝戦|びわこ", "T2": f"2/{N}", "T3": f"6機の機歴は{lo}位〜{hi}位",
      "T4": "枠", "T5": "選手", "T6": "号機", "T7": "機歴", "T8": "2連対率"}
k = 9
for b in range(1, 7):
    p = P[b]
    for v in (f"{b}号艇", p["name"], f'{p["motor"]}号機', f'{p["rank"]}位', f'{p["motor_2r"]}%'):
        s2[f"T{k}"] = v; k += 1
s2["T39"] = f'機歴10位以内は2号艇の{P[2]["motor"]}号機と4号艇の{P[4]["motor"]}号機'
s2["T40"] = (f'BOAT RACE公式の競走成績と番組表を独自に集計。機歴はびわこの2026/4/8〜12/6の開催分で、'
             f'乗り手のクセを除いた展示タイムの速さで{d["n_motors"]}機を並べた順位。2連対率は12/7の番組表のモーター2連対率')
e["s2"] = s2
s3 = {"T1": "今節の成績|びわこ", "T2": f"3/{N}", "T3": "6人の今節5日間の成績",
      "T4": "選手", "T5": "機歴", "T6": "展示1〜2位", "T7": "1着", "T8": "2連対"}
k = 9
for b in range(1, 7):
    p = P[b]
    for v in (p["name"], f'{p["rank"]}位', f'{p["ex12"]}/{p["n"]}', f'{p["w"]}/{p["n"]}', f'{p["r2"]}/{p["n"]}'):
        s3[f"T{k}"] = v; k += 1
s3["T39"] = f'1号艇の{P[1]["name"]}は9走で2連対{P[1]["r2"]}回'
s3["T40"] = "5日間だけの結果で、数字は大きく振れる"
s3["T41"] = ("BOAT RACE公式の競走成績を独自に集計。びわこ12/1〜12/6で、12/2はレースなし。数字は回数/走数。"
             "展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい")
e["s3"] = s3
e["s4"] = {"T1": "まとめ|びわこ", "T2": f"4/{N}", "T3": "まとめ",
           "T4": f"優勝戦の6機は機歴{lo}位〜{hi}位",
           "T5": f'1号艇の{P[1]["motor"]}号機は機歴{P[1]["rank"]}位、今節9走で2連対{P[1]["r2"]}回',
           "T6": f'2号艇の{P[2]["motor"]}号機は機歴{P[2]["rank"]}位、今節の展示1〜2位は9走で{P[2]["ex12"]}回',
           "T7": f'4号艇の{P[4]["motor"]}号機は機歴{P[4]["rank"]}位、今節9走で2連対{P[4]["r2"]}回',
           "T8": "着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。",
           "T9": DIS}
json.dump(e, open(F / "expected.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for s, it in e.items():
    for t, v in it.items():
        print(s, t, v)
