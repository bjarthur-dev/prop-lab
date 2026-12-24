"""Official NBA injury report -> data/injuries/nba/<date>/<HHMM>.csv + alerts for open bet legs.

    python engine/cloud/nba_injuries.py            # latest report for today (ET)
    python engine/cloud/nba_injuries.py --parse FILE.txt   # parser self-test on extracted text

The league posts a PDF every 15 min on game days:
  https://ak-static.cms.nba.com/referee/injury/Injury-Report_YYYY-MM-DD_HH_MMAM.pdf
Writes data/injuries/nba/latest.csv (used by pricing) and status/injury_alerts.md
(players on today's open bets listed Out/Doubtful/Questionable, or whose status changed).
"""
import datetime as dt, io, os, re, sys, urllib.request
import pandas as pd
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
BASE = "https://ak-static.cms.nba.com/referee/injury/Injury-Report_{d}_{h:02d}_{m:02d}{ap}.pdf"
TEAMS = ["Atlanta Hawks","Boston Celtics","Brooklyn Nets","Charlotte Hornets","Chicago Bulls","Cleveland Cavaliers","Dallas Mavericks",
 "Denver Nuggets","Detroit Pistons","Golden State Warriors","Houston Rockets","Indiana Pacers","LA Clippers","Los Angeles Clippers",
 "Los Angeles Lakers","Memphis Grizzlies","Miami Heat","Milwaukee Bucks","Minnesota Timberwolves","New Orleans Pelicans","New York Knicks",
 "Oklahoma City Thunder","Orlando Magic","Philadelphia 76ers","Phoenix Suns","Portland Trail Blazers","Sacramento Kings","San Antonio Spurs",
 "Toronto Raptors","Utah Jazz","Washington Wizards"]
STATUS = r"(Out|Questionable|Doubtful|Probable|Available)"
NAME = r"([A-Z][A-Za-z'\.\- ]*?,[A-Z][A-Za-z'\.\- ]*?)"           # "Diabate,Moussa", "UdehJr.,Ernest", "Gilgeous-Alexander,Shai"
ROW = re.compile(r"^" + NAME + r"\s+" + STATUS + r"\b\s*(.*)$")
MATCHUP = re.compile(r"\b([A-Z]{2,3}@[A-Z]{2,3})\b")
SQ = {t.replace(" ", ""): t for t in TEAMS}                           # the PDF text drops spaces: "CharlotteHornets"

def key(n): return re.sub(r"[^a-z]", "", str(n).lower().replace("jr.", "").replace("iii", "").replace("ii", ""))

def roster():
    """normalized 'firstlast' -> real name, from our box scores and odds files (resolves 'JonesGarcia' etc.)"""
    import glob
    names = set()
    for f in sorted(glob.glob("data/box/nba/2026-*.csv"))[-40:]:
        try: names |= set(pd.read_csv(f, usecols=["player"]).player.dropna())
        except Exception: pass
    for f in sorted(glob.glob("data/odds/nba/*/pregame_*.csv"))[-6:]:
        try: names |= set(pd.read_csv(f, usecols=["player"]).player.dropna())
        except Exception: pass
    return {key(n): n for n in names}

def flip(n, R={}):
    last, first = [x.strip() for x in n.split(",", 1)]
    suf = ""
    for sfx in ("Jr.", "Sr.", "III", "II", "IV"):
        if last.endswith(sfx) and len(last) > len(sfx): last, suf = last[: -len(sfx)], " " + sfx
    guess = f"{first} {last}{suf}"
    return R.get(key(first + last + suf), guess)

