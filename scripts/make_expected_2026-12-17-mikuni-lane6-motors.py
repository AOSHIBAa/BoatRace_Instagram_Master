"""data.json から expected.json と spec.md を作る(2026-12-17 三国2日目 機歴トップ10の6号艇)。"""
import json
from pathlib import Path
N = "2026-12-17-mikuni-lane6-motors"
F = Path("handoff/slides") / N
d = json.load(open(F / "data.json", encoding="utf-8"))
L6, C, M = d["lanes"], d["lane6_class"], d["motors"]
assert d["end"] == "2026-12-16" and d["races"] == 1672 and d["n_motors"] == 60 and d["lane6_no_class"] == 1
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
KI = "機歴は三国の2026/4/5〜12/16の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して60機で並べた順位"
SAME = "で、成績と同じ期間の展示タイムから計算"
K = ("A1", "A2", "B1", "B2")
assert sum(C[c][g]["n"] for c in K for g in ("top10", "others")) == L6["6"]["all"]["n"] - 1
p = lambda x, k="r2": f"{x[k + '_pct']:.1f}%"
t6 = [r for r in d["today"] if r["boat"] == 6]
assert [(r["race"], r["motor"], r["rank"], r["class"]) for r in t6] == [(7, 42, 5, "B2"), (8, 40, 1, "A2"), (11, 45, 2, "B1")]
e = {"s1": {"T1": "三国2日目|12/17", "T2": "機歴1位と2位が", "T3": "今日は6号艇", "T4": "トップ10の6号艇は2連対13.8%、ほかは7.8%", "T5": "データで読むボートレース"}}
A1 = C["A1"]["top10"]; assert p(A1) == "37.1%" and (A1["n"], A1["r2"]) == (62, 23)
def cells(s, i, rows):
    for r in rows:
        for t in r: s[f"T{i}"] = t; i += 1
    return i
s = {"T1": "枠ごとの比較|三国", "T2": "2/5", "T3": "機歴トップ10の2連対の割合", "T4": "枠", "T5": "トップ10", "T6": "ほかの50機"}
i = cells(s, 7, [(f"{b}号艇", p(L6[str(b)]["top10"]), p(L6[str(b)]["others"])) for b in range(1, 7)])
assert all(L6[str(b)]["top10"]["r2_pct"] > L6[str(b)]["others"]["r2_pct"] for b in range(1, 7)); assert i == 25
s["T25"] = "6つの枠すべてでトップ10が上"
s["T26"] = f"BOAT RACE公式の競走成績を独自に集計。集計期間は2026/4/5〜12/16の1672レース。枠は艇番で、進入した位置とは異なることがある。{KI}{SAME}。乗り手の級別や腕の差は除いていない。着順のない走も走数に含む"
e["s2"] = s
s = {"T1": "6号艇と乗り手|三国", "T2": "3/5", "T3": "6号艇の2連対を級別で見ると", "T4": "乗り手", "T5": "トップ10", "T6": "ほかの50機"}
i = cells(s, 7, [(f"{c}級", p(C[c]["top10"]), p(C[c]["others"])) for c in K])
assert i == 19 and not any(r["class"] == "A1" for r in t6)
s["T19"] = "トップ10にA1級が乗ると62走で2連対23回"
s["T20"] = "今日のトップ10の6号艇にA1級はいない"
n = lambda g: "、".join(f"{c}級{C[c][g]['n']}走" for c in K)
s["T21"] = f"BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は2026/4/5〜12/16の1672レース。6号艇は艇番。トップ10は{n('top10')}、ほかの50機は{n('others')}。級別は各日の番組表の値で、級別が分からない1走は除く。{KI}{SAME}。着順のない走も走数に含む。走数の少ない級別は数字が大きく振れる"
e["s3"] = s
s = {"T1": "今日の6号艇|三国", "T2": "4/5", "T3": "12/17、トップ10の6号艇は3機", "T4": "レース", "T5": "選手", "T6": "級別", "T7": "号機", "T8": "機歴", "T9": "6号艇"}
i = cells(s, 10, [(f"{r['race']}R", r["name"], r["class"], f"{r['motor']}号機", f"{r['rank']}位", f"{M[str(r['motor'])]['lane6']['n']}走{M[str(r['motor'])]['lane6']['r2']}回") for r in t6])
assert i == 28
s["T28"] = "表の右端は6号艇での走数と2連対の回数"
s["T29"] = "1位の40号機でも27走で2連対2回"
assert (M["40"]["lane6"]["n"], M["40"]["lane6"]["r2"]) == (27, 2)
s["T30"] = f"BOAT RACE公式の番組表と競走成績を独自に集計。6号艇は艇番で、進入は変わることがある。6号艇での成績は2026/4/5〜12/16の分で、乗り手はその時ごとに異なる。{KI}{SAME}。1機ごとの走数は少なく、数字は大きく振れる"
e["s4"] = s
e["s5"] = {"T1": "まとめ|三国", "T2": "5/5", "T3": "まとめ", "T4": "6号艇の2連対は、トップ10が13.8%、ほかは7.8%", "T5": "トップ10とA1級は37.1%、A2級14.5%、B1級3.9%", "T6": "今日は1位の40号機にA2級、2位の45号機にB1級",
 "T7": "6号艇で出るのは8Rと11R、5位の42号機は7R", "T8": "過去の傾向です。6号艇はもともと2連対が少ない枠で、着順は進入やスタート、相手にも左右されます。", "T9": DIS}
