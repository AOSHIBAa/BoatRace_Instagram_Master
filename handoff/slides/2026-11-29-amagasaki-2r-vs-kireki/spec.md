# Slide spec: handoff/slides/2026-11-29-amagasaki-2r-vs-kireki

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-11-29-amagasaki-2r-vs-kireki/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5 (e.g. 1122x1402). All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana (機歴, 連対, 号艇, 号機, 先着, 番組表). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "11/29", "2026/5/8", "8/1" and in page numbers such as "2/5"), "%", ".", "R", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "727レース", "3号艇45号機", "20.9%", "393対334" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T20 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T9, s3 T15, s4 T18, s5 T19, s5 T20; and s2 T5, s2 T7, s5 T17. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400 (always used for "機歴トップ"), light blue #7cc4ff (always used for "2連対率トップ"), main text white, secondary text #9fb3c8.
- Within sentence items, keep the WHOLE item in its one stated color; do not recolor substrings such as "機歴トップ" or "2連対率トップ" inside sentences (the only exception is the s2 T8 numbers).
- Margins ~7% each side, left-aligned (except the number columns in the s3 and s4 tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 56px. Table header rows about 30px in #9fb3c8. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-11-29/cover.png (one white open-cockpit kyotei boat banking to the right toward an orange-and-white cylindrical buoy at the right edge, racer in a white suit and white full-face helmet, big white spray on the left, a dim riverside town in the background, the whole top half almost black). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~40% of the photo (the boat, the buoy and the spray) clearly visible and do not put any text over the boat. If that file does not exist, use a plain navy background with no photo.
- Blend the dark top half into navy. Top-left small yellow label T1 (about 30px) on a slim yellow-outlined pill, same style as the data slides. Huge title on two lines (about 96px, each on ONE line, never wrap): T2 in light blue #7cc4ff, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 40px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, bottom-left over the water with a subtle shadow.
- T1: 尼崎3日目|11/29
- T2: 2連対率トップか
- T3: 機歴トップか
- T4: 別々だった727レースの結果
- T5: データで読むボートレース

## s2 (how we compare)
- Headline T3 (one line).
- Two stacked cards, each about 200px tall. Card 1: T4 in light blue #7cc4ff bold about 46px, under it T5 in white about 32px (may wrap to two lines). Card 2: T6 in yellow #FFC400 bold about 46px, under it T7 in white about 32px (may wrap to two lines).
- Under the cards: T8 in white bold about 44px (one line; shrink slightly if needed), with the numbers "1468" and "727" in yellow #FFC400 (same characters, only the color changes).
- Footnote T9 at the bottom (may wrap).
- T1: 比べ方|尼崎
- T2: 2/5
- T3: 同じレースの2つの1番
- T4: 2連対率トップ
- T5: 番組表のモーター2連対率が6艇で1番高い機
- T6: 機歴トップ
- T7: 前日までの展示タイムを乗り手のクセを除いて比べ、6艇で1番上の機
- T8: 1468レース中727レースで別のモーター
- T9: BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/5/8〜11/28の1468レース。機歴は2026/4/17からの現行モーターで、各レースの前日までのデータで計算。2連対率はその日の番組表の値。2連対率が同率1位のレース、機歴が出せない機がいるレース、2機のどちらかに着順がないレースは除く

## s3 (results in the 727 races)
- Headline T3 (one line, big).
- Table card with 3 columns: group label (left), win rate, top-2 rate (the two number columns right-aligned). Header row T4, T5, T6 in #9fb3c8.
- 2 data rows, each about 180px tall, with a thin divider: Row 1 T7, T8, T9 — T7 in yellow #FFC400 bold about 42px, numbers white about 76px, and this row has a slightly brighter warm-tinted background. Row 2 T10, T11, T12 — T10 in light blue #7cc4ff bold about 42px, numbers white about 76px.
- In the number cells the "%" is drawn about 60% of the digit height (same characters, only smaller); the digits are big.
- Under the table: T13 in white about 34px (one line; shrink slightly if needed). Then T14 in yellow #FFC400 about 34px (one line). Footnote T15 at the bottom (may wrap).
- T1: 別々だった727レース|尼崎
- T2: 3/5
- T3: どちらがよく来たか
- T4: 区分
- T5: 1着
- T6: 2連対
- T7: 機歴トップ
- T8: 20.9%
- T9: 42.4%
- T10: 2連対率トップ
- T11: 17.7%
- T12: 33.1%
- T13: 2連対は機歴トップが308回、2連対率トップが241回
- T14: 先着は機歴トップ393回、2連対率トップ334回
- T15: BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/5/8〜11/28の1468レース。2つが別のモーターだった727レースで、それぞれの着順を数えた割合

## s4 (same comparison under 3 conditions)
- Headline T3 (one line).
- Table card with 3 columns: condition (left, white about 32px), 機歴トップ column (yellow #FFC400 numbers about 58px), 2連対率トップ column (light blue #7cc4ff numbers about 58px); number columns right-aligned. Header row T4, T5, T6: T4 in #9fb3c8, T5 in yellow #FFC400, T6 in light blue #7cc4ff, all about 30px.
- 3 data rows, each about 140px tall, with thin dividers: Row 1 T7, T8, T9. Row 2 T10, T11, T12. Row 3 T13, T14, T15. Condition labels stay on one line (shrink slightly if needed).
- Under the table: T16 in #9fb3c8 about 28px (one line). Then T17 in white bold about 36px (one line). Footnote T18 at the bottom (may wrap).
- T1: 条件を変えても|尼崎
- T2: 4/5
- T3: 枠と時期で分けた2連対
- T4: 条件
- T5: 機歴トップ
- T6: 2連対率トップ
- T7: 全727レース
- T8: 42.4%
- T9: 33.1%
- T10: どちらも1号艇でない481レース
- T11: 32.2%
- T12: 24.5%
- T13: 8/1以降の453レース
- T14: 39.3%
- T15: 34.4%
- T16: 1号艇だった回数は機歴トップ132回、2連対率トップ114回
- T17: 3つとも機歴トップが上。差は4.9〜9.3ポイント
- T18: BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/5/8〜11/28の1468レース。数字は2連対の割合。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s5 (today's races + summary)
- Headline T3 (one line).
- Four stacked cards, one per race, each about 120px tall. In each card: race label big white in a fixed-width left column (about 52px; the column is as wide as "12R" so the two text lines start at the same x in all four cards), and to its right two lines: first line in yellow #FFC400 bold about 32px, second line in light blue #7cc4ff about 30px (both one line).
  - Card 1: T4 (race), T5 (first line), T6 (second line)
  - Card 2: T7 (race), T8 (first line), T9 (second line)
  - Card 3: T10 (race), T11 (first line), T12 (second line)
  - Card 4: T13 (race), T14 (first line), T15 (second line)
- Below the cards: small yellow heading T16 (about 30px), then T17 in white about 30px (may wrap), then T18 in #9fb3c8 about 26px (one line).
- Footnote T19 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T20 in small #9fb3c8 (about 22px, may wrap).
- T1: 今日の出番|尼崎
- T2: 5/5
- T3: 今日11/29、別々の4レース
- T4: 1R
- T5: 機歴トップは3号艇45号機
- T6: 2連対率トップは1号艇32号機
- T7: 2R
- T8: 機歴トップは4号艇4号機
- T9: 2連対率トップは5号艇55号機
- T10: 3R
- T11: 機歴トップは6号艇51号機
- T12: 2連対率トップは3号艇35号機
- T13: 12R
- T14: 機歴トップは6号艇12号機
- T15: 2連対率トップは2号艇16号機
- T16: まとめ
- T17: 別々だった727レースで、2連対は機歴トップ42.4%、2連対率トップ33.1%。今日は12レース中4レースで別々。
- T18: 着順は乗り手や枠、進入にも左右されます。
- T19: BOAT RACE公式の競走成績と番組表を独自に集計。今日の機歴は11/28までのデータで63機中の順位。選手名と順位はキャプションに掲載
- T20: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-11-29-amagasaki-2r-vs-kireki/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
