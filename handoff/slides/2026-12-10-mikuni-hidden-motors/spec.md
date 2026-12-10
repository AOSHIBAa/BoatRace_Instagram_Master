# Slide spec: handoff/slides/2026-12-10-mikuni-hidden-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-10-mikuni-hidden-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names are exactly: 谷川将太 (four characters: 谷, 川, 将, 太), 森悠稀 (three characters: 森, 悠, 稀 — 稀 with the 禾 radical), 細川裕子 (four characters: 細, 川, 裕 with the 衤 radical, 子). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). The class codes "A1", "A2", "B1", the "R" in race numbers such as "5R" and "12R", "/" (in dates such as "12/10", "12/7", "2026/4/5", in page numbers such as "2/5" and in the s3 count cells such as "4/7" and "91/267"), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "55号機", "4号艇", "32.96%", "21走で" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T25, s3 T34, s4 T35; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except the numeric columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells).
- Data slides (s2-s5): small yellow label T1 top-left (about 30px, yellow text) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, plain text directly on the background (no band or box), about 56px. Table header row about 30px in #9fb3c8. Table cells: racer name white bold about 40px, motor white about 38px, rank and number columns about 44px. In table data cells only, the unit "位" is about 45% of the digit height, on the same line, and "%" is about 60% of the digit height. These unit-size rules do NOT apply to header cells (e.g. s3 T6 "展示1〜2位"), headlines, or sentences: there every character is the same size. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-10/cover.png (three white open-cockpit kyotei boats racing in a close pack from left to right on choppy grey-green sea water, racers in red, blue and white suits with full-face helmets, big white spray behind them on the left, low dark hills on the horizon, and a heavy dark stormy cloud sky filling the top half). Use it as the photo background; keep the same boats and scene, do not redraw different boats. Keep the bottom ~42% of the photo (the three boats and the spray) clearly visible and do not put any text over the boats. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Darken the top half with a navy gradient. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5. Huge title on two lines (about 92px, each on ONE line, never wrap): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 36px, on a dark translucent pill so it reads clearly (one line; shrink slightly if needed). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area just above the boats (NOT over the boats), with a subtle shadow.
- T1: 三国5日目|12/10
- T2: 2連対率は平凡でも
- T3: 機歴は上位寄りの3機
- T4: 今節21走で展示1〜2位12回、2連対10回
- T5: データで読むボートレース

## s2 (the three motors)
- Headline T3 (one line, about 52px; shrink slightly if needed to keep one line).
- Table card with 5 columns in this order: rank (white), motor (white), racer (white bold), class (white), 2-rate (yellow #FFC400, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- 3 data rows with thin divider lines, evenly spaced and generous height. Rank cells are white; the 2-rate cells T13, T18, T23 are all yellow.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
- Under the table: T24 in white, about 40px, on a slim dark translucent pill (one line). Footnote T25 at the bottom (may wrap).
- T1: 上位寄りの3機|三国
- T2: 2/5
- T3: 機歴は上位寄り、2連対率は中央値以下
- T4: 機歴
- T5: 号機
- T6: 今節の選手
- T7: 級別
- T8: 2連対率
- T9: 3位
- T10: 55号機
- T11: 谷川将太
- T12: B1
- T13: 32.96%
- T14: 13位
- T15: 69号機
- T16: 森悠稀
- T17: A2
- T18: 30.64%
- T19: 24位
- T20: 63号機
- T21: 細川裕子
- T22: A1
- T23: 32.00%
- T24: 60機の中央値は34.12%
- T25: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜12/9の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して60機で並べた順位。2連対率は12/10の番組表の値で、中央値は60機それぞれの最新の番組表の値から計算。同じ条件の15号機と66号機は今節の出走なし

## s3 (this series, 12/6-12/9)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: motor (white), racer (white bold), exhibition 1st-2nd count, 2-in count, win count (the three count columns right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- Count cells are written as "count/starts" (e.g. "4/7"): draw the whole cell in ONE size, about 44px, all half-width, no spaces.
- 5 rows with thin divider lines, evenly spaced:
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4 (total of the 3 motors): T24 spans the motor and racer columns, then T25, T26, T27. This row has a slightly brighter, warm-tinted background and a thicker divider line above it; T24-T27 all in yellow #FFC400, bold.
  - Row 5 (all other rides): T28 spans the motor and racer columns, then T29, T30, T31. All in #9fb3c8 (grey-blue), regular weight.
- In rows 1-3 the count cells are white, except T21 "6/7" which is yellow #FFC400.
- Under the table: T32 in yellow #FFC400, about 34px (one line; shrink slightly if needed). Then T33 in warning red #ff8a8a, about 30px (one line). Footnote T34 at the bottom (may wrap).
- T1: 今節の成績|三国
- T2: 3/5
- T3: 3機の今節21走
- T4: 号機
- T5: 選手
- T6: 展示1〜2位
- T7: 2連対
- T8: 1着
- T9: 55号機
- T10: 谷川将太
- T11: 4/7
- T12: 4/7
- T13: 1/7
- T14: 69号機
- T15: 森悠稀
- T16: 2/7
- T17: 5/7
- T18: 1/7
- T19: 63号機
- T20: 細川裕子
- T21: 6/7
- T22: 1/7
- T23: 1/7
- T24: 3機の合計
- T25: 12/21
- T26: 10/21
- T27: 3/21
- T28: それ以外
- T29: 91/267
- T30: 86/267
- T31: 45/267
- T32: 12/7の10Rは69号機が展示4位から1着
- T33: 4日間だけの結果で、数字は大きく振れる
- T34: BOAT RACE公式の競走成績を独自に集計。三国12/6〜12/9の48レース。数字は回数/走数で、それ以外の267走には着順のない2走を含む。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s4 (today's slots)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: race (yellow #FFC400, about 40px), lane (white), racer (white bold), motor (white), rank (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- 5 data rows with thin divider lines, evenly spaced, generous height. Rows 4 and 5 (both 12R: T24-T33) get a slightly brighter, warm-tinted row background; rows 1-3 have none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400, about 38px (one line). Footnote T35 at the bottom (may wrap).
- T1: 今日の出番|三国
- T2: 4/5
- T3: 今日12/10の出番
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 5R
- T10: 4号艇
- T11: 森悠稀
- T12: 69号機
- T13: 13位
- T14: 6R
- T15: 1号艇
- T16: 谷川将太
- T17: 55号機
- T18: 3位
- T19: 9R
- T20: 4号艇
- T21: 細川裕子
- T22: 63号機
- T23: 24位
- T24: 12R
- T25: 3号艇
- T26: 森悠稀
- T27: 69号機
- T28: 13位
- T29: 12R
- T30: 6号艇
- T31: 谷川将太
- T32: 55号機
- T33: 3位
- T34: 3機は今日5走、12Rには2機
- T35: BOAT RACE公式の番組表を独自に集計。号艇は12/10の番組表の枠番で、進入は変わることがある

## s5 (summary)
- Headline T3 (まとめ).
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "3位、13位、24位" in T4, "2連対10回" in T5, "2連対1回" in T6, "12R" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px, plain text with no box or frame (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|三国
- T2: 5/5
- T3: まとめ
- T4: 2連対率は中央値以下でも、機歴は3位、13位、24位の3機
- T5: 今節21走で展示1〜2位12回、2連対10回、1着3回
- T6: 63号機は7走で展示1〜2位6回、2連対1回
- T7: 今日は5走、12Rに69号機と55号機
- T8: 着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-10-mikuni-hidden-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
