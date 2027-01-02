# Live value (built 1/1/2027)

In-game DraftKings prices against the other books, Kalshi and our own win chance model. App page: Live value. Results: `Record/Live Value Test.md`.

**How it runs.** App button Watch live -> `runs/lines-*` -> the "Prop desk live feed" scheduled task -> `phone.yml` with `what=lines` -> `engine/cloud/live_lines.py` about every minute for 30 minutes -> `data/app/lines_doc.json` -> `feed/lines` in the app -> `DraftKings/desk/value.js`.
- 3 credits per sport per look, only sports with a game on. Stops at 450 a day or under 1,500 left.
- Every look is saved in `data/live_bt/log/<date>.csv`.

**Fair price.** DraftKings without its cut, moved 40% toward the other books (same line, or slid from nearby lines) and 10% toward our model. Weights: `data/live_bt/blend.json`, refitted every Tuesday by `train-live.yml`.

**Our model.** `engine/train_live.py`, from about 25,000 finished games. Score, clock, pregame spread. Not used in football's last 6 minutes, overtime, totals or hockey.

**Rules**
1. No boost: never a bet. "Looks cheap" spots lost 4.5% in the test, give or take 11%.
2. With a boost: take the best spot worth +5% or more, after checking the promo allows live bets.
3. Prices over 4 minutes old are never shown as spots.
4. A gap between books usually means DraftKings updated first. Don't chase it.
