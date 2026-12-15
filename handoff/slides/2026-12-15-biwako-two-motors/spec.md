# Slide spec: handoff/slides/2026-12-15-biwako-two-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-15-biwako-two-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (s2-s5 share the same navy background; same label pill on all slides; same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. There are NO racer names in this series. Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks, NO middle dots "・" and NO bullet symbols (no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "A1", "A2", "R" in "10R", "/" (dates, page numbers and counts such as "7/7", and "回数/走数" in footnotes), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "17号機", "1号艇", "32.92%", "7回" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Counts such as "2/6" and "7/7" are plain inline digits with a slash, NOT stacked or diagonal fractions.
- Wrapping: any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T23, s3 T41, s4 T40; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except count and percent columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells).
- Data slides (s2-s5): small yellow label T1 top-left (about 30px, yellow text) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px, plain text, no frame), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, plain text directly on the background (no band or box), about 56px, all characters white. Table header row about 30px in #9fb3c8. Every character inside one text item is the same size (no smaller units). Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-15/cover.png (night scene: one white open-cockpit kyotei boat running to the right with a racer in a pale grey suit and a plain white full-face helmet, outboard motor and white spray on the left, two floodlight towers, blurred city lights, dark water; the top ~40% is plain dark sky). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~45% of the photo clearly visible and do not put any text over the boat. If that file does not exist, use the plain navy background with no photo.
- All text sits in the dark sky in the top ~40% (above the floodlights); add a subtle navy gradient there. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5. Big title on two lines, T2 and T3 in the SAME font size (about 100px, each on ONE line, never wrap; if T3 does not fit, shrink BOTH lines equally): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 42px, one line. Footer T5 small (about 28px), white at 80% opacity, directly below T4 and still above the floodlight towers.
- T1: びわこ5日目|12/15
- T2: 17号機と58号機
- T3: 展示1〜2位が14回
- T4: 2機合わせて14走すべてで記録
- T5: データで読むボートレース

## s2 (the two motors, four days)
- Headline T3 (one line).
- Table card with 3 columns: item name (left), motor A (right-aligned), motor B (right-aligned). Header row: an empty cell, then T4 and T5 in yellow #FFC400, about 46px, bold.
- 5 data rows with thin dividers, each about 130px tall. Item name white about 38px; count cells white about 60px bold, EXCEPT T13 and T14, which are yellow #FFC400. Row 3 (T12-T14) has a slightly brighter, warm-tinted row background; other rows none.
  - Row 1: T6, T7, T8
  - Row 2: T9, T10, T11
  - Row 3: T12, T13, T14
  - Row 4: T15, T16, T17
  - Row 5: T18, T19, T20
- Under the card: T21 in yellow #FFC400, about 40px (one line). Then T22 in white, about 34px (one line). Footnote T23 at the bottom (may wrap).
- T1: 2機の4日間|びわこ
- T2: 2/5
- T3: 12/11〜12/14の成績
- T4: 17号機
- T5: 58号機
- T6: 走数
- T7: 7走
- T8: 7走
- T9: 展示1位
- T10: 5回
- T11: 7回
- T12: 展示1〜2位
- T13: 7回
- T14: 7回
- T15: 2連対
- T16: 6回
- T17: 4回
- T18: 1着
- T19: 3回
- T20: 4回
- T21: 今節、全走で展示1〜2位はこの2機だけ
- T22: 17号機はA1級、58号機はA2級の選手
- T23: BOAT RACE公式の競走成績を独自に集計。集計期間は12/11〜12/14の48レース。展示の順位は各レース内の展示タイムの順で、同タイムは上位扱い

