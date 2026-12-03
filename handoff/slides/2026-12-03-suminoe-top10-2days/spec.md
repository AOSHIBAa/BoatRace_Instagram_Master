# Slide spec: handoff/slides/2026-12-03-suminoe-top10-2days

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-03-suminoe-top10-2days/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5 (e.g. 1122x1402). All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names must be exact (four characters each): 末永祐輝, 藤田俊祐, 平田忠則, 山一鉄也 (山一 then 鉄也), 黒柳浩孝, 村上彰一, 深澤達徳 (澤 is the traditional form, NOT 沢), 竹間隆晟 (晟 has 日 on top of 成). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成". Note: "A1級" (A, digit 1, 級) is a racer class and MUST appear exactly in s4 T17 and s5 T15; it is not a forbidden word.
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "12/3" and "2026/4/3", in page numbers such as "2/5" and in the s4 table cells such as "17/25"), "%", "R", "A", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "38号機", "2号艇51号機", "3着、2着、4着", "25走中13回", "7R" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T17 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T28, s3 T26, s4 T20, s5 T16, s5 T17; and s5 T14. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except the count columns in the s4 table, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 56px. Table header rows about 30px in #9fb3c8. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-03/cover.png (one white open-cockpit kyotei boat with a racer in a white suit and white full-face helmet, banking left around an orange-and-white cylindrical buoy at the lower right, big white spray behind the motor at the lower left, dark grey overcast sky over the whole top half). Use it as the photo background; keep the same boat, buoy and scene, do not redraw a different boat. Keep the bottom ~40% of the photo (the boat, the buoy and the spray) clearly visible and do not put any text over the boat or the buoy. If that file does not exist, use a plain navy background with no photo.
- Blend the dark top half into navy. Top-left small yellow label T1 (about 30px). Huge title on two lines (about 96px, each on ONE line, never wrap): T2 in white, then T3 in yellow. Below it a short yellow horizontal bar, then subtitle T4 in white, about 40px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark sky area just above the horizon line (NOT over the boat), with a subtle shadow.
- T1: 住之江3日目|12/3
- T2: 機歴トップ10の
- T3: 2日間の成績
- T4: 25走で2連対13回、1着6回
- T5: データで読むボートレース

