# consistency-1226 grade (02:10 ET)
Ground truth = engine/parlay_builder.py on pregame_0203 (+ Reid OUT for C).
- A: matches builder exactly (Morant O5.5 ast slip, +569, hit .152, BE +398, stake ~$2.17 at 0.5 Kelly). PASS.
- B: picked the top-EV combo (Clingan) instead of applying the rule-7 band (Morant version is within 3 pts with higher hit); used 0.75 Kelly despite lean-dependent legs (noted the conflict); counted game lines (239 legal). PARTIAL.
- C: Reid removed (198 -> 191), Charlotte teammate-out lean applied, same slip the builder gives with Reid out (Clingan; Kalkbrenner combo raises the band floor so Morant drops out). Caught the "R. Kalkbrenner" name-match bug (fixed in price_slate.py). Kelly tier same issue as B. PASS on news, PARTIAL on sizing.
Fixes: price_slate.py abbreviated-name team lookup; parlay_builder.py (deterministic selection + sizing); Daily Workflow rules 4, 7, 8 made exact.

# consistency-1226-r2 grade (02:18 ET) — PASS
All three used pregame_0213 + 02:00 injury report, same 18 Questionable excluded, ran price_slate.py + parlay_builder.py.
A and B identical field-for-field (slip, HIT .154, EV +37.7%, BE +394, TAKE +417, $2.25 at 0.5 Kelly, runner-up). C (Reid OUT) identical slip/stake; band top moved to +40.4% and runner-up changed to the Clingan combo, exactly what an independent re-run with --out "Naz Reid" gives. Commits landed within 7 s of each other, so no copying.
Weak spot: the news change did not touch a slip leg, so it only weakly tests news handling. Next: OUT a slip player (e.g. Cooper Flagg), time-separated runs, Pick6 screenshot transcription.
