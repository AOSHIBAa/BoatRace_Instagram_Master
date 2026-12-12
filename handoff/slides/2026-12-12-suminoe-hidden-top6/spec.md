# Slide spec: handoff/slides/2026-12-12-suminoe-hidden-top6

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-12-suminoe-hidden-top6/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names are exactly:
  - 森竜也 (three characters: 森, 竜, 也)
  - 関根彰人 (four characters: 関, 根, 彰, 人)
  - 古澤光紀 (four characters: 古, 澤 — the traditional form 澤, NOT 沢 —, 光, 紀)
  - 竹腰正樹 (four characters: 竹, 腰, 正, 樹)
  - 天野友和 (four characters: 天, 野, 友, 和)
  - 登玉隼百 (four characters: 登, 玉, 隼, 百)
  Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). The class codes "A1", the "R" in race numbers such as "1R" and "11R", "/" (in dates such as "12/12", "12/5", "2026/4/3" and in page numbers such as "2/5"), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "30号機", "5号艇", "25.17%", "38番手", "A1級騎乗" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T41, s3 T40, s4 T35; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except the numeric columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells).
- Data slides (s2-s5): small yellow label T1 top-left (about 30px, yellow text) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px, plain text, no frame), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, plain text directly on the background (no band or box), about 56px, all characters white. Table header row about 30px in #9fb3c8. Table cells: racer name white bold about 40px, motor white about 38px, rank and number columns about 44px. In table data cells only, the unit "位" is about 45% of the digit height, on the same line, and "%" is about 60% of the digit height. These unit-size rules do NOT apply to header cells, headlines, or sentences: there every character is the same size. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-12/cover.png (three white open-cockpit kyotei boats on grey choppy lake water with soft mountains on the horizon: front boat racer in a white suit, left boat racer in a blue suit, right-back boat racer in a red suit, all in white full-face helmets, big white spray to the right; a heavy dark-grey cloudy sky fills the top ~55%). Use it as the photo background; keep the same boats and scene, do not redraw different boats. Keep the bottom ~42% of the photo (the boats and the spray) clearly visible and do not put any text over the boats. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Darken the top half with a navy gradient. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5 (same size as on s2-s5, left-aligned, not centered). Big title on two lines, T2 and T3 in the SAME font size (about 76px, each on ONE line, never wrap; if T2 does not fit inside the margins, shrink BOTH lines equally): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 38px, on a dark translucent pill so it reads clearly (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark sky area just above the boats (NOT over the boats), with a subtle shadow.
- T1: 住之江初日|12/12
- T2: 出走47機の機歴上位6機は
- T3: 2連対率では16番手以下
- T4: 機歴1〜7位は今日の出走表になし
- T5: データで読むボートレース

