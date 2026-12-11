# Slide spec: handoff/slides/2026-12-11-biwako-top10-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-11-biwako-top10-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names are exactly:
  - 高田綾 (three characters: 高, 田, 綾 with the 糸 radical)
  - 佐藤大介 (four characters: 佐, 藤, 大, 介)
  - 春園功太 (four characters: 春, 園, 功, 太)
  - 田中宏樹 (four characters: 田, 中, 宏, 樹)
  - 渡邊哲也 (four characters: 渡, 邊 — the traditional form 邊, NOT 辺 and NOT 邉 —, 哲, 也)
  - 高山智至 (four characters: 高, 山, 智, 至)
  Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). The class codes "A1", "A2", "B1", the "R" in race numbers such as "1R" and "11R", "/" (in dates such as "12/11", "12/7", "2026/4/8" and in page numbers such as "2/5"), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "40号機", "4号艇", "45.51%", "今日10走" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T41, s3 T35, s4 T35; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except the numeric columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells).
- Data slides (s2-s5): small yellow label T1 top-left (about 30px, yellow text) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px, plain text, no frame), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, plain text directly on the background (no band or box), about 56px, all characters white. Table header row about 30px in #9fb3c8. Table cells: racer name white bold about 40px, motor white about 38px, rank and number columns about 44px. In table data cells only, the unit "位" is about 45% of the digit height, on the same line, and "%" is about 60% of the digit height. These unit-size rules do NOT apply to header cells, headlines, or sentences: there every character is the same size. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-11/cover.png (one white open-cockpit kyotei boat with a racer in a white suit and white full-face helmet, banking left around an orange-and-white cylindrical turn buoy on the right, big white spray on the left, choppy grey-green water, and a heavy dark cloudy sky filling the top half). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~42% of the photo (the boat, the buoy and the spray) clearly visible and do not put any text over the boat or the buoy. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Darken the top half with a navy gradient. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5 (same size as on s2-s5, left-aligned, not centered). Huge title on two lines (about 92px, each on ONE line, never wrap): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 38px, on a dark translucent pill so it reads clearly (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area just above the boat (NOT over the boat), with a subtle shadow.
- T1: びわこ初日|12/11
- T2: 機歴トップ10の
- T3: モーターは誰の手に
- T4: トップ10中6機が出走、今日10走
- T5: データで読むボートレース

## s2 (the six top-10 motors in today's lineup)
- Headline T3 (one line).
- Table card with 5 columns in this order: rank (white), motor (white), racer (white bold), class (white), 2-rate (right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- Column alignment on s2: rank, motor, racer and class left-aligned; 2-rate right-aligned. "号機" is the same size as its digits.
- 6 data rows with thin divider lines, evenly spaced. Rank, motor, racer and class cells are white. 2-rate cells T13, T18, T23 and T38 are yellow #FFC400; 2-rate cells T28 and T33 (rows 4 and 5, below the median) are warning red #ff8a8a.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
- Under the table: T39 in white, about 38px, on a slim dark translucent pill (one line). Then T40 in warning red #ff8a8a, about 34px, plain text (one line). Footnote T41 at the bottom (may wrap).
- T1: 機歴トップ10|びわこ
- T2: 2/5
- T3: 今日乗る6機と選手
- T4: 機歴
- T5: 号機
- T6: 今節の選手
- T7: 級別
- T8: 2連対率
- T9: 1位
- T10: 40号機
- T11: 高田綾
- T12: B1
- T13: 45.51%
- T14: 4位
- T15: 57号機
- T16: 佐藤大介
- T17: A1
- T18: 43.83%
- T19: 6位
- T20: 17号機
- T21: 春園功太
- T22: A1
- T23: 32.92%
- T24: 7位
- T25: 58号機
- T26: 田中宏樹
- T27: A2
- T28: 31.82%
- T29: 8位
- T30: 51号機
- T31: 渡邊哲也
- T32: B1
- T33: 30.72%
- T34: 10位
- T35: 21号機
- T36: 高山智至
- T37: B1
- T38: 36.02%
- T39: 62機の中央値は32.72%
- T40: 7位58号機と8位51号機は中央値未満
- T41: BOAT RACE公式の競走成績と番組表を独自に集計。機歴はびわこの2026/4/8〜12/7の開催分で、乗り手のクセを除いた展示タイムの速さを62機で並べた順位。2連対率は12/11の番組表の値。機歴2位11号機、3位25号機、5位18号機、9位37号機は今日の出走表になし

## s3 (today's slots, 1R-5R)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: race (yellow #FFC400, about 40px), lane (white), racer (white bold), motor (white), rank (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- Column alignment on s3 and s4: race, lane, racer and motor left-aligned; rank right-aligned. "号艇" and "号機" are the same size as their digits.
- 5 data rows with thin divider lines, evenly spaced, generous height. Rows 1 and 2 (both 1R: T9-T18) get a slightly brighter, warm-tinted row background; rows 3-5 have none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400, about 38px (one line). Footnote T35 at the bottom (may wrap).
- T1: 今日の出番|びわこ
- T2: 3/5
- T3: 今日12/11の出番、1R〜5R
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 1R
- T10: 1号艇
- T11: 渡邊哲也
- T12: 51号機
- T13: 8位
- T14: 1R
- T15: 4号艇
- T16: 高田綾
- T17: 40号機
- T18: 1位
- T19: 3R
- T20: 4号艇
- T21: 佐藤大介
- T22: 57号機
- T23: 4位
- T24: 4R
- T25: 3号艇
- T26: 春園功太
- T27: 17号機
- T28: 6位
- T29: 5R
- T30: 5号艇
- T31: 高山智至
- T32: 21号機
- T33: 10位
- T34: 1Rには機歴1位と8位がそろう
- T35: BOAT RACE公式の番組表を独自に集計。号艇は12/11の番組表の枠番で、進入は変わることがある

## s4 (today's slots, 6R-11R)
- Same layout as s3. Rows 2 and 3 (both 8R: T14-T23) get the slightly brighter, warm-tinted row background; rows 1, 4, 5 have none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400, about 38px (one line). Footnote T35 at the bottom (may wrap).
- T1: 今日の出番|びわこ
- T2: 4/5
- T3: 今日12/11の出番、6R〜11R
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 6R
- T10: 2号艇
- T11: 高田綾
- T12: 40号機
- T13: 1位
- T14: 8R
- T15: 4号艇
- T16: 渡邊哲也
- T17: 51号機
- T18: 8位
- T19: 8R
- T20: 6号艇
- T21: 田中宏樹
- T22: 58号機
- T23: 7位
- T24: 10R
- T25: 6号艇
- T26: 春園功太
- T27: 17号機
- T28: 6位
- T29: 11R
- T30: 1号艇
- T31: 佐藤大介
- T32: 57号機
- T33: 4位
- T34: 8Rには機歴7位と8位がそろう
- T35: BOAT RACE公式の番組表を独自に集計。号艇は12/11の番組表の枠番で、進入は変わることがある

## s5 (summary)
- Headline T3 (まとめ).
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "40号機" in T4, "今日10走" in T5, "中央値未満" in T6, "2人" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px, plain text with no box or frame (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|びわこ
- T2: 5/5
- T3: まとめ
- T4: 機歴1位の40号機は、今節B1級の高田綾選手
- T5: トップ10の6機が今日10走、1Rと8Rに2機ずつ
- T6: 7位58号機と8位51号機は2連対率が中央値未満
- T7: A1級8人のうち、トップ10を引いたのは2人
- T8: 着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-11-biwako-top10-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
