"""2026-11-29 尼崎3日目 2連対率トップと機歴トップ: data.json から expected.json を作り、数字を表示する。"""
import json, runpy, sys
from pathlib import Path
F = Path("handoff/slides/2026-11-29-amagasaki-2r-vs-kireki")
d = json.load(open(F / "data.json", encoding="utf-8"))


def pct(a, n):
    return f"{a / n * 100:.1f}%"


def md(s):  # 2026-05-08 -> 2026/5/8
    y, m, dd = s.split("-")
    return f"{int(y)}/{int(m)}/{int(dd)}"


def md2(s):  # -> 5/8
    y, m, dd = s.split("-")
    return f"{int(m)}/{int(dd)}"


N, DN = d["races"], d["diff_n"]
kk, r2 = d["diff_kk"], d["diff_r2"]
bk, br = d["both_not_boat1_kk"], d["both_not_boat1_r2"]
# 8/1以降
sys.argv = ["x"]
late = json.load(open(F / "late.json", encoding="utf-8"))
lk, lr = late["kk"], late["r2"]
today = [r for r in d["today"] if not r["same"]]
assert [r["race"] for r in today] == [1, 2, 3, 12]
assert all(r["n_ranked"] == 63 for r in d["today"])
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
SRC = f'BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の{md(d["first_day"])}〜{md2(d["last_day"])}の{N}レース。'
E = {}
E["s1"] = {"T1": "尼崎3日目|11/29", "T2": "2連対率トップか", "T3": "機歴トップか",
           "T4": f"別々だった{DN}レースの結果", "T5": "データで読むボートレース"}
E["s2"] = {"T1": "比べ方|尼崎", "T2": "2/5", "T3": "同じレースの2つの1番",
           "T4": "2連対率トップ", "T5": "番組表のモーター2連対率が6艇で1番高い機",
           "T6": "機歴トップ", "T7": "前日までの展示タイムを乗り手のクセを除いて比べ、6艇で1番上の機",
           "T8": f"{N}レース中{DN}レースで別のモーター",
           "T9": SRC + f'機歴は{md(d["period_start"])}からの現行モーターで、各レースの前日までのデータで計算。2連対率はその日の番組表の値。2連対率が同率1位のレース、機歴が出せない機がいるレース、2機のどちらかに着順がないレースは除く'}
E["s3"] = {"T1": f"別々だった{DN}レース|尼崎", "T2": "3/5", "T3": "どちらがよく来たか",
           "T4": "区分", "T5": "1着", "T6": "2連対",
           "T7": "機歴トップ", "T8": pct(kk["win"], DN), "T9": pct(kk["top2"], DN),
           "T10": "2連対率トップ", "T11": pct(r2["win"], DN), "T12": pct(r2["top2"], DN),
           "T13": f'2連対は機歴トップが{kk["top2"]}回、2連対率トップが{r2["top2"]}回',
           "T14": f'先着は機歴トップ{d["diff_better"]["kk"]}回、2連対率トップ{d["diff_better"]["r2"]}回',
           "T15": SRC + f'2つが別のモーターだった{DN}レースで、それぞれの着順を数えた割合'}
diffs = [round(a / n * 100, 1) - round(b / n2 * 100, 1) for a, n, b, n2 in ((kk["top2"], DN, r2["top2"], DN), (bk["top2"], bk["n"], br["top2"], br["n"]), (lk["top2"], lk["n"], lr["top2"], lr["n"]))]
E["s4"] = {"T1": "条件を変えても|尼崎", "T2": "4/5", "T3": "枠と時期で分けた2連対",
           "T4": "条件", "T5": "機歴トップ", "T6": "2連対率トップ",
           "T7": f"全{DN}レース", "T8": pct(kk["top2"], DN), "T9": pct(r2["top2"], DN),
           "T10": f'どちらも1号艇でない{bk["n"]}レース', "T11": pct(bk["top2"], bk["n"]), "T12": pct(br["top2"], br["n"]),
           "T13": f'8/1以降の{lk["n"]}レース', "T14": pct(lk["top2"], lk["n"]), "T15": pct(lr["top2"], lr["n"]),
           "T16": f'1号艇だった回数は機歴トップ{kk["boat1"]}回、2連対率トップ{r2["boat1"]}回',
           "T17": f"3つとも機歴トップが上。差は{min(diffs):.1f}〜{max(diffs):.1f}ポイント",
           "T18": SRC + "数字は2連対の割合。展示タイムは直線寄りの指標で、まわり足は反映されにくい"}
cards = {}
for i, r in enumerate(today):
    cards[i] = (f'{r["race"]}R', f'機歴トップ {r["kk"]["boat"]}号艇{r["kk"]["motor"]}号機', f'2連対率トップ {r["r2"]["boat"]}号艇{r["r2"]["motor"]}号機')
# 半角スペースを使わない表記にする
cards = {i: (a, b.replace(" ", "は"), c.replace(" ", "は")) for i, (a, b, c) in cards.items()}
s5 = {"T1": "今日の出番|尼崎", "T2": "5/5", "T3": "今日11/29、別々の4レース"}
k = 4
for i in range(4):
    for v in cards[i]:
        s5[f"T{k}"] = v; k += 1
s5.update({f"T{k}": "まとめ",
           f"T{k+1}": f'別々だった{DN}レースで、2連対は機歴トップ{pct(kk["top2"], DN)}、2連対率トップ{pct(r2["top2"], DN)}。今日は12レース中4レースで別々。',
           f"T{k+2}": "着順は乗り手や枠、進入にも左右されます。",
           f"T{k+3}": "BOAT RACE公式の競走成績と番組表を独自に集計。今日の機歴は11/28までのデータで63機中の順位。選手名と順位はキャプションに掲載",
           f"T{k+4}": DIS})
E["s5"] = s5
(F / "expected.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
for s, v in E.items():
    for t, x in v.items():
        print(s, t, x)
for r in today:
    print(r)
