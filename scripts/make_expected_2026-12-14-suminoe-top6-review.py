"""data.json から expected.json を作る(2026-12-14 住之江3日目 12/12に取り上げた機歴上位6機の2日間の答え合わせ)。"""
import json
from collections import OrderedDict, Counter
from pathlib import Path

F = Path("handoff/slides/2026-12-14-suminoe-top6-review")
d = json.load(open(F / "data.json", encoding="utf-8"))
S, O = d["six"], d["others"]
assert (S["n"], S["ex12"], S["r2"], S["win"]) == (18, 10, 9, 6) and (O["n"], O["ex12"], O["r2"], O["win"]) == (126, 42, 39, 18)
assert S["n"] + O["n"] == 144 and d["races_per_day"] == {"2026-12-12": 12, "2026-12-13": 12}
assert all(v["win"] == 1 for v in d["per_motor"].values())
wins = [r for r in d["six_runs"] if r["pos"] == 1]
assert len(wins) == 6 and all(len(r["sanrentan"]) == 1 for r in wins)
assert sum(r["boat"] == 1 for r in wins) == 4
assert d["a1_six"] == 0
pct = lambda a, b: f"{100 * a / b:.1f}%"
ORDER = [30, 13, 12, 52, 61, 36]
wm = {r["motor"]: r for r in wins}
T = d["today"]; assert len(T) == 12
cls = Counter({r["name"]: r["class"] for r in T}.values()); assert cls == {"B1": 3, "A2": 3}
byrace = OrderedDict()
for r in T:
    byrace.setdefault(r["race"], []).append(f"{r['boat']}号艇{r['motor']}号機")
c = {k: len(v) for k, v in byrace.items()}
assert [k for k, v in c.items() if v == 3] == [2] and [k for k, v in c.items() if v == 2] == [11, 12]

DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
SRC6 = "6機は12/12に取り上げた、住之江の2026/4/3〜12/5の開催分の機歴で8・9・11・13・14・15位のモーター"
e = {}
e["s1"] = {"T1": "住之江3日目|12/14", "T2": "12/12の機歴上位6機", "T3": "18走で1着6回",
           "T4": "6機すべてが1着1回", "T5": "データで読むボートレース"}
e["s2"] = {"T1": "答え合わせ|住之江", "T2": "2/5", "T3": "12/12〜12/13の144走",
           "T4": "展示1〜2位", "T5": "2連対", "T6": "1着",
           "T7": "6機", "T8": f"{S['n']}走", "T9": f"{S['ex12']}回", "T10": f"{S['r2']}回", "T11": f"{S['win']}回",
           "T12": "それ以外", "T13": f"{O['n']}走", "T14": f"{O['ex12']}回", "T15": f"{O['r2']}回", "T16": f"{O['win']}回",
           "T17": f"1着の割合は6機{pct(S['win'], S['n'])}、それ以外{pct(O['win'], O['n'])}",
           "T18": "6機の1着6回のうち4回は1号艇",
           "T19": "BOAT RACE公式の競走成績を独自に集計。" + SRC6 + "。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。それ以外の126走には着順のない2走を含む"}
s3 = {"T1": "6機の1着|住之江", "T2": "3/5", "T3": "6機はそれぞれ1着1回",
      "T4": "号機", "T5": "1着のレース", "T6": "枠", "T7": "3連単"}
i = 8
for k in ORDER:
    r = wm[k]
    for v in (f"{k}号機", f"{r['date'][5:7].lstrip('0')}/{r['date'][8:10].lstrip('0')}の{r['race']}R", f"{r['boat']}号艇", f"{int(r['sanrentan'][0])}円"):
        s3[f"T{i}"] = v; i += 1
s3[f"T{i}"] = "12/12の9Rは6号艇から1着"; i += 1
s3[f"T{i}"] = "BOAT RACE公式の競走成績と払戻金を独自に集計。" + SRC6 + "。枠は番組表の枠番。3連単は100円あたりの払戻金"
e["s3"] = s3
s4 = {"T1": "今日の出番|住之江", "T2": "4/5", "T3": "今日12/14の出番", "T4": "レース", "T5": "枠と号機"}
i = 6
for race, cells in byrace.items():
    s4[f"T{i}"] = f"{race}R"; s4[f"T{i+1}"] = "、".join(cells); i += 2
s4[f"T{i}"] = "乗り手はB1級3人とA2級3人"; i += 1
s4[f"T{i}"] = "BOAT RACE公式の番組表を独自に集計。号艇は12/14の番組表の枠番で、進入は変わることがある"
e["s4"] = s4
e["s5"] = {"T1": "まとめ|住之江", "T2": "5/5", "T3": "まとめ",
           "T4": "12/12に取り上げた6機は、2日間18走で1着6回",
           "T5": "6機すべてが1着1回、それ以外の126走は1着18回",
           "T6": "6機の1着6回のうち4回は1号艇から",
           "T7": "今日は6機で12走、2Rに3機、11Rと12Rに2機ずつ",
           "T8": "2日間だけの結果なので、数字は大きく振れます。着順は乗り手や枠にも左右されます。",
           "T9": DIS}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=1))
