"""2026-12-17 三国 機歴トップ10の6号艇: Codex が応答しない場合の予備。slides.py の CSS を土台に
expected.json の文字そのままで s1〜s5(1122x1402)を作る。表紙写真なし。デザインは spec.md に合わせる。
使い方: python3 scripts/fallback_2026-12-17-mikuni-lane6-motors.py [出力先]"""
import json, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from slides import CSS, ROOT
from playwright.sync_api import sync_playwright
F = ROOT / "handoff/slides/2026-12-17-mikuni-lane6-motors"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else F
E = json.load(open(F / "expected.json", encoding="utf-8"))
STYLE = CSS + """
body{width:1122px;height:1402px;background:radial-gradient(circle at 100% 0,rgba(255,196,0,.13),transparent 45%),radial-gradient(circle at 0 100%,rgba(60,140,255,.16),transparent 45%),linear-gradient(180deg,#071a33,#0b2a4a);font-weight:700}
.a{position:absolute;white-space:nowrap}.y{color:#ffc400}
.pill{top:62px;left:78px;font-size:31px;color:#ffc400;border:3px solid #ffc400;padding:5px 26px;border-radius:40px}
.pg{top:70px;right:78px;font-size:30px;color:#9fb3c8}
.hd{top:160px;left:78px;font-size:62px;font-weight:900}
.foot{position:absolute;left:78px;right:78px;bottom:56px;font-size:23px;line-height:1.5;color:#9fb3c8;font-weight:500}
table{position:absolute;left:78px;width:966px;border-collapse:separate;border-spacing:0;border-radius:22px;overflow:hidden;background:rgba(4,14,30,.55);border:2px solid rgba(159,179,200,.3)}
td,th{padding:0 30px;text-align:right;white-space:nowrap;font-weight:900}
th{font-size:30px;color:#9fb3c8;font-weight:700}
tr+tr td{border-top:1px solid rgba(159,179,200,.25)}
td.l,th.l{text-align:left}table.n td,table.n th{padding:0 15px}tr.w td{background:rgba(255,196,0,.13)}"""
doc = lambda b: f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{STYLE}</style></head><body>{b}</body></html>'
t = lambda k, i: f'<span data-id="T{i}">{E[k][f"T{i}"]}</span>'
top = lambda k: f'<div class="a pill">{t(k,1)}</div><div class="a pg">{t(k,2)}</div><div class="a hd">{t(k,3)}</div>'
foot = lambda k, i: f'<div class="foot">{t(k,i)}</div>'
line = lambda k, i, y, c="", s=44: f'<div class="a {c}" style="top:{y}px;left:78px;font-size:{s}px;font-weight:900">{t(k,i)}</div>'
def hl(k, i, part=None):
    s = E[k][f"T{i}"]
    if part: assert part in s; s = s.replace(part, f'<span class="y">{part}</span>', 1)
    return f'<span data-id="T{i}">{s}</span>'
def grid(k, n, w, left, first, h, size, warm=(), yel=(), hs=30):
    head = "".join(f'<th class="{"l" if j < left else ""}" style="font-size:{hs}px">{t(k,4+j)}</th>' for j in range(w))
    b = "".join(f'<tr class="{"w" if r in warm else ""}" style="height:{h}px">' + "".join(
        f'<td class="{"l" if j < left else ""} {"y" if first+w*r+j in yel else ""}" style="font-size:{size(j)}px">{t(k,first+w*r+j)}</td>' for j in range(w)) + "</tr>" for r in range(n))
    return f'<table style="top:262px"><tr style="height:76px">{head}</tr>{b}</table>'
s1 = f'''<div class="a pill">{t("s1",1)}</div><div class="a" style="top:430px;left:78px;font-size:134px;font-weight:900;line-height:1.25">{t("s1",2)}<br><span class="y">{t("s1",3)}</span></div>
<div class="a" style="top:800px;left:80px;width:150px;height:10px;background:#ffc400"></div>
<div class="a" style="top:846px;left:78px;font-size:46px;font-weight:900">{t("s1",4)}</div><div class="a" style="top:946px;left:78px;font-size:32px;opacity:.8">{t("s1",5)}</div>'''
s2 = top("s2") + grid("s2", 6, 3, 1, 7, 108, lambda j: 62 if j else 50, warm=(5,), yel=(23,), hs=36) + line("s2",25,1030,"y",46) + foot("s2",26)
s3 = top("s3") + grid("s3", 4, 3, 1, 7, 140, lambda j: 72 if j else 50, warm=(0,), yel=(8,), hs=36) + line("s3",19,930,"y",46) + line("s3",20,1000) + foot("s3",21)
s4 = top("s4") + grid("s4", 3, 6, 2, 10, 170, lambda j: 38, warm=(1,2), yel=(20,26)).replace("<table", '<table class="n"') + line("s4",28,900,"",42) + line("s4",29,972,"y",46) + foot("s4",30)
L = [hl("s5",4,"13.8%"), hl("s5",5,"37.1%"), hl("s5",6), hl("s5",7)]
s5 = top("s5") + '<table style="top:270px">' + "".join(f'<tr style="height:148px"><td class="l" style="font-size:37px">{x}</td></tr>' for x in L) + "</table>" + \
    f'<div style="position:absolute;top:910px;left:78px;right:78px;font-size:37px;line-height:1.6">{t("s5",8).replace("。", "。<br>", 1)}</div><div class="foot" style="font-size:26px">{t("s5",9)}</div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1122, "height": 1402})
    for i, h in enumerate((s1, s2, s3, s4, s5), 1):
        pg.set_content(doc(h)); pg.evaluate("document.fonts.ready")
        got = pg.evaluate("Object.fromEntries([...document.querySelectorAll('[data-id]')].map(e=>[e.dataset.id,e.textContent]))")
        assert got == E[f"s{i}"], i  # 描画した文字が expected.json と同じこと
        over = pg.evaluate("[...document.querySelectorAll('[data-id]')].filter(e=>{const r=e.getBoundingClientRect();return r.right>1050||r.left<70||r.bottom>1352}).map(e=>e.dataset.id).concat([...document.querySelectorAll('table')].filter(t=>t.getBoundingClientRect().right>1046).map(()=>'table'))")
        assert not over, (i, over)
        pg.screenshot(path=str(OUT / f"s{i}.png"))
    b.close()
print("ok")
