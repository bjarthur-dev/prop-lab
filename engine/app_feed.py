"""The newest prices, compressed to fit the app's database, so the phone updates without reloading.  python engine/app_feed.py -> data/app/board_doc.json
Written to feed/board by the "Prop desk live feed" task."""
import base64, gzip, json
D = json.load(open("data/app/board.json")); z = base64.b64encode(gzip.compress(json.dumps(D, separators=(",", ":"), ensure_ascii=False).encode(), 9)).decode()
if len(z) > 240000: raise SystemExit("board too big for the phone feed")
json.dump(dict(built=D["built"], gz=z), open("data/app/board_doc.json", "w")); print("board_doc", len(z), "bytes, built", D["built"])
