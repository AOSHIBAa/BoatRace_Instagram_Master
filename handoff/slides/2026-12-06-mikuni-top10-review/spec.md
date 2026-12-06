# Slide spec: handoff/slides/2026-12-06-mikuni-top10-review

Slides: s1.png ... s5.png (5 slides). Format: REEL (each slide shown about 4 seconds on a phone, so keep layouts simple and numbers very big).
Report: write handoff/slides/2026-12-06-mikuni-top10-review/report.json  {"slides":[{"file":"s1.png","size_px":"WxH","attempts":N}],"notes":""}

## Absolute rules (all slides)
- Use the built-in image generation tool. Do NOT draw with code, HTML, SVG, PIL or any font rendering library.
- Portrait 4:5, exactly 1122x1402 for every slide. All 5 slides share ONE design system so they look like one series.
- Render EVERY text item EXACTLY as written below (also in expected.json): same characters, digits, decimal points, punctuation, half/full width. Correct Japanese kanji/kana. Racer names are exactly: 後藤盛也, 桑原啓, 岩崎正哉, 森定晃史, 谷川将太, 松本博昭, 本部めぐみ (本, 部, め, ぐ, み). Do not translate, paraphrase, round, or add any other text, numbers, logos, watermarks, signatures, arrows-with-text or flags.
- Forbidden words anywhere: "AI", "Claude", "ChatGPT", "Codex", "OpenAI", "Gemini", "生成". Note: "B1級" (s3 T3) and "A1級" (s2 T19) are racer classes (letter, digit 1, 級) and MUST appear exactly; they are not forbidden words.
- Symbols: There are NO parentheses, NO question marks and NO bullet symbols (no "・", no "•") anywhere in this series. Every "|" is a half-width ASCII vertical bar with NO spaces around it (T1 of every slide). "〜" is the Japanese wave dash U+301C (not the full-width tilde "～"). "/" (in dates such as "12/6", "11/21" and "2026/4/5", in page numbers such as "2/5"), "%", ".", "R", "A", "B", the letters of "BOAT RACE" and all digits are half-width. The ONLY half-width spaces in the whole series are inside "BOAT RACE" in the footnotes. No other spaces anywhere (e.g. "45号機", "10走中10回", "3連単66550円", "機歴トップ10" have no spaces). "、" and "。" are Japanese full-width punctuation. "※" in s5 T10 is the full-width reference mark. Numbers such as "23990" and "66550" have no thousands separator.
- Wrapping: Any item not listed here as may-wrap must stay on ONE line; if it is too long, shrink its font slightly rather than wrap. May wrap: footnotes s2 T20, s3 T16, s4 T45, s5 T9, s5 T10; and s2 T19, s3 T15, s4 T44, s5 T4-T8. Wrapping must never add, remove or change characters. Each item is its own element; do not merge or split items.
- After generating, read every text item yourself and compare character by character. If ANY item differs, regenerate that slide (max 3 attempts per slide).

