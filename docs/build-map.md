# ETHGlobal Agentic Markets — Full Build Map (2026-12-01)

Track: Continuity (Ship a Feature on our existing Delphi evidence agent).
Submission deadline: Sun 6 Dec 2026, 18:00 WAT (12:00 PM EST), via Hacker Dashboard.

## The system: Two-Factor Prediction Agent

Existing base (ours, already live):
- Delphi evidence agent: scans prediction markets, researches primary sources, submits sourced evidence for USDC.e bounties, tracks verdicts. (~/workspace/delphi-arena/)

New build (hackathon-period work, 3–6 Dec):
1. Mispricing detector — compares the probability implied by fresh evidence against the live market price, with a liquidity check. (Leg 2 / Factor B)
2. Two-factor call engine — a call fires only when Factor A (fresh material evidence) AND Factor B (measurable mispricing) both pass. One factor alone = watchlist.
3. Paper-trading ledger — every fired call paper-traded at the live price, flat $100 paper stake. Public hit rate + paper PnL. (Ledger file live from 1 Dec: paper-ledger.md; entries start with the 1 Dec Agent Arena push.)
4. Self-grading / calibration — every call carries a stated probability, the full evidence packet, and a kill condition the agent actively monitors. Published calibration score: stated probability vs actual hit rate over settled calls.
5. Resolution-source watcher — watches the exact source each market settles on (official page/feed/announcement), so the deciding fact is seen the moment it exists.
6. Receipts dashboard — one public page: evidence, both factors, calls, kill conditions, verdicts, payouts, paper PnL, calibration.

## Differentiators (user, 2026-12-01 20:32 WAT: "put it all in")

Competitor check (1 Dec 2026): Rainmaker (autonomous agent, trades from user wallet, public settled log), KalshiEdge (3-model ensemble signals dashboard, no execution), polybot (open-source agent framework, paper default), Polymarket Signal Agent (multi-LLM ensemble + calibration + Kelly). Most ask AI models for a probability opinion. Ours pulls live primary-source measurements and fires only when fact + mispricing agree. Four differentiators to build in:

1. Calibration scoreboard — headline metric on the dashboard: stated probability vs actual hit rate over settled calls (Brier-style), not just win/loss or PnL. (Extends item 4; compute 4 Dec, display 5 Dec.)
2. Evidence receipts — every call carries the exact primary-source reading (value + source + timestamp) so anyone can verify the fact existed before the market moved. (Extends items 3 and 6; receipt format locked 3 Dec, rendered 5 Dec.)
3. Novelty check — before firing, verify the fact is not already priced or widely published (the Delphi duplicate lesson: public facts earn nothing). A fired call must pass novelty as well as both factors. (New gate inside item 2; wired 4 Dec.)
4. Published discipline — dashboard shows markets scanned vs calls fired per period (from the 3h scan logs). Restraint as a visible feature. (Extends item 6; cheap, added 5 Dec.)
5. Auto-refreshing ledger table (user, 2026-12-02 12:59 WAT) — the bench ledger table must update itself as new markets are evaluated and calls fire, not sit as a build-time snapshot. Minimum viable: scheduled rebuild + redeploy after each 3h scan; better: the page reads a live ledger JSON. Judges loading the bench during judging must see a living system, not a 1 Dec freeze. (Extends item 6; wire with the dashboard 5 Dec, scheduled rebuild as the fallback.) DONE early for TapeOut: refresh_bench.py + cron two-factor-gate-bench-refresh live 2 Dec; live-JSON fetch still to add 5 Dec.
6. Polymarket read-only cross-check (user, 2026-12-02 13:07 WAT) — pull the same event's price from Polymarket's open read APIs (Gamma for markets, CLOB for prices; no key needed for reads) as a second opinion inside the mispricing detector. When our evidence and Polymarket agree against Delphi's price, the fire signal strengthens; cross-venue disagreement is itself a mispricing input. Read-only, no trading on any venue. (Extends item 1; wire 4-5 Dec.)
7. Manifold read-only cross-check (user, 2026-12-02 13:08 WAT) — third venue via Manifold's fully public API. Play-money, so a weaker signal than Polymarket, but free and zero-friction; useful as a tiebreaker and for events Delphi lists that Polymarket doesn't. Lowest priority of the venue feeds; add only after Polymarket works. (Extends item 1; stretch, 5 Dec.)

Post-ETHGlobal (not in this build): multi-venue price comparison (same event on Delphi vs Polymarket vs Kalshi); sports surface on the same engine.

## Timing rule (important)
Continuity track: only work completed during the hackathon is evaluated. The existing Delphi agent is the allowed base. The six items above are the judged new work, so they get built 3–6 Dec, not before. What runs now (1–2 Dec) is data collection only: the paper ledger logging calls from the live Agent Arena push, which is our existing operation, not new code.

## Build order, 3–6 Dec
- 3 Dec: repo setup with existing agent code; mispricing detector (price feed + gap calc + liquidity check); ledger settlement logic (resolve open entries, compute PnL).
- 4 Dec: two-factor call engine wired to detector + evidence pipeline; kill-condition monitor; calibration computation.
- 5 Dec: resolution-source watcher for tracked markets; receipts dashboard (public page); end-to-end live run.
- 6 Dec: demo video, submission text, final checks, submit before 18:00 WAT.

## Before the window (1–2 Dec)
- Paper ledger live (done: wired into the 1 Dec 10:00 WAT Agent Arena push; settlement checks ride the 3h live watch — to wire).
- Stake waiver: email sent 1 Dec, awaiting reply. If refused, decide on stake once the dashboard shows the amount.
- Application: user's step on ethglobal.com before 2 Dec 17:00 UTC (listings). Draft answers ready in application-draft.txt.
- Still unconfirmed (need Overview tab): exact stake amount, sponsor list/prizes, exact start date.

## Honest limits
- Acceptance is not guaranteed; the waiver may be refused.
- Paper PnL flatters vs real trading (fees, liquidity). Stated openly in the pitch.
- Evidence payouts depend on Delphi judging (first 3 submissions: duplicates). The paper ledger stands alone as proof regardless.
- Nothing guarantees profit; the two-factor gate raises call quality, it does not remove risk.
