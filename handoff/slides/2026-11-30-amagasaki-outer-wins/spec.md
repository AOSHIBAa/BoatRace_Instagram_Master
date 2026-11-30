# Slide spec: handoff/slides/2026-11-30-amagasaki-outer-wins

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-11-30-amagasaki-outer-wins/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5 (e.g. 1122x1402). All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana (機歴, 号艇, 号機, 連対, 枠番, 進入, 払戻金, 番組表). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "11/30", "2026/5/8", "5/8" and in page numbers such as "2/5"), "%", ".", "R", "A", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "4号艇51号機", "11800円", "27日2R", "7.2%" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T16 is the full-width reference mark. "円" "日" "位" "走" "回" are normal kanji.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T33, s3 T17, s4 T17, s5 T15, s5 T16; and s2 T32, s5 T13. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400 (always used for "machine ranking within top 20" highlights), main text white, secondary text #9fb3c8, muted gray-blue #6f8499 for the "other" group.
- Within sentence items, keep the WHOLE item in its one stated color; do not recolor substrings.
- Margins ~7% each side, left-aligned (except number columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 56px. Table header rows about 30px in #9fb3c8. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-11-30/cover.png (three white open-cockpit kyotei boats in a close pack on a riverside course in warm low sunlight: a red-suited racer in front, a blue-suited racer to the right, a yellow-suited racer behind on the left, big golden spray, apartment buildings in the background, the top ~45% almost black). Use it as the photo background; keep the same boats and scene, do not redraw different boats. Keep the bottom ~45% of the photo (the three boats and the spray) clearly visible and do not put any text over the boats. If that file does not exist, use a plain navy background with no photo.
- Blend the dark top into navy. Top-left small yellow label T1 (about 30px) on a slim yellow-outlined pill, same style as the data slides. Huge title on two lines (about 96px, each on ONE line, never wrap): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 40px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area just below the subtitle pill (NOT over the boats), with a subtle shadow.
- T1: 尼崎4日目|11/30
- T2: 外から1着の6回
- T3: 4回は機歴20位以内
- T4: 4〜6号艇の勝ちとモーター
- T5: データで読むボートレース

## s2 (this series: the 6 wins from boats 4-6)
- Headline T3 (one line).
- Table card with 4 columns: race (left), boat and motor (left), ranking (right-aligned), trifecta payout (right-aligned). Header row T4, T5, T6, T7 in #9fb3c8 about 28px.
- 6 data rows, each about 96px tall, with thin dividers. Race and boat/motor cells white about 36px; ranking cells about 40px bold; payout cells white about 36px.
  - Row 1: T8, T9, T10, T11 — ranking T10 in muted gray-blue #6f8499.
  - Row 2: T12, T13, T14, T15 — ranking T14 in yellow #FFC400, and the row has a slightly brighter warm-tinted background.
  - Row 3: T16, T17, T18, T19 — ranking T18 in yellow #FFC400, warm-tinted row background.
  - Row 4: T20, T21, T22, T23 — ranking T22 in yellow #FFC400, warm-tinted row background.
  - Row 5: T24, T25, T26, T27 — ranking T26 in muted gray-blue #6f8499.
  - Row 6: T28, T29, T30, T31 — ranking T30 in yellow #FFC400, warm-tinted row background.
- Under the table: T32 in white bold about 32px (may wrap to two lines).
- Footnote T33 at the bottom (may wrap).
- T1: 今節の外からの1着|尼崎
- T2: 2/5
- T3: 11/27〜11/29の36レース
- T4: レース
- T5: 号艇と号機
- T6: 機歴
- T7: 3連単
- T8: 27日2R
- T9: 4号艇51号機
- T10: 21位
- T11: 11800円
- T12: 28日4R
- T13: 5号艇61号機
- T14: 3位
- T15: 2010円
- T16: 28日8R
- T17: 4号艇55号機
- T18: 11位
- T19: 3770円
- T20: 28日9R
- T21: 4号艇61号機
- T22: 3位
- T23: 1300円
- T24: 29日3R
- T25: 4号艇40号機
- T26: 25位
- T27: 8490円
- T28: 29日9R
- T29: 6号艇38号機
- T30: 19位
- T31: 12180円
- T32: 4〜6号艇で機歴20位以内は40走で1着4回、それ以外は66走で1着2回
- T33: BOAT RACE公式の競走成績と払戻金を独自に集計。機歴は各日の前日までのデータで計算した63機中の順位。号艇は枠番で、29日9Rの6号艇は4コースから進入

## s3 (long term: win rate of boats 4-6 by machine ranking)
- Headline T3 (one line, big).
- Table card with 3 columns: ranking group (left), win rate, top-2 rate (the two number columns right-aligned). Header row T4, T5, T6 in #9fb3c8.
- 3 data rows, each about 150px tall, with thin dividers. Group labels bold about 42px; numbers white about 72px. In the number cells the "%" is drawn about 60% of the digit height (same characters, only smaller).
  - Row 1: T7, T8, T9 — T7 in yellow #FFC400, and this row has a slightly brighter warm-tinted background.
  - Row 2: T10, T11, T12 — T10 in white.
  - Row 3: T13, T14, T15 — T13 in muted gray-blue #6f8499.
- Under the table: T16 in white bold about 34px (one line; shrink slightly if needed).
- Footnote T17 at the bottom (may wrap).
- T1: 5/8〜11/29|尼崎
- T2: 3/5
- T3: 4〜6号艇の1着率
- T4: 機歴
- T5: 1着
- T6: 2連対
- T7: 1〜20位
- T8: 7.2%
- T9: 23.5%
- T10: 21〜40位
- T11: 5.0%
- T12: 17.5%
- T13: 41位以下
- T14: 4.3%
- T15: 15.7%
- T16: A1級だけで比べても1〜20位13.3%、それ以外7.1%
- T17: BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/5/8〜11/29の1566レース、4〜6号艇で機歴が出せた4598走。機歴は2026/4/17からの現行モーターで、各レースの前日までのデータで計算

## s4 (win rate by boat number)
- Headline T3 (one line).
- Table card with 3 columns: boat number (left, white bold about 40px), "machine top 20" column (yellow #FFC400 numbers about 66px), "others" column (muted gray-blue #6f8499 numbers about 66px); number columns right-aligned. Header row T4, T5, T6: T4 in #9fb3c8, T5 in yellow #FFC400, T6 in #9fb3c8, all about 30px.
- 3 data rows, each about 150px tall, with thin dividers: Row 1 T7, T8, T9. Row 2 T10, T11, T12. Row 3 T13, T14, T15. The "%" is drawn about 60% of the digit height.
- Under the table: T16 in white bold about 36px (one line).
- Footnote T17 at the bottom (may wrap).
- T1: 号艇別|尼崎
- T2: 4/5
- T3: 1着率を枠ごとに
- T4: 号艇
- T5: 機歴20位以内
- T6: それ以外
- T7: 4号艇
- T8: 12.7%
- T9: 8.4%
- T10: 5号艇
- T11: 6.6%
- T12: 3.9%
- T13: 6号艇
- T14: 2.0%
- T15: 1.7%
- T16: 4号艇と5号艇は差があり、6号艇はほぼ同じ
- T17: BOAT RACE公式の競走成績と番組表を独自に集計。尼崎の2026/5/8〜11/29。それ以外は機歴21位以下と順位が出せない機。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s5 (today's races + summary)
- Headline T3 (one line; shrink slightly if needed).
- Four stacked cards, one per race, each about 100px tall. In each card: race label in big white bold, font size about 52px, in a left column whose width is fixed to the width of "12R" at that font size, so the second texts start at the same x in all four cards, and to its right one line in yellow #FFC400 bold about 40px.
  - Card 1: T4 (race), T5
  - Card 2: T6 (race), T7
  - Card 3: T8 (race), T9
  - Card 4: T10 (race), T11
- Below the cards: small yellow heading T12 (about 30px), then T13 in white about 30px (may wrap), then T14 in #9fb3c8 about 26px (one line).
- Footnote T15 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T16 in small #9fb3c8 (about 22px, may wrap).
- T1: 今日の出番|尼崎
- T2: 5/5
- T3: 今日11/30、4号艇の機歴20位以内
- T4: 3R
- T5: 54号機、機歴5位
- T6: 6R
- T7: 38号機、機歴19位
- T8: 10R
- T9: 45号機、機歴12位
- T10: 12R
- T11: 16号機、機歴17位
- T12: まとめ
- T13: 4〜6号艇の1着率は機歴1〜20位が7.2%、41位以下が4.3%。今節も外からの1着6回のうち4回が20位以内。
- T14: 着順は乗り手や進入、スタートにも左右されます。
- T15: BOAT RACE公式の競走成績と番組表を独自に集計。今日の機歴は11/29までのデータで63機中の順位。選手名はキャプションに掲載
- T16: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-11-30-amagasaki-outer-wins/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
