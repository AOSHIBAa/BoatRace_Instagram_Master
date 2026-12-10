"""data.json から expected.json を作る(2026-12-10 三国5日目 2連対率は平凡でも機歴は上位寄りの3機)。"""
import json, csv, collections
from pathlib import Path
F = Path("handoff/slides/2026-12-10-mikuni-hidden-motors")
d = json.load(open(F / "data.json", encoding="utf-8"))
V = "三国"; DAYS = ["2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09"]
H = [h for h in d["hidden"] if d["summary"][h["motor"]]["rides"] > 0]
assert [h["motor"] for h in H] == ["55", "69", "63"] and d["n_motors"] == 60
med = round(d["motor_2r_median"], 2); assert med == 34.12
assert all(h["motor_2r"] <= med for h in H)
cls = {t["motor"]: t["class"] for t in d["today"]}
name = {h: d["summary"][h]["names"][0] for h in ("55", "69", "63")}
assert all(len(d["summary"][h]["names"]) == 1 for h in name)
# それ以外の走の集計(展示はレース内順位、同タイム上位扱い)
o = collections.Counter(); nopos = 0
for day in DAYS:
    by = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/results/{day}.csv", encoding="utf-8")):
        if r["venue"] == V: by[r["race"]].append(r)
    for es in by.values():
        ex = [float(e["exhibition"]) for e in es if e["exhibition"] and float(e["exhibition"]) > 0]
        for e in es:
            if e["motor"] in name: continue
            t = float(e["exhibition"]) if e["exhibition"] else 0
            o["n"] += 1; o["ex"] += t > 0 and 1 + sum(x < t for x in ex) <= 2
            o["t2"] += e["position"] in ("1", "2"); o["w"] += e["position"] == "1"; nopos += e["position"] == ""
assert (o["n"], o["ex"], o["t2"], o["w"], nopos) == (267, 91, 86, 45, 2), o
A = d["summary"]["all"]; assert (A["rides"], A["ex_top2"], A["top2"], A["wins"]) == (21, 12, 10, 3)
big = [r for r in d["rides"] if r["date"] == "2026-12-07" and r["race"] == 10 and r["motor"] == "69"][0]
assert big["ex_rank"] == 4 and big["pos"] == "1" and big["boat"] == 4 and big["sanrentan"][1] == 25160
DIS = "※舟券の購入は20歳から。余裕資金で楽しみましょう。データは過去の傾向で、結果を保証するものではありません。"
N = 5
e = {}
e["s1"] = {"T1": "三国5日目|12/10", "T2": "2連対率は平凡でも", "T3": "機歴は上位寄りの3機",
           "T4": f'今節{A["rides"]}走で展示1〜2位{A["ex_top2"]}回、2連対{A["top2"]}回', "T5": "データで読むボートレース"}
s2 = {"T1": "上位寄りの3機|三国", "T2": f"2/{N}", "T3": "機歴は上位寄り、2連対率は中央値以下",
      "T4": "機歴", "T5": "号機", "T6": "今節の選手", "T7": "級別", "T8": "2連対率"}
k = 9
for h in H:
    for v in (f'{h["rank"]}位', f'{h["motor"]}号機', name[h["motor"]], cls[h["motor"]], f'{h["motor_2r"]:.2f}%'):
        s2[f"T{k}"] = v; k += 1
s2["T24"] = f"60機の中央値は{med:.2f}%"
s2["T25"] = ("BOAT RACE公式の競走成績と番組表を独自に集計。機歴は三国の2026/4/5〜12/9の開催分で、乗り手のクセを除いた展示タイムの速さを、"
             "走数とばらつきも加味して60機で並べた順位。2連対率は12/10の番組表の値で、中央値は60機それぞれの最新の番組表の値から計算。"
             "同じ条件の15号機と66号機は今節の出走なし")
e["s2"] = s2
s3 = {"T1": "今節の成績|三国", "T2": f"3/{N}", "T3": "3機の今節21走",
      "T4": "号機", "T5": "選手", "T6": "展示1〜2位", "T7": "2連対", "T8": "1着"}
k = 9
for h in ("55", "69", "63"):
    s = d["summary"][h]
    for v in (f"{h}号機", name[h], f'{s["ex_top2"]}/{s["rides"]}', f'{s["top2"]}/{s["rides"]}', f'{s["wins"]}/{s["rides"]}'):
        s3[f"T{k}"] = v; k += 1
for lab, a, b, c, n in (("3機の合計", A["ex_top2"], A["top2"], A["wins"], A["rides"]), ("それ以外", o["ex"], o["t2"], o["w"], o["n"])):
    s3[f"T{k}"] = lab; k += 1
    for v in (a, b, c):
        s3[f"T{k}"] = f"{v}/{n}"; k += 1
assert k == 32
s3["T32"] = f'12/7の10Rは69号機が展示{big["ex_rank"]}位から1着'
s3["T33"] = "4日間だけの結果で、数字は大きく振れる"
s3["T34"] = ("BOAT RACE公式の競走成績を独自に集計。三国12/6〜12/9の48レース。数字は回数/走数で、それ以外の267走には着順のない2走を含む。"
             "展示1〜2位は各レース内の展示タイムの順で、同タイムは上位扱い。展示タイムは直線寄りの指標で、まわり足は反映されにくい")
e["s3"] = s3
s4 = {"T1": "今日の出番|三国", "T2": f"4/{N}", "T3": "今日12/10の出番",
      "T4": "レース", "T5": "枠", "T6": "選手", "T7": "号機", "T8": "機歴"}
rk = {h["motor"]: h["rank"] for h in H}
k = 9
for t in sorted(d["today"], key=lambda x: (x["race"], x["boat"])):
    for v in (f'{t["race"]}R', f'{t["boat"]}号艇', t["name"], f'{t["motor"]}号機', f'{rk[t["motor"]]}位'):
        s4[f"T{k}"] = v; k += 1
assert k == 34
s4["T34"] = "3機は今日5走、12Rには2機"
s4["T35"] = "BOAT RACE公式の番組表を独自に集計。号艇は12/10の番組表の枠番で、進入は変わることがある"
e["s4"] = s4
e["s5"] = {"T1": "まとめ|三国", "T2": f"5/{N}", "T3": "まとめ",
           "T4": "2連対率は中央値以下でも、機歴は3位、13位、24位の3機",
           "T5": "今節21走で展示1〜2位12回、2連対10回、1着3回",
           "T6": "63号機は7走で展示1〜2位6回、2連対1回",
           "T7": "今日は5走、12Rに69号機と55号機",
           "T8": "着順は乗り手や枠にも左右されます。機歴は材料のひとつとして見てください。",
           "T9": DIS}
assert d["summary"]["63"]["ex_top2"] == 6 and d["summary"]["63"]["top2"] == 1
assert sorted(t["motor"] for t in d["today"] if t["race"] == 12) == ["55", "69"]
(F / "expected.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
for s, items in e.items():
    print("##", s)
    for k2, v in items.items(): print(f"- {k2}: {v}")