## Design system
- Background: deep navy gradient (#071a33 to #0b2a4a), subtle warm glow top-right, faint blue glow bottom-left.
- Font look: bold modern Japanese gothic (sans-serif), very legible on a phone. Use the SAME bold gothic weight on all 5 slides.
- Colors: accent yellow #FFC400, main text white, secondary text #9fb3c8, warning red #ff8a8a.
- Margins ~7% each side, left-aligned. Cards: dark translucent rounded boxes with thin semi-transparent borders.
- Data slides (s2-s5): small yellow label T1 top-left (about 30px) on a slim yellow-outlined pill, page number T2 top-right in #9fb3c8 (about 28px), footnote at the bottom in small #9fb3c8 (about 22px).
- Sizes at 1122x1402: headline T3 on s2-s5 white, about 52px. Per-slide sizes below override these defaults.

## s1 (cover)
- Base image: handoff/images/2026-12-06/cover.png (one white open-cockpit kyotei boat with a racer in a white suit and white full-face helmet, moving to the right across dark water at night, big white spray behind the motor at the left, two stadium floodlights and blurred city lights on the horizon, plain dark navy night sky over the whole top ~55%). Use it as the photo background; keep the same boat and scene, do not redraw a different boat. Keep the bottom ~40% of the photo (the boat and the spray) clearly visible and do not put any text over the boat. If that file does not exist, use the plain navy background of the design system with no photo; in that case put T1 at the top, the title block T2-T4 in the upper-middle, and T5 at the bottom-left.
- Top-left small yellow label T1 (about 30px). Huge title on two lines (each on ONE line, never wrap): T2 in white about 84px, then T3 in yellow #FFC400 about 140px (the biggest text of the series). Below it a short yellow horizontal bar, then subtitle T4 in white, about 38px, on a dark translucent pill (one line). Footer T5 small (about 28px), white at 80% opacity, placed in the dark sky area above the floodlights (NOT over the boat), with a subtle shadow.
- T1: 三国初日|12/6
- T2: 前節の答え合わせ
- T3: 機歴トップ10
- T4: 展示1〜2位は52.1%、トップ10以外は34.9%
- T5: データで読むボートレース

## s2 (previous series: top 10 vs others)
- Headline T3 (one line), then T4 in #9fb3c8 about 30px (one line).
- Comparison table card. Header row: an empty first column, then column 2 header T5 in yellow #FFC400 about 34px with T6 under it in #9fb3c8 about 26px, then column 3 header T7 in white about 34px with T8 under it in #9fb3c8 about 26px.
- 3 data rows with thin divider lines, each about 150px tall. Row label in #9fb3c8 about 34px on the left; column 2 value in yellow #FFC400 about 76px; column 3 value in white about 76px. "%" is about 45% of the digit height on the same baseline.
  - Row 1: T9, T10, T11 (this row has a slightly brighter warm-tinted background highlight)
  - Row 2: T12, T13, T14
  - Row 3: T15, T16, T17
- Under the table: T18 in yellow #FFC400 about 36px (one line), then T19 in warning red #ff8a8a about 26px (may wrap to 2 lines).
- Footnote T20 at the bottom (may wrap).
- T1: 前節の答え合わせ|三国
- T2: 2/5
- T3: 節前の機歴トップ10は展示で上位
- T4: 11/21〜11/26の72レース、432走
- T5: 機歴トップ10
- T6: 94走
- T7: それ以外
- T8: 338走
- T9: 展示1〜2位
- T10: 52.1%
- T11: 34.9%
- T12: 2連対
- T13: 36.2%
- T14: 32.5%
- T15: 1着
- T16: 18.1%
- T17: 16.3%
- T18: 展示の差は大きく、着順の差は小さめ
- T19: A1級が乗った割合はトップ10側34.0%、それ以外26.9%。6日間だけの結果で、数字は大きく振れる
- T20: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜11/20の1516レースで計算した節前の順位で、トップ10の10機はすべて前節に出走。展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい

## s3 (previous rank-1 motor 45)
- Headline T3 (one line, "B1級" is B, digit 1, 級).
- Two stat cards side by side. Left card: label T4 in #9fb3c8 about 30px, value T5 in yellow #FFC400 about 72px (one line). Right card: label T6 in #9fb3c8 about 30px, value T7 in white about 72px (one line).
- Under them, T8 in yellow #FFC400 about 38px (one line).
- Two highlight cards stacked, each about 130px tall. In each: the race (left, white about 44px), the result (middle, white about 40px), the payout (right, yellow #FFC400 about 44px), all on ONE line with clear gaps.
  - Card 1: T9, T10, T11
  - Card 2: T12, T13, T14
- Then T15 in warning red #ff8a8a about 26px (may wrap).
- Footnote T16 at the bottom (may wrap).
- T1: 節前の機歴1位|三国
- T2: 3/5
- T3: 45号機はB1級の後藤盛也
- T4: 展示1〜2位
- T5: 10走中10回
- T6: 1着
- T7: 10走中4回
- T8: 1着4回はすべて2〜6号艇から
- T9: 11/21の2R
- T10: 5号艇から1着
- T11: 3連単23990円
- T12: 11/23の7R
- T13: 6号艇から1着
- T14: 3連単66550円
- T15: 着順のない1走を含む10走。走数が少なく、数字は大きく振れる
- T16: BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。三国11/21〜11/26。号艇は枠番。展示順位は各レース内の展示タイムの順で、同タイムは上位扱い。払戻金は100円あたり。45号機は最新の機歴で2位、今日12/6の出走表にはいない

## s4 (today's rides)
- Headline T3 (one line).
- Table card with 5 columns: race, boat, racer, motor, rank. Header row T4, T5, T6, T7, T8 all in #9fb3c8 about 26px.
- 7 data rows with thin divider lines, evenly spaced (each row about 88px tall), cells white about 38px; the race cell is yellow #FFC400; the rank cell is yellow #FFC400.
  - Row 1: T9, T10, T11, T12, T13
  - Row 2: T14, T15, T16, T17, T18
  - Row 3: T19, T20, T21, T22, T23
  - Row 4: T24, T25, T26, T27, T28 — this row has a slightly brighter warm-tinted background (highlight)
  - Row 5: T29, T30, T31, T32, T33
  - Row 6: T34, T35, T36, T37, T38
  - Row 7: T39, T40, T41, T42, T43
- Under the table: T44 in white about 28px (may wrap to 2 lines).
- Footnote T45 at the bottom (may wrap).
- T1: 今日の出番|三国
- T2: 4/5
- T3: 今日12/6、機歴トップ10は6機で7走
- T4: レース
- T5: 枠
- T6: 選手
- T7: モーター
- T8: 機歴
- T9: 4R
- T10: 3号艇
- T11: 桑原啓
- T12: 35号機
- T13: 6位
- T14: 5R
- T15: 5号艇
- T16: 岩崎正哉
- T17: 57号機
- T18: 10位
- T19: 6R
- T20: 4号艇
- T21: 森定晃史
- T22: 52号機
- T23: 5位
- T24: 8R
- T25: 1号艇
- T26: 谷川将太
- T27: 55号機
- T28: 3位
- T29: 8R
- T30: 6号艇
- T31: 松本博昭
- T32: 51号機
- T33: 8位
- T34: 9R
- T35: 2号艇
- T36: 岩崎正哉
- T37: 57号機
- T38: 10位
- T39: 9R
- T40: 4号艇
- T41: 本部めぐみ
- T42: 48号機
- T43: 7位
- T44: 機歴1位40号機、2位45号機、4位42号機、9位53号機は今日の出走表にいない
- T45: BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜11/26の1588レースで計算した最新の順位。今日の出番は12/6の番組表。号艇は枠番。55号機の公式2連対率は32.96%で、60機の中央値34.12%を下回る

## s5 (summary)
- Headline T3 in yellow #FFC400 about 60px.
- Four statements T4, T5, T6, T7, each in white about 36px in its own row with a small yellow square marker drawn as a shape (NOT a text character) at the left; each may wrap to 2 lines. Generous spacing.
- Then T8 in #9fb3c8 about 28px (may wrap).
- Footnote T9 in small #9fb3c8 (about 22px, may wrap), and at the very bottom T10 in small #9fb3c8 (about 22px, may wrap).
- T1: まとめ|三国
- T2: 5/5
- T3: まとめ
- T4: 節前の機歴トップ10は、前節94走で展示1〜2位52.1%。それ以外は34.9%。
- T5: 2連対は36.2%と32.5%で、着順の差は展示ほど大きくなかった。
- T6: 節前の機歴1位45号機は10走で展示1〜2位10回、1着4回。
- T7: 今日は機歴トップ10の6機が7走。8Rは1号艇に機歴3位の55号機。
- T8: 着順は乗り手や枠、スタートにも左右され、6日間だけでは大きく振れます。
- T9: BOAT RACE公式の競走成績、番組表、払戻金を独自に集計。三国の現行モーター、2026/4/5〜11/26の開催分
- T10: ※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。

## Commit
Commit only s1.png-s5.png and report.json in handoff/slides/2026-12-06-mikuni-top10-review/, then `git pull --rebase origin main` and `git push origin HEAD:main`.
