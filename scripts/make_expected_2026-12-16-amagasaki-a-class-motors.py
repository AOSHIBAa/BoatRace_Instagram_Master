"""data.json から expected.json と spec.md を作る(2026-12-16 尼崎初日 機歴トップ5が全機A級の手に)。"""
import json
from pathlib import Path
N = "2026-12-16-amagasaki-a-class-motors"
F = Path("handoff/slides") / N
d = json.load(open(F / "data.json", encoding="utf-8"))
T, P, C = d["table"], d["prev_b2"], d["by_class"]
assert [t["rank"] for t in T] == [1, 2, 3, 4, 5] and [t["prev_class"] for t in T] == ["A1"] + ["B2"] * 4
assert all(t["now_class"] in ("A1", "A2") for t in T) and d["no_class"] == 0 and d["end"] == "2026-12-13" and d["races"] == 1866
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
KI = "機歴は尼崎の2026/4/17〜12/13の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べた順位"
pc = lambda g, c: f"{C[g][c]['r2_pct']:.1f}%"
e = {"s1": {"T1": "尼崎初日|12/16", "T2": "機歴トップ5が", "T3": "全機A級の手に", "T4": "前節は5機のうち4機がB2級", "T5": "データで読むボートレース"}}
def cells(s, i, rows):
    for r in rows:
        for t in r: s[f"T{i}"] = t; i += 1
    return i
