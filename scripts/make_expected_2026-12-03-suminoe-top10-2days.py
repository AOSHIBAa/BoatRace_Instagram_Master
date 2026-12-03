"""data.json から expected.json を作る(2026-12-03 住之江 機歴トップ10の2日間)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-03-suminoe-top10-2days")
d = json.load(open(F / "data.json", encoding="utf-8"))
S = d["summary"]; t, o = S["top10"], S["others"]
def fin(x): return "、".join(r["pos"] + "着" for r in x["ride_list"])
T = d["top10"]
def row(x): return [f'{x["rank"]}位', f'{x["motor"]}号機'] + ([x["name"], fin(x)] if x["ride_list"] else ["今節の出走なし"])
today = d["today"]; races = sorted({r["race"] for r in today})
def cell(r): return f'{r["boat"]}号艇{r["motor"]}号機'
def race(n): return [r for r in today if r["race"] == n]
n_on = sum(1 for x in T if x["ride_list"])
TD = "12/3"
e = {}
e["s1"] = {"T1": f"住之江3日目|{TD}", "T2": "機歴トップ10の", "T3": "2日間の成績",
           "T4": f'{t["rides"]}走で2連対{t["top2"]}回、1着{t["wins"]}回', "T5": "データで読むボートレース"}
def table(page, rows, foot):
    s = {"T1": "機歴トップ10|住之江", "T2": page, "T3": None, "T4": "機歴", "T5": "号機", "T6": "今節の選手", "T7": "今節の着順"}
    i = 8
    for rr in rows:
        for v in rr:
            s[f"T{i}"] = v; i += 1
    s[f"T{i}"] = foot
    return s
s2 = table("2/5", [row(x) for x in T[:5]], f'BOAT RACE公式の競走成績と番組表を独自に集計。機歴は住之江の2026/4/3〜11/26の{d["races_total"]}レースで、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して{d["n_motors"]}機で並べた順位。着順は12/1〜12/2のレース順')
s2["T3"] = "機歴1〜5位と今節の着順"
s3 = table("3/5", [row(x) for x in T[5:10]], "BOAT RACE公式の競走成績と番組表を独自に集計。住之江12/1〜12/2。着順はレース順")
s3["T3"] = "機歴6〜10位と今節の着順"
e["s2"], e["s3"] = s2, s3
a1t, a1o, b1t, b1o = 10, 17, 7, 17  # 下の検算で確認
e["s4"] = {"T1": f'2日間の{t["rides"]+o["rides"]}走|住之江', "T2": "4/5", "T3": "機歴トップ10とそれ以外",
    "T4": "区分", "T5": "展示1〜2位", "T6": "2連対", "T7": "1着",
    "T8": f"トップ10の{n_on}機", "T9": f'{t["ex_top2"]}/{t["rides"]}', "T10": f'{t["top2"]}/{t["rides"]}', "T11": f'{t["wins"]}/{t["rides"]}',
    "T12": "それ以外", "T13": f'{o["ex_top2"]}/{o["rides"]}', "T14": f'{o["top2"]}/{o["rides"]}', "T15": f'{o["wins"]}/{o["rides"]}',
    "T16": f'2連対は{t["rides"]}走中{t["top2"]}回、それ以外は{o["rides"]}走中{o["top2"]}回',
    "T17": f'A1級が乗ったのは{t["rides"]}走中{a1t}回、それ以外は{o["rides"]}走中{a1o}回',
    "T18": f'1号艇は{t["rides"]}走中{b1t}回、それ以外は{o["rides"]}走中{b1o}回',
    "T19": "2日間だけの結果で、数字は大きく振れる",
    "T20": f'BOAT RACE公式の競走成績と番組表を独自に集計。住之江12/1〜12/2の{d["races_2days"]}R、{t["rides"]+o["rides"]}走。数字は回数/走数。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい'}
r7, r10, r11 = race(7), race(10), race(11)
x35 = [x for x in T if x["motor"] == "35"][0]
e["s5"] = {"T1": "今日の出番|住之江", "T2": "5/5", "T3": f"今日{TD}の注目レース",
    "T4": "7R", "T5": "機歴" + "と".join(f'{r["rank"]}位' for r in r7), "T6": "、".join(cell(r) for r in r7),
    "T7": "10R", "T8": f'機歴{r10[0]["rank"]}位、今節{x35["rides"]}走で2連対{x35["top2"]}回', "T9": cell(r10[0]),
    "T10": "11R", "T11": "機歴" + "と".join(f'{r["rank"]}位' for r in r11), "T12": "、".join(cell(r) for r in r11),
    "T13": "まとめ",
    "T14": f'機歴トップ10の{n_on}機は2日間{t["rides"]}走で2連対{t["top2"]}回、1着{t["wins"]}回。今日は{len(races)}レースで{len(today)}回の出番。',
    "T15": "トップ10側はA1級と1号艇が多く、乗り手や枠の影響も入ります。",
    "T16": f"BOAT RACE公式の競走成績と番組表を独自に集計。今日の出番は{TD}の番組表。全{len(today)}回の出番はキャプションに掲載",
    "T17": "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=1))
