# Slide spec: handoff/slides/2026-12-14-suminoe-top6-review

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-14-suminoe-top6-review/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series (same background, same label pill, same table style on s2-s4).
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. There are NO racer names in this series. Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成".
- No human faces. No official BOAT RACE logos or marks; "BOAT RACE" in footnotes is plain text in the footnote font.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "•") anywhere in this series. The ONLY "・" (Japanese middle dot, full-width) characters are the five inside "8・9・11・13・14・15位" in the footnotes s2 T19 and s3 T33. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). The class codes "B1" and "A2", the "R" in race numbers such as "1R" and "11R", "/" (in dates such as "12/12" including s1 T2, "12/14", "2026/4/3" and in page numbers such as "2/5"), "%", ".", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "30号機", "1号艇", "12/12の4R", "92740円", "18走", "10回" have no spaces; payouts have NO thousands comma: "92740円", "21930円"). "、" and "。" are Japanese full-width punctuation. "※" in s5 T9 is the full-width reference mark.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T19, s3 T33, s4 T23; s5 T4-T9. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned (except numeric columns in tables, right-aligned). Cards: dark translucent rounded boxes with thin semi-transparent borders. Table cells sit directly on the dark card (no light-colored cells).
- Data slides (s2-s5): small yellow label T1 top-left (about 30px, yellow text) on a slim yellow-outlined pill (outline only, not filled), page number T2 top-right in #9fb3c8 (about 28px, plain text, no frame), footnote (last item) at the bottom in small #9fb3c8 (about 22px; s5 T9 about 24px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, plain text directly on the background (no band or box), about 56px, all characters white. Table header row about 30px in #9fb3c8. Every character inside one text item is the same size (no smaller units). Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-14/cover.png (one white open-cockpit kyotei boat with a racer in a white suit and white full-face helmet, banking left around an orange-and-white cylindrical turn buoy at the lower right, big white spray on the left, grey lake with soft blue mountains on the horizon, and an overcast grey sky filling the top ~50%). Use it as the photo background; keep the same boat, buoy and scene, do not redraw a different boat. Keep the bottom ~45% of the photo (the boat, the buoy and the spray) clearly visible and do not put any text over the boat or the buoy. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Darken the top half with a navy gradient. Top-left small yellow label T1 (about 30px) on the same slim yellow-outlined pill as s2-s5 (left-aligned, not centered). Big title on two lines, T2 and T3 in the SAME font size (about 84px, each on ONE line, never wrap; if T2 does not fit inside the margins, shrink BOTH lines equally): T2 in white, then T3 in yellow #FFC400. Below it a short yellow horizontal bar, then subtitle T4 in white, about 42px, on a dark translucent pill so it reads clearly (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the sky area just above the mountains (NOT over the boat), with a subtle shadow.
- T1: 住之江3日目|12/14
- T2: 12/12の機歴上位6機
- T3: 18走で1着6回
- T4: 6機すべてが1着1回
- T5: データで読むボートレース

## s2 (two days: the six motors vs the rest)
- Headline T3 (one line).
- Table card with 4 columns: group (left), then three count columns (right-aligned): 展示1〜2位, 2連対, 1着. Header row: an empty cell above the group column, then T4, T5, T6 in #9fb3c8.
- 2 data rows, each about 170px tall, with a thin divider between them.
  - Row 1 (slightly brighter, warm-tinted row background): group cell has T7 in yellow #FFC400 bold about 46px with T8 directly below it in white about 30px; count cells T9, T10, T11 in white, about 64px, bold.
  - Row 2 (no tint): group cell has T12 in white about 40px with T13 directly below it in #9fb3c8 about 30px; count cells T14, T15, T16 in white, about 64px.
  - "回" in the count cells is the same size as the digits.
- Under the card: T17 in yellow #FFC400, about 40px, plain text (one line). Then T18 in warning red #ff8a8a, about 36px, plain text (one line). Footnote T19 at the bottom (may wrap).
- T1: 答え合わせ|住之江
- T2: 2/5
- T3: 12/12〜12/13の144走
- T4: 展示1〜2位
- T5: 2連対
- T6: 1着
- T7: 6機
- T8: 18走
- T9: 10回
- T10: 9回
- T11: 6回
- T12: それ以外
- T13: 126走
- T14: 42回
- T15: 39回
- T16: 18回
- T17: 1着の割合は6機33.3%、それ以外14.3%
- T18: 6機の1着6回のうち4回は1号艇
- T19: BOAT RACE公式の競走成績を独自に集計。6機は12/12に取り上げた、住之江の2026/4/3〜12/5の開催分の機歴で8・9・11・13・14・15位のモーター。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。それ以外の126走には着順のない2走を含む

