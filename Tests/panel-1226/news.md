# NEWS review: 12/26 card v1 (checked about 13:45-14:05 ET)

Baseline: the official report at 13:30 ET (data/injuries/nba/latest.csv). I couldn't reach the NBA's own report PDFs from here (the host was blocked), so later official PDFs could not be checked directly. As of this check, nothing on the web shows a confirmed final status for any Questionable player. Every "likely plays" or "likely sits" below is a projection, not a confirmation.

**Do not use the FanDuel Research "X out December 26 2026" pages.** They were auto-generated on 12/24 at about 04:00 UTC and say Out for Poeltl, Battle, Allen and P. Williams. The official 13:30 report contradicts them for Poeltl, Battle and Allen, who are all listed Questionable.
- https://www.fanduel.com/research/nba/player-news/injuries/jakob-poeltl-out-december-26-2026-against-magic-oblique
- https://www.fanduel.com/research/nba/player-news/injuries/jamison-battle-out-december-26-2026-against-magic-ankle
- https://www.fanduel.com/research/nba/player-news/injuries/grayson-allen-out-december-26-2026-against-hawks-knee

## Questionable and Doubtful players
| Player | Status | Latest news |
|---|---|---|
| Lauri Markkanen (UTA, left calf contusion) | Q | ClutchPoints (13:19 ET) expects him to play after two days of rest. Projection only, not confirmed. Tip is 5:00 ET. https://clutchpoints.com/nba/utah-jazz/are-lauri-markkanen-jusuf-nurkic-playing-tonight-jazz-pacers-injury-report ; https://www.fantasypros.com/nba/news/629155/lauri-markkanen-calf-listed-questionable-saturday.php ; https://heavy.com/sports/nba/utah-jazz/injury-report-vs-pacers-december-26/ |
| Jusuf Nurkic (UTA, right foot injury management) | Q | Game-time decision, and "could rest" (ClutchPoints). If he sits, Jaxson Hayes is the top center (FanRecap). https://fanrecap.com/utah-jazz/jazz-could-be-forced-into-a-very-different-look-vs-pacers--KkycF |
| Jakob Poeltl (TOR, right oblique strain since 12/18) | Q | Two previews project Collin Murray-Boyles as Toronto's starting center, so they expect Poeltl to sit. Not confirmed. https://raptorsrepublic.com/2026/12/26/gameday-raptors-magic-december-26/ ; https://orlandomagicdaily.com/orlando-magic-toronto-raptors-dec-26-2026-3-keys-odds-prediction-12262026 ; https://www.tsn.ca/nba/article/raptors-c-poeltl-exits-game-with-right-oblique-strain/ |
| Jamison Battle (TOR, left ankle sprain) | Q | No update. https://www.talkbasket.net/236453-nba-injury-report-davis-markkanen-listed-saturday-december-26 |
| Grayson Allen (CHA, right knee inflammation) | Q | Game-time decision, and "some previews project him to sit" (ClutchPoints 10:50 ET). Not confirmed. Tip is 3:30 ET. https://clutchpoints.com/nba/charlotte-hornets/hornets-vs-hawks-injury-report-grayson-allen |
| Collin Gillespie (PHX, right ankle) | Q | Has missed 5 straight games. If he sits, Kennard and Goodwin get more minutes. https://rotowire.com/basketball/headlines/collin-gillespie-injury-marked-questionable-545520 ; https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-21/collin-gillespie-ankle-doubtful-vs-minnesota |
| Tobi Lawal (DAL, right ankle impingement) | Doubtful | No newer news. https://www.talkbasket.net/236453-nba-injury-report-davis-markkanen-listed-saturday-december-26 |

Other report changes since 12/24 that matter:
- **Chicago:** Patrick Williams is now Out (he was Q on ESPN). Caleb Wilson and Noa Essengue are Probable. Williams averages 6.6 points, so the usage effect is small.
- **Orlando:** Jase Richardson is Out (concussion protocol). Previews had him Q.
- **New Orleans:** Bennedict Mathurin and Karlo Matkovic are Available.

Source for older statuses: https://www.espn.com/nba/injuries

No minutes restrictions or late starter scratches were found in any of the 7 games as of this check. That is a negative finding from a thin search: same-day news is sparse 1-3 hours before tip.

