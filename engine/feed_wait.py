"""Helper for the "Prop desk live feed" task: waits for new feed files from GitHub and says what to write to the app.
    python engine/feed_wait.py start KINDS [MS]   (scores,btc,board,lines: remember what is already there; MS: anything made after that moment counts as new)
    python engine/feed_wait.py next SECONDS  -> lines "WRITE <document> <absolute file>", or "FINISHED" (the pull ended, nothing new), or "NOTHING YET"
A file is reported once."""
import json, os, subprocess, sys, time
F = dict(scores=("feed/live", "data/app/live_doc.json", "at"), btc=("feed/btck", "data/app/btck_doc.json", "at"), board=("feed/board", "data/app/board_doc.json", "built"), lines=("feed/lines", "data/app/lines_doc.json", "at")); S = ".git/feed_state.json"
WITH = dict(board=("track", "picks")); F |= dict(track=("feed/track", "data/app/track_doc.json", "at"), picks=("feed/picks", "data/app/picks_doc.json", "at"))   # these travel with new prices
def stamp(p, k):
    try: return json.load(open(p))[k]
    except Exception: return 0
if sys.argv[1] == "start":
    json.dump(dict(t=time.time(), seen={**{k: min([stamp(F[k][1], F[k][2])] + ([float(sys.argv[3]) / (1000 if F[k][2] == "built" else 1)] if len(sys.argv) > 3 else [])) for k in sys.argv[2].split(",")}, **{x: 0 for k in sys.argv[2].split(",") for x in WITH.get(k, ())}}), open(S, "w")); print("ready"); raise SystemExit
st = json.load(open(S)); end = time.time() + float(sys.argv[2]); last = 0
while True:
    subprocess.run(["git", "pull", "-q", "--rebase", "--autostash"], capture_output=True); new = [k for k in st["seen"] if stamp(F[k][1], F[k][2]) > st["seen"][k]]
    if new:
        for k in new: st["seen"][k] = stamp(F[k][1], F[k][2]); print("WRITE", F[k][0], os.path.abspath(F[k][1]))
        json.dump(st, open(S, "w")); break
    if time.time() - last > 15:
        last = time.time(); r = subprocess.run(["gh", "api", "repos/bjarthur-dev/prop-lab/actions/runs?per_page=12&event=workflow_dispatch", "--jq", '.workflow_runs[]|select(.name=="phone" or .name=="odds" or .name=="quick")|[.status,.created_at]|@tsv'], capture_output=True, text=True).stdout.split("\n")
        import datetime as dt
        A = [x.split("\t") for x in r if x]; A = [a for a in A if dt.datetime.fromisoformat(a[1].replace("Z", "+00:00")).timestamp() > st["t"] - 30]
        if A and all(a[0] == "completed" for a in A):
            subprocess.run(["git", "pull", "-q", "--rebase", "--autostash"], capture_output=True)
            if not [k for k in st["seen"] if stamp(F[k][1], F[k][2]) > st["seen"][k]]: print("FINISHED"); break
            continue
    if time.time() > end: print("NOTHING YET"); break
    time.sleep(3)
