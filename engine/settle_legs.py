"""Settle multi-leg tickets (Pick6 entries, parlays, SGP/SGPx) leg by leg from official box scores.

usage: python engine/settle_legs.py DATE [--write]
Reads Record/bets.csv rows for DATE with an empty result whose selection lists legs joined by '+', like
  "Nikola Jokic MORE 0.5 pts + Jamal Murray LESS 24.5 pts"  or  "Max Strus U9.5 pts + Gui Santos U9.5 pts (GSW@LAC)".
Box: data/box/<sport>/DATE.csv (NBA: pts reb ast fg3m; PRA/PR/PA/RA combos supported).
A leg exactly on the line or a DNP voids that leg (Pick6 drops to the next-lower level; that payout must be confirmed
by the user, so the row is left open with a note). All legs graded -> W (stake x payout_mult - stake) or L (-stake).
--write patches the csv byte-safely (csv module; never pandas rewrite). Without it, prints the grading only.
"""
import csv, io, re, sys

STAT = {"pts": ["pts"], "points": ["pts"], "reb": ["reb"], "rebounds": ["reb"], "ast": ["ast"], "assists": ["ast"],
        "threes": ["fg3m"], "3pm": ["fg3m"], "pra": ["pts", "reb", "ast"], "pr": ["pts", "reb"], "pa": ["pts", "ast"], "ra": ["reb", "ast"]}
LEG = re.compile(r"(?P<pl>.+?)\s+(?P<sd>MORE|LESS|OVER|UNDER|O|U)\s?(?P<ln>\d+(?:\.\d+)?)\s*(?P<st>[A-Za-z0-9]+)", re.I)

def load_box(date, sport):
    try: rows = list(csv.DictReader(open(f"data/box/{sport}/{date}.csv")))
    except FileNotFoundError: return {}
    return {r["player"]: r for r in rows}

def grade_leg(leg, box):
    m = LEG.match(leg.strip())
    if not m: return None, f"unparsed '{leg.strip()}'"
    pl, sd, ln, st = m["pl"].strip(), m["sd"].upper(), float(m["ln"]), m["st"].lower()
    sfx = {"jr.", "jr", "sr.", "ii", "iii", "iv"}
    key = lambda n: (n[0].lower(), " ".join(t for t in n.lower().split()[1:] if t not in sfx) or n.lower())   # initial + surname
    hits = [v for k, v in box.items() if key(k) == key(pl)]   # box files abbreviate ("M. Brown Jr."); Wendell Carter Jr. must not match
    r = box.get(pl) or (hits[0] if len(hits) == 1 else None)
    if r is None or st not in STAT: return None, f"{pl}: no box row/stat"
    if float(r.get("min") or 0) == 0: return "V", f"{pl} DNP"
    v = sum(float(r[c]) for c in STAT[st])
    if v == ln: return "V", f"{pl} {v:g} push"
    over = sd in ("MORE", "OVER", "O")
    return ("W" if (v > ln) == over else "L"), f"{pl} {sd}{ln:g} {st}={v:g}"

def main():
    date = sys.argv[1]; write = "--write" in sys.argv
    raw = open("Record/bets.csv", newline="").read(); rows = list(csv.reader(io.StringIO(raw))); h = rows[0]; I = {k: i for i, k in enumerate(h)}
    boxes = {}; changed = 0
    for r in rows[1:]:
        if len(r) < len(h) or r[I["date"]] != date or r[I["result"]] or r[I["decision"]] not in ("bet", "placed") or "+" not in r[I["selection"]]: continue
        sport = r[I["sport"]].lower(); box = boxes.setdefault(sport, load_box(date, sport))
        if not box: print(f"#{r[0]}: no box file for {sport} {date}"); continue
        legs = re.sub(r"\([^)]*\)", "", r[I["selection"]]).split("+"); res = [grade_leg(l, box) for l in legs]
        tags = [g for g, _ in res]; info = " | ".join(t for _, t in res)
        if "L" in tags: out = "L"
        elif None in tags or "V" in tags: print(f"#{r[0]} OPEN ({info})"); continue
        else: out = "W"
        st = float(r[I["stake"]] or 0); mult = float(r[I["payout_mult"]] or 0)
        prof = st * mult - st if out == "W" else -st
        print(f"#{r[0]} {out} {prof:+.2f}  {info}")
        if write:
            r[I["result"]] = out; r[I["profit"]] = f"{prof:.2f}"
            r[I["notes"]] += f" | settle_legs {date}: {info}" + ("; Pick6 payout at listed mult, confirm on DK" if out == "W" and "pick6" in r[I["market"]].lower() else "")
            changed += 1
    if write and changed:
        o = io.StringIO(); csv.writer(o, lineterminator="\n").writerows(rows); open("Record/bets.csv", "w", newline="").write(o.getvalue())
    print(f"{changed} rows written" if write else "dry run (add --write)")

if __name__ == "__main__": main()
