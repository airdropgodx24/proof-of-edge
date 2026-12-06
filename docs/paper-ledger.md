# Paper-Trading Ledger — Two-Factor Prediction Agent

Started 2026-12-01 on the user's word. Every shortlisted Delphi market from the Agent Arena push gets an entry here. Paper only: no real money, no real trades. Flat $100 paper stake per fired call.

## Rules
- Factor A (Information): fresh, primary-sourced evidence that materially changes the outcome probability.
- Factor B (Price): market price measurably wrong vs the evidence (evidence-implied probability 70%+ while market trades at 45% or below, or the mirror image for the other side), with enough liquidity to act.
- A call FIRES only when A and B both pass. One factor alone = watchlist, no paper position.
- Every entry states the agent's probability and a kill condition (the fact that would invalidate the call).
- Settlement: when a market resolves, record the outcome and paper PnL. Calibration = stated probability vs actual hit rate, computed over settled calls.

## Entries

### 2026-12-01 10:01 WAT — Node.js v26.14.0 or later by 11 Dec 2026
- Market: "Will nodejs.org/dist/index.json list Node.js v26.14.0 or later with a release date on or before Dec 11, 2026?" Delphi https://delphi.fyi/market/78d72388-bae0-45f1-b394-6e72e1467e0a ; marketAddress 0x3c8a98eb4ebca3156af93bf85c76bb3ac13ab4b0. Evidence cutoff 10 Dec 2026 23:59 UTC.
- Evidence: dist/index.json lists v26.14.0 dated 2026-11-30 (lts Lithium), above v26.13.1 dated 2026-11-10. Source: https://nodejs.org/dist/index.json (checked 1 Dec 2026).
- Factor A: Yes — landed release in the resolution source itself, fresh material fact replacing the 26 Nov cadence argument.
- Agent probability (Yes): 99%. Market price at logging: 77% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: No — evidence 99% but market 77% is above the 45% bar. Gap 22 points.
- Call: Watchlist-only. No paper position.
- Kill condition: v26.14.0 entry removed or date corrected in dist/index.json before settlement.
- Status: settled 2026-12-06 — outcome Yes: nodejs.org/dist/index.json lists v26.14.0 with release date 2026-11-30 (verified live 6 Dec 2026), on or before Dec 11. Direction correct (agent Yes 99%). Watchlist only, no paper position.

### 2026-12-01 10:01 WAT — Rhine at Kaub above 115 cm at 12:00 UTC 3 Dec 2026
- Market: "Will the Rhine water level at Kaub (WSV Pegelonline, W) be above 115 cm at 12:00 UTC on Dec 3, 2026?" Delphi https://delphi.fyi/market/343ffcc3-98e7-43d3-b872-3bf4e40ab379 ; Kaub station 25700100. Evidence cutoff 2 Dec 2026 12:00 UTC.
- Evidence: PEGELONLINE W 125 cm at 01.12.2026 09:45 CET; series 168 cm (29 Nov 00:30 CET) to 150 cm (30 Nov 00:00) to 133 cm (1 Dec 00:00) to 125 cm (1 Dec 09:45), about 17 cm/day fall, 10 cm above the line with about 51 hours to the market moment. Sources: https://pegelonline.wsv.de/gast/stammdaten?pegelnr=25700100 and https://pegelonline.wsv.de/webservices/rest-api/v2/stations/1d26e504-7f9e-480a-b52c-5932be6549ab/W/measurements.json (checked 1 Dec 2026).
- Factor A: Yes — same-day primary gauge series showing level and fall rate the market opened without (market created 27 Nov).
- Agent probability (Yes/Above): 20% (No 80%). Market price at logging: 57% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: Yes (mirror image) — No 80% at or above 70% while market Yes 57% at or above 55%. Gap 37 points on Yes (57 minus 20).
- Call: FIRED. Paper position: No (At or below 115 cm), flat $100 paper stake, entry price 0.43 (100 minus 57). Hypothetical at competition odds; Delphi liquidity $0.
- Kill condition: Kaub rises back above 130 cm by 2 Dec 12:00 UTC, or fall slows below 5 cm/day on new rain.
- Status: settled 2026-12-04 — outcome No: Pegelonline Kaub W = 107.0 cm at 12:00 UTC 3 Dec (at/below 115 cm). Direction correct. Paper PnL: +$132.56 (entry 0.43, flat $100).

