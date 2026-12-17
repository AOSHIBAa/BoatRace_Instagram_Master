# Slide spec: handoff/slides/2026-12-17-mikuni-lane6-motors

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-17-mikuni-lane6-motors/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same navy background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names appear only on s4; copy each kanji exactly. Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: NO parentheses, NO question marks, NO middle dots and NO bullet symbols anywhere. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "A1", "A2", "B1", "B2", the "A" in "A級", the "B" in "B級", the "R" in "4R", "/", "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces are inside "BOAT RACE" in the footnotes. No other spaces anywhere. "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: any item not listed here as may-wrap must stay on ONE line; if too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T26, s3 T21, s4 T30; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: the SAME bold modern Japanese gothic (sans-serif) on all 5 slides, very legible on a phone.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8.
- Margins ~7% each side, left-aligned (except columns noted as right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells). "Warm row" means a slightly brighter, warm-tinted row background.
- s2-s5: small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill (outline only), page number T2 top-right in #9fb3c8 (about 28px, no frame), headline T3 white about 56px directly on the background, last item at the bottom in #9fb3c8 (about 22px; s5 T9 about 24px). Table header row in #9fb3c8, size as given per slide. Every character inside one text item is the same size.

## s1 (cover)
- Base image: handoff/images/2026-12-17/cover.png as the photo background if that file exists; keep the same boat and scene, keep the bottom ~45% clearly visible, put no text over the boat, and add a subtle navy gradient in the top ~40%. If the file does not exist, use the plain navy design-system background with NO photo and NO boat.
- Top-left small yellow label T1 (about 30px) on the same pill as s2-s5. Big title on two lines, T2 white then T3 yellow #FFC400, SAME size (about 120px, each on ONE line; if one does not fit, shrink both equally). Below it a short yellow horizontal bar, then T4 in white about 46px (one line), then T5 about 28px, white at 80% opacity. With a photo, all text stays in the top ~42%. Without a photo, center this block vertically (the pill stays at the top).
- T1: 三国2日目|12/17
- T2: 機歴1位と2位が
- T3: 今日は6号艇
- T4: トップ10の6号艇は2連対13.8%、ほかは7.8%
- T5: データで読むボートレース

