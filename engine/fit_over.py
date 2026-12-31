"""How far the app's chance for an over is off, by sport and market, from every graded pick in data/picks (pulled toward zero, so small samples barely move it).
    python engine/fit_over.py -> data/over_fix.json   (app_board.py adds it to each prop's chance). Re-fitted every Monday. Test: Record/Slip Accuracy Study.md
Picks made after a fix already include it, so each pick's own fix ("x" in the file for its date) is taken back out first."""
import glob, json, os, time
import pandas as pd
F = "data/over_fix.json"; K = 3000
def main():
    d = pd.concat([pd.read_csv(f, usecols=["date", "sport", "market", "c_at", "c_line", "c_f", "actual", "played"]) for f in glob.glob("data/picks/*.csv.gz")], ignore_index=True)
    d = d[d.actual.notna() & d.c_f.notna() & (d.played == 1) & (d.actual != d.c_line)].copy(); J = json.load(open(F)) if os.path.exists(F) else dict(log=[])
    past = J.get("log", [])
    def had(r):
        a = [x for x in past if x["at"] <= r.c_at]; return a[-1]["fix"].get(f"{r.sport}|{r.market}", 0) if a else 0
    d["e"] = (d.actual > d.c_line).astype(int) - (d.c_f - (d.apply(had, axis=1) if past else 0)); g = d.e.mean(); fix = {}
    for sp, x in d.groupby("sport"):
        b = (x.e.sum() + K * g) / (len(x) + K)
        for m, y in x.groupby("market"): fix[f"{sp}|{m}"] = round(max(-.015, min(.015, (y.e.sum() + K * b) / (len(y) + K))), 4)
        fix[f"{sp}|*"] = round(max(-.01, min(.01, b)), 4)
    now = int(time.time()); past.append(dict(at=now, n=len(d), fix=fix)); json.dump(dict(at=now, n=len(d), fix=fix, log=past[-60:]), open(F, "w"), separators=(",", ":")); print(len(d), fix)
if __name__ == "__main__": main()