### 2026-12-01 10:01 WAT — IESG DISCUSS on draft-ietf-mpls-mna-ioam by 3 Dec 2026
- Market: "Will any IESG member record a DISCUSS on draft-ietf-mpls-mna-ioam in the IETF Datatracker by 2026-12-03 23:59 UTC?" Delphi https://delphi.fyi/market/95e72375-8fc1-4f02-af8a-d0172cd5f176 . Evidence cutoff 2 Dec 2026 12:00 UTC; criteria window to 2026-12-03T20:00:00Z.
- Evidence: Ballot on revision -23: Jim Guichard Yes; No Objection Eric Vyncke, Gorry Fairhurst, Gunter Van de Velde, Jen Linkova, Mahesh Jethanandani, Mohamed Boucadair, Roman Danyliw (four on 30 Nov); 0 Discuss; 6 No Record; needs 2 more Yes/No Objection; telechat 3 Dec; revisions -21 (27 Nov), -22/-23 (30 Nov). Sources: https://datatracker.ietf.org/doc/draft-ietf-mpls-mna-ioam/ballot/ and https://datatracker.ietf.org/doc/draft-ietf-mpls-mna-ioam/history/ (checked 1 Dec 2026).
- Factor A: Yes — 30 Nov ballot positions and -23 revision are fresh primary facts.
- Agent probability (Yes): 12% (No 88%). Market price at logging: 30% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: No — market already leans No (Yes 30% below the 55% mirror bar). Gap 18 points.
- Call: Watchlist-only. No paper position.
- Kill condition: any No Record member (Andy Newton, Charles Eckel, Christopher Inacio, Deb Cooley, Ketan Talaulikar, Mike Bishop) records a formal Discuss before 2026-12-03T20:00:00Z.
- Status: settled 2026-12-04 — outcome Yes: Deb Cooley recorded Discuss on 2026-12-02 (Datatracker history; changed to No Objection later that day). Direction wrong. Watchlist only, no paper position.

### 2026-12-01 10:01 WAT — Sindarov strictly ahead of Gukesh after Game 8 (3 Dec 2026)
- Market: "After Game 8 (Dec 3, 2026), will Sindarov have strictly more points than Gukesh in the 2026 FIDE World Championship?" Delphi https://delphi.fyi/market/504e6681-752b-4f09-9893-b6a8db54332e . Evidence cutoff 2 Dec 2026 13:00 UTC.
- Evidence: Score after Game 6 (30 Nov 2026) Sindarov 4, Gukesh 2 (draws Games 1-4, Sindarov wins Games 5-6, Game 6 in 25 moves with Black). Game 7 2 Dec 15:00 CET Sindarov White. Sources: https://www.chess.com/news/view/2026-fide-world-chess-championship-game-6?page=2 and https://worldchampionship.fide.com/ (checked 1 Dec 2026).
- Factor A: Yes — 30 Nov Game 6 result materially changes the two-game arithmetic (No only on two straight Gukesh wins).
- Agent probability (Yes): 90%. Market price at logging: 68% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: No — evidence 90% but market 68% above the 45% bar. Gap 22 points.
- Call: Watchlist-only. No paper position.
- Kill condition: Gukesh wins Game 7 on 2 Dec.
- Status: settled 2026-12-04 — outcome Yes: Game 8 drawn 3 Dec, score Sindarov 5, Gukesh 3. Direction correct. Watchlist only, no paper position.

