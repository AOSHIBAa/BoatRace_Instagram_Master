# Slide spec: handoff/slides/2026-12-05-biwako-top-motor40

Slides: s1.png ... s4.png (4 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-05-biwako-top-motor40/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5 (e.g. 1122x1402). All 4 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. The racer name is exactly 大石真央 (four characters: 大, 石, 真, 央). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成". Note: "B1級" (B, digit 1, 級) is a racer class and MUST appear exactly in s3 T3; it is not a forbidden word.
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "12/5" and "2026/4/8", in page numbers such as "2/4"), "%", ".", "R", "B", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "40号機", "0.044秒速い", "19人中17人", "162走中106回", "3連単19190円" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s4 T14 is the full-width reference mark. "19190" has no thousands separator.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T17, s3 T36, s4 T13, s4 T14; and s4 T11. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 4 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned. Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s4): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s4 white, about 54px. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-05/cover.png (one white open-cockpit kyotei boat with a racer in a blue suit and white full-face helmet, moving to the right toward an orange-and-white cylindrical buoy at the lower right, big white spray behind the motor at the left, soft mountains on the horizon, dark grey overcast sky over the whole top half). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~40% of the photo (the boat, any buoy and the spray) clearly visible and do not put any text over the boat or the buoy. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Blend the dark top half into navy. Top-left small yellow label T1 (about 30px). Huge title on two lines (each on ONE line, never wrap): T2 in white about 84px, then T3 in yellow #FFC400 about 150px (the biggest text of the series). Below it a short yellow horizontal bar, then subtitle T4 in white, about 40px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area above the boat (NOT over the boat), with a subtle shadow.
- T1: びわこ4日目|12/5
- T2: 62機で機歴1位の
- T3: 40号機
- T4: 今節5走で2連対4回、1着2回
- T5: データで読むボートレース

## s2 (why it is rank 1)
- Headline T3 (one line).
- Big hero card: T4 in #9fb3c8 about 32px; below it T5 in yellow #FFC400 with the digits "0.044" very large (about 130px) and "秒速い" about 45% of the digit height on the same baseline (T5 is ONE item, one line); then T6 in #9fb3c8 about 26px (one line); then T7 in white about 34px (one line).
- Below, three small stat cards stacked vertically (each about 120px tall). In each card: left label in #9fb3c8 about 28px, big value in white about 60px right of it, and a small note in #9fb3c8 about 24px under the value (one line; shrink slightly if needed).
  - Card 1: label T8, value T9, note T10
  - Card 2: label T11, value T12, note T13
  - Card 3: label T14, value T15, note T16
- Footnote T17 at the bottom (may wrap).
- T1: 機歴1位の40号機|びわこ
- T2: 2/4
- T3: 62機の中で1機だけ抜けた展示
- T4: 乗り手のクセを除いた展示タイム
- T5: 0.044秒速い
- T6: レース内中央値との差から乗り手の平均を引いた値、162走
- T7: 機歴2〜5位は0.016〜0.019秒速い
- T8: 展示1〜2位
- T9: 65.4%
- T10: 162走中106回、機歴2〜5位は46.5〜49.7%
- T11: 乗った選手
- T12: 19人中17人
- T13: ほかの機に乗った時より平均で速かった
- T14: 公式2連対率
- T15: 43.95%
- T16: 62機中4位
- T17: BOAT RACE公式の競走成績と番組表を独自に集計。びわこの2026/4/8〜12/4の開催分。機歴は乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して62機で並べた順位。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。ほかの機の記録がない3人はレース内中央値と比べた。2連対率は各機の最新の番組表の値

## s3 (this series, 5 rides)
- Headline T3 (one line; "B1級" is B, digit 1, 級).
- Table card with 5 columns: date, race, boat, exhibition rank, finish. Header row T4, T5, T6, T7, T8 all in #9fb3c8 about 28px.
- 5 data rows with thin divider lines, evenly spaced (each row about 105px tall), cells white about 44px; in the finish column the cell is yellow #FFC400 when it is "1着" or "2着" and white otherwise.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23 — this row has a slightly brighter warm-tinted background (highlight)
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400 about 34px (one line; shrink slightly if needed), then T35 in warning red #ff8a8a about 28px (one line; shrink slightly if needed).
- Footnote T36 at the bottom (may wrap).
- T1: 今節の5走|びわこ
- T2: 3/4
- T3: B1級の大石真央が5走で2連対4回
- T4: 日付
- T5: レース
- T6: 枠
- T7: 展示順位
- T8: 着順
- T9: 12/1
- T10: 1R
- T11: 3号艇
- T12: 1位
- T13: 2着
- T14: 12/1
- T15: 7R
- T16: 1号艇
- T17: 6位
- T18: 1着
- T19: 12/3
- T20: 4R
- T21: 5号艇
- T22: 5位
- T23: 1着
- T24: 12/4
- T25: 4R
- T26: 4号艇
- T27: 4位
- T28: 2着
- T29: 12/4
- T30: 11R
- T31: 6号艇
- T32: 6位
- T33: 5着
- T34: 12/3の4Rは5号艇から1着、3連単19190円
- T35: 展示1〜2位は5走中1回。5走だけの結果で、数字は大きく振れる
- T36: BOAT RACE公式の競走成績と払戻金を独自に集計。びわこ12/1〜12/4で、12/2はレースなし。展示順位は各レース内の展示タイムの順位で、同タイムは上位扱い。進入は5走とも枠どおり。展示タイムは直線寄りの指標で、まわり足は反映されにくい。払戻金は100円あたり

## s4 (today + summary)
- Headline T3 (one line).
- Two stacked cards, one per race, each about 140px tall. In each card: race label big yellow #FFC400 on the left (about 64px), then the boat in white bold about 44px, then the racer name in white about 44px, all on ONE line with clear gaps between the three items.
  - Card 1: T4, T5, T6
  - Card 2: T7, T8, T9
- Below the cards: small yellow heading T10 (about 32px), then T11 in white about 32px (may wrap), then T12 in #9fb3c8 about 26px (one line).
- Footnote T13 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T14 in small #9fb3c8 (about 22px, may wrap).
- T1: 今日の出番|びわこ
- T2: 4/4
- T3: 今日12/5の40号機
- T4: 3R
- T5: 2号艇
- T6: 大石真央
- T7: 9R
- T8: 4号艇
- T9: 大石真央
- T10: まとめ
- T11: 40号機は乗り手のクセを除いた展示が平均0.044秒速く、62機で機歴1位。今節は展示1〜2位が5走中1回でも、2連対4回、1着2回。
- T12: 着順は乗り手や枠、スタートにも左右され、5走だけでは大きく振れます。
- T13: BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。機歴はびわこの2026/4/8〜12/4、今節は12/1〜12/4。今日の出番は12/5の番組表
- T14: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s4.png and report.json in handoff/slides/2026-12-05-biwako-top-motor40/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
