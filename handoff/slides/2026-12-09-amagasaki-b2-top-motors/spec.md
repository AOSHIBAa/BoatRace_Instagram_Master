# Slide spec: handoff/slides/2026-12-09-amagasaki-b2-top-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-09-amagasaki-b2-top-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names are exactly: 守屋美穂, 高橋涼夏 (涼 is the water radical 氵 form, NOT 凉), 古園井綾南 (five characters: 古, 園, 井, 綾, 南), 宮城那菜, 島田なぎさ (島田 then hiragana な, ぎ, さ). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). The class codes "A1" and "B2", the "R" in race numbers such as "3R" and "11R", "/" (in dates such as "12/9", "12/8", "2026/4/17", in page numbers such as "2/5" and in the s3 count cells such as "1/2"), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "56号機", "4号艇", "B2級", "45.71%", "2着、1着" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T35, s3 T30, s4 T45; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except the numeric columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 56px. Table header row about 30px in #9fb3c8. Table cells: racer name white bold about 40px (古園井綾南 and 島田なぎさ are five characters: keep the name column wide enough so all names stay on one line), motor white about 38px, rank and number columns about 44px. In table data cells only, the unit "位" is about 45% of the digit height, on the same line, and "%" is about 60% of the digit height. These unit-size rules do NOT apply to header cells (e.g. s3 T6 "展示1〜2位"), headlines, or sentences (e.g. s5 T5 "48.11%"): there every character is the same size. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-09/cover.png (one white open-cockpit kyotei boat with a racer in a white suit and white helmet, banking past an orange-and-white striped turn buoy at the left edge, big white spray behind, warm low sunlight on the water, blurred city buildings on the far bank, plain dark sky in the top half). Use it as the photo background; keep the same boat(s), buoy and scene, do not redraw different boats. Keep the bottom ~40% of the photo (the boat, the buoy and the spray) clearly visible and do not put any text over the boats. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Darken the top half with a navy gradient. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5. Huge title on two lines (about 92px, each on ONE line, never wrap): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 38px, on a dark translucent pill so it reads clearly (one line; shrink slightly if needed). Footer T5 small (about 28px), white at 80% opacity, placed in the dark area just above the boats (NOT over the boats), with a subtle shadow.
- T1: 尼崎2日目|12/9
- T2: 機歴トップ5のうち
- T3: 4機はB2級の手に
- T4: 機歴2位〜5位の乗り手はすべてB2級
- T5: データで読むボートレース

## s2 (top 5 motors and their riders)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: rank (left), motor (white), racer (white bold), class, 2-rate (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- 5 data rows with thin divider lines, evenly spaced and generous height. Rank cells all white. Class cells: "A1" (T12) in white; the four "B2" cells (T17, T22, T27, T32) in yellow #FFC400, bold, about 44px. 2-rate cells all white, except T28 "48.11%" in yellow #FFC400. Rows 2-5 (T14-T33) get a slightly brighter, warm-tinted row background; row 1 has none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in yellow #FFC400, about 38px (one line). Footnote T35 at the bottom (may wrap).
- T1: 機歴トップ5|尼崎
- T2: 2/5
- T3: 上位5機の乗り手と級別
- T4: 機歴
- T5: 号機
- T6: 選手
- T7: 級別
- T8: 2連対率
- T9: 1位
- T10: 56号機
- T11: 守屋美穂
- T12: A1
- T13: 45.71%
- T14: 2位
- T15: 63号機
- T16: 高橋涼夏
- T17: B2
- T18: 38.82%
- T19: 3位
- T20: 23号機
- T21: 古園井綾南
- T22: B2
- T23: 46.29%
- T24: 4位
- T25: 61号機
- T26: 宮城那菜
- T27: B2
- T28: 48.11%
- T29: 5位
- T30: 54号機
- T31: 島田なぎさ
- T32: B2
- T33: 42.13%
- T34: 今節の46人のうちB2級は12人
- T35: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は尼崎の2026/4/17から今節初日12/8までの開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べた順位。級別と2連対率は12/9の番組表で、今節出走のない機の2連対率は最新の番組表の値