assert p(L6["6"]["top10"]) == "13.8%" and p(L6["6"]["others"]) == "7.8%" and [p(C[c]["top10"]) for c in K[:3]] == ["37.1%", "14.5%", "3.9%"]
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
L = lambda k: "\n".join(f"- {a}: {b}" for a, b in e[k].items())
R = lambda n, first, w: "\n".join(f"  - Row {r+1}: " + ", ".join(f"T{first+r*w+j}" for j in range(w)) for r in range(n))
# ヘッダーの文字サイズは個別指定を優先
# 共通ルールとデザインは 12/16 の spec.md と同じ
old = Path("handoff/slides/2026-12-16-amagasaki-a-class-motors/spec.md").read_text(encoding="utf-8")
head = old[:old.index("## s1 (cover)")].replace("2026-12-16-amagasaki-a-class-motors", N).replace('the "A" in "A級"', 'the "A" in "A級", the "B" in "B級"').replace("footnotes s2 T36, s3 T21, s4 T50; s5 T4-T9", "footnotes s2 T26, s3 T21, s4 T30; s5 T4-T9")
assert "s2 T26" in head and '"B級"' in head
head = head.replace('Table header row about 30px in #9fb3c8.', 'Table header row in #9fb3c8, size as given per slide.')
spec = head + f'''## s1 (cover)
- Base image: handoff/images/2026-12-17/cover.png as the photo background if that file exists; keep the same boat and scene, keep the bottom ~45% clearly visible, put no text over the boat, and add a subtle navy gradient in the top ~40%. If the file does not exist, use the plain navy design-system background with NO photo and NO boat.
- Top-left small yellow label T1 (about 30px) on the same pill as s2-s5. Big title on two lines, T2 white then T3 yellow #FFC400, SAME size (about 120px, each on ONE line; if one does not fit, shrink both equally). Below it a short yellow horizontal bar, then T4 in white about 46px (one line), then T5 about 28px, white at 80% opacity. With a photo, all text stays in the top ~42%. Without a photo, center this block vertically (the pill stays at the top).
{L("s1")}

## s2 (top-two finish share by lane)
- Headline T3 (one line).
- Table card with 3 columns: lane (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 6 data rows with thin dividers, each about 108px tall; lane cells white about 46px; percent cells white about 58px, EXCEPT T23, which is yellow #FFC400. Row 6 is a warm row; the others are not. No colored lane markers.
{R(6, 7, 3)}
- Under the table: T25 in yellow #FFC400 about 42px (one line). Footnote T26 at the bottom (may wrap).
{L("s2")}

## s3 (lane 6 by rider class)
- Headline T3 (one line).
- Table card with 3 columns: label (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 4 data rows with thin dividers, each about 145px tall; label cells white about 46px; percent cells white about 64px, EXCEPT T8, which is yellow #FFC400. Row 1 is a warm row; the others are not.
{R(4, 7, 3)}
- Under the table: T19 in yellow #FFC400 about 42px (one line), then T20 in white about 40px (one line). Footnote T21 at the bottom (may wrap).
{L("s3")}

## s4 (today's lane 6 entries)
- Headline T3 (one line).
- Table card with 6 columns: race (left), racer name (left), class (right-aligned), motor (right-aligned), rank (right-aligned), lane 6 record (right-aligned). Header row T4, T5, T6, T7, T8, T9 in #9fb3c8, about 30px.
- 3 data rows with thin dividers, each about 170px tall, all cells white about 38px, EXCEPT T20 and T26, which are yellow #FFC400. Rows 2 and 3 are warm rows; row 1 is not. No colored lane markers.
{R(3, 10, 6)}
- Under the table: T28 in white about 38px (one line), then T29 in yellow #FFC400 about 42px (one line). Footnote T30 at the bottom (may wrap).
{L("s4")}

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "13.8%" in T4, "37.1%" in T5; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
{L("s5")}

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/{N}/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
'''
(F / "spec.md").write_text(spec, encoding="utf-8")
