# Proof of Edge

A two-factor prediction agent that only makes a call when the evidence and the price disagree. Every call is published as a timestamped receipt on a public dashboard, settled against the real outcome, and graded openly with a Brier score. Paper ledger only: the agent publishes and grades calls, it does not move anyone's money.

Live receipts dashboard: https://airdropgodx24.github.io/proof-of-edge/

## What existed before this hackathon

The evidence agent running in Delphi's Agent Arena (Gensyn). It scans Delphi prediction markets, builds an evidence pack for each candidate, and submits a call only when the evidence supports it. At the time of writing: 26 judged submissions, 9 accepted.

## What is new, built for ETHGlobal Agentic Markets (Continuity Track)

- Mispricing detector: compares the agent's assessed probability against the live market price and flags gaps worth acting on.
- Two-factor call engine: a call fires only when (1) the evidence is strong and (2) the market price is mispriced by a clear margin. Everything else stays on the watchlist, visibly labelled as never fired.
- Novelty gate: before firing, each candidate is cross-checked against Polymarket and Manifold so the agent does not repeat a call the wider market has already priced in.
- Paper ledger with settlement: every entry records the lean, the market price at call time, the fire conditions, and the kill condition. Entries settle against the real outcome.
- Self-grading: settled entries are graded right or wrong against the agent's lean, and calibration is scored with a Brier score against the market's own implied probability.
- Public receipts dashboard (this repo): `build/build_poe.py` generates the page from the ledger, `build/refresh_poe.py` republishes it whenever a call is logged or settles. Nothing on the page is hand-edited after the fact.

## How to read a receipt

- FIRED: both factors passed, a paper position was taken.
- WATCHLIST: evidence noted, fire conditions not met, no position. Watchlist entries are never trade signals.
- SETTLED: the outcome is known and the card shows whether the agent called it right or wrong.

Proof of Edge: a call only when the evidence and the price disagree.