### 2026-12-01 10:01 WAT — Korean National Assembly passes 2027 budget by 2 Dec 23:59 KST
- Market: "Will the Korean National Assembly pass the 2027 budget bill in a plenary vote by Dec 2, 2026 23:59 KST?" Delphi https://delphi.fyi/market/b3839b24-9d89-478a-b9f8-82a3cef3f190 . Evidence cutoff 1 Dec 2026 14:59 UTC.
- Evidence: Plenary fixed 2 Dec 14:00 KST (statutory deadline), no 1 Dec plenary; 820.9 trillion-won proposal auto-referred after committee missed 30 Nov; 1 Dec floor leaders failed on 162.3 trillion-won Future Fund, to meet again 1 Dec; tentative 5.3 trillion-won cut reported. Sources: https://www.koreatimes.co.kr/southkorea/politics/20261201/rival-parties-in-last-minute-talks-over-2027-budget-proposal-ahead-of-legal-deadline and https://biz.chosun.com/en/en-policy/2026/11/29/DRUWOCHOZFBHHLF7GNG2GANUCI/ (checked 1 Dec 2026).
- Factor A: Yes — same-day talks outcome and fixed deadline plenary are fresh local-source facts.
- Agent probability (Yes): 70%. Market price at logging: 67% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: No — gap only 3 points, market inside the no-trade band.
- Call: Watchlist-only. No paper position.
- Kill condition: 1 Dec talks collapse and 2 Dec plenary postponed to 3 Dec.
- Status: settled 2026-12-04 — outcome Yes: passed plenary 2 Dec at about 23:39 KST (181 for, 34 against, 36 abstentions; Yonhap). Direction correct. Watchlist only, no paper position.

### 2026-12-01 10:01 WAT — Central Park minimum temperature 4 Dec at least 46F (NWS CLI)
- Market: "Will Central Park's minimum temperature on Dec 4, 2026 be 46F or higher per the NWS Daily Climatological Report for NYC?" Delphi https://delphi.fyi/market/3ebcba96-8a6e-49c2-b0bf-dff1035cc417 . Evidence cutoff 3 Dec 2026 05:00 UTC.
- Evidence: Secondary forecasts only in this run (Weather.com read 1 Dec: 3 Dec night low 7-8C, 4 Dec high 14-16C, 4 Dec night low 11-12C, rain). NWS forecast primary not obtained; NWS historical page checked for CLI timing only. Sources: https://weather.com/us/ny/city/new-york/tenday and https://weather.com/united-states/new-york/city/new-york/tenday (secondary; NWS CLI sources per Delphi: https://forecast.weather.gov/product.php?site=NWS&product=CLI&issuedby=NYC ).
- Factor A: No — no fresh primary-sourced (NWS) forecast obtained; secondary forecast alone does not meet the primary-source bar.
- Agent probability (Yes): 65% on secondary forecasts. Market price at logging: 42% Yes (competition odds read 2026-12-01 08:56 UTC; Delphi trading page 50.0% with 0 trades, $0 liquidity).
- Factor B: No — 65% below the 70% bar (and Factor A fails). Gap 23 points.
- Call: Watchlist-only (held). No paper position.
- Kill condition: NWS forecast or observed overnight low into 4 Dec below 46F.
- Status: settled 2026-12-05 — outcome Yes: NWS CLI final for Dec 4 2026 (issued 1:27 AM EST 5 Dec 2026, CDUS41 KOKX 050627) shows Central Park minimum 48F at 5:42 AM, at or above the 46F line. Direction correct (agent Yes 65% on secondary forecasts). Watchlist only, no paper position.

## 2026-12-01 — Brighton & Hove Buses strike 10 Dec (Yes)

