"""data.json から expected.json を作る(2026-12-05 びわこ 機歴1位の40号機)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-05-biwako-top-motor40")
d = json.load(open(F / "data.json", encoding="utf-8"))
t1 = d["top5"][0]; others = d["top5"][1:]; S = d["summary"]
k, n, pct = t1["ex_top2_tie_upper"]
lo = min(x["ex_top2_tie_upper"][2] for x in others); hi = max(x["ex_top2_tie_upper"][2] for x in others)
r2rank = 1 + sum(1 for x in json.load(open("data/analysis/motors.json", encoding="utf-8"))["びわこ"]["motors"] if x["motor_2r"] > t1["motor_2r"])
a, b = d["ex_adj_rank2to5_display"]
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
e = {}
e["s1"] = {"T1": "びわこ4日目|12/5", "T2": f'{d["n_motors"]}機で機歴1位の', "T3": "40号機",
           "T4": f'今節{S["rides"]}走で2連対{S["top2"]}回、1着{S["wins"]}回', "T5": "データで読むボートレース"}
e["s2"] = {"T1": "機歴1位の40号機|びわこ", "T2": "2/4", "T3": f'{d["n_motors"]}機の中で1機だけ抜けた展示',
           "T4": "乗り手のクセを除いた展示タイム", "T5": f'{-t1["ex_adj"]:.3f}秒速い',
           "T6": f'レース内中央値との差から乗り手の平均を引いた値、{t1["starts"]}走', "T7": f"機歴2〜5位は{a}〜{b}秒速い",
           "T8": "展示1〜2位", "T9": f"{pct}%", "T10": f"{n}走中{k}回、機歴2〜5位は{lo}〜{hi}%",
           "T11": "乗った選手", "T12": f'{t1["riders"]}人中{t1["fast_n"]}人', "T13": "ほかの機に乗った時より平均で速かった",
           "T14": "公式2連対率", "T15": f'{t1["motor_2r"]:.2f}%', "T16": f'{d["n_motors"]}機中{r2rank}位',
           "T17": f'BOAT RACE公式の競走成績と番組表を独自に集計。びわこの2026/4/8〜12/4の開催分。機歴は乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して{d["n_motors"]}機で並べた順位。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。ほかの機の記録がない3人はレース内中央値と比べた。2連対率は各機の最新の番組表の値'}
s3 = {"T1": "今節の5走|びわこ", "T2": "3/4", "T3": f'B1級の大石真央が{S["rides"]}走で2連対{S["top2"]}回',
      "T4": "日付", "T5": "レース", "T6": "枠", "T7": "展示順位", "T8": "着順"}
i = 9
for r in d["rides"]:
    md = f'{int(r["date"][5:7])}/{int(r["date"][8:10])}'
    for v in [md, f'{r["race"]}R', f'{r["boat"]}号艇', f'{r["ex_rank"]}位', f'{r["pos"]}着']:
        s3[f"T{i}"] = v; i += 1
big = [r for r in d["rides"] if r["date"] == "2026-12-03" and r["race"] == 4][0]
s3[f"T{i}"] = f'12/3の4Rは{big["boat"]}号艇から1着、3連単{big["sanrentan"][1]}円'; i += 1
s3[f"T{i}"] = f'展示1〜2位は{S["rides"]}走中{S["ex_top2"]}回。{S["rides"]}走だけの結果で、数字は大きく振れる'; i += 1
s3[f"T{i}"] = "BOAT RACE公式の競走成績と払戻金を独自に集計。びわこ12/1〜12/4で、12/2はレースなし。展示順位は各レース内の展示タイムの順位で、同タイムは上位扱い。進入は5走とも枠どおり。展示タイムは直線寄りの指標で、まわり足は反映されにくい。払戻金は100円あたり"
e["s3"] = s3
td = d["today"]
e["s4"] = {"T1": "今日の出番|びわこ", "T2": "4/4", "T3": "今日12/5の40号機",
           "T4": f'{td[0]["race"]}R', "T5": f'{td[0]["boat"]}号艇', "T6": td[0]["name"],
           "T7": f'{td[1]["race"]}R', "T8": f'{td[1]["boat"]}号艇', "T9": td[1]["name"],
           "T10": "まとめ",
           "T11": f'40号機は乗り手のクセを除いた展示が平均{-t1["ex_adj"]:.3f}秒速く、{d["n_motors"]}機で機歴1位。今節は展示1〜2位が{S["rides"]}走中{S["ex_top2"]}回でも、2連対{S["top2"]}回、1着{S["wins"]}回。',
           "T12": "着順は乗り手や枠、スタートにも左右され、5走だけでは大きく振れます。",
           "T13": "BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。機歴はびわこの2026/4/8〜12/4、今節は12/1〜12/4。今日の出番は12/5の番組表",
           "T14": DIS}
assert all(r["entrance"] == str(r["boat"]) for r in d["rides"])
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=1))
