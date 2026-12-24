"""Promo-rule checker: validate slips against a promo's rules BEFORE sending them to the user.

    python engine/promo_check.py slips.json      # exit 1 + list of violations if any slip breaks a rule
    python engine/promo_check.py --selftest

slips.json = {"promo": {"kind": "...", ...rule params...}, "cash": 65.18, "slips": [{"type": "SGPx", "stake": 1.01, "odds": 567,
              "legs": [{"player": "...", "team": "LAC", "game": "GSW@LAC", "stat": "points", "line": 9.5, "side": "under",
                        "odds": -105, "mult": 1.0, "p": 0.52, "promo": false, "sport": "NBA"}]}]}

Kinds and their rules (see System/Promo Rules.md for the plain-English versions and where each came from):
  sgp_boost     DK SGP/SGPx profit boost: min_legs, min_odds (American, total), max_stake, sport. SGP = one game.
                SGPx = 2+ games AND at least one game with 2+ legs (3 singles from 3 games is a regular parlay).
                NFL rush attempts can't be in an SGP/SGPx.
  parlay_boost  DK regular parlay boost: min_legs, min_odds, max_stake; no same-game legs.
  single_boost  min_odds per bet (e.g. -200 or longer), max_stake.
  bet_and_get   qualifier: stake >= min_stake, NO boost on it, its own leg/odds rules; reward token checked separately.
  kotc          King of the Court: NBA single player prop or same-player parlay, every leg -200 or longer, stake >= 5.
  pick6         any Pick6 entry: 2+ teams, one prop per player, at most one promo pick, stake <= max_stake.
  gimme_ring    Pick6 gimme night (user rule 12/16): every entry = the gimme + exactly 2 picks, $1 each,
                entries = min(10, floor(cash)); the 2 picks from different games; no other prop on the gimme player;
                picks 1x or 0.9x only (never 0.8x or >= 1.1x) and mult*p >= 0.50; each pick used once across the ring;
                no other promo (e.g. a winnings boost) stacked on a gimme entry; single sport.
"""
import json, math, sys

def dec(o): return 1 + o / 100 if o > 0 else 1 + 100 / -o

def total_odds(slip):
    if slip.get("odds") is not None: return slip["odds"]
    d = math.prod(dec(l["odds"]) for l in slip["legs"]); return round((d - 1) * 100) if d >= 2 else round(-100 / (d - 1))

def longer_or_equal(o, floor): return dec(o) >= dec(floor) - 1e-9   # "-200 or longer" / "+100 or longer"

def games(slip): 
    g = {}
    for l in slip["legs"]: g[l["game"]] = g.get(l["game"], 0) + 1
    return g

