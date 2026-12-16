# Slide spec: handoff/slides/2026-12-16-amagasaki-a-class-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-16-amagasaki-a-class-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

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
- T1: 尼崎初日|12/16
- T2: 機歴トップ5が
- T3: 全機A級の手に
- T4: 前節は5機のうち4機がB2級
- T5: データで読むボートレース

## s2 (rider class, previous series and this series)
- Headline T3 (one line).
- Table card with 5 columns: rank (left), motor (left), previous class (right-aligned), current class (right-aligned), percent (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 5 data rows with thin dividers, each about 125px tall, cells white about 46px, EXCEPT the current-class cells T12, T17, T22, T27, T32, which are yellow #FFC400. No warm rows.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
- Under the table: T34 in white about 40px (one line), then T35 in yellow #FFC400 about 40px (one line). Footnote T36 at the bottom (may wrap).
- T1: 乗り手の級別|尼崎
- T2: 2/5
- T3: 前節と今節の乗り手の級別
- T4: 機歴
- T5: 号機
- T6: 前節
- T7: 今節
- T8: 2連対率
- T9: 1位
- T10: 56号機
- T11: A1
- T12: A2
- T13: 46.49%
- T14: 2位
- T15: 23号機
- T16: B2
- T17: A2
- T18: 44.81%
- T19: 3位
- T20: 63号機
- T21: B2
- T22: A1
- T23: 37.43%
- T24: 4位
- T25: 54号機
- T26: B2
- T27: A1
- T28: 41.49%
- T29: 5位
- T30: 61号機
- T31: B2
- T32: A2
- T33: 46.11%
- T34: 前節のB2級4機は36走で2連対5回
- T35: 今節は5機ともA1級かA2級
- T36: BOAT RACE公式の番組表と競走成績を独自に集計。前節は12/8〜12/13。級別はそれぞれの節の番組表、2連対率は12/16の番組表の値。機歴は尼崎の2026/4/17〜12/13の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べた順位。36走には着順のない1走を含む

## s3 (top-two finish share by rider class)
- Headline T3 (one line).
- Table card with 3 columns: rider class (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 4 data rows with thin dividers, each about 145px tall; class cells white about 46px; percent cells white about 64px, EXCEPT T8 and T11, which are yellow #FFC400. Rows 1 and 2 are warm rows; rows 3 and 4 are not.
  - Row 1: T7, T8, T9
  - Row 2: T10, T11, T12
  - Row 3: T13, T14, T15
  - Row 4: T16, T17, T18
- Under the table: T19 in yellow #FFC400 about 42px (one line), then T20 in white about 40px (one line). Footnote T21 at the bottom (may wrap).
- T1: 級別の比較|尼崎
- T2: 3/5
- T3: 乗り手の級別と2連対の割合
- T4: 乗り手
- T5: 機歴トップ5
- T6: ほかの58機
- T7: A1級
- T8: 56.3%
- T9: 48.1%
- T10: A2級
- T11: 56.6%
- T12: 38.6%
- T13: B1級
- T14: 30.4%
- T15: 24.0%
- T16: B2級
- T17: 10.0%
- T18: 8.7%
- T19: トップ5とA級は535走で2連対56.4%
- T20: ほかの58機とA級は4995走で43.7%
- T21: BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は2026/4/17〜12/13の1866レース。級別は各日の番組表の値。A級はA1級とA2級の合計。機歴は尼崎の2026/4/17〜12/13の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べた順位で、成績と同じ期間の展示タイムから計算。着順のない走も走数に含む。トップ5とB2級は100走と少なく、数字は大きく振れる

## s4 (today's entries)
- Headline T3 (one line).
- Table card with 5 columns: race (left), lane (left), racer name (left), motor (right-aligned), rank (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 8 data rows with thin dividers, each about 92px tall, all cells white about 40px. Rows 1, 2, 4, 5, 7, 8 are warm rows; rows 3 and 6 are not. No colored lane markers.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
  - Row 7: T39, T40, T41, T42, T43
  - Row 8: T44, T45, T46, T47, T48
- Under the table: T49 in yellow #FFC400 about 42px (one line). Footnote T50 at the bottom (may wrap).
- T1: 今日の出番|尼崎
- T2: 4/5
- T3: 今日12/16の出番
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 4R
- T10: 2号艇
- T11: 櫻井優
- T12: 61号機
- T13: 5位
- T14: 4R
- T15: 6号艇
- T16: 渡邉優美
- T17: 63号機
- T18: 3位
- T19: 7R
- T20: 6号艇
- T21: 伊藤将吉
- T22: 23号機
- T23: 2位
- T24: 8R
- T25: 2号艇
- T26: 土屋南
- T27: 56号機
- T28: 1位
- T29: 8R
- T30: 4号艇
- T31: 山下大輝
- T32: 54号機
- T33: 4位
- T34: 11R
- T35: 5号艇
- T36: 櫻井優
- T37: 61号機
- T38: 5位
- T39: 12R
- T40: 1号艇
- T41: 山下大輝
- T42: 54号機
- T43: 4位
- T44: 12R
- T45: 3号艇
- T46: 渡邉優美
- T47: 63号機
- T48: 3位
- T49: 4R、8R、12Rには2機ずつそろう
- T50: BOAT RACE公式の番組表を独自に集計。枠は12/16の番組表の値で、進入は変わることがある。機歴は尼崎の2026/4/17〜12/13の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べた順位

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "全員がA級" in T4, "56.4%" in T5, "43.7%" in T6; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|尼崎
- T2: 5/5
- T3: まとめ
- T4: 機歴トップ5の乗り手は、今節は全員がA級
- T5: 4/17〜12/13、トップ5とA級は2連対56.4%
- T6: ほかの58機とA級は2連対43.7%
- T7: 今日は4R、7R、8R、11R、12Rに登場
- T8: 過去の傾向です。着順は枠や進入、スタートにも左右され、1節だけの成績は大きく振れます。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-16-amagasaki-a-class-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