## s3 (each motor's win)
- Headline T3 (one line, keep it big).
- Table card with 4 columns in this order: motor (white, left), race (white, left, about 38px), lane (white, left, about 38px), payout (right-aligned, about 44px). Header row T4, T5, T6, T7 in #9fb3c8.
- 6 data rows with thin divider lines, evenly spaced, generous height. Motor cells about 40px white. Payout cells white, EXCEPT T15 (92740円) and T31 (21930円), which are yellow #FFC400. Row 2 (T12-T15) gets a slightly brighter, warm-tinted row background; other rows none. "円" is the same size as the digits.
  - Row 1: T8, T9, T10, T11
  - Row 2: T12, T13, T14, T15
  - Row 3: T16, T17, T18, T19
  - Row 4: T20, T21, T22, T23
  - Row 5: T24, T25, T26, T27
  - Row 6: T28, T29, T30, T31
- Under the table: T32 in yellow #FFC400, about 38px (one line). Footnote T33 at the bottom (may wrap).
- T1: 6機の1着|住之江
- T2: 3/5
- T3: 6機はそれぞれ1着1回
- T4: 号機
- T5: 1着のレース
- T6: 枠
- T7: 3連単
- T8: 30号機
- T9: 12/12の4R
- T10: 1号艇
- T11: 840円
- T12: 13号機
- T13: 12/12の9R
- T14: 6号艇
- T15: 92740円
- T16: 12号機
- T17: 12/13の7R
- T18: 1号艇
- T19: 1310円
- T20: 52号機
- T21: 12/13の11R
- T22: 2号艇
- T23: 6690円
- T24: 61号機
- T25: 12/13の9R
- T26: 1号艇
- T27: 520円
- T28: 36号機
- T29: 12/13の10R
- T30: 1号艇
- T31: 21930円
- T32: 12/12の9Rは6号艇から1着
- T33: BOAT RACE公式の競走成績と払戻金を独自に集計。6機は12/12に取り上げた、住之江の2026/4/3〜12/5の開催分の機歴で8・9・11・13・14・15位のモーター。枠は番組表の枠番。3連単は100円あたりの払戻金

## s4 (today's slots, all races)
- Headline T3 (one line, keep it big).
- Table card with 2 columns: race (yellow #FFC400, about 40px, left) and lane+motor (white, about 34px, left). Header row T4, T5 in #9fb3c8.
- 8 data rows with thin divider lines, evenly spaced. Rows 2 (T8-T9), 7 (T18-T19) and 8 (T20-T21) get a slightly brighter, warm-tinted row background; other rows none. Each lane+motor cell is ONE line (T9 is the longest; shrink that cell's font slightly if needed, never wrap).
  - Row 1: T6, T7
  - Row 2: T8, T9
  - Row 3: T10, T11
  - Row 4: T12, T13
  - Row 5: T14, T15
  - Row 6: T16, T17
  - Row 7: T18, T19
  - Row 8: T20, T21
- Under the table: T22 in white, about 36px (one line). Footnote T23 at the bottom (may wrap).
- T1: 今日の出番|住之江
- T2: 4/5
- T3: 今日12/14の出番
- T4: レース
- T5: 枠と号機
- T6: 1R
- T7: 2号艇30号機
- T8: 2R
- T9: 4号艇12号機、5号艇61号機、6号艇36号機
- T10: 3R
- T11: 1号艇13号機
- T12: 5R
- T13: 4号艇30号機
- T14: 7R
- T15: 6号艇12号機
- T16: 8R
- T17: 1号艇52号機
- T18: 11R
- T19: 4号艇36号機、5号艇13号機
- T20: 12R
- T21: 3号艇61号機、4号艇52号機
- T22: 乗り手はB1級3人とA2級3人
- T23: BOAT RACE公式の番組表を独自に集計。号艇は12/14の番組表の枠番で、進入は変わることがある

## s5 (summary)
- Headline T3 (まとめ).
- One card containing the four lines T4-T7, each in its own row separated by thin divider lines, white, about 38px, generous spacing (each may wrap inside the card). NO bullet symbols before the lines. Only these parts are yellow #FFC400: "1着6回" in T4, "1着1回" in T5, "4回は1号艇" in T6, "2Rに3機" in T7; everything else in those lines is white.
- Below the card: T8 in white, about 32px, plain text with no box or frame (may wrap).
- At the bottom, T9 in small #9fb3c8 (about 24px, may wrap).
- T1: まとめ|住之江
- T2: 5/5
- T3: まとめ
- T4: 12/12に取り上げた6機は、2日間18走で1着6回
- T5: 6機すべてが1着1回、それ以外の126走は1着18回
- T6: 6機の1着6回のうち4回は1号艇から
- T7: 今日は6機で12走、2Rに3機、11Rと12Rに2機ずつ
- T8: 2日間だけの結果なので、数字は大きく振れます。着順は乗り手や枠にも左右されます。
- T9: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-14-suminoe-top6-review/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