## s2 (the six highest-ranked motors among today's 47)
- Headline T3 (one line).
- Table card with 5 columns in this order: rank (white), motor (white), 2-rate (right-aligned), rank-among-47 (right-aligned), A1-share (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- Column alignment on s2: rank and motor left-aligned; the other three columns right-aligned. "号機" and "番手" are the same size as their digits (only "位" and "%" use the smaller unit size).
- 6 data rows with thin divider lines, evenly spaced, generous height. Rank, motor and A1-share cells are white. 2-rate cells T11, T16 and T36 (rows 1, 2 and 6, below today's median) are warning red #ff8a8a; 2-rate cells T21, T26 and T31 (rows 3, 4 and 5) are white. All six rank-among-47 cells (T12, T17, T22, T27, T32, T37) are yellow #FFC400.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
- Under the table: T39 in warning red #ff8a8a, about 36px, plain text (one line). Then T40 in white, about 34px, plain text (one line). Footnote T41 at the bottom (may wrap).
- T1: 機歴上位6機|住之江
- T2: 2/5
- T3: 今日の47機で機歴上位の6機
- T4: 機歴
- T5: 号機
- T6: 2連対率
- T7: 47機中
- T8: A1級騎乗
- T9: 8位
- T10: 30号機
- T11: 25.17%
- T12: 38番手
- T13: 14.0%
- T14: 9位
- T15: 13号機
- T16: 27.46%
- T17: 36番手
- T18: 13.3%
- T19: 11位
- T20: 12号機
- T21: 33.33%
- T22: 17番手
- T23: 26.8%
- T24: 13位
- T25: 52号機
- T26: 33.12%
- T27: 18番手
- T28: 39.0%
- T29: 14位
- T30: 61号機
- T31: 33.77%
- T32: 16番手
- T33: 16.9%
- T34: 15位
- T35: 36号機
- T36: 21.99%
- T37: 44番手
- T38: 15.7%
- T39: 今日の47機の中央値は31.41%
- T40: A1級騎乗は65機全体で29.8%
- T41: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は住之江の2026/4/3〜12/5の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して65機で並べた順位。2連対率は12/12の番組表の値で、47機中は今日出走する47機の中の順位、同率は上の順位。A1級騎乗は同じ期間にA1級の選手が乗った出走の割合

## s3 (today's slots, 1R-5R)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: race (yellow #FFC400, about 40px), lane (white), racer (white bold), motor (white), rank (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- Column alignment on s3 and s4: race, lane, racer and motor left-aligned; rank right-aligned. The lane cells ("5号艇" etc.) are white, about 38px. "号艇" and "号機" are the same size as their digits.
- 6 data rows with thin divider lines, evenly spaced. Rows 2 and 3 (both 2R: T14-T23) and rows 5 and 6 (both 5R: T29-T38) get a slightly brighter, warm-tinted row background; rows 1 and 4 have none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
- Under the table: T39 in yellow #FFC400, about 38px (one line). Footnote T40 at the bottom (may wrap).
- T1: 今日の出番|住之江
- T2: 3/5
- T3: 今日12/12の出番、1R〜5R
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 1R
- T10: 5号艇
- T11: 森竜也
- T12: 12号機
- T13: 11位
- T14: 2R
- T15: 4号艇
- T16: 関根彰人
- T17: 13号機
- T18: 9位
- T19: 2R
- T20: 5号艇
- T21: 古澤光紀
- T22: 36号機
- T23: 15位
- T24: 4R
- T25: 1号艇
- T26: 竹腰正樹
- T27: 30号機
- T28: 8位
- T29: 5R
- T30: 3号艇
- T31: 森竜也
- T32: 12号機
- T33: 11位
- T34: 5R
- T35: 6号艇
- T36: 天野友和
- T37: 61号機
- T38: 14位
- T39: 2Rと5Rには2機ずつ
- T40: BOAT RACE公式の番組表を独自に集計。号艇は12/12の番組表の枠番で、進入は変わることがある

## s4 (today's slots, 9R-11R)
- Same layout as s3, but 5 data rows (slightly taller rows). Rows 1 and 2 (both 9R: T9-T18) and rows 4 and 5 (both 11R: T24-T33) get the slightly brighter, warm-tinted row background; row 3 has none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400, about 38px (one line). Footnote T35 at the bottom (may wrap).
- T1: 今日の出番|住之江
- T2: 4/5
- T3: 今日12/12の出番、9R〜11R
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 9R
- T10: 5号艇
- T11: 竹腰正樹
- T12: 30号機
- T13: 8位
- T14: 9R
- T15: 6号艇
- T16: 関根彰人
- T17: 13号機
- T18: 9位
- T19: 10R
- T20: 5号艇
- T21: 登玉隼百
- T22: 52号機
- T23: 13位
- T24: 11R
- T25: 3号艇
- T26: 古澤光紀
- T27: 36号機
- T28: 15位
- T29: 11R
- T30: 4号艇
- T31: 天野友和
- T32: 61号機
- T33: 14位
- T34: 9Rと11Rにも2機ずつ
- T35: BOAT RACE公式の番組表を独自に集計。号艇は12/12の番組表の枠番で、進入は変わることがある

## s5 (summary)
- Headline T3 (まとめ).
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "16番手以下" in T4, "1〜7位" in T5, "6機中5機" in T6, "11走" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px, plain text with no box or frame (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|住之江
- T2: 5/5
- T3: まとめ
- T4: 今日の47機で機歴上位6機は、2連対率ではすべて16番手以下
- T5: 機歴1〜7位の7機は今日の出走表になし
- T6: 6機中5機は、A1級騎乗が全体の29.8%より低い
- T7: 6機で今日11走、2R、5R、9R、11Rに2機ずつ
- T8: 着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-12-suminoe-hidden-top6/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
