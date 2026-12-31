"""Today's written card for the app's Home page.  python engine/app_card.py -> data/app/card.json (today's or yesterday's Slates/*card*.md, newest day only)"""
import glob, json, os, re, sys
import pandas as pd
now = pd.Timestamp.now(tz="America/New_York"); O = []
for d in (now, now - pd.Timedelta(days=1)):
    for f in sorted(glob.glob(f"Slates/{d:%Y-%m-%d}*card*.md")): O.append([os.path.basename(f)[:-3], re.sub(r"^---\n.*?\n---\n", "", open(f, encoding="utf-8").read(), flags=re.S)[:60000]])
    if O: break
J = dict(built=int(now.timestamp()), day=f"{d:%Y-%m-%d}" if O else "", cards=O); p = "data/app/card.json"
old = json.load(open(p)) if os.path.exists(p) else {}
if old.get("cards") != O or old.get("day") != J["day"]: json.dump(J, open(p, "w"), separators=(",", ":"))
print(J["day"], [c[0] for c in O])
