"""2026-11-30 尼崎 外からの1着と機歴: data.json から expected.json を作る(数字は全部 data.json から)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-11-30-amagasaki-outer-wins")
d = json.loads((F / "data.json").read_text(encoding="utf-8"))
t, bb, bc = d["tiers"], d["by_boat"], d["by_class"]
p = lambda x: f"{x:.1f}%"
md = lambda s: f"{int(s[5:7])}/{int(s[8:10])}"
wins = d["series_wins"]
top_w = sum(1 for w in wins if w["kireki"] <= 20)
sr = d["series"]
n_races_series = 36
e = {}
e["s1"] = {"T1": "尼崎4日目|11/30", "T2": f"外から1着の{len(wins)}回",
           "T3": f"{top_w}回は機歴20位以内", "T4": "4〜6号艇の勝ちとモーター", "T5": "データで読むボートレース"}
s2 = {"T1": "今節の外からの1着|尼崎", "T2": "2/5", "T3": f"11/27〜11/29の{n_races_series}レース",
      "T4": "レース", "T5": "号艇と号機", "T6": "機歴", "T7": "3連単"}
i = 8
for w in wins:
    s2[f"T{i}"] = f"{int(w['date'][8:10])}日{w['race']}R"
    s2[f"T{i+1}"] = f"{w['boat']}号艇{w['motor']}号機"
    s2[f"T{i+2}"] = f"{w['kireki']}位"
    s2[f"T{i+3}"] = f"{w['sanrentan'][1]}円"
    i += 4
s2[f"T{i}"] = f"4〜6号艇で機歴20位以内は{sr['top']['n']}走で1着{sr['top']['win']}回、それ以外は{sr['rest']['n']}走で1着{sr['rest']['win']}回"
s2[f"T{i+1}"] = "BOAT RACE公式の競走成績と払戻金を独自に集計。機歴は各日の前日までのデータで計算した63機中の順位。号艇は枠番で、29日9Rの6号艇は4コースから進入"
e["s2"] = s2
n_ranked = t["t1_20"]["n"] + t["t21_40"]["n"] + t["t41"]["n"]
e["s3"] = {"T1": f"{md(d['first_day'])}〜{md(d['last_day'])}|尼崎", "T2": "3/5", "T3": "4〜6号艇の1着率",
           "T4": "機歴", "T5": "1着", "T6": "2連対",
           "T7": "1〜20位", "T8": p(t["t1_20"]["win_pct"]), "T9": p(t["t1_20"]["top2_pct"]),
           "T10": "21〜40位", "T11": p(t["t21_40"]["win_pct"]), "T12": p(t["t21_40"]["top2_pct"]),
           "T13": "41位以下", "T14": p(t["t41"]["win_pct"]), "T15": p(t["t41"]["top2_pct"]),
           "T16": f"A1級だけで比べても1〜20位{p(bc['A1_top']['win_pct'])}、それ以外{p(bc['A1_rest']['win_pct'])}",
           "T17": f"BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/{md(d['first_day'])}〜{md(d['last_day'])}の{d['races']}レース、4〜6号艇で機歴が出せた{n_ranked}走。機歴は2026/4/17からの現行モーターで、各レースの前日までのデータで計算"}
e["s4"] = {"T1": "号艇別|尼崎", "T2": "4/5", "T3": "1着率を枠ごとに", "T4": "号艇", "T5": "機歴20位以内", "T6": "それ以外"}
i = 7
for b in (4, 5, 6):
    e["s4"][f"T{i}"] = f"{b}号艇"
    e["s4"][f"T{i+1}"] = p(bb[f"{b}_top"]["win_pct"])
    e["s4"][f"T{i+2}"] = p(bb[f"{b}_rest"]["win_pct"])
    i += 3
e["s4"]["T16"] = "4号艇と5号艇は差があり、6号艇はほぼ同じ"
e["s4"]["T17"] = f"BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/{md(d['first_day'])}〜{md(d['last_day'])}。それ以外は機歴21位以下と順位が出せない機。展示タイムは直線寄りの指標で、まわり足は反映されにくい"
today4 = [x for x in d["today"] if x["boat"] == 4]
s5 = {"T1": "今日の出番|尼崎", "T2": "5/5", "T3": "今日11/30、4号艇の機歴20位以内"}
i = 4
for x in today4:
    s5[f"T{i}"] = f"{x['race']}R"
    s5[f"T{i+1}"] = f"{x['motor']}号機、機歴{x['kireki']}位"
    i += 2
s5[f"T{i}"] = "まとめ"
s5[f"T{i+1}"] = (f"4〜6号艇の1着率は機歴1〜20位が{p(t['t1_20']['win_pct'])}、41位以下が{p(t['t41']['win_pct'])}。"
                 f"今節も外からの1着{len(wins)}回のうち{top_w}回が20位以内。")
s5[f"T{i+2}"] = "着順は乗り手や進入、スタートにも左右されます。"
s5[f"T{i+3}"] = f"BOAT RACE公式の競走成績と番組表を独自に集計。今日の機歴は11/29までのデータで{d['n_ranked_today']}機中の順位。選手名はキャプションに掲載"
s5[f"T{i+4}"] = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
e["s5"] = s5
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=1))