s = {"T1": "乗り手の級別|尼崎", "T2": "2/5", "T3": "前節と今節の乗り手の級別", "T4": "機歴", "T5": "号機", "T6": "前節", "T7": "今節", "T8": "2連対率"}
i = cells(s, 9, [(f"{t['rank']}位", f"{t['motor']}号機", t["prev_class"], t["now_class"], f"{t['motor_2r']}%") for t in T])
s[f"T{i}"] = f"前節のB2級4機は{P['n']}走で2連対{P['r2']}回"
s[f"T{i+1}"] = "今節は5機ともA1級かA2級"
s[f"T{i+2}"] = f"BOAT RACE公式の番組表と競走成績を独自に集計。前節は12/8〜12/13。級別はそれぞれの節の番組表、2連対率は12/16の番組表の値。{KI}。36走には着順のない1走を含む"
assert P["nopos"] == 1; e["s2"] = s
s = {"T1": "級別の比較|尼崎", "T2": "3/5", "T3": "乗り手の級別と2連対の割合", "T4": "乗り手", "T5": "機歴トップ5", "T6": "ほかの58機"}
assert d["n_motors"] == 63
i = cells(s, 7, [(f"{c}級", pc("top5", c), pc("others", c)) for c in ("A1", "A2", "B1", "B2")])
a, o = C["top5"]["A1+A2"], C["others"]["A1+A2"]
s[f"T{i}"] = f"トップ5とA級は{a['n']}走で2連対{a['r2_pct']}%"
s[f"T{i+1}"] = f"ほかの58機とA級は{o['n']}走で{o['r2_pct']}%"
s[f"T{i+2}"] = f"BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は2026/4/17〜12/13の1866レース。級別は各日の番組表の値。A級はA1級とA2級の合計。{KI}で、成績と同じ期間の展示タイムから計算。着順のない走も走数に含む。トップ5とB2級は{C['top5']['B2']['n']}走と少なく、数字は大きく振れる"
e["s3"] = s
s = {"T1": "今日の出番|尼崎", "T2": "4/5", "T3": "今日12/16の出番", "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
D = d["today"]; assert len(D) == 8
i = cells(s, 9, [(f"{r['race']}R", f"{r['boat']}号艇", r["name"], f"{r['motor']}号機", f"{r['rank']}位") for r in D])
two = [x for x in sorted({r["race"] for r in D}) if sum(r["race"] == x for r in D) == 2]; assert two == [4, 8, 12]
s[f"T{i}"] = "4R、8R、12Rには2機ずつそろう"
s[f"T{i+1}"] = f"BOAT RACE公式の番組表を独自に集計。枠は12/16の番組表の値で、進入は変わることがある。{KI}"
e["s4"] = s
e["s5"] = {"T1": "まとめ|尼崎", "T2": "5/5", "T3": "まとめ", "T4": "機歴トップ5の乗り手は、今節は全員がA級", "T5": f"4/17〜12/13、トップ5とA級は2連対{a['r2_pct']}%",
 "T6": f"ほかの58機とA級は2連対{o['r2_pct']}%", "T7": "今日は4R、7R、8R、11R、12Rに登場", "T8": "過去の傾向です。着順は枠や進入、スタートにも左右され、1節だけの成績は大きく振れます。", "T9": DIS}
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
L = lambda k: "\n".join(f"- {a}: {b}" for a, b in e[k].items())
R = lambda n, first, w: "\n".join(f"  - Row {r+1}: " + ", ".join(f"T{first+r*w+j}" for j in range(w)) for r in range(n))
H = "T4, T5, T6, T7, T8 in #9fb3c8"
spec = f'''# Slide spec: handoff/slides/{N}

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/{N}/report.json  {{"slides":[{{"file":"s1.png","size_px":"WxH","attempts":N}}],"notes":""}}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same navy background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names appear only on s4; copy each kanji exactly. Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: NO parentheses, NO question marks, NO middle dots and NO bullet symbols anywhere. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "A1", "A2", "B1", "B2", the "A" in "A級", the "R" in "4R", "/", "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces are inside "BOAT RACE" in the footnotes. No other spaces anywhere. "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: any item not listed here as may-wrap must stay on ONE line; if too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T36, s3 T21, s4 T50; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: the SAME bold modern Japanese gothic (sans-serif) on all 5 slides, very legible on a phone.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8.
- Margins ~7% each side, left-aligned (except columns noted as right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells). "Warm row" means a slightly brighter, warm-tinted row background.
- s2-s5: small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill (outline only), page number T2 top-right in #9fb3c8 (about 28px, no frame), headline T3 white about 56px directly on the background, last item at the bottom in #9fb3c8 (about 22px; s5 T9 about 24px). Table header row about 30px in #9fb3c8. Every character inside one text item is the same size.

## s1 (cover)
- Base image: handoff/images/2026-12-16/cover.png as the photo background if that file exists; keep the same boat and scene, keep the bottom ~45% clearly visible, put no text over the boat, and add a subtle navy gradient in the top ~40%. If the file does not exist, use the plain navy design-system background with NO photo and NO boat.
- Top-left small yellow label T1 (about 30px) on the same pill as s2-s5. Big title on two lines, T2 white then T3 yellow #FFC400, SAME size (about 120px, each on ONE line; if one does not fit, shrink both equally). Below it a short yellow horizontal bar, then T4 in white about 46px (one line), then T5 about 28px, white at 80% opacity. With a photo, all text stays in the top ~42%. Without a photo, center this block vertically (the pill stays at the top).
{L("s1")}

## s2 (rider class, previous series and this series)
- Headline T3 (one line).
- Table card with 5 columns: rank (left), motor (left), previous class (right-aligned), current class (right-aligned), percent (right-aligned). Header row {H}.
- 5 data rows with thin dividers, each about 125px tall, cells white about 46px, EXCEPT the current-class cells T12, T17, T22, T27, T32, which are yellow #FFC400. No warm rows.
{R(5, 9, 5)}
- Under the table: T34 in white about 40px (one line), then T35 in yellow #FFC400 about 40px (one line). Footnote T36 at the bottom (may wrap).
{L("s2")}

## s3 (top-two finish share by rider class)
- Headline T3 (one line).
- Table card with 3 columns: rider class (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 4 data rows with thin dividers, each about 145px tall; class cells white about 46px; percent cells white about 64px, EXCEPT T8 and T11, which are yellow #FFC400. Rows 1 and 2 are warm rows; rows 3 and 4 are not.
{R(4, 7, 3)}
- Under the table: T19 in yellow #FFC400 about 42px (one line), then T20 in white about 40px (one line). Footnote T21 at the bottom (may wrap).
{L("s3")}

## s4 (today's entries)
- Headline T3 (one line).
- Table card with 5 columns: race (left), lane (left), racer name (left), motor (right-aligned), rank (right-aligned). Header row {H}.
- 8 data rows with thin dividers, each about 92px tall, all cells white about 40px. Rows 1, 2, 4, 5, 7, 8 are warm rows; rows 3 and 6 are not. No colored lane markers.
{R(8, 9, 5)}
- Under the table: T49 in yellow #FFC400 about 42px (one line). Footnote T50 at the bottom (may wrap).
{L("s4")}

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "全員がA級" in T4, "56.4%" in T5, "43.7%" in T6; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
{L("s5")}

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/{N}/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
'''
(F / "spec.md").write_text(spec, encoding="utf-8")
print(json.dumps(e, ensure_ascii=False, indent=0))
