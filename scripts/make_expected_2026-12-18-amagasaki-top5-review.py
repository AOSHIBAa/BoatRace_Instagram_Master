"""data.json から expected.json を作る(2026-12-18 尼崎3日目 12/16に取り上げた機歴トップ5の答え合わせ)。"""
import json
from pathlib import Path
F = Path("handoff/slides/2026-12-18-amagasaki-top5-review")
d = json.load(open(F / "data.json", encoding="utf-8"))
S, O = d["top5"], d["others_A"]
g = lambda x: (x["n"], x["ex12"], x["r2"], x["win"])
assert g(S) == (16, 7, 8, 4) and g(O) == (58, 25, 23, 13) and S["A"] == S["n"] and O["nopos"] == 1 and S["nopos"] == 0
pct = lambda a, b: f"{100 * a / b + 1e-9:.1f}%"
ORDER = [56, 23, 63, 54, 61]
pm = {int(k): v for k, v in d["per_motor"].items()}
assert pm[56]["r2"] == pm[56]["n"] == 3 and pm[63]["r2"] == 0 and pm[63]["n"] == 4
T = d["today"]; assert len(T) == 9
assert [(r["race"], r["rank"]) for r in T][:4] == [(4, 2), (4, 1), (5, 4), (5, 5)]
KI = "機歴は12/16に取り上げた時の順位で、尼崎の2026/4/17〜12/13の開催分から、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べたもの"
e = {}
e["s1"] = {"T1": "尼崎3日目|12/18", "T2": "機歴トップ5は", "T3": "16走で2連対8回", "T4": "12/16〜12/17の答え合わせ", "T5": "データで読むボートレース"}
e["s2"] = {"T1": "答え合わせ|尼崎", "T2": "2/5", "T3": "A級が乗った74走で比べる", "T4": "モーター", "T5": "走数", "T6": "展示1〜2位", "T7": "2連対", "T8": "1着",
           "T9": "トップ5", "T10": f"{S['n']}走", "T11": f"{S['ex12']}回", "T12": f"{S['r2']}回", "T13": f"{S['win']}回",
           "T14": "ほかの機", "T15": f"{O['n']}走", "T16": f"{O['ex12']}回", "T17": f"{O['r2']}回", "T18": f"{O['win']}回",
           "T19": f"2連対の割合は{pct(S['r2'], S['n'])}と{pct(O['r2'], O['n'])}",
           "T20": f"展示1〜2位は{pct(S['ex12'], S['n'])}と{pct(O['ex12'], O['n'])}でほぼ同じ",
           "T21": "BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は12/16〜12/17の尼崎24レース。A級はA1級とA2級。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。58走には着順のない1走を含む。" + KI + "。2日間だけの結果なので、数字は大きく振れる"}
s = {"T1": "5機の着順|尼崎", "T2": "3/5", "T3": "2日間の着順", "T4": "機歴", "T5": "号機", "T6": "着順", "T7": "2連対"}
i = 8
for k, m in enumerate(ORDER, 1):
    rs = [r for r in d["runs"] if r["motor"] == m]
    for v in (f"{k}位", f"{m}号機", "、".join(f"{r['pos']}着" for r in rs), f"{pm[m]['r2']}回"): s[f"T{i}"] = v; i += 1
