# Slide spec: handoff/slides/2026-12-02-suminoe-2r-vs-kireki

Slides: s1.png ... s5.png (5 slides). Format: POST (a swipeable carousel; viewers read each slide at their own pace, so tables may be denser than in a reel, but numbers must still be very legible on a phone).
Report: write handoff/slides/2026-12-02-suminoe-2r-vs-kireki/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5 (e.g. 1122x1402). All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana (住之江, 機歴, 号機, 号艇, 連対, 中央値, 展示, 番組表, 競走成績, 級別, 舟券). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- "A1級" (s3 T7 and the class name in s3 T20) is the capital letter A followed by the half-width DIGIT 1, never the letter I or l. Check this carefully.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "12/2", "12/1", "2026/4/3", "4/3" and in page numbers such as "2/5"), "%", ".", "R", "A" in "A1級", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "85号機", "38.57%", "11R3号艇", "5R4号艇、10R3号艇" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T11 is the full-width reference mark. Decimal numbers keep every digit exactly as written: "38.57%" has two decimals, "49.8%" has one.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T32, s3 T21, s4 T21, s5 T10, s5 T11; and s2 T31, s3 T20, s4 T20, s5 T8, s5 T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning coral #ff8a8a (used ONLY for low machine rankings "40位"〜"65位" in s2 and for the "この8機" row label in s3), muted gray-blue #6f8499.
- Within sentence items, keep the WHOLE item in its one stated color; do not recolor substrings.
- Margins ~7% each side, left-aligned (except number columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 54px. Table header rows about 30px in #9fb3c8. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-02/cover.png (a white open-cockpit kyotei boat racing at night under stadium floodlights, the top ~45% dark). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~45% of the photo (the boat and the spray) clearly visible and do not put any text over the boat. If that file does not exist, use a plain navy background with no photo.
- Blend the dark top into navy. Top-left small yellow label T1 (about 30px) on a slim yellow-outlined pill, same style as the data slides. Huge title on two lines (about 80px, each on ONE line, never wrap; shrink both equally if needed): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 40px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area just below the subtitle pill (NOT over the boat), with a subtle shadow.
- T1: 住之江2日目|12/2
- T2: 2連対率は中央値超えでも
- T3: 機歴は40位以下の8機
- T4: 公式の数字と展示の速さのズレ
- T5: データで読むボートレース

## s2 (the 8 machines: official top-2 rate vs machine ranking)
- Headline T3 (one line).
- Table card with 3 columns: machine (left), official top-2 rate (right-aligned), machine ranking (right-aligned). Header row T4, T5, T6 in #9fb3c8 about 28px.
- 8 data rows, each about 82px tall, with thin dividers. Machine cells white bold about 38px; rate cells white about 40px; ranking cells bold about 40px in coral #ff8a8a.
  - Row 1: T7, T8, T9 — this row has a slightly brighter warm-tinted background (it is the example in T31).
  - Row 2: T10, T11, T12
  - Row 3: T13, T14, T15
  - Row 4: T16, T17, T18
  - Row 5: T19, T20, T21
  - Row 6: T22, T23, T24
  - Row 7: T25, T26, T27
  - Row 8: T28, T29, T30
- Under the table: T31 in yellow #FFC400 bold about 32px (may wrap to two lines).
- Footnote T32 at the bottom (may wrap).
- T1: 2連対率と機歴|住之江
- T2: 2/5
- T3: 2連対率は中央値超え、機歴は下位
- T4: 号機
- T5: 2連対率
- T6: 機歴
- T7: 85号機
- T8: 38.57%
- T9: 65位
- T10: 27号機
- T11: 36.73%
- T12: 42位
- T13: 19号機
- T14: 36.62%
- T15: 44位
- T16: 71号機
- T17: 35.86%
- T18: 43位
- T19: 75号機
- T20: 35.46%
- T21: 50位
- T22: 73号機
- T23: 35.17%
- T24: 40位
- T25: 17号機
- T26: 34.97%
- T27: 62位
- T28: 83号機
- T29: 34.51%
- T30: 52位
- T31: 85号機は2連対率が65機中14位、機歴は65機中65位
- T32: BOAT RACE公式の番組表と競走成績を独自に集計。2連対率は12/2時点の最新の番組表の数字で、65機の中央値は34.03%。機歴は乗り手のクセを除いた展示タイムの速さの順位で、12/1までのデータで計算

## s3 (group comparison over the whole period)
- Headline T3 (one line, about 54px).
- Table card with 4 columns: group (left), exhibition top-2 rate, actual top-2 finish rate, A1-class rider share (the three number columns right-aligned). Header row T4, T5, T6, T7 in #9fb3c8 about 28px.
- 3 data rows, each about 150px tall, with thin dividers. Group labels bold about 36px; numbers white about 58px. In the number cells the "%" is drawn at the same size as the digits.
  - Row 1: T8, T9, T10, T11 — T8 in yellow #FFC400.
  - Row 2: T12, T13, T14, T15 — T12 in coral #ff8a8a, and this row has a slightly brighter warm-tinted background; T15 is drawn in yellow #FFC400.
  - Row 3: T16, T17, T18, T19 — T16 in muted gray-blue #6f8499, numbers in #9fb3c8.
- Under the table: T20 in white bold about 34px (may wrap).
- Footnote T21 at the bottom (may wrap).
- T1: 4/3〜12/1|住之江
- T2: 3/5
- T3: 全体より展示1〜2位は少ない
- T4: モーター
- T5: 展示1〜2位
- T6: 2連対
- T7: A1級
- T8: 機歴1〜10位
- T9: 49.8%
- T10: 39.5%
- T11: 24.8%
- T12: この8機
- T13: 29.1%
- T14: 36.4%
- T15: 33.7%
- T16: 全65機
- T17: 33.4%
- T18: 33.8%
- T19: 30.2%
- T20: 8機はA1級が乗った割合が3つの中で一番高い
- T21: BOAT RACE公式の競走成績と番組表を独自に集計。住之江の2026/4/3〜12/1の1512レース。展示1〜2位はレース内の展示タイム順、2連対はこの期間の実際の着順、A1級は乗った選手の級別の割合。8機は2連対率で選んだため、2連対は高く出やすい

## s4 (today's races for the 8 machines)
- Headline T3 (one line).
- Eight stacked thin cards (each about 84px tall). In each card: machine label in big white bold (about 42px) in a left column whose width is fixed to the width of "85号機" at that font size, so the second texts start at the same x in all eight cards; to its right one line in yellow #FFC400 bold about 36px.
  - Card 1: T4, T5
  - Card 2: T6, T7
  - Card 3: T8, T9
  - Card 4: T10, T11
  - Card 5: T12, T13
  - Card 6: T14, T15
  - Card 7: T16, T17
  - Card 8: T18, T19
- Below the cards: T20 in white about 30px (may wrap).
- Footnote T21 at the bottom (may wrap).
- T1: 今日の出番|住之江
- T2: 4/5
- T3: 今日12/2、8機すべて出走
- T4: 85号機
- T5: 11R3号艇
- T6: 27号機
- T7: 5R4号艇、10R3号艇
- T8: 19号機
- T9: 1R3号艇、6R2号艇
- T10: 71号機
- T11: 5R1号艇、11R5号艇
- T12: 75号機
- T13: 8R1号艇、12R3号艇
- T14: 73号機
- T15: 6R6号艇
- T16: 17号機
- T17: 4R3号艇、8R4号艇
- T18: 83号機
- T19: 5R3号艇
- T20: 初日12/1の8機は11走で展示1〜2位は2回、2連対は3回
- T21: BOAT RACE公式の番組表と競走成績を独自に集計。号艇は枠番。選手名はキャプションに掲載

## s5 (summary)
- Headline T3 (one line, about 54px).
- Two cards side by side or stacked (stacked is fine), each with a yellow #FFC400 bold heading about 44px and a white line about 34px under it: Card 1: T4 heading, T5 line. Card 2: T6 heading, T7 line.
- Below the cards: T8 in white bold about 32px (may wrap), then T9 in #9fb3c8 about 26px (may wrap).
- Footnote T10 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T11 in small #9fb3c8 (about 22px, may wrap).
- T1: まとめ|住之江
- T2: 5/5
- T3: 2つの数字の読み方
- T4: 2連対率
- T5: 乗り手の腕も入った結果の数字
- T6: 機歴
- T7: 乗り手のクセを除いた展示タイムの速さ
- T8: 2つがズレるモーターは、今節の乗り手と展示タイムをあわせて見るのが手がかりになります。
- T9: 展示タイムは直線寄りの指標で、まわり足は反映されにくい。着順は乗り手や進入、スタートにも左右されます。
- T10: BOAT RACE公式の番組表と競走成績を独自に集計
- T11: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-02-suminoe-2r-vs-kireki/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
