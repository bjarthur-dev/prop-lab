"""Copy what the user saved in the Prop desk app into the vault, so it reaches the database and the training.
    python engine/app_export.py bets=FILE track=FILE promos=FILE grade=FILE dkq=FILE p6m=FILE
Each FILE is what db_list returned (as_file true, or saved text): one JSON object per line with id and data. A collection not given keeps its last copy; an empty one is `name=`.
Writes data/app/app_export.json and one data/pick6_mults/<day>_<HHMM>.csv per Pick6 board (engine/pick6_mults.py fit learns from those). Wallets are never copied: the repo is public."""
import csv, json, os, re, sys, time
OK = {"bets", "track", "promos", "grade", "dkq", "p6m"}; F = "data/app/app_export.json"
def lines(f):
    out = {}
    for l in open(f, encoding="utf-8") if f else []:
        i = l.find('{"'); l = l[i:].strip() if i >= 0 else ""
        try: x = json.loads(l)
        except ValueError: continue
        for d in x.get("docs", [x]):
            if "id" in d and isinstance(d.get("data"), dict): out[d["id"]] = d["data"]
    return out
def main():
    J = json.load(open(F)) if os.path.exists(F) else dict(docs={}); D = J["docs"]
    for a in sys.argv[1:]:
        k, f = a.split("=", 1); assert k in OK, f"{k} is not copied"
        new = lines(f)
        if f and not new and os.path.getsize(f) > 400: print(f"{k}: couldn't read {f}, kept the old copy"); continue
        if k in ("bets", "promos"):   # anything that disappears from the app stays here, so a wrong delete can be undone
            for i, x in D.get(k, {}).items():
                if i not in new: J.setdefault("gone", {}).setdefault(k, {})[i] = dict(x, gone=int(time.time()))
        D[k] = {**D.get(k, {}), **new} if k in ("track", "grade", "dkq", "p6m") else new   # history builds up even if it is cleared in the app
    s = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "", json.dumps(D)); D = json.loads(s); G = json.loads(re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "", json.dumps(J.get("gone", {})))); json.dump(dict(at=int(time.time()), docs=D, gone=G), open(F, "w"), separators=(",", ":"))
    by = {}
    for x in D.get("p6m", {}).values():
        if re.fullmatch(r"\d{4}-\d\d-\d\d", str(x.get("day"))) and re.fullmatch(r"\d{4}", str(x.get("hm"))): by.setdefault((x["day"], x["hm"]), []).extend(x.get("cards", []))
    for (day, hm), C in by.items():
        with open(f"data/pick6_mults/{day}_{hm}.csv", "w", newline="") as o:
            w = csv.writer(o); w.writerow(["player", "game", "stat", "line", "more_mult", "less_mult", "sport", "promo"])
            for c in C: w.writerow([c.get("player"), "", c.get("stat"), c.get("line"), c.get("more"), c.get("less"), c.get("sport") or "nba", bool(c.get("promo"))])
    print({k: len(v) for k, v in D.items()}, f"{len(by)} Pick6 boards")
if __name__ == "__main__": main()
