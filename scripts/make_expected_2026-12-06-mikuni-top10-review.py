"""data.json から expected.json を作る(2026-12-06 三国 新節初日 前節の答え合わせ)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-06-mikuni-top10-review")
d = json.load(open(F / "data.json", encoding="utf-8"))
T, O, A = d["summary"]["top10"], d["summary"]["others"], d["summary"]["all"]
m45 = [x for x in d["pre_top10"] if x["pre_rank"] == 1][0]
assert m45["motor"] == "45" and m45["names"] == ["後藤盛也"] and m45["classes"] == ["B1"]
wins = [r for r in m45["ride_list"] if r["pos"] == "1"]
assert all(r["boat"] >= 2 for r in wins)
blank = sum(1 for r in m45["ride_list"] if r["pos"] == "")
big = sorted(wins, key=lambda r: -r["sanrentan"][1])[:2]
big.sort(key=lambda r: (r["date"], r["race"]))
md = lambda s: f'{int(s[5:7])}/{int(s[8:10])}'
today = d["today_top10"]
n_used = len({r["motor"] for r in today})
idle = [x for x in d["cur_top10"] if not x["in_use"]]
r8 = [r for r in today if r["race"] == 8 and r["boat"] == 1][0]
cur55 = [x for x in d["cur_top10"] if x["motor"] == "55"][0]
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
N = 5
e = {}
e["s1"] = {"T1": "三国初日|12/6", "T2": "前節の答え合わせ", "T3": "機歴トップ10",
           "T4": f'展示1〜2位は{T["ex_top2_pct"]}%、トップ10以外は{O["ex_top2_pct"]}%', "T5": "データで読むボートレース"}
e["s2"] = {"T1": "前節の答え合わせ|三国", "T2": f"2/{N}", "T3": "節前の機歴トップ10は展示で上位",
           "T4": f'11/21〜11/26の{d["races_prev_series"]}レース、{A["rides"]}走',
           "T5": "機歴トップ10", "T6": f'{T["rides"]}走', "T7": "それ以外", "T8": f'{O["rides"]}走',
           "T9": "展示1〜2位", "T10": f'{T["ex_top2_pct"]}%', "T11": f'{O["ex_top2_pct"]}%',
           "T12": "2連対", "T13": f'{T["top2_pct"]}%', "T14": f'{O["top2_pct"]}%',
           "T15": "1着", "T16": f'{T["wins_pct"]}%', "T17": f'{O["wins_pct"]}%',
           "T18": "展示の差は大きく、着順の差は小さめ",
           "T19": f'A1級が乗った割合はトップ10側{T["a1_pct"]}%、それ以外{O["a1_pct"]}%。6日間だけの結果で、数字は大きく振れる',
           "T20": f'BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜11/20の{d["pre_races"]}レースで計算した節前の順位で、トップ10の10機はすべて前節に出走。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい'}
e["s3"] = {"T1": "節前の機歴1位|三国", "T2": f"3/{N}", "T3": f'45号機はB1級の後藤盛也',
           "T4": "展示1〜2位", "T5": f'{m45["rides"]}走中{m45["ex_top2"]}回',
           "T6": "1着", "T7": f'{m45["rides"]}走中{m45["wins"]}回', "T8": "1着4回はすべて2〜6号艇から",
           "T9": f'{md(big[0]["date"])}の{big[0]["race"]}R', "T10": f'{big[0]["boat"]}号艇から1着', "T11": f'3連単{big[0]["sanrentan"][1]}円',
           "T12": f'{md(big[1]["date"])}の{big[1]["race"]}R', "T13": f'{big[1]["boat"]}号艇から1着', "T14": f'3連単{big[1]["sanrentan"][1]}円',
           "T15": f'着順のない{blank}走を含む{m45["rides"]}走。走数が少なく、数字は大きく振れる',
           "T16": "BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。三国11/21〜11/26。号艇は枠番。展示順位は各レース内の展示タイムの順で、同タイムは上位扱い。払戻金は100円あたり。45号機は最新の機歴で2位、今日12/6の出走表にはいない"}
assert e["s3"]["T8"] == f'1着{m45["wins"]}回はすべて2〜6号艇から'
s4 = {"T1": "今日の出番|三国", "T2": f"4/{N}", "T3": f'今日12/6、機歴トップ10は{n_used}機で{len(today)}走',
      "T4": "レース", "T5": "枠", "T6": "選手", "T7": "モーター", "T8": "機歴"}
i = 9
for r in today:
    for v in [f'{r["race"]}R', f'{r["boat"]}号艇', r["name"], f'{r["motor"]}号機', f'{r["rank"]}位']:
        s4[f"T{i}"] = v; i += 1
s4[f"T{i}"] = "機歴" + "、".join(f'{x["rank"]}位{x["motor"]}号機' for x in idle) + "は今日の出走表にいない"; i += 1
s4[f"T{i}"] = f'BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜11/26の{d["cur_races"]}レースで計算した最新の順位。今日の出番は12/6の番組表。号艇は枠番。55号機の公式2連対率は{cur55["motor_2r"]:.2f}%で、{d["n_motors"]}機の中央値{d["motor_2r_median_cur"]:.2f}%を下回る'
e["s4"] = s4
e["s5"] = {"T1": "まとめ|三国", "T2": f"5/{N}", "T3": "まとめ",
           "T4": f'節前の機歴トップ10は、前節{T["rides"]}走で展示1〜2位{T["ex_top2_pct"]}%。それ以外は{O["ex_top2_pct"]}%。',
           "T5": f'2連対は{T["top2_pct"]}%と{O["top2_pct"]}%で、着順の差は展示ほど大きくなかった。',
           "T6": f'節前の機歴1位45号機は{m45["rides"]}走で展示1〜2位{m45["ex_top2"]}回、1着{m45["wins"]}回。',
           "T7": f'今日は機歴トップ10の{n_used}機が{len(today)}走。8Rは1号艇に機歴{r8["rank"]}位の{r8["motor"]}号機。',
           "T8": "着順は乗り手や枠、スタートにも左右され、6日間だけでは大きく振れます。",
           "T9": "BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。三国の現行モーター、2026/4/5〜11/26の開催分",
           "T10": DIS}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=1))