def parse(text):
    R = roster()
    rows, team, matchup = [], None, None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("Injury Report:") or line.startswith("Page") or line.startswith("GameDate"): continue
        mm = MATCHUP.search(line)
        if mm: matchup = mm.group(1); line = line[mm.end():].strip()
        for sq in sorted(SQ, key=len, reverse=True):
            if line.startswith(sq) or line.startswith(SQ[sq]):
                team = SQ[sq]; line = line[len(sq) if line.startswith(sq) else len(SQ[sq]):].strip(); break
        m = ROW.match(line)
        if m:
            rows.append(dict(matchup=matchup, team=team, player=flip(m.group(1), R), status=m.group(2), reason=m.group(3).strip()))
    return pd.DataFrame(rows, columns=["matchup", "team", "player", "status", "reason"])

def fetch_latest(now):
    t = now.replace(minute=now.minute - now.minute % 15, second=0, microsecond=0)
    for _ in range(48):   # look back up to 12 h
        h12 = t.hour % 12 or 12; ap = "AM" if t.hour < 12 else "PM"
        url = BASE.format(d=t.date().isoformat(), h=h12, m=t.minute, ap=ap)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "prop-lab"}), timeout=20) as r:
                if r.status == 200: return t, url, r.read()
        except Exception: pass
        t -= dt.timedelta(minutes=15)
    return None, None, None

def pdf_text(data):
    import pdfplumber
    with pdfplumber.open(io.BytesIO(data)) as pdf:
        return "\n".join((p.extract_text() or "") for p in pdf.pages)

def open_bet_text(today):
    try:
        b = pd.read_csv("Record/bets.csv")
        b = b[(b["date"].astype(str) == today) & (b["result"].isna())]
        return {int(r.id): f"{r.player} | {r.selection}" for r in b.itertuples()}
    except Exception: return {}

def norm(s): return key(s)

def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--parse":
        df = parse(open(sys.argv[2]).read()); print(df.to_string(index=False)); return
    now = dt.datetime.now(ET); today = now.date().isoformat()
    t, url, data = fetch_latest(now)
    if data is None: print("::warning::no NBA injury report found in the last 12 h"); return
    txt = pdf_text(data)
    d0 = f"data/injuries/nba/{t.date().isoformat()}"; os.makedirs(d0, exist_ok=True)
    open(f"{d0}/{t:%H%M}.txt", "w").write(txt)   # raw text kept for parser checks
    df = parse(txt); df.insert(0, "report_et", t.isoformat(timespec="minutes"))
    d = f"data/injuries/nba/{t.date().isoformat()}"; os.makedirs(d, exist_ok=True)
    path = f"{d}/{t:%H%M}.csv"
    prev = sorted(f for f in os.listdir(d) if f.endswith(".csv") and f != os.path.basename(path))
    old = pd.read_csv(f"{d}/{prev[-1]}") if prev else pd.DataFrame(columns=df.columns)
    df.to_csv(path, index=False); df.to_csv("data/injuries/nba/latest.csv", index=False)
    print(f"::notice::injury report {t:%I:%M %p} ET: {len(df)} rows ({url})")
    oldst = dict(zip(old.player, old.status)) if len(old) else {}
    bets = open_bet_text(today); alerts = []
    for r in df.itertuples():
        hits = [i for i, txt in bets.items() if norm(r.player) and norm(r.player) in norm(txt)]
        changed = oldst.get(r.player) not in (None, r.status)
        if hits and (r.status in ("Out", "Doubtful", "Questionable") or changed):
            alerts.append(f"| {r.player} | {r.team} | {oldst.get(r.player, '-')} -> {r.status} | {r.reason} | {', '.join('#'+str(i) for i in hits)} |")
            print(f"::warning::INJURY {r.player} {r.status} ({r.reason}) on bet {hits}")
    os.makedirs("status", exist_ok=True)
    with open("status/injury_alerts.md", "w") as f:
        f.write(f"# Injury alerts for open bets\n\nReport: {t:%Y-%m-%d %I:%M %p} ET ({url})\n\n")
        f.write("| Player | Team | Status | Reason | Bets |\n|---|---|---|---|---|\n" + ("\n".join(alerts) if alerts else "| none | | | | |") + "\n")

if __name__ == "__main__": main()