## s2 (top-two finish share by lane)
- Headline T3 (one line).
- Table card with 3 columns: lane (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 6 data rows with thin dividers, each about 108px tall; lane cells white about 46px; percent cells white about 58px, EXCEPT T23, which is yellow #FFC400. Row 6 is a warm row; the others are not. No colored lane markers.
  - Row 1: T7, T8, T9
  - Row 2: T10, T11, T12
  - Row 3: T13, T14, T15
  - Row 4: T16, T17, T18
  - Row 5: T19, T20, T21
  - Row 6: T22, T23, T24
- Under the table: T25 in yellow #FFC400 about 42px (one line). Footnote T26 at the bottom (may wrap).
- T1: 枠ごとの比較|三国
- T2: 2/5
- T3: 機歴トップ10の2連対の割合
- T4: 枠
- T5: トップ10
- T6: ほかの50機
- T7: 1号艇
- T8: 74.1%
- T9: 68.2%
- T10: 2号艇
- T11: 48.0%
- T12: 39.5%
- T13: 3号艇
- T14: 41.9%
- T15: 34.3%
- T16: 4号艇
- T17: 34.4%
- T18: 26.6%
- T19: 5号艇
- T20: 21.1%
- T21: 17.3%
- T22: 6号艇
- T23: 13.8%
- T24: 7.8%
- T25: 6つの枠すべてでトップ10が上
- T26: BOAT RACE公式の競走成績を独自に集計。集計期間は2026/4/5〜12/16の1672レース。枠は艇番で、進入した位置とは異なることがある。機歴は三国の2026/4/5〜12/16の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して60機で並べた順位で、成績と同じ期間の展示タイムから計算。乗り手の級別や腕の差は除いていない。着順のない走も走数に含む

## s3 (lane 6 by rider class)
- Headline T3 (one line).
- Table card with 3 columns: label (left), percent (right-aligned), percent (right-aligned). Header row T4, T5, T6 in #9fb3c8, about 34px.
- 4 data rows with thin dividers, each about 145px tall; label cells white about 46px; percent cells white about 64px, EXCEPT T8, which is yellow #FFC400. Row 1 is a warm row; the others are not.
  - Row 1: T7, T8, T9
  - Row 2: T10, T11, T12
  - Row 3: T13, T14, T15
  - Row 4: T16, T17, T18
- Under the table: T19 in yellow #FFC400 about 42px (one line), then T20 in white about 40px (one line). Footnote T21 at the bottom (may wrap).
- T1: 6号艇と乗り手|三国
- T2: 3/5
- T3: 6号艇の2連対を級別で見ると
- T4: 乗り手
- T5: トップ10
- T6: ほかの50機
- T7: A1級
- T8: 37.1%
- T9: 15.0%
- T10: A2級
- T11: 14.5%
- T12: 10.5%
- T13: B1級
- T14: 3.9%
- T15: 4.7%
- T16: B2級
- T17: 4.1%
- T18: 2.0%
- T19: トップ10にA1級が乗ると62走で2連対23回
- T20: 今日のトップ10の6号艇にA1級はいない
- T21: BOAT RACE公式の競走成績と番組表を独自に集計。集計期間は2026/4/5〜12/16の1672レース。6号艇は艇番。トップ10はA1級62走、A2級76走、B1級102走、B2級49走、ほかの50機はA1級280走、A2級324走、B1級578走、B2級196走。級別は各日の番組表の値で、級別が分からない1走は除く。機歴は三国の2026/4/5〜12/16の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して60機で並べた順位で、成績と同じ期間の展示タイムから計算。着順のない走も走数に含む。走数の少ない級別は数字が大きく振れる

## s4 (today's lane 6 entries)
- Headline T3 (one line).
- Table card with 6 columns: race (left), racer name (left), class (right-aligned), motor (right-aligned), rank (right-aligned), lane 6 record (right-aligned). Header row T4, T5, T6, T7, T8, T9 in #9fb3c8, about 30px.
- 3 data rows with thin dividers, each about 170px tall, all cells white about 38px, EXCEPT T20 and T26, which are yellow #FFC400. Rows 2 and 3 are warm rows; row 1 is not. No colored lane markers.
  - Row 1: T10, T11, T12, T13, T14, T15
  - Row 2: T16, T17, T18, T19, T20, T21
  - Row 3: T22, T23, T24, T25, T26, T27
- Under the table: T28 in white about 38px (one line), then T29 in yellow #FFC400 about 42px (one line). Footnote T30 at the bottom (may wrap).
- T1: 今日の6号艇|三国
- T2: 4/5
- T3: 12/17、トップ10の6号艇は3機
- T4: レース
- T5: 選手
- T6: 級別
- T7: 号機
- T8: 機歴
- T9: 6号艇
- T10: 7R
- T11: 星田夢結
- T12: B2
- T13: 42号機
- T14: 5位
- T15: 26走7回
- T16: 8R
- T17: 堀之内紀代子
- T18: A2
- T19: 40号機
- T20: 1位
- T21: 27走2回
- T22: 11R
- T23: 仲本舜
- T24: B1
- T25: 45号機
- T26: 2位
- T27: 33走3回
- T28: 表の右端は6号艇での走数と2連対の回数
- T29: 1位の40号機でも27走で2連対2回
- T30: BOAT RACE公式の番組表と競走成績を独自に集計。6号艇は艇番で、進入は変わることがある。6号艇での成績は2026/4/5〜12/16の分で、乗り手はその時ごとに異なる。機歴は三国の2026/4/5〜12/16の開催分で、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して60機で並べた順位で、成績と同じ期間の展示タイムから計算。1機ごとの走数は少なく、数字は大きく振れる

## s5 (summary)
- Headline T3.
- One card containing the four lines T4-T7, each in its own row separated by thin dividers, white, about 40px, generous spacing. NO bullet symbols. Only these parts are yellow #FFC400: "13.8%" in T4, "37.1%" in T5; everything else is white.
- Below the card: T8 in white, about 34px, plain text with no box (may wrap). At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|三国
- T2: 5/5
- T3: まとめ
- T4: 6号艇の2連対は、トップ10が13.8%、ほかは7.8%
- T5: トップ10とA1級は37.1%、A2級14.5%、B1級3.9%
- T6: 今日は1位の40号機にA2級、2位の45号機にB1級
- T7: 6号艇で出るのは8Rと11R、5位の42号機は7R
- T8: 過去の傾向です。6号艇はもともと2連対が少ない枠で、着順は進入やスタート、相手にも左右されます。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-17-mikuni-lane6-motors/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