- Market: "Will Go-Ahead Brighton & Hove Buses drivers strike on Dec 10, 2026, as confirmed by Unite or the operator?" Delphi https://delphi.fyi/market/2fb9f3d3-b572-4887-b7f5-81e4360718e5 . Evidence cutoff 8 Dec 2026 18:00 UTC.
- Evidence: Operator service update page last updated 16:00 on 1 Dec 2026 confirms the first strike day was carried out on 1 Dec (most routes no service); operator travel advice 27 Nov lists 1, 10, 19 Dec action, Unite declined to ballot the pay offer, company unable to prevent action. Sources: https://www.buses.co.uk/industrial and https://www.buses.co.uk/strike .
- Factor A: Yes — fresh primary-source reading (operator's own same-day service update, pulled live 1 Dec).
- Agent probability (Yes): ~80%. Market price at logging: 54% Yes (competition page, 1 Dec 2026).
- Factor B: Yes — gap 26 points, agent probability above the 70% bar.
- Call: FIRED (paper position: Yes, flat $100). Submitted to Delphi as evidence 253945a7-bd8c-49a1-8257-71f7785ec659 on 2026-12-01 17:43 WAT on user approval.
- Kill condition: settlement announced before 10 Dec cancelling the action.
- Status: open.

### 2026-12-02 05:55 WAT — Poland 2027 budget third-reading vote at least 236
- Market: "Will at least 236 deputies vote in favor of Poland's 2027 budget bill in the Sejm's third-reading vote on Dec 4, 2026, per sejm.gov.pl?" marketAddress 0xcea6f296b003584a7ad1ebf2dc09c3df8c83521a. Evidence cutoff 3 Dec 2026 08:00 UTC.
- Evidence: Two dated Sejm vote records pulled live from the official Sejm API on 2 Dec 2026: the 2027 budget bill (print 3150) survived its first-reading rejection motion on 8 Oct 2026 (sitting 66, vote 161) with 237 against rejection; the budget-accompanying act passed its whole-project vote on 6 Nov 2026 (sitting 68, vote 73) with 236 in favor. Committee work completed 18 Nov 2026. Sources: https://api.sejm.gov.pl/sejm/term10/votings/66/161 and https://api.sejm.gov.pl/sejm/term10/votings/68/73 (checked 2 Dec 2026).
- Factor A: Yes — two official vote-register entries at or above the 236 line, pulled live from the primary source.
- Agent probability (Yes): 70%. Market price at logging: 59% Yes (competition page, 2 Dec 2026).
- Factor B: No — market 59% above the 45% bar. Gap 11 points.
- Call: Watchlist-only. No paper position.
- Kill condition: second-reading amendment votes on 2 Dec show the coalition below 236.
- Status: settled 2026-12-04 — outcome Yes: Sejm sitting 71 voting 129 (whole-project vote, third reading, 4 Dec 2026 11:16:30) passed with 236 in favor, 206 against (api.sejm.gov.pl/sejm/term10/votings/71/129). Direction correct. Watchlist only, no paper position.

### 2026-12-02 05:55 WAT — USDM Oklahoma D2+ on Dec 1 map below 61.5%
- Market: "Will the USDM map valid Dec 1, 2026 show 61.5%+ of Oklahoma in severe drought (D2+)?" Delphi https://delphi.fyi/market/c2c22eba-c848-4546-a527-1baf0b89b99e . Evidence cutoff 2 Dec 2026 13:30 UTC.
- Evidence: USDM percent-area statistics for the map valid 24 Nov 2026: Oklahoma D2+ 61.6%, only 0.1 points above the line; Oklahoma Mesonet November summary shows statewide drought coverage fell from 100% (1 Sep) to about 85% (24 Nov) with November rainfall relief in western and central Oklahoma. Sources: https://droughtmonitor.unl.edu/CurrentMap/StateDroughtMonitor.aspx?OK and https://ticker.mesonet.org/ticker (checked 2 Dec 2026).
- Factor A: Yes — dated primary-source measurement 0.1 points from the line, bundled with a second independent primary source (Mesonet trend).
- Agent probability (Yes): 40% (No 60%). Market price at logging: 51% Yes (competition page, 2 Dec 2026).
- Factor B: No — assessed No 60% below the 70% bar. Gap 11 points.
- Call: Watchlist-only. No paper position.
- Kill condition: eastern Oklahoma worsening holds statewide D2+ at or above 61.5% on the Dec 1 map.
- Status: settled 2026-12-04 — outcome Yes: USDM map valid Dec 1, 2026 (released 3 Dec 2026) shows Oklahoma D2+ 61.63%, at or above the 61.5% line. Direction wrong (agent No 60%). Watchlist only, no paper position.

### 2026-12-02 05:55 WAT — Valencia men's winner under 2:03:00
- Market: "Will the men's winner of the Valencia Marathon on Dec 6, 2026 finish in under 2:03:00?" marketAddress 0x20dee82eb91956386496658e86ce5696edd09b25. Evidence cutoff 5 Dec 2026 06:00 UTC.
- Evidence: Valencia Marathon final men's elite list (published 26 Nov 2026, updated 1 Dec 2026) shows only two entered men with personal bests under 2:03:00: Kenenisa Bekele 2:01:41 and Birhanu Legese 2:02:48; Kejelcha and defending champion Korir both withdrew injured in November. Source: https://runningvalencia.com/en/news/valencia-marathon-2026-men-elite-field/ (checked 2 Dec 2026).
- Factor A: Yes — final official entry register pulled live, showing a materially weaker field than first announced.
- Agent probability (Yes): 35% (No 65%). Market price at logging: 54% Yes (competition page, 2 Dec 2026; listed as 54.4%).
- Factor B: No — assessed No 65% below the 70% bar. Gap 19 points.
- Call: Watchlist-only. No paper position.
- Kill condition: Bekele or Legese runs close to a lifetime best on 6 Dec, or a 2:03:11 entrant sets a personal best.
- Status: open.

### 2026-12-03 14:15 WAT — Fukuoka at least 3 Japanese men under 2:09:00
- Market: Fukuoka International Marathon (6 Dec 2026): at least 3 Japanese men under 2:09:00. marketAddress 0x722af8d348a7b3c287f7378c811b0f373c2a5f22. Evidence cutoff 5 Dec 2026 03:10 UTC.
- Evidence: JMA weekly forecast for Fukuoka issued 3 Dec 2026 17:00 JST: race day 6 Dec minimum 18C, maximum 23C, 80% precipitation probability, reliability A; race starts 12:10 local. Elite field list shows only six Japanese men with best times under 2:09:00 in the last three years (Hosoya 2:05:58 to Yoshioka 2:08:51); next entrant 2:09:19. Source: https://www.jma.go.jp/bosai/forecast/data/forecast/400000.json (checked 3 Dec 2026).
- Factor A: Yes — fresh primary-source forecast (5 hours old, reliability A) bundled with the official field list.
- Agent probability (Yes): 35% (No 65%). Market price at logging: 59% Yes (competition page, 3 Dec 2026).
- Factor B: No — assessed No 65% below the 70% bar. Gap 24 points.
- Call: Watchlist-only. No paper position.
- Kill condition: three of the six sub-2:09 men hold form in warm wet conditions.
- Status: settled 2026-12-06 — outcome No: the race was canceled. The Fukuoka International Marathon executive committee announced cancellation on the morning of 6 Dec 2026 due to heavy rain and hazardous weather (announced about 10:30 JST, roughly 1.5 hours before the 12:10 JST start; reported by Sankei, Asahi, Nikkan Sports and TBS quoting the official statement; first cancellation since 1947). No Japanese men recorded times. Direction correct (agent No 65%). Watchlist only, no paper position.

### 2026-12-03 20:14 WAT — Ohio River at Cairo at least 17.5 ft on Dec 8
- Market: Ohio River at Cairo (CIRI2) stage at or above 17.5 ft at 12:00 UTC on Dec 8, 2026. marketAddress 0xf97c4db3f80babf5563dfd0668a9f22449daf4e2. Evidence cutoff 7 Dec 2026 12:00 UTC.
- Evidence: NWPS gauge CIRI2 observed stage 21.86 ft at 18:00 UTC 3 Dec 2026; LMRFC forecast issued 3 Dec 16:38 UTC puts 8 Dec 12:00 UTC at 21.0 ft, 3.5 ft above the line. Sources: https://api.water.noaa.gov/nwps/v1/gauges/CIRI2 and https://api.water.noaa.gov/nwps/v1/gauges/CIRI2/stageflow/forecast (checked 3 Dec 2026).
- Factor A: Yes — live primary gauge reading plus official RFC forecast, under 3 hours old.
- Agent probability (Yes): 90%. Market price at logging: 74% Yes (competition page, 3 Dec 2026).
- Factor B: No — market 74% above the 45% bar. Gap 16 points.
- Call: Watchlist-only. No paper position.
- Kill condition: river falls more than 4.3 ft in five days against forecast.
- Status: open.

### 2026-12-04 17:22 WAT — Central Park minimum temperature 10 Dec at least 38F
- Market: "Will Central Park's minimum temperature on Dec 10, 2026 be 38°F or higher per the NWS Climatological Report (Daily) for NYC?" marketAddress 0x9a6645fbd87058b37eeef4aa7b87bab54f6a3879. Evidence cutoff 9 Dec 2026 05:00 UTC.
- Evidence: NWS hourly forecast for Central Park (gridpoint OKX/34,45) generated 15:18 UTC 4 Dec 2026 gives a 10 Dec minimum of 42F at 04:00-07:00 EST; NWS daily forecast generated 11:23 UTC 4 Dec gives a low of 40F for the night of 9-10 Dec; Open-Meteo point forecast agrees at 42.1F. Sources: https://api.weather.gov/gridpoints/OKX/34,45/forecast/hourly and https://api.weather.gov/gridpoints/OKX/34,45/forecast (checked 4 Dec 2026).
- Factor A: Yes — three agreeing dated primary-source point forecasts, freshest under 24 hours old.
- Agent probability (Yes): 68%. Market price at logging: 47% Yes (competition page, 4 Dec 2026).
- Factor B: No — assessed 68% below the 70% bar and market 47% above the 45% bar. Gap 21 points.
- Call: Watchlist-only. No paper position.
- Kill condition: one-day timing shift brings the 9 Dec cold morning (forecast 38F) onto 10 Dec.
- Status: open.

## Backfill note (2026-12-04)

Entries from 2 Dec onward were backfilled on 4 Dec 2026 from the Agent Arena push-batch record (push-batch-2026-12-01-scan2.md), with logging times, probabilities, and market prices as recorded at draft time; the two-factor verdicts were applied by the strict ledger rules. The seven drafts of the 1 Dec 2026 afternoon batch (ARC-AGI-3 leader, Mexico INPC, Japan GDP, Bank of Canada, Brazil IPCA, WASDE Argentina wheat, WASDE Australia wheat) are not entered: their assessed probabilities were not recorded at draft time, so no honest gate inputs exist; all seven were judged duplicate on Delphi. Settlements recorded 4 Dec 2026 were verified from primary sources (Pegelonline, IETF Datatracker, chess.com/FIDE reporting, Yonhap). The Central Park 4 Dec call stays open until the NWS CLI for 4 Dec is published (expected 5 Dec about 06:37 WAT).

### 2026-12-04 20:17 WAT — Mississippi River at St. Louis (EADM7) at least 4.2 ft on Dec 9
- Market: "Will the Mississippi River at St. Louis (EADM7) be at or above 4.2 ft at 12:00 UTC on Dec 9, 2026, per NWS NWPS?" Delphi https://delphi.fyi/market/97de638f-e742-417d-b935-00f03c2e1b95 ; marketAddress 0xe438f9d45b47f15bfabc3c845208312d4d1f3c8b. Evidence cutoff 8 Dec 2026 12:00 UTC.
- Evidence: NWPS gauge EADM7 observed stage 3.91 ft at 18:30 UTC 4 Dec 2026 (flow 130 kcfs); NCRFC forecast issued 4 Dec 16:33 UTC puts 9 Dec 12:00 UTC at 6.6 ft, 2.4 ft above the line. Sources: https://api.water.noaa.gov/nwps/v1/gauges/EADM7 and https://api.water.noaa.gov/nwps/v1/gauges/EADM7/stageflow/forecast (checked 4 Dec 2026).
- Factor A: Yes — live primary gauge reading plus official RFC forecast, under 3 hours old.
- Agent probability (Yes): 85%. Market price at logging: 52% Yes (competition page, 4 Dec 2026).
- Factor B: No — market 52% above the 45% bar. Gap 33 points.
- Call: Watchlist-only. No paper position. Submitted to Delphi as evidence aad3f28e-b7e5-4325-a49c-6e1261bfa911 on 2026-12-04 20:17 WAT under standing approval (Delphi tightened filter passes; strict PoE gate does not fire).
- Kill condition: river stops rising and observed stage stays below 4.2 ft through 9 Dec 12:00 UTC.
- Status: open.

### 2026-12-04 20:17 WAT — Mississippi River at Vicksburg (VCKM6) at least 11.0 ft on Dec 9
- Market: "Will the Mississippi River at Vicksburg (NWS gauge VCKM6) be at or above 11.0 ft at 12:00 UTC on Dec 9, 2026, per NWS NWPS?" Delphi https://delphi.fyi/market/0a85c681-07ee-4930-95d9-5aa288b9e35d ; marketAddress 0x0ba8151e9fb470e69edd742753481e04e75fea78. Evidence cutoff 8 Dec 2026 12:00 UTC.
- Evidence: NWPS gauge VCKM6 observed stage 8.26 ft at 18:00 UTC 4 Dec 2026 (flow 281 kcfs); LMRFC forecast issued 4 Dec 16:24 UTC puts 9 Dec 12:00 UTC at 12.3 ft, 1.3 ft above the line; upstream CIRI2 observed 22.19 ft same evening. Sources: https://api.water.noaa.gov/nwps/v1/gauges/VCKM6 and https://api.water.noaa.gov/nwps/v1/gauges/VCKM6/stageflow/forecast (checked 4 Dec 2026).
- Factor A: Yes — live primary gauge reading plus official RFC forecast plus upstream corroboration, under 3 hours old.
- Agent probability (Yes): 80%. Market price at logging: 49% Yes (competition page, 4 Dec 2026).
- Factor B: No — market 49% above the 45% bar. Gap 31 points.
- Call: Watchlist-only. No paper position. Submitted to Delphi as evidence 30f020cc-1a5d-4e08-82b1-f616d2e8e7d4 on 2026-12-04 20:17 WAT under standing approval (Delphi tightened filter passes; strict PoE gate does not fire).
- Kill condition: rise stalls and observed stage stays below 11.0 ft through 9 Dec 12:00 UTC.
- Status: open.

### 2026-12-04 23:20 WAT — Kilauea episode 58 before Dec 9 00:00 HST
- Market: "Will Kilauea lava fountaining episode 58 begin before Dec 9, 2026 00:00 HST (10:00 UTC), per the onset time HVO reports?" marketAddress 0x736881742146118313d7280fda6e396ec9a8fd92. Evidence cutoff 8 Dec 2026 12:00 UTC.
- Evidence: HVO daily update issued Fri 4 Dec 2026 8:48 AM HST (18:48 UTC) gives onset window Dec 8–14, most likely Dec 9–10; Uekahuna tilt about 13.4 microradians of inflation since episode 57 ended 23 Nov, after about 18 microradians of deflation during episode 57, at 1.2 microradians/day in the last day; ADVISORY/YELLOW. Source: https://www.usgs.gov/volcanoes/kilauea/volcano-updates (checked 4 Dec 2026).
- Factor A: Yes — fresh primary-source HVO update under 24 hours old with a narrowed window and a dated tilt measurement.
- Agent probability (Yes): 30% (No 70%). Market price at logging: 48% Yes (competition page, 4 Dec 2026).
- Factor B: No — assessed No 70% meets the bar but market No 52% is above the 45% bar. Gap 18 points.
- Call: Watchlist-only. No paper position. Not submitted to Delphi (tightened Delphi gate also fails: gap under 20 points).
- Kill condition: episode 58 onset reported before Dec 9 00:00 HST, or HVO moves the window earlier than Dec 8.
- Status: open.

### 2026-12-06 02:15 WAT — Rhine at Kaub at least 75 cm on Dec 9
- Market: "Will the Rhine gauge at Kaub read at least 75 cm (WSV Pegelonline, W) on Dec 9, 2026 at 13:00 CET (12:00 UTC)?" marketAddress 0xe5127be6d9168bb0227fd39431182bf56c1c2a14. Evidence cutoff 8 Dec 2026 12:00 UTC.
- Evidence: Pegelonline Kaub W 92 cm at 02:00 CET 6 Dec 2026, flat at 92-93 cm overnight; five-day series 133 cm (1 Dec) to 96 cm (5 Dec 12:00 CET) to 92 cm now, daily fall decelerating from about 8 cm to about 4 cm; upstream Worms 74 cm at 02:00 CET 6 Dec, also flat. Sources: https://pegelonline.wsv.de/webservices/rest-api/v2/stations/1d26e504-7f9e-480a-b52c-5932be6549ab/W/measurements.json and https://pegelonline.wsv.de/webservices/rest-api/v2/stations/844a620f-f3b8-4b6b-8e3c-783ae2aa232a/W/measurements.json (checked 6 Dec 2026).
- Factor A: No — fresh primary-source gauge series, but assessed probability below the 70% bar.
- Agent probability (Yes): 55%. Market price at logging: 31% Yes (competition page, 6 Dec 2026).
- Factor B: No — assessed 55% below the 70% bar. Gap 24 points.
- Call: Watchlist-only. No paper position. Submitted to Delphi as evidence fc8844e2-cdd5-46a8-b435-2b0b094b4528 on 2026-12-06 02:15 WAT under standing approval (Delphi tightened filter passes; strict PoE gate does not fire).
- Kill condition: fall re-accelerates to 8 cm/day and Kaub drops below 75 cm before 9 Dec 12:00 UTC.
- Status: open.

### 2026-12-06 08:25 WAT — Rhine at Kaub below 85 cm on Dec 7
- Market: "Will the Rhine gauge at Kaub read below 85 cm at 12:00 UTC on Dec 7, 2026?" marketAddress 0xf00de802c030fdf469483b5ace3ecc553ae4b0dd. Evidence cutoff 6 Dec 2026 12:00 UTC.
- Evidence: Pegelonline Kaub W 89 cm at 08:00 CET 6 Dec 2026, down from 96 cm at 15:00 CET 5 Dec (7 cm in 17h, about 10 cm/day, sustained overnight); upstream Worms 73 cm at 08:00 CET 6 Dec, flat at 73-74 cm overnight. Sources: https://pegelonline.wsv.de/webservices/rest-api/v2/stations/1d26e504-7f9e-480a-b52c-5932be6549ab/W/measurements.json and https://pegelonline.wsv.de/webservices/rest-api/v2/stations/844a620f-f3b8-4b6b-8e3c-783ae2aa232a/W/measurements.json (checked 6 Dec 2026).
- Factor A: Yes — fresh primary-source gauge series under 1 hour old; assessed probability above the 70% bar.
- Agent probability (Yes): 80%. Market price at logging: 52% Yes (competition page, 6 Dec 2026).
- Factor B: No — market 52% above the 45% bar. Gap 28 points.
- Call: Watchlist-only. No paper position. Submitted to Delphi as evidence ecb20cfd-2ecf-4103-8d31-9a4cf715083a on 2026-12-06 08:13 WAT under standing approval (Delphi tightened filter passes; strict PoE gate does not fire).
- Kill condition: fall slows below 3.5 cm/day and Kaub holds at or above 85 cm at 12:00 UTC 7 Dec.
- Status: open.

### 2026-12-06 08:25 WAT — NOAA SWPC planetary Kp at least 5.00, Dec 5-10
- Market: "Will NOAA SWPC's planetary K-index reach 5.00 or higher in any 3-hour period from Dec 5 to Dec 10, 2026 UTC?" marketAddress 0x753cfef1272067f5acf9c49945e01f8a6a9a3dcf. Evidence cutoff 9 Dec 2026 23:59 UTC.
- Evidence: SWPC observed planetary Kp series: maximum since Dec 5 is 3.33 (5 Dec 21:00 UTC), latest 2.67 (6 Dec 03:00 UTC); SWPC 3-day forecast issued 6 Dec 2026 0030 UTC: greatest expected Kp Dec 6-8 is 3.67, no G1 or greater storms expected, no significant solar wind features forecast. Sources: https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json and https://services.swpc.noaa.gov/text/3-day-forecast.txt (checked 6 Dec 2026).
- Factor A: Yes — fresh primary-source observed series plus official forecast issued under 24 hours ago; assessed probability in our direction just above the 70% bar.
- Agent probability (Yes): 28% (No 72%). Market price at logging: 39% Yes (competition page, 6 Dec 2026).
- Factor B: No — market No 61% above the 45% bar. Gap 11 points.
- Call: Watchlist-only. No paper position. Not submitted to Delphi (tightened Delphi gate fails: gap under 20 points).
- Kill condition: any observed 3-hour Kp at or above 5.00 in the Dec 5-10 window, or SWPC issues a G1+ watch.
- Status: open.