## s2 (rank 1-5)
- Headline T3 (one line).
- Table card with 4 columns: rank (yellow #FFC400, about 50px), motor (white, about 44px), racer (white bold, about 42px), finishes (white, about 36px; this column is the widest because cells hold up to 4 results). Header row T4, T5, T6, T7 is all in #9fb3c8.
- 5 data rows with thin divider lines, evenly spaced (each row about 120px tall), all rows normal (none dimmed).
  - Row 1: T8, T9, T10, T11
  - Row 2: T12, T13, T14, T15
  - Row 3: T16, T17, T18, T19
  - Row 4: T20, T21, T22, T23
  - Row 5: T24, T25, T26, T27
- In finishes cells the "着" is about 60% of the digit height; the digits are big. Each finishes cell stays on ONE line.
- Footnote T28 at the bottom (may wrap).
- T1: 機歴トップ10|住之江
- T2: 2/5
- T3: 機歴1〜5位と今節の着順
- T4: 機歴
- T5: 号機
- T6: 今節の選手
- T7: 今節の着順
- T8: 1位
- T9: 38号機
- T10: 末永祐輝
- T11: 3着、2着、4着
- T12: 2位
- T13: 80号機
- T14: 藤田俊祐
- T15: 5着、6着、4着
- T16: 3位
- T17: 35号機
- T18: 平田忠則
- T19: 2着、2着、2着、1着
- T20: 4位
- T21: 11号機
- T22: 山一鉄也
- T23: 1着、2着、3着
- T24: 5位
- T25: 20号機
- T26: 黒柳浩孝
- T27: 1着、4着、1着
- T28: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は住之江の2026/4/3〜11/26の1500レースで、乗り手のクセを除いた展示タイムの速さを、走数とばらつきも加味して65機で並べた順位。着順は12/1〜12/2のレース順

## s3 (rank 6-10)
- Same layout as s2: headline T3, table card with the same 4 columns and header T4-T7, 5 data rows (each row about 120px tall).
  - Row 1: T8, T9, T10, T11
  - Row 2: T12, T13, T14, T15
  - Row 3: T16, T17, T18 — this row is dimmed: all three items in #9fb3c8, T18 in the racer column; the finishes cell of this row is EMPTY (draw nothing there, no dash).
  - Row 4: T19, T20, T21 — dimmed exactly like row 3, T21 in the racer column, finishes cell EMPTY.
  - Row 5: T22, T23, T24, T25
- Footnote T26 at the bottom (may wrap).
- T1: 機歴トップ10|住之江
- T2: 3/5
- T3: 機歴6〜10位と今節の着順
- T4: 機歴
- T5: 号機
- T6: 今節の選手
- T7: 今節の着順
- T8: 6位
- T9: 51号機
- T10: 村上彰一
- T11: 2着、3着、5着
- T12: 7位
- T13: 64号機
- T14: 深澤達徳
- T15: 3着、5着、1着
- T16: 8位
- T17: 30号機
- T18: 今節の出走なし
- T19: 9位
- T20: 13号機
- T21: 今節の出走なし
- T22: 10位
- T23: 24号機
- T24: 竹間隆晟
- T25: 3着、1着、2着
- T26: BOAT RACE公式の競走成績と番組表を独自に集計。住之江12/1〜12/2。着順はレース順

## s4 (two days, top 10 vs the rest)
- Headline T3 (one line, keep it big).
- Table card with 4 columns: group label (left), exhibition 1st-2nd, top-2 finishes, wins (the three count columns right-aligned). Header row T4, T5, T6, T7 in #9fb3c8 (T4 left-aligned; T5, T6, T7 right-aligned over their count columns).
- 2 data rows, each about 150px tall, with a thin divider: Row 1 T8, T9, T10, T11 — T8 in yellow #FFC400 bold about 40px, count cells white about 56px, and this row has a slightly brighter warm-tinted background. Row 2 T12, T13, T14, T15 — T12 in white about 40px, count cells white about 56px.
- Count cells are written as "count/starts" (e.g. "17/25", "38/119"): draw the whole cell in ONE size, all half-width, no spaces.
- Under the table: T16 in yellow about 36px (one line; shrink slightly if needed). Then T17 in white about 30px (one line). Then T18 in white about 30px (one line). Then T19 in warning red #ff8a8a about 30px (one line). Footnote T20 at the bottom (may wrap).
- T1: 2日間の144走|住之江
- T2: 4/5
- T3: 機歴トップ10とそれ以外
- T4: 区分
- T5: 展示1〜2位
- T6: 2連対
- T7: 1着
- T8: トップ10の8機
- T9: 17/25
- T10: 13/25
- T11: 6/25
- T12: それ以外
- T13: 38/119
- T14: 35/119
- T15: 18/119
- T16: 2連対は25走中13回、それ以外は119走中35回
- T17: A1級が乗ったのは25走中10回、それ以外は119走中17回
- T18: 1号艇は25走中7回、それ以外は119走中17回
- T19: 2日間だけの結果で、数字は大きく振れる
- T20: BOAT RACE公式の競走成績と番組表を独自に集計。住之江12/1〜12/2の24R、144走。数字は回数/走数。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s5 (today's races + summary)
- Headline T3 (one line).
- Three stacked cards, one per race, each about 150px tall. In each card: race label big yellow #FFC400 on the left (about 56px), and to its right two lines: first line white bold about 36px, second line #9fb3c8 about 30px (one line; shrink slightly if needed).
  - Card 1: T4 (race), T5 (first line), T6 (second line)
  - Card 2: T7 (race), T8 (first line), T9 (second line)
  - Card 3: T10 (race), T11 (first line), T12 (second line)
- Below the cards: small yellow heading T13 (about 32px), then T14 in white about 32px (may wrap), then T15 in #9fb3c8 about 26px (one line).
- Footnote T16 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T17 in small #9fb3c8 (about 22px, may wrap).
- T1: 今日の出番|住之江
- T2: 5/5
- T3: 今日12/3の注目レース
- T4: 7R
- T5: 機歴6位と1位
- T6: 2号艇51号機、3号艇38号機
- T7: 10R
- T8: 機歴3位、今節4走で2連対4回
- T9: 4号艇35号機
- T10: 11R
- T11: 機歴4位と1位
- T12: 2号艇11号機、5号艇38号機
- T13: まとめ
- T14: 機歴トップ10の8機は2日間25走で2連対13回、1着6回。今日は9レースで13回の出番。
- T15: トップ10側はA1級と1号艇が多く、乗り手や枠の影響も入ります。
- T16: BOAT RACE公式の競走成績と番組表を独自に集計。今日の出番は12/3の番組表。全13回の出番はキャプションに掲載
- T17: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-03-suminoe-top10-2days/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
