"""2026-12-05 びわこ 機歴1位の40号機: Codex版の作り直し後も s1 T5(ボ→ポ)と s2 T6(中央値→平均)がNGのため、
slides.py の部品で expected.json の文字そのままに s1・s2 を作る(Codex版のレイアウトに合わせる)。
使い方: python3 scripts/fallback_2026-12-05-biwako-top-motor40.py <出力先> s1 s2"""
import json, sys, base64
sys.path.insert(0, 'scripts')
from slides import CSS, render
from PIL import Image
from pathlib import Path

F = 'handoff/slides/2026-12-05-biwako-top-motor40'
OUT = sys.argv[1]; which = sys.argv[2:]
E_ = json.load(open(f'{F}/expected.json', encoding='utf-8'))
HEAD = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}' + '''
body{background:linear-gradient(180deg,#071a33,#0b2a4a)}
.pill{position:absolute;top:30px;left:40px;font-size:36px;color:#ffc400;border:4px solid #ffc400;padding:2px 30px;border-radius:40px;font-weight:900;white-space:nowrap}
.pg{position:absolute;top:36px;right:60px;font-size:48px;color:#fff;font-weight:900}
.hd{position:absolute;top:105px;left:40px;right:30px;font-size:70px;font-weight:900;white-space:nowrap}
.box{position:absolute;left:34px;right:34px;border-radius:22px;background:rgba(10,25,50,.6);border:2px solid rgba(160,200,255,.35)}
.ab{position:absolute;white-space:nowrap}
.fn{position:absolute;left:34px;right:30px;font-size:22px;color:#cfe3ff;line-height:1.45}
</style></head><body><div class="glow"></div>'''

def s1():
    h = E_['s1']
    uri = "data:image/png;base64," + base64.b64encode(Path('handoff/images/2026-12-05/cover.png').read_bytes()).decode()
    return HEAD + f'''<div style="position:absolute;inset:0;background:url({uri}) center bottom/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,26,51,1) 0%,rgba(7,26,51,.96) 40%,rgba(7,26,51,.55) 55%,rgba(7,26,51,0) 66%)"></div>
<div class="ab" style="top:64px;left:72px;background:#ffc400;color:#071a33;font-size:38px;font-weight:900;padding:6px 22px">{h["T1"]}</div>
<div class="ab" style="top:170px;left:70px;font-size:96px;font-weight:900">{h["T2"]}</div>
<div class="ab" style="top:300px;left:66px;font-size:200px;font-weight:900;color:#ffc400;line-height:1">{h["T3"]}</div>
<div style="position:absolute;top:535px;left:74px;width:160px;height:16px;background:#ffc400"></div>
<div class="ab" style="top:585px;left:60px;font-size:50px;font-weight:900;background:rgba(40,55,80,.75);padding:12px 32px;border-radius:24px">{h["T4"]}</div>
<div class="ab" style="top:705px;left:80px;font-size:34px;font-weight:700;color:rgba(255,255,255,.85);text-shadow:0 2px 8px rgba(0,0,0,.8)">{h["T5"]}</div>
</body></html>'''

def s2():
    h = E_['s2']
    b = f'<div class="pill">{h["T1"]}</div><div class="pg">{h["T2"]}</div><div class="hd">{h["T3"]}</div>'
    b += '<div class="box" style="top:205px;height:265px"></div>'
    b += f'<div class="ab" style="top:220px;left:70px;font-size:44px;font-weight:900">{h["T4"]}</div>'
    b += f'<div class="ab" style="top:265px;left:62px;font-size:150px;font-weight:900;color:#ffc400;line-height:1.05">{h["T5"].replace("秒速い", "")}<span style="font-size:76px">秒速い</span></div>'
    b += f'<div class="ab" style="top:415px;left:70px;font-size:32px;font-weight:700;color:#9fb3c8">{h["T6"]}</div>'
    b += '<div class="box" style="top:485px;height:78px"></div>'
    b += f'<div class="ab" style="top:494px;left:70px;font-size:44px;font-weight:900">{h["T7"]}</div>'
    for i, (k, v, n) in enumerate([("T8", "T9", "T10"), ("T11", "T12", "T13"), ("T14", "T15", "T16")]):
        y = 576 + i * 186
        b += f'<div class="box" style="top:{y}px;height:176px"></div>'
        b += f'<div class="ab" style="top:{y+10}px;left:70px;font-size:38px;font-weight:900">{h[k]}</div>'
        b += f'<div class="ab" style="top:{y+44}px;left:66px;font-size:74px;font-weight:900;color:#ffc400;line-height:1.1">{h[v]}</div>'
        b += f'<div class="ab" style="top:{y+124}px;left:70px;font-size:29px;font-weight:700;color:#9fb3c8">{h[n]}</div>'
    b += f'<div class="fn" style="top:1150px">{h["T17"]}</div>'
    return HEAD + b + '</body></html>'

htmls = [{'s1': s1, 's2': s2}[w]() for w in which]
ps = render(htmls, OUT, contact=False)
for w, p in zip(which, ps):
    Image.open(p).convert('RGB').resize((1122, 1402), Image.LANCZOS).save(f'{OUT}/{w}_fallback.png')
    print(w, f'{OUT}/{w}_fallback.png')
