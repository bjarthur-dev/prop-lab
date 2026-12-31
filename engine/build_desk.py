"""Joins the two sources into the one app the user opens: DraftKings/desk/index.html (main) + DraftKings/Predictions/chart/index.html (Bitcoin page).
    python engine/build_desk.py  -> DraftKings/desk/build/index.html  (publish this one with data/app/board.json)
Bitcoin's ids get a b- prefix and its styles are nested under #btc, so edit the two sources, never the build."""
import os, re
D = open("DraftKings/desk/index.html").read(); B = open("DraftKings/Predictions/chart/index.html").read()
css = re.findall(r"<style>(.*?)</style>", B, re.S); js = re.search(r"<script>(\{.*\})</script></body>", B, re.S).group(1)
body = re.sub(r"<style>.*?</style>|<script>.*?</script>", "", B[B.index("<body>") + 6:B.index("</body>")], flags=re.S).replace("<main>", "<div>").replace("</main>", "</div>")
ids = set(re.findall(r'\bid="([\w-]+)"', body)); body = re.sub(r'\b(id|for)="([\w-]+)"', r'\1="b-\2"', body)
head = [l for l in css[0].splitlines() if not re.match(r"\s*(:root|body|@media \(prefers)", l)]; css = "\n".join(["\n".join(head)] + css[1:]); css = re.sub(r"#(" + "|".join(sorted(ids, key=len, reverse=True)) + r")\b(?![0-9a-fA-F])", r"#b-\1", css)
root = re.search(r":root\{([^}]*)\}", B).group(1); v = ";".join(x for x in root.split(";") if x.startswith(("--field", "--fink", "--deep")))
part = f"<style>\n#btc{{{v}}}\n#btc{{{css}}}\n</style>\n<div id=\"btc\" hidden>{body}</div>\n"
assert D.count("<!--BTC-->") == 1 and D.count("</script></body>") == 1
out = D.replace("<!--BTC-->", part).replace("<script>{", "<script>window.DESK_HOST=1</script>\n<script>{", 1).replace("</script></body>", "</script>\n<script>" + js + "</script></body>")
allids = re.findall(r'\bid="([\w-]+)"', out.split("<script>window.DESK_HOST")[0]); dup = {i for i in allids if allids.count(i) > 1}; assert not dup, dup
os.makedirs("DraftKings/desk/build", exist_ok=True); open("DraftKings/desk/build/index.html", "w").write(out); print(len(out), "bytes")
