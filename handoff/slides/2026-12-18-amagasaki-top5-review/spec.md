# Slide spec: handoff/slides/2026-12-18-amagasaki-top5-review

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-18-amagasaki-top5-review/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same navy background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names appear only on s4; copy each kanji exactly. Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: NO parentheses, NO question marks, NO middle dots and NO bullet symbols anywhere. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "A1", "A2", the "A" in "A級", the "R" in "4R", "/", "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces are inside "BOAT RACE" in the footnotes. No other spaces anywhere. "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: any item not listed here as may-wrap must stay on ONE line; if too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T21, s3 T30, s4 T55; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: the SAME bold modern Japanese gothic (sans-serif) on all 5 slides, very legible on a phone.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8.
- Margins ~7% each side, left-aligned (except columns noted as right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells). "Warm row" means a slightly brighter, warm-tinted row background.
- s2-s5: small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill (outline only), page number T2 top-right in #9fb3c8 (about 28px, no frame), headline T3 white about 56px directly on the background, last item at the bottom in #9fb3c8 (about 22px; s5 T9 about 24px). Table header row about 30px in #9fb3c8. Every character inside one text item is the same size.

## s1 (cover)
- Base image: handoff/images/2026-12-18/cover.png as the photo background if that file exists; keep the same boat and scene, keep the bottom ~45% clearly visible, put no text over the boat, and add a subtle navy gradient in the top ~40%. If the file does not exist, use the plain navy design-system background with NO photo and NO boat.
- Top-left small yellow label T1 (about 30px) on the same pill as s2-s5. Big title on two lines, T2 white then T3 yellow #FFC400, SAME size (about 115px, each on ONE line; if one does not fit, shrink both equally). Below it a short yellow horizontal bar, then T4 in white about 46px (one line), then T5 about 28px, white at 80% opacity. With a photo, all text stays in the top ~42%. Without a photo, center this block vertically (the pill stays at the top).
- T1: 尼崎3日目|12/18
- T2: 機歴トップ5は
- T3: 16走で2連対8回
- T4: 12/16〜12/17の答え合わせ
- T5: データで読むボートレース

## s2 (top 5 motors vs other motors, both with A-class riders)
- Headline T3 (one line).
- Table card with 5 columns: group (left), then four right-aligned columns. Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 2 data rows with a thin divider, each about 200px tall; group cells about 44px, number cells about 56px, white, EXCEPT T9 and T12, which are yellow #FFC400. Row 1 is a warm row; row 2 is not.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
- Under the table: T19 in yellow #FFC400 about 46px (one line), then T20 in white about 42px (one line). Footnote T21 at the bottom (may wrap).
- T1: 答え合わせ|尼崎
- T2: 2/5
- T3: A級が乗った74走で比べる
- T4: モーター
- T5: 走数
- T6: 展示1〜2位
- T7: 2連対
- T8: 1着
- T9: トップ5
- T10: 16走
- T11: 7回
- T12: 8回
- T13: 4回
- T14: ほかの機
- T15: 58走
- T16: 25回
- T17: 23回
- T18: 13回
- T19: 2連対の割合は50.0%と39.7%
- T20: 展示1〜2位は43.8%と43.1%でほぼ同じ
- T21: BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は12/16〜12/17の尼崎24レース。A級はA1級とA2級。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。58走には着順のない1走を含む。機歴は12/16に取り上げた時の順位で、尼崎の2026/4/17〜12/13の開催分から、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べたもの。2日間だけの結果なので、数字は大きく振れる

## s3 (finishing positions of the 5 motors)
- Headline T3 (one line).
- Table card with 4 columns: rank (left), motor (left), finishing positions (left), count (right-aligned). Header row T4, T5, T6, T7 in #9fb3c8.
- 5 data rows with thin dividers, each about 125px tall, cells white about 46px, EXCEPT the count cells T11, T15, T23, T27, which are yellow #FFC400. Row 1 is a warm row; the others are not.
  - Row 1: T8, T9, T10, T11
  - Row 2: T12, T13, T14, T15
  - Row 3: T16, T17, T18, T19
  - Row 4: T20, T21, T22, T23
  - Row 5: T24, T25, T26, T27