s[f"T{i}"] = "56号機は3走すべてで2連対"; s[f"T{i+1}"] = "63号機は4走で2連対なし"
s[f"T{i+2}"] = "BOAT RACE公式の競走成績を独自に集計。12/16〜12/17の着順をレース順に並べたもの。" + KI
e["s3"] = s
s = {"T1": "5機の出番|尼崎", "T2": "4/5", "T3": "12/18の出番", "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
i = 9
for r in T:
    for v in (f"{r['race']}R", f"{r['boat']}号艇", r["name"], f"{r['motor']}号機", f"{r['rank']}位"): s[f"T{i}"] = v; i += 1
s[f"T{i}"] = "4Rに機歴1位と2位、5Rに4位と5位"
s[f"T{i+1}"] = "BOAT RACE公式の番組表を独自に集計。枠は12/18の番組表の値。12/18の結果は集計に含まない。" + KI
e["s4"] = s
e["s5"] = {"T1": "まとめ|尼崎", "T2": "5/5", "T3": "まとめ",
           "T4": f"機歴トップ5は2日間16走で2連対8回、{pct(S['r2'], S['n'])}",
           "T5": f"ほかの機に乗ったA級は58走で2連対{pct(O['r2'], O['n'])}",
           "T6": "5機の中でも、2連対は0回から3回まで差がある",
           "T7": "12/18は4Rに機歴1位と2位がそろう",
           "T8": "2日間だけの結果なので、数字は大きく振れます。着順は乗り手や枠、スタートにも左右されます。",
           "T9": "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")

# spec.md
B = lambda k: "\n".join(f"- {a}: {b}" for a, b in e[k].items())
rows = lambda first, n, w: "\n".join(f"  - Row {r+1}: " + ", ".join(f"T{first+w*r+j}" for j in range(w)) for r in range(n))
old = Path("handoff/slides/2026-12-16-amagasaki-a-class-motors/spec.md").read_text(encoding="utf-8")
head = old[:old.index("## s1 (cover)")].replace("2026-12-16-amagasaki-a-class-motors", F.name)
a, b = head.index("- Symbols:"), head.index("- After generating")
head = head[:a] + '''- Symbols: NO parentheses, NO question marks, NO middle dots and NO bullet symbols anywhere. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "A1", "A2", the "A" in "A級", the "R" in "4R", "/", "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces are inside "BOAT RACE" in the footnotes. No other spaces anywhere. "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: any item not listed here as may-wrap must stay on ONE line; if too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T21, s3 T30, s4 T55; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
''' + head[b:]
spec = head + f'''## s1 (cover)
- Base image: handoff/images/2026-12-18/cover.png as the photo background if that file exists; keep the same boat and scene, keep the bottom ~45% clearly visible, put no text over the boat, and add a subtle navy gradient in the top ~40%. If the file does not exist, use the plain navy design-system background with NO photo and NO boat.
- Top-left small yellow label T1 (about 30px) on the same pill as s2-s5. Big title on two lines, T2 white then T3 yellow #FFC400, SAME size (about 115px, each on ONE line; if one does not fit, shrink both equally). Below it a short yellow horizontal bar, then T4 in white about 46px (one line), then T5 about 28px, white at 80% opacity. With a photo, all text stays in the top ~42%. Without a photo, center this block vertically (the pill stays at the top).
{B("s1")}

## s2 (top 5 motors vs other motors, both with A-class riders)
- Headline T3 (one line).
- Table card with 5 columns: group (left), then four right-aligned columns. Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 2 data rows with a thin divider, each about 200px tall; group cells about 44px, number cells about 56px, white, EXCEPT T9 and T12, which are yellow #FFC400. Row 1 is a warm row; row 2 is not.
{rows(9,2,5)}
- Under the table: T19 in yellow #FFC400 about 46px (one line), then T20 in white about 42px (one line). Footnote T21 at the bottom (may wrap).
{B("s2")}

## s3 (finishing positions of the 5 motors)
- Headline T3 (one line).
- Table card with 4 columns: rank (left), motor (left), finishing positions (left), count (right-aligned). Header row T4, T5, T6, T7 in #9fb3c8.
- 5 data rows with thin dividers, each about 125px tall, cells white about 46px, EXCEPT the count cells T11, T15, T23, T27, which are yellow #FFC400. Row 1 is a warm row; the others are not.
{rows(8,5,4)}
- Under the table: T28 in yellow #FFC400 about 44px (one line), then T29 in white about 44px (one line). Footnote T30 at the bottom (may wrap).
{B("s3")}

## s4 (entries on 12/18)
- Headline T3 (one line).
- Table card with 5 columns: race (left), lane (left), racer name (left), motor (right-aligned), rank (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 9 data rows with thin dividers, each about 84px tall, all cells white about 40px. Rows 1 to 4 are warm rows; rows 5 to 9 are not. No colored lane markers.
{rows(9,9,5)}
- Under the table: T54 in yellow #FFC400 about 42px (one line). Footnote T55 at the bottom (may wrap).
{B("s4")}

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "50.0%" in T4, "39.7%" in T5; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
{B("s5")}

## Commit
Commit only s1.png-s5.png and report.json in {F}/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
'''
(F / "spec.md").write_text(spec, encoding="utf-8")