## s3 (day 1, 12/8)
- Headline T3 (one line, keep it big).
- Table card with 4 columns in this order: racer (white bold), rank (white, right-aligned), exhibition 1st-2nd count (yellow #FFC400, right-aligned), finishing positions (white, left-aligned). Header row T4, T5, T6, T7 is all in #9fb3c8.
- Count cells are written as "count/starts" (e.g. "1/2"): draw the whole cell in ONE size, about 48px, all half-width, no spaces. All five count cells, including T14 "0/2", are in the same yellow. Finishing-position cells (T11, T15, T19, T23, T27) about 40px, "着" the same size as the digits, "、" full-width, one line each.
- 5 data rows with thin divider lines, evenly spaced. Rows 2-5 (T12-T27) get the same slightly brighter, warm-tinted row background as on s2; row 1 has none.
  - Row 1: T8, T9, T10, T11
  - Row 2: T12, T13, T14, T15
  - Row 3: T16, T17, T18, T19
  - Row 4: T20, T21, T22, T23
  - Row 5: T24, T25, T26, T27
- Under the table: T28 in yellow, about 36px (one line; shrink slightly if needed). Then T29 in warning red #ff8a8a, about 30px (one line). Footnote T30 at the bottom (may wrap).
- T1: 初日の成績|尼崎
- T2: 3/5
- T3: 初日12/8の上位5機
- T4: 選手
- T5: 機歴
- T6: 展示1〜2位
- T7: 着順
- T8: 守屋美穂
- T9: 1位
- T10: 1/2
- T11: 2着、1着
- T12: 高橋涼夏
- T13: 2位
- T14: 0/2
- T15: 4着、6着
- T16: 古園井綾南
- T17: 3位
- T18: 1/2
- T19: 6着、4着
- T20: 宮城那菜
- T21: 4位
- T22: 1/1
- T23: 3着
- T24: 島田なぎさ
- T25: 5位
- T26: 1/2
- T27: 4着、2着
- T28: B2級の4機は7走で展示1〜2位3回、2連対1回
- T29: 1日だけの結果で、数字は大きく振れる
- T30: BOAT RACE公式の競走成績を独自に集計。尼崎12/8の12レース。数字は回数/走数、着順はレース順。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s4 (today's slots)
- Headline T3 (one line, keep it big).
- Table card with 5 columns in this order: race (yellow #FFC400, about 40px), lane (white), racer (white bold), motor (white), rank (white, right-aligned). Header row T4, T5, T6, T7, T8 is all in #9fb3c8.
- 7 data rows with thin divider lines, evenly spaced (rows a little tighter than on s2 so all 7 fit, but keep text sizes). Rows for the B2 riders (rows 2, 3, 4, 5 and 7: T14-T33 and T39-T43) get the same slightly brighter, warm-tinted row background as on s2; rows 1 and 6 (守屋美穂) have none.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
  - Row 7: T39, T40, T41, T42, T43
- Under the table: T44 in yellow #FFC400, about 36px (one line). Footnote T45 at the bottom (may wrap).
- T1: 今日の出番|尼崎
- T2: 4/5
- T3: 今日12/9の出番
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 3R
- T10: 4号艇
- T11: 守屋美穂
- T12: 56号機
- T13: 1位
- T14: 4R
- T15: 3号艇
- T16: 高橋涼夏
- T17: 63号機
- T18: 2位
- T19: 5R
- T20: 6号艇
- T21: 宮城那菜
- T22: 61号機
- T23: 4位
- T24: 6R
- T25: 3号艇
- T26: 島田なぎさ
- T27: 54号機
- T28: 5位
- T29: 7R
- T30: 4号艇
- T31: 古園井綾南
- T32: 23号機
- T33: 3位
- T34: 8R
- T35: 6号艇
- T36: 守屋美穂
- T37: 56号機
- T38: 1位
- T39: 11R
- T40: 4号艇
- T41: 宮城那菜
- T42: 61号機
- T43: 4位
- T44: B2級の4機は今日5走、すべて3〜6号艇
- T45: BOAT RACE公式の番組表を独自に集計。号艇は12/9の番組表の枠番で、進入は変わることがある

## s5 (summary)
- Headline T3 (まとめ).
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "2位〜5位" in T4, "48.11%" in T5, "2連対1回" in T6, "3〜6号艇" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|尼崎
- T2: 5/5
- T3: まとめ
- T4: 機歴トップ5のうち2位〜5位の4機はB2級が乗る
- T5: 61号機は2連対率48.11%で63機中1位、乗るのはB2級の宮城那菜
- T6: 初日はB2級の4機が7走で展示1〜2位3回、2連対1回
- T7: 今日はB2級の4機が5走、すべて3〜6号艇
- T8: 着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-09-amagasaki-b2-top-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
