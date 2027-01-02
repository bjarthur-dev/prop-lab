"""Joins the two sources into the one app the user opens: DraftKings/desk/index.html (main) + DraftKings/Predictions/chart/index.html (Bitcoin page).
    python engine/build_desk.py  -> DraftKings/desk/build/index.html  (publish this one with data/app/board.json)
Bitcoin's ids get a b- prefix and its styles are nested under #btc, so edit the two sources, never the build."""
import json, os, re
D = open("DraftKings/desk/index.html").read(); B = open("DraftKings/Predictions/chart/index.html").read()
css = re.findall(r"<style>(.*?)</style>", B, re.S); js = re.search(r"<script>(\{.*\})</script></body>", B, re.S).group(1)
body = re.sub(r"<style>.*?</style>|<script>.*?</script>", "", B[B.index("<body>") + 6:B.index("</body>")], flags=re.S).replace("<main>", "<div>").replace("</main>", "</div>")
ids = set(re.findall(r'\bid="([\w-]+)"', body)); body = re.sub(r'\b(id|for)="([\w-]+)"', r'\1="b-\2"', body)
head = [l for l in css[0].splitlines() if not re.match(r"\s*(:root|body|@media \(prefers)", l)]; css = "\n".join(["\n".join(head)] + css[1:]); css = re.sub(r"#(" + "|".join(sorted(ids, key=len, reverse=True)) + r")\b(?![0-9a-fA-F])", r"#b-\1", css)
root = re.search(r":root\{([^}]*)\}", B).group(1); v = ";".join(x for x in root.split(";") if x.startswith(("--field", "--fink", "--deep")))
part = f"<style>\n#btc{{{v}}}\n#btc{{{css}}}\n</style>\n<div id=\"btc\" hidden>{body}</div>\n"
M = json.load(open("data/live_bt/model.json")); LM = {k: dict(K=v["K"], a=v["a"], b=0, c=v["b"], v=v["v"], phi=v["phi"]) for k, v in M.items()}; LM.update(json.load(open("data/live_bt/model_nfl.json"))); LM["player_pass_yds"] = dict(K=5, a=1, b=.25, c=0, v=20, phi=20)   # passing: too few props to fit
assert D.count("/*LIVE_MODEL*/{}") == 1; D = D.replace("/*LIVE_MODEL*/{}", json.dumps(LM, separators=(",", ":")))
SJ = open("DraftKings/desk/stats.js").read(); FC = json.load(open("data/factors.json")); assert SJ.count("/*FACTORS*/{}") == 1 and D.count("/*STATS_JS*/") == 1 and D.count("<!--STATS-->") == 1   # Stats page: its own two source files
D = D.replace("/*STATS_JS*/", SJ.replace("/*FACTORS*/{}", json.dumps(FC, separators=(",", ":")))).replace("<!--STATS-->", open("DraftKings/desk/stats.html").read())
assert D.count("<!--DATA-->") == 1 and D.count("/*DATA_JS*/") == 1; D = D.replace("<!--DATA-->", open("DraftKings/desk/data.html").read()).replace("/*DATA_JS*/", open("DraftKings/desk/data.js").read())   # Database page
KJ = open("DraftKings/desk/kings.js").read(); assert KJ.count("/*KOC*/{}") == 1 and D.count("/*KINGS_JS*/") == 1; D = D.replace("/*KINGS_JS*/", KJ.replace("/*KOC*/{}", json.dumps(json.load(open("data/koc.json")), separators=(",", ":"))))   # prize-pool contests and promo rules
assert D.count("/*PICKS_JS*/") == 1; D = D.replace("/*PICKS_JS*/", open("DraftKings/desk/picks.js").read())   # every pick ever logged, and the price story
assert D.count("/*LIMITS_JS*/") == 1; D = D.replace("/*LIMITS_JS*/", open("DraftKings/desk/limits.js").read())   # what a promo is limited to
assert D.count("/*RUN_JS*/") == 1; D = D.replace("/*RUN_JS*/", open("DraftKings/desk/run.js").read())   # Run button, + button, status bar
assert D.count("<!--TOOLS-->") == 1 and D.count("/*TOOLS_JS*/") == 1; D = D.replace("<!--TOOLS-->", open("DraftKings/desk/tools.html").read()).replace("/*TOOLS_JS*/", open("DraftKings/desk/tools.js").read())   # navigation, Find, display settings, Tools page
TJ = open("DraftKings/desk/tight.js").read(); assert TJ.count("/*CUT_REF*/{}") == 1 and D.count("/*TIGHT_JS*/") == 1; D = D.replace("/*TIGHT_JS*/", TJ.replace("/*CUT_REF*/{}", json.dumps(json.load(open("data/cut_ref.json")), separators=(",", ":"))))   # DraftKings' cut
assert D.count("/*WAYS_JS*/") == 1; D = D.replace("/*WAYS_JS*/", open("DraftKings/desk/ways.js").read() + open("DraftKings/desk/rate.js").read() + open("DraftKings/desk/share.js").read())   # every way to use a promo, and the report card, and screenshots on every device
assert D.count("/*SHELL_JS*/") == 1 and D.count("/*SKIN_CSS*/") == 1; D = D.replace("/*SHELL_JS*/", open("DraftKings/desk/shell.js").read()).replace("/*SKIN_CSS*/", open("DraftKings/desk/skin.css").read())   # Home, My bets, and the look
assert D.count("/*FUN_JS*/") == 1; D = D.replace("/*FUN_JS*/", open("DraftKings/desk/fun.js").read().replace("/*CREW_ART*/{}", open("DraftKings/desk/crew_art.json").read()))   # the corner crew and its game
VJ = open("DraftKings/desk/value.js").read(); VG = {k: dict(q=v["q"]) for k, v in json.load(open("data/live_bt/model_game.json")).items()}; assert D.count("<!--VALUE-->") == 1 and D.count("/*VALUE_JS*/") == 1; D = D.replace("<!--VALUE-->", open("DraftKings/desk/value.html").read()).replace("/*VALUE_JS*/", VJ.replace("/*LIVE_GAME*/{}", json.dumps(VG, separators=(",", ":"))).replace("/*LIVE_BLEND*/{}", open("data/live_bt/blend.json").read().strip()))   # Live value page
assert D.count("/*SCAN_JS*/") == 1; D = D.replace("/*SCAN_JS*/", open("DraftKings/desk/scan.js").read())   # many screenshots at once
PJ = open("DraftKings/desk/pick6.js").read(); BD = json.load(open("engine/data/pick6_bands.json")); assert PJ.count("/*P6_BANDS*/[]") == 1 and D.count("/*PICK6_JS*/") == 1; D = D.replace("/*PICK6_JS*/", PJ.replace("/*P6_BANDS*/[]", json.dumps(BD["cuts"], separators=(",", ":"))))
BM = json.load(open("data/predictions/btc_model.json")); BM = dict(s=BM["season"], h={k: dict(w=v["w"], k=v["k"], nu=v["nu"]) for k, v in BM["h"].items()}); assert js.count("/*BTC_MODEL*/{}") == 1; js = js.replace("/*BTC_MODEL*/{}", json.dumps(BM, separators=(",", ":")))
BT = json.load(open("data/predictions/btc_trust.json")); PA = open("data/predictions/btc_past.json").read(); assert js.count("/*BTC_TRUST*/{}") == 1 and js.count("/*BTC_PAST*/{}") == 1; js = js.replace("/*BTC_TRUST*/{}", json.dumps({k: BT[k] for k in ("mix", "say", "say2", "price", "days") if k in BT})).replace("/*BTC_PAST*/{}", PA)
assert D.count("<!--BTC-->") == 1 and D.count("</script></body>") == 1
out = D.replace("<!--BTC-->", part).replace("<script>{", "<script>window.DESK_HOST=1</script>\n<script>{", 1).replace("</script></body>", "</script>\n<script>" + js + "</script></body>")
allids = re.findall(r'\bid="([\w-]+)"', out.split("<script>window.DESK_HOST")[0]); dup = {i for i in allids if allids.count(i) > 1}; assert not dup, dup
os.makedirs("DraftKings/desk/build", exist_ok=True); open("DraftKings/desk/build/index.html", "w").write(out); print(len(out), "bytes")
