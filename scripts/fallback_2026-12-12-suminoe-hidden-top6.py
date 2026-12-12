"""2026-12-12 住之江 機歴上位6機: s5 は作り直し後も照合で T8 が NG(書き起こしに文字化け「��」)、
slides.py の部品で expected.json の文字そのままに s5 を作る
(Codex版のレイアウトに合わせる)。
使い方: python3 scripts/fallback_2026-12-12-suminoe-hidden-top6.py <出力先>"""
import json
import sys
sys.path.insert(0, 'scripts')
from slides import CSS, render
from PIL import Image

F = 'handoff/slides/2026-12-12-suminoe-hidden-top6'
OUT = sys.argv[1]
h = json.load(open(f'{F}/expected.json', encoding='utf-8'))['s5']
Y = '<span style="color:#ffc400">{}</span>'
HEAD = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}' + '''
body{background:linear-gradient(180deg,#071a33,#0b2a4a)}
.pill{position:absolute;top:44px;left:36px;font-size:36px;color:#ffc400;border:4px solid #ffc400;padding:2px 34px;border-radius:40px;font-weight:900;white-space:nowrap}
.pg{position:absolute;top:50px;right:44px;font-size:46px;color:#fff;font-weight:900}
.hd{position:absolute;top:150px;left:40px;font-size:118px;font-weight:900;white-space:nowrap}
.box{position:absolute;left:30px;right:30px;top:330px;height:590px;border-radius:30px;background:rgba(10,25,50,.6);border:2px solid rgba(160,200,255,.35)}
.ln{position:absolute;left:66px;right:66px;font-size:44px;font-weight:900;white-space:nowrap;height:140px;display:flex;align-items:center;line-height:1.4}
.dv{position:absolute;left:66px;right:66px;height:2px;background:rgba(160,200,255,.35)}
.t8{position:absolute;top:980px;left:48px;right:40px;font-size:46px;font-weight:900;line-height:1.55}
.t9{position:absolute;top:1200px;left:48px;right:30px;font-size:30px;font-weight:700;color:#9fb3c8;line-height:1.6}
</style></head><body><div class="glow"></div>'''


def hl(text, part):
    assert part in text
    return text.replace(part, Y.format(part), 1)


lines = [hl(h["T4"], "16番手以下").replace("、", "、<br>", 1), hl(h["T5"], "1〜7位"), hl(h["T6"], "6機中5機"), hl(h["T7"], "11走")]
b = f'<div class="pill">{h["T1"]}</div><div class="pg">{h["T2"]}</div><div class="hd">{h["T3"]}</div><div class="box"></div>'
for i, t in enumerate(lines):
    y = 345 + i * 142
    b += f'<div class="ln" style="top:{y}px"><div>{t}</div></div>'
    if i:
        b += f'<div class="dv" style="top:{y}px"></div>'
t8 = h["T8"].replace("。", "。<br>", 1)
t9 = h["T9"].replace("。", "。<br>", 2).replace("<br>", "", 1)  # 2文目の後で改行
b += f'<div class="t8">{t8}</div><div class="t9">{t9}</div>'
ps = render([HEAD + b + '</body></html>'], OUT, contact=False)
Image.open(ps[0]).convert('RGB').resize((1122, 1402), Image.LANCZOS).save(f'{OUT}/s5_fallback.png')
print(f'{OUT}/s5_fallback.png')