## Verdicts for each leg
| Slip | Leg | Verdict | Evidence |
|---|---|---|---|
| 1 | Norman Powell (CHI) LESS 22.5 pts | NO CHANGE | Chicago's Out list is Williams and Smith, both role players. Detroit was already without Cunningham and Duren. latest.csv; ESPN |
| 1 | Danny Wolf (BKN) LESS 5.5 reb | NO CHANGE | Brooklyn's only real absence is Traore (long-term). Matkovic being Available adds a very small amount of rebounding competition, which helps LESS. latest.csv |
| 2 | Julius Randle (BKN) MORE 18.5 pts | NO CHANGE | No news. |
| 2 | Ausar Thompson (DET) LESS 12.5 pts | NO CHANGE | Cunningham and Duren have been out since 12/9 and 12/24, so the line already reflects it. Covers / ESPN |
| 2 | Miles Bridges (CHA) LESS 16.5 pts | CHANGES PROB if Allen sits (slightly worse for LESS) | With White and Knueppel out, Allen sitting moves more shots to Bridges and Miller. Allen is still Q, with "previews project sit" unconfirmed. ClutchPoints |
| 3 | Daniss Jenkins (DET) LESS 15.5 pts | NO CHANGE | Cunningham being out is priced in. |
| 3 | Day'Ron Sharpe (BKN) LESS 9.5 pts | NO CHANGE | No news. |
| 3 | Brandon Miller (CHA) LESS 3.5 ast | CHANGES PROB if Allen sits (slightly worse) | One fewer ball-handler and creator alongside White's absence. The slip locks at 15:40, so check Allen's status about 30 minutes before the 3:30 tip. |
| 4 | Trey Murphy III (NOP) MORE 16.5 pts | NO CHANGE (very slightly worse) | Mathurin being Available takes a little usage. latest.csv |
| 4 | Keaton Wagler (LAC) LESS 15.5 pts | NO CHANGE | Garland (Out since 12/24) and Beal being out are already in the line. Note for the auditor: slate1340 has teammate_out=False for Wagler even though Garland is Out. |
| 4 | Collin Murray-Boyles (TOR) LESS 6.5 reb | CHANGES PROB, worse for LESS if Poeltl sits | Previews project CMB as the starting center, with Barnes, Jackson-Davis and Poeltl all out. Starting at center raises his rebound ceiling. The line may only partly price this because Poeltl is still Q. Raptors Republic, Orlando Magic Daily |
| 5 | R.J. Barrett (TOR) LESS 19.5 pts | NO CHANGE (slightly worse if Poeltl/Battle sit) | Barnes being out is priced in. Losing Poeltl or Battle shifts a small amount of usage to him. |
| 5 | Zach Edey (MEM) LESS 7.5 reb | NO CHANGE | Quinten Post (Out since 12/24) is priced in. His November ankle soreness is old news with no follow-up. https://www.yardbarker.com/nba/articles/grizzlies_hold_off_clippers_after_edey_sits_second_half/s1_17908_44621244 |
| 5 | Isaiah Joe (DET) LESS 15.5 pts | NO CHANGE | No news. |
| 6 | Desmond Bane (ORL) MORE 19.5 pts | NO CHANGE (slightly better) | Banchero and Wagner being out is priced in. Raptors Republic expects "a lot of shots" from him. Jase Richardson being Out removes another guard. latest.csv |
| 6 | Zaccharie Risacher (ATL) LESS 12.5 pts | NO CHANGE | Atlanta's Out list (Johnson, McCollum, Wiggins and others) dates from 12/14-12/24 and is priced in. ClutchPoints |
| 6 | Kevin Huerter (DET) LESS 9.5 pts | NO CHANGE | No news. |
| SGPx 1 | Kelly Oubre Jr. (IND) UNDER 12.5 pts | NO CHANGE if Markkanen plays (projected). Slightly worse if he sits | Utah without Markkanen (and possibly Nurkic) is weaker defensively and plays at a higher pace, which pushes Indiana's scoring up. Haliburton being out is priced in. |
| SGPx 2 | Keyonte George (UTA) UNDER 7.5 ast | NO CHANGE if Markkanen plays. Riskier if Markkanen sits | George takes on even more of the ball-handling. Fewer finishers partly offsets this, but on balance it leans worse for the UNDER. A Nurkic absence alone has little effect. FanRecap |
| SGPx 3 | Nikola Vucevic (ORL) OVER 10.5 pts | NO CHANGE now. Better if Poeltl sits | Toronto's frontcourt would be Murray-Boyles and Graves, with Barnes, Jackson-Davis and Poeltl out. That is a weak interior matchup for Vucevic, who is the projected starter. Orlando Magic Daily, Raptors Republic |

No REMOVE verdicts. Every card leg is a player not on any injury list.

## Checks before placing
1. **Grayson Allen** (Hornets at Hawks, tip 3:30 ET). Affects slips 2 and 3 (Bridges, Miller). If he is Out, both LESS legs lose a little value.
2. **Markkanen and Nurkic** (Jazz decision likely around 3:30-4:30 ET). Affects SGPx legs 1 and 2. If Markkanen is Out, consider the runner-up SGPx, but note that both runners-up also use Oubre and George legs.
3. **Poeltl** (Raptors, about 5:30-6:30 ET). If Out, it helps SGPx leg 3 (Vucevic over) and hurts slip 4 (CMB LESS 6.5 rebounds).
