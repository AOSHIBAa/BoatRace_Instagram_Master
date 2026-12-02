"""2026-12-02 住之江 2連対率と機歴のズレ: data.json から expected.json を作る(数字は全部 data.json から)。"""
import json
from collections import defaultdict
from pathlib import Path
F = Path("handoff/slides/2026-12-02-suminoe-2r-vs-kireki")
d = json.loads((F / "data.json").read_text(encoding="utf-8"))
N = d["n_motors"]; g = d["groups"]
md = lambda s: f"{int(s[5:7])}/{int(s[8:10])}"
p = lambda x: f"{x:.1f}%"
gap = d["gap"]
e = {}
e["s1"] = {"T1": "住之江2日目|12/2", "T2": "2連対率は中央値超えでも", "T3": f"機歴は40位以下の{len(gap)}機",
           "T4": "公式の数字と展示の速さのズレ", "T5": "データで読むボートレース"}
s2 = {"T1": "2連対率と機歴|住之江", "T2": "2/5", "T3": "2連対率は中央値超え、機歴は下位",
      "T4": "号機", "T5": "2連対率", "T6": "機歴"}
i = 7
for m in gap:
    s2[f"T{i}"] = f"{m['motor']}号機"; s2[f"T{i+1}"] = f"{m['motor_2r']:.2f}%"; s2[f"T{i+2}"] = f"{m['kireki']}位"; i += 3
w = gap[0]
s2[f"T{i}"] = f"{w['motor']}号機は2連対率が{N}機中{w['r2_rank']}位、機歴は{N}機中{w['kireki']}位"
s2[f"T{i+1}"] = (f"BOAT RACE公式の番組表と競走成績を独自に集計。2連対率は12/2時点の最新の番組表の数字で、{N}機の中央値は{d['motor_2r_median']:.2f}%。"
                 f"機歴は乗り手のクセを除いた展示タイムの速さの順位で、{md(d['last_day'])}までのデータで計算")
e["s2"] = s2
e["s3"] = {"T1": f"{md(d['first_day'])}〜{md(d['last_day'])}|住之江", "T2": "3/5", "T3": "全体より展示1〜2位は少ない",
           "T4": "モーター", "T5": "展示1〜2位", "T6": "2連対", "T7": "A1級",
           "T8": "機歴1〜10位", "T9": p(g["top10"]["ex_top2_pct"]), "T10": p(g["top10"]["r2_pct"]), "T11": p(g["top10"]["a1_pct"]),
           "T12": f"この{len(gap)}機", "T13": p(g["gap"]["ex_top2_pct"]), "T14": p(g["gap"]["r2_pct"]), "T15": p(g["gap"]["a1_pct"]),
           "T16": f"全{N}機", "T17": p(g["all"]["ex_top2_pct"]), "T18": p(g["all"]["r2_pct"]), "T19": p(g["all"]["a1_pct"]),
           "T20": f"{len(gap)}機はA1級が乗った割合が3つの中で一番高い",
           "T21": (f"BOAT RACE公式の競走成績と番組表を独自に集計。住之江の2026/{md(d['first_day'])}〜{md(d['last_day'])}の{d['races']}レース。"
                   "展示1〜2位はレース内の展示タイム順、2連対はこの期間の実際の着順、A1級は乗った選手の級別の割合。8機は2連対率で選んだため、2連対は高く出やすい")}
assert g["gap"]["a1_pct"] > max(g["top10"]["a1_pct"], g["all"]["a1_pct"])
by = defaultdict(list)
for t in d["today"]:
    by[t["motor"]].append(f"{t['race']}R{t['boat']}号艇")
s4 = {"T1": "今日の出番|住之江", "T2": "4/5", "T3": f"今日12/2、{len(gap)}機すべて出走"}
assert all(m["motor"] in by for m in gap)
i = 4
for m in gap:
    s4[f"T{i}"] = f"{m['motor']}号機"; s4[f"T{i+1}"] = "、".join(by[m["motor"]]); i += 2
pv = d["prev_day"]
s4[f"T{i}"] = f"初日12/1の{len(gap)}機は{pv['n']}走で展示1〜2位は{pv['ex_top2']}回、2連対は{pv['r2']}回"
s4[f"T{i+1}"] = "BOAT RACE公式の番組表と競走成績を独自に集計。号艇は枠番。選手名はキャプションに掲載"
e["s4"] = s4
e["s5"] = {"T1": "まとめ|住之江", "T2": "5/5", "T3": "2つの数字の読み方",
           "T4": "2連対率", "T5": "乗り手の腕も入った結果の数字",
           "T6": "機歴", "T7": "乗り手のクセを除いた展示タイムの速さ",
           "T8": "2つがズレるモーターは、今節の乗り手と展示タイムをあわせて見るのが手がかりになります。",
           "T9": "展示タイムは直線寄りの指標で、まわり足は反映されにくい。着順は乗り手や進入、スタートにも左右されます。",
           "T10": "BOAT RACE公式の番組表と競走成績を独自に集計",
           "T11": "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
for s, it in e.items():
    for k, v in it.items(): print(s, k, v)