## s3 (six motors from the pre-series top 10)
- Headline T3 (one line).
- Table card with 5 columns in this order: rank (left), motor (left), then three count columns (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 6 data rows with thin divider lines, evenly spaced, each about 105px tall. Rank and motor cells white about 40px; count cells white about 44px, EXCEPT T21 and T26, which are yellow #FFC400. Rows 3 and 4 get a slightly brighter, warm-tinted row background; other rows none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
- Under the table: T39 in yellow #FFC400, about 36px (one line). Then T40 in white, about 36px (one line). Footnote T41 at the bottom (may wrap).
- T1: 機歴上位の6機|びわこ
- T2: 3/5
- T3: 節の前の機歴トップ10から6機
- T4: 機歴
- T5: 号機
- T6: 展示1〜2位
- T7: 2連対
- T8: 1着
- T9: 1位
- T10: 40号機
- T11: 2/6
- T12: 3/6
- T13: 1/6
- T14: 4位
- T15: 57号機
- T16: 0/7
- T17: 5/7
- T18: 2/7
- T19: 6位
- T20: 17号機
- T21: 7/7
- T22: 6/7
- T23: 3/7
- T24: 7位
- T25: 58号機
- T26: 7/7
- T27: 4/7
- T28: 4/7
- T29: 8位
- T30: 51号機
- T31: 2/6
- T32: 0/6
- T33: 0/6
- T34: 10位
- T35: 21号機
- T36: 1/6
- T37: 1/6
- T38: 1/6
- T39: 6機の合計は39走で2連対19回、1着11回
- T40: それ以外は248走で2連対77回、1着37回
- T41: BOAT RACE公式の競走成績を独自に集計。成績は12/11〜12/14の回数/走数。機歴は乗り手のクセを除いた展示タイムの速さの順位で、節の前の2026/4/8〜12/7の開催分で計算。びわこ62機中。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。それ以外の248走には着順のない1走を含む

## s4 (race 10 today)
- Headline T3 (one line).
- Table card with 5 columns in this order: lane (left), motor (left), rank (right-aligned), percent (right-aligned), count (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 6 data rows with thin divider lines, evenly spaced, each about 105px tall, cells white about 40px, EXCEPT T13 and T23, which are yellow #FFC400. Rows 1 and 3 get a slightly brighter, warm-tinted row background; other rows none. No colored lane markers.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
- Under the table: T39 in white, about 36px (one line). Footnote T40 at the bottom (may wrap).
- T1: 今日の10R|びわこ
- T2: 4/5
- T3: 12/15の10Rに2機がそろう
- T4: 枠
- T5: 号機
- T6: 機歴
- T7: 2連対率
- T8: 展示1〜2位
- T9: 1号艇
- T10: 17号機
- T11: 6位
- T12: 32.92%
- T13: 7/7
- T14: 2号艇
- T15: 36号機
- T16: 19位
- T17: 29.27%
- T18: 0/7
- T19: 3号艇
- T20: 58号機
- T21: 7位
- T22: 31.82%
- T23: 7/7
- T24: 4号艇
- T25: 31号機
- T26: 28位
- T27: 34.57%
- T28: 2/7
- T29: 5号艇
- T30: 45号機
- T31: 38位
- T32: 36.18%
- T33: 2/6
- T34: 6号艇
- T35: 27号機
- T36: 54位
- T37: 29.22%
- T38: 1/7
- T39: 62機の2連対率の中央値は32.72%
- T40: BOAT RACE公式の番組表と競走成績を独自に集計。枠と2連対率は12/15の番組表の値。展示1〜2位は12/11〜12/14の回数/走数。機歴は乗り手のクセを除いた展示タイムの速さの順位で、節の前の2026/4/8〜12/7の開催分で計算。びわこ62機中。進入は変わることがある

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card; T4 breaks into two lines right after "、"). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "14走すべて" in T4, "1着7回" in T5, "6位と7位" in T6, "10R" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px, plain text with no box or frame (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|びわこ
- T2: 5/5
- T3: まとめ
- T4: 17号機と58号機は、2機合わせて14走すべてで展示1〜2位
- T5: 2機で2連対10回、1着7回
- T6: 節の前の機歴は62機中6位と7位
- T7: 今日の10Rは1号艇が17号機、3号艇が58号機
- T8: 4日間だけの結果なので、数字は大きく振れます。着順は乗り手や枠にも左右されます。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-15-biwako-two-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
