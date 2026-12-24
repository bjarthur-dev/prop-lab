"""Daily pre-slate board -> Inbox/Claude/<date> board.md (read this first in a new chat).

    python engine/daily_board.py [YYYY-MM-DD]

Uses the latest pregame (or board) props snapshot of the day: best DK-value prop legs (boost candidates), best Pick6
sides by predicted multiplier value, the official injury report's questionable/out players with lines, and the balance.
"""
import glob, os, subprocess, sys, datetime as dt
import pandas as pd
from zoneinfo import ZoneInfo
sys.path.insert(0, "engine")
today = sys.argv[1] if len(sys.argv) > 1 else dt.datetime.now(ZoneInfo("America/New_York")).date().isoformat()
fs = sorted(glob.glob(f"data/odds/nba/{today}/pregame_*.csv")) or sorted(glob.glob(f"data/odds/nba/{today}/board_*.csv"))
out = [f"# Daily board {today}", ""]
if not fs: out.append("No NBA props snapshot today yet.")
else:
    f = fs[-1]; out.append(f"Snapshot: `{f}`\n")
    subprocess.run([sys.executable, "engine/nba/price_slate.py", f, "--pick6", f, "--csv", "/tmp/board_p6.csv"], capture_output=True)
    subprocess.run([sys.executable, "engine/nba/price_slate.py", f, "--csv", "/tmp/board_dk.csv"], capture_output=True)
    try:
        d = pd.read_csv("/tmp/board_dk.csv").dropna(subset=["dk_value"]); d = d[d.books >= 6].sort_values("dk_value", ascending=False)
        out += ["## Best DK prop legs (boost / SGPx candidates, 6+ books)", "", d.head(15)[["game", "player", "stat", "line", "side", "books", "adj_p", "dk", "dk_value"]].to_markdown(index=False), ""]
    except Exception as e: out.append(f"DK scan failed: {e}")
    try:
        from pick6_mults import scan
        R = scan(f, 0.53)
        out += ["## Pick6 sides by predicted value (fair x predicted multiplier; break-even ~0.55 for a 3-pick, ~0.50 with a promo pick)", "",
                R.head(15).to_markdown(index=False), "", "Verify every multiplier on a two-sided card before using it.", ""]
    except Exception as e: out.append(f"Pick6 scan failed: {e}")
try:
    inj = pd.read_csv("data/injuries/nba/latest.csv")
    if len(inj) and str(inj.report_et.iloc[0])[:10] == today:
        q = inj[inj.status.isin(["Questionable", "Doubtful"])]
        out += [f"## Injury report {inj.report_et.iloc[0]}: {len(q)} questionable/doubtful", "", q[["team", "player", "status", "reason"]].to_markdown(index=False), ""]
except FileNotFoundError: pass
subprocess.run([sys.executable, "engine/balance.py"], capture_output=True)
if os.path.exists("Record/Balance.md"): out += ["## Balance", ""] + open("Record/Balance.md").read().splitlines()[2:7]
os.makedirs("Inbox/Claude", exist_ok=True); path = f"Inbox/Claude/{today} board.md"
open(path, "w").write("\n".join(out) + "\n"); print(path)
