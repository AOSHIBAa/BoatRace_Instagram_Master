"""2026-12-03 住之江 機歴トップ10の2日間: Codex版 s5 の注意書き T17 が「購入」→「側入」のまま作り直し後もNGのため、
slides.py の部品で expected.json の文字そのままに s5 を作る(Codex版のレイアウトに合わせる)。"""
import json, sys
sys.path.insert(0, 'scripts')
from slides import page, render
from PIL import Image

F = 'handoff/slides/2026-12-03-suminoe-top10-2days'
OUT = sys.argv[1]
h = json.load(open(f'{F}/expected.json', encoding='utf-8'))['s5']
b = ''
for i, (r, a, c) in enumerate([('T4', 'T5', 'T6'), ('T7', 'T8', 'T9'), ('T10', 'T11', 'T12')]):
    y = 250 + i * 180
    b += f'<div class="card" style="top:{y}px;height:160px;border-color:rgba(160,200,255,.45)"></div>'
    b += f'<div style="position:absolute;top:{y+30}px;left:100px;width:200px;text-align:center;font-size:84px;font-weight:900;color:#ffc400;line-height:1.2">{h[r]}</div>'
    b += f'<div style="position:absolute;top:{y+35}px;left:300px;width:6px;height:90px;background:#ffc400"></div>'
    b += f'<div style="position:absolute;top:{y+22}px;left:330px;right:90px;font-size:44px;font-weight:900;white-space:nowrap">{h[a]}</div>'
    b += f'<div style="position:absolute;top:{y+88}px;left:330px;right:90px;font-size:38px;font-weight:700;color:#9fb3c8;white-space:nowrap">{h[c]}</div>'
b += f'<div style="position:absolute;top:800px;left:70px;font-size:60px;font-weight:900;color:#ffc400">{h["T13"]}</div>'
b += f'<div style="position:absolute;top:885px;left:70px;right:60px;font-size:40px;font-weight:900;line-height:1.4">{h["T14"]}</div>'
b += f'<div style="position:absolute;top:1015px;left:70px;right:40px;font-size:30px;font-weight:700;color:#9fb3c8;white-space:nowrap">{h["T15"]}</div>'
b += f'<div style="position:absolute;top:1100px;left:70px;right:60px;font-size:27px;color:#fff;line-height:1.45">{h["T16"]}</div>'
b += f'<div style="position:absolute;top:1200px;left:70px;right:60px;font-size:27px;color:#fff;line-height:1.45">{h["T17"]}</div>'
html = page(5, 5, h['T1'], h['T3'], '', b, '')
html = html.replace('.tag{position:absolute;top:70px;left:80px;font-size:30px;letter-spacing:.12em;color:#ffc400;font-weight:700}',
                    '.tag{position:absolute;top:36px;left:60px;font-size:40px;color:#ffc400;border:4px solid #ffc400;padding:4px 30px;border-radius:40px;font-weight:900}')
html = html.replace('.page{position:absolute;top:70px;right:80px;font-size:30px;color:#6f8bb0', '.page{position:absolute;top:44px;right:80px;font-size:50px;color:#ffc400')
html = html.replace('h2{position:absolute;top:150px;left:80px;right:80px;font-size:66px', 'h2{position:absolute;top:120px;left:60px;right:40px;font-size:84px;white-space:nowrap')
p = render([html], OUT, contact=False)[0]
Image.open(p).resize((1122, 1402), Image.LANCZOS).save(f'{OUT}/s5_fallback.png')
open(f'{OUT}/s5.html', 'w').write(html)
print('done', p)