def check(spec):
    P, cash, errs = spec["promo"], spec.get("cash"), []
    k = P["kind"]
    def e(i, msg): errs.append(f"slip {i+1}: {msg}")
    seen_picks = {}
    for i, s in enumerate(spec["slips"]):
        L, st = s["legs"], s.get("stake", 0)
        if P.get("max_stake") is not None and st > P["max_stake"] + 1e-9: e(i, f"stake {st} over the promo max {P['max_stake']}")
        if P.get("min_stake") is not None and st < P["min_stake"] - 1e-9: e(i, f"stake {st} under the promo minimum {P['min_stake']}")
        if P.get("sport") and any(l.get("sport", P["sport"]) != P["sport"] for l in L): e(i, f"every leg must be {P['sport']}")
        players = [l["player"] for l in L]
        if len(set(players)) < len(players) and k not in ("kotc",): e(i, "same player twice (one prop per player)")
        g = games(s)
        if k in ("sgp_boost", "parlay_boost", "bet_and_get"):
            if len(L) < P.get("min_legs", 1): e(i, f"{len(L)} legs, promo needs {P['min_legs']}+")
            if P.get("min_odds") is not None and not longer_or_equal(total_odds(s), P["min_odds"]): e(i, f"total odds {total_odds(s):+d} shorter than {P['min_odds']:+d}")
        if k == "sgp_boost":
            t = s.get("type", "SGPx")
            if t == "SGP" and len(g) != 1: e(i, "SGP must be one game")
            if t == "SGPx" and (len(g) < 2 or max(g.values()) < 2): e(i, "not a valid SGPx: needs 2+ games with at least one same-game pair (3 legs from 3 games = regular parlay, no boost)")
            if any(l.get("sport") == "NFL" and "rush_att" in l.get("stat", "") for l in L): e(i, "NFL rush attempts can't be in an SGP/SGPx")
        if k == "parlay_boost" and max(g.values()) > 1: e(i, "regular parlay can't have two legs from the same game")
        if k == "single_boost":
            if len(L) != 1: e(i, "must be a single")
            elif not longer_or_equal(L[0]["odds"], P["min_odds"]): e(i, f"odds {L[0]['odds']:+d} shorter than {P['min_odds']:+d}")
        if k == "bet_and_get" and s.get("boosted"): e(i, "the qualifier can't carry a boost")
        if k == "kotc":
            if len({l["player"] for l in L}) != 1: e(i, "King of the Court: single player prop or same-player parlay only")
            for l in L:
                if not longer_or_equal(l["odds"], -200): e(i, f"{l['player']} leg {l['odds']:+d} shorter than -200")
            if st < 5: e(i, "King of the Court minimum is $5")
        if k in ("pick6", "gimme_ring"):
            if len({l["team"] for l in L}) < 2: e(i, "Pick6 entry needs 2+ teams")
            promos = [l for l in L if l.get("promo")]
            if len(promos) > 1: e(i, "more than one promo pick in an entry")
        if k == "gimme_ring":
            gm = [l for l in L if l.get("promo")]
            rest = [l for l in L if not l.get("promo")]
            if len(gm) != 1 or len(rest) != 2: e(i, f"gimme entry must be gimme + exactly 2 picks (has {len(gm)} gimme, {len(rest)} picks)")
            if abs(st - 1) > 1e-9: e(i, "gimme entries are $1 each")
            if s.get("boosted"): e(i, "no other promo (winnings boost etc.) on a gimme entry")
            if gm and any(l["player"] == gm[0]["player"] for l in rest): e(i, "no other prop on the gimme player")
            if len(rest) == 2 and rest[0]["game"] == rest[1]["game"]: e(i, "the 2 picks must be from different games")
            if len({l.get("sport") for l in L}) > 1: e(i, "single sport per entry")
            for l in rest:
                m = l.get("mult", 1.0)
                if m not in (1.0, 0.9): e(i, f"{l['player']} is {m}x: only 1x or 0.9x picks")
                if l.get("p") is not None and m * l["p"] < 0.50 - 1e-9: e(i, f"{l['player']} mult*p = {m*l['p']:.3f} < 0.50")
                key = (l["player"], l["stat"], l["line"], l["side"])
                if key in seen_picks: e(i, f"{l['player']} {l['stat']} already used in entry {seen_picks[key]} (each pick once)")
                seen_picks[key] = i + 1
    if k == "gimme_ring" and cash is not None:
        want = min(10, math.floor(cash))
        if len(spec["slips"]) != want: errs.append(f"ring has {len(spec['slips'])} entries; rule says min(10, floor(cash)) = {want}")
    return errs

def selftest():
    G = dict(player="Nikola Jokic", team="DEN", game="DEN@LAL", stat="points", line=0.5, side="over", promo=True, sport="NBA")
    pick = lambda n, t, g: dict(player=n, team=t, game=g, stat="points", line=10.5, side="under", mult=1.0, p=0.52, sport="NBA")
    bad2 = {"promo": {"kind": "gimme_ring"}, "cash": 65, "slips": [{"stake": 10, "boosted": True, "legs": [G, pick("A", "HOU", "HOU@PHI")]}]}
    e = check(bad2); assert any("exactly 2 picks" in x for x in e) and any("$1" in x for x in e) and any("no other promo" in x for x in e), e
    xpar = {"promo": {"kind": "sgp_boost", "min_legs": 3, "min_odds": 100, "max_stake": 20}, "slips": [{"type": "SGPx", "stake": 1, "odds": 600,
            "legs": [pick("A", "X", "G1"), pick("B", "Y", "G2"), pick("C", "Z", "G3")]}]}
    assert any("not a valid SGPx" in x for x in check(xpar))
    ok = {"promo": {"kind": "sgp_boost", "min_legs": 3, "min_odds": 100, "max_stake": 20}, "slips": [{"type": "SGPx", "stake": 1.01, "odds": 567,
          "legs": [pick("Max Strus", "LAC", "GSW@LAC"), pick("Gui Santos", "GSW", "GSW@LAC"), pick("Anthony Black", "ORL", "CHA@ORL")]}]}
    assert check(ok) == [], check(ok)
    k = {"promo": {"kind": "kotc"}, "slips": [{"stake": 5, "legs": [dict(player="Cooper Flagg", team="DAL", game="DAL@GSW", stat="rebounds", line=7.5, side="under", odds=-130)]}]}
    assert check(k) == []
    k["slips"][0]["legs"][0]["odds"] = -210; assert check(k)
    print("promo_check selftest: all rules OK")

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest(); sys.exit(0)
    errs = check(json.load(open(sys.argv[1])))
    print("\n".join(errs) if errs else "OK: every slip passes the promo rules"); sys.exit(1 if errs else 0)
