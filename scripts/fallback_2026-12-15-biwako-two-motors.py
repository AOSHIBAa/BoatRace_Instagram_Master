"""2026-12-15 びわこ 17号機と58号機: Codex が25分待っても応答しなかったため、slides.py の CSS を土台に
expected.json の文字そのままで s1〜s5(1122x1402)を作る。デザインは spec.md に合わせる。
使い方: python3 scripts/fallback_2026-12-15-biwako-two-motors.py"""
import base64, json, sys
sys.path.insert(0, "scripts")
from slides import CSS, ROOT
from playwright.sync_api import sync_playwright
F = ROOT / "handoff/slides/2026-12-15-biwako-two-motors"
E = json.load(open(F / "expected.json", encoding="utf-8"))
bg = base64.b64encode((ROOT / "handoff/images/2026-12-15/cover.png").read_bytes()).decode()
STYLE = CSS + """
body{width:1122px;height:1402px;background:linear-gradient(180deg,#071a33,#0b2a4a);font-weight:700}
.a{position:absolute;white-space:nowrap}.y{color:#ffc400}.g{color:#9fb3c8}
.pill{top:62px;left:78px;font-size:31px;color:#ffc400;border:3px solid #ffc400;padding:5px 26px;border-radius:40px}
.pg{top:70px;right:78px;font-size:30px;color:#9fb3c8}
.hd{top:160px;left:78px;font-size:62px;font-weight:900}
.foot{position:absolute;left:78px;right:78px;bottom:56px;font-size:23px;line-height:1.5;color:#9fb3c8;font-weight:500}
.card{left:78px;right:78px}
table{position:absolute;left:78px;width:966px;border-collapse:separate;border-spacing:0;border-radius:22px;overflow:hidden;background:rgba(4,14,30,.55);border:2px solid rgba(159,179,200,.3)}
td,th{padding:0 30px;text-align:right;white-space:nowrap;font-weight:900}
th{font-size:30px;color:#9fb3c8;font-weight:700}
tr+tr td{border-top:1px solid rgba(159,179,200,.25)}
td.l,th.l{text-align:left}tr.w td{background:rgba(255,196,0,.13)}"""
doc = lambda b: f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{STYLE}</style></head><body>{b}</body></html>'
t = lambda k, i: f'<span data-id="T{i}">{E[k][f"T{i}"]}</span>'
top = lambda k: f'<div class="glow"></div><div class="a pill">{t(k,1)}</div><div class="a pg">{t(k,2)}</div><div class="a hd">{t(k,3)}</div>'
def hl(k, i, part):
    s = E[k][f"T{i}"]; assert part in s
    return f'<span data-id="T{i}">' + s.replace(part, f'<span class="y">{part}</span>', 1) + "</span>"
s1 = f'''<div style="position:absolute;inset:0;background:url(data:image/png;base64,{bg}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,26,51,.75),rgba(7,26,51,.45) 38%,rgba(7,26,51,0) 48%)"></div>
<div class="a pill">{t("s1",1)}</div><div class="a" style="top:138px;left:78px;font-size:108px;font-weight:900;line-height:1.2">{t("s1",2)}<br><span class="y">{t("s1",3)}</span></div>
<div class="a" style="top:412px;left:80px;width:150px;height:9px;background:#ffc400"></div>
<div class="a" style="top:436px;left:78px;font-size:46px;font-weight:900">{t("s1",4)}</div>
<div class="a" style="top:510px;left:78px;font-size:29px;opacity:.8">{t("s1",5)}</div>'''
rows = "".join(f'<tr class="{"w" if r==2 else ""}" style="height:134px"><td class="l" style="font-size:42px">{t("s2",6+3*r)}</td>' +
    "".join(f'<td class="{"y" if r==2 else ""}" style="font-size:68px;width:300px">{t("s2",7+3*r+j)}</td>' for j in (0,1)) + "</tr>" for r in range(5))
s2 = top("s2") + f'''<table style="top:270px"><tr style="height:96px"><th></th><th class="y" style="font-size:48px;font-weight:900">{t("s2",4)}</th><th class="y" style="font-size:48px;font-weight:900">{t("s2",5)}</th></tr>{rows}</table>
<div class="a y" style="top:1076px;left:78px;font-size:44px;font-weight:900">{t("s2",21)}</div><div class="a" style="top:1150px;left:78px;font-size:38px">{t("s2",22)}</div><div class="foot">{t("s2",23)}</div>'''
def grid(k, left, warm, yel):
    h = "".join(f'<th class="{"l" if j < left else ""}">{t(k,4+j)}</th>' for j in range(5))
    b = "".join(f'<tr class="{"w" if r in warm else ""}" style="height:112px">' + "".join(
        f'<td class="{"l" if j < left else ""} {"y" if 9+5*r+j in yel else ""}" style="font-size:{44 if j < 2 else 48}px">{t(k,9+5*r+j)}</td>' for j in range(5)) + "</tr>" for r in range(6))
    return f'<table style="top:262px"><tr style="height:72px">{h}</tr>{b}</table>'
s3 = top("s3") + grid("s3", 2, (2, 3), (21, 26)) + f'''<div class="a y" style="top:1036px;left:78px;font-size:40px;font-weight:900">{t("s3",39)}</div><div class="a" style="top:1104px;left:78px;font-size:40px">{t("s3",40)}</div><div class="foot">{t("s3",41)}</div>'''
s4 = "<style>td,th{padding:0 25px}</style>" + top("s4") + grid("s4", 2, (0, 2), (13, 23)) + f'<div class="a" style="top:1046px;left:78px;font-size:42px">{t("s4",39)}</div><div class="foot">{t("s4",40)}</div>'
L = [hl("s5",4,"14走すべて").replace("、", "、<br>", 1), hl("s5",5,"1着7回"), hl("s5",6,"6位と7位"), hl("s5",7,"10R")]
s5 = top("s5") + '<table style="top:270px">' + "".join(f'<tr style="height:{190 if i==0 else 142}px"><td class="l" style="font-size:41px;line-height:1.5">{x}</td></tr>' for i, x in enumerate(L)) + "</table>" + \
    f'<div style="position:absolute;top:940px;left:78px;right:78px;font-size:37px;line-height:1.6">{t("s5",8).replace("。", "。<br>", 1)}</div><div class="foot" style="font-size:26px">{t("s5",9)}</div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1122, "height": 1402})
    for i, h in enumerate((s1, s2, s3, s4, s5), 1):
        pg.set_content(doc(h)); pg.evaluate("document.fonts.ready")
        got = pg.evaluate("Object.fromEntries([...document.querySelectorAll('[data-id]')].map(e=>[e.dataset.id,e.textContent]))")
        assert got == E[f"s{i}"], i  # 描画した文字が expected.json と同じこと
        over = pg.evaluate("[...document.querySelectorAll('[data-id]')].filter(e=>{const r=e.getBoundingClientRect();return [...document.querySelectorAll('table')].some(t=>t.getBoundingClientRect().right>1046)|| r.right>1050||r.left<70||r.bottom>1352}).map(e=>e.dataset.id)")
        assert not over, (i, over)
        pg.screenshot(path=str(F / f"s{i}.png"))
    b.close()
print("ok")