- Under the table: T28 in yellow #FFC400 about 44px (one line), then T29 in white about 44px (one line). Footnote T30 at the bottom (may wrap).
- T1: 5機の着順|尼崎
- T2: 3/5
- T3: 2日間の着順
- T4: 機歴
- T5: 号機
- T6: 着順
- T7: 2連対
- T8: 1位
- T9: 56号機
- T10: 2着、1着、1着
- T11: 3回
- T12: 2位
- T13: 23号機
- T14: 5着、5着、2着
- T15: 1回
- T16: 3位
- T17: 63号機
- T18: 3着、5着、4着、3着
- T19: 0回
- T20: 4位
- T21: 54号機
- T22: 3着、1着、2着
- T23: 2回
- T24: 5位
- T25: 61号機
- T26: 1着、3着、2着
- T27: 2回
- T28: 56号機は3走すべてで2連対
- T29: 63号機は4走で2連対なし
- T30: BOAT RACE公式の競走成績を独自に集計。12/16〜12/17の着順をレース順に並べたもの。機歴は12/16に取り上げた時の順位で、尼崎の2026/4/17〜12/13の開催分から、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べたもの

## s4 (entries on 12/18)
- Headline T3 (one line).
- Table card with 5 columns: race (left), lane (left), racer name (left), motor (right-aligned), rank (right-aligned). Header row T4, T5, T6, T7, T8 in #9fb3c8.
- 9 data rows with thin dividers, each about 84px tall, all cells white about 40px. Rows 1 to 4 are warm rows; rows 5 to 9 are not. No colored lane markers.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
  - Row 7: T39, T40, T41, T42, T43
  - Row 8: T44, T45, T46, T47, T48
  - Row 9: T49, T50, T51, T52, T53
- Under the table: T54 in yellow #FFC400 about 42px (one line). Footnote T55 at the bottom (may wrap).
- T1: 5機の出番|尼崎
- T2: 4/5
- T3: 12/18の出番
- T4: レース
- T5: 枠
- T6: 選手
- T7: 号機
- T8: 機歴
- T9: 4R
- T10: 1号艇
- T11: 伊藤将吉
- T12: 23号機
- T13: 2位
- T14: 4R
- T15: 4号艇
- T16: 土屋南
- T17: 56号機
- T18: 1位
- T19: 5R
- T20: 2号艇
- T21: 山下大輝
- T22: 54号機
- T23: 4位
- T24: 5R
- T25: 3号艇
- T26: 櫻井優
- T27: 61号機
- T28: 5位
- T29: 8R
- T30: 6号艇
- T31: 土屋南
- T32: 56号機
- T33: 1位
- T34: 9R
- T35: 6号艇
- T36: 櫻井優
- T37: 61号機
- T38: 5位
- T39: 10R
- T40: 5号艇
- T41: 渡邉優美
- T42: 63号機
- T43: 3位
- T44: 11R
- T45: 4号艇
- T46: 伊藤将吉
- T47: 23号機
- T48: 2位
- T49: 12R
- T50: 3号艇
- T51: 山下大輝
- T52: 54号機
- T53: 4位
- T54: 4Rに機歴1位と2位、5Rに4位と5位
- T55: BOAT RACE公式の番組表を独自に集計。枠は12/18の番組表の値。12/18の結果は集計に含まない。機歴は12/16に取り上げた時の順位で、尼崎の2026/4/17〜12/13の開催分から、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して63機で並べたもの

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "50.0%" in T4, "39.7%" in T5; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|尼崎
- T2: 5/5
- T3: まとめ
- T4: 機歴トップ5は2日間16走で2連対8回、50.0%
- T5: ほかの機に乗ったA級は58走で2連対39.7%
- T6: 5機の中でも、2連対は0回から3回まで差がある
- T7: 12/18は4Rに機歴1位と2位がそろう
- T8: 2日間だけの結果なので、数字は大きく振れます。着順は乗り手や枠、スタートにも左右されます。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-18-amagasaki-top5-review/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
