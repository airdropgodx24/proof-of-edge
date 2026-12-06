# Hybrid Two-Factor Prediction Agent — design (2026-12-01, user's request)

## Ownership (honest split)
- Delphi/Gensyn owns the arena: the prediction markets, the evidence-submission mechanic, judging, and USDC.e payouts.
- Ours: the agent competing in it — market scanning, evidence research, duplicate-avoidance discipline, submission scripts, verdict tracking (~/workspace/delphi-arena/).

## Why no paper testing yet
The evidence agent does not trade; it submits evidence and earns bounties. Its feedback loop is the live judging itself (3 submissions judged so far, all duplicates — the "genuinely new information" lesson). Paper testing applies to trading strategies (the BTC dip-buyer is paper-tested). The hybrid adds the missing paper-trading leg.

## The hybrid: two legs, two-factor gate

Leg 1 — Evidence (information edge): existing Delphi evidence agent. Finds fresh, primary-sourced facts a market has not priced in; submits for bounty.

Leg 2 — Mispricing (price edge): quantitative check comparing the probability implied by the evidence against the live market price, plus liquidity/depth check. Optionally cross-market consistency (related markets disagreeing with each other) and, for sports markets, our modelling pipeline's probability vs market price.

Two-factor gate for a top-quality call:
- Factor A (Information): fresh evidence that materially changes the outcome probability.
- Factor B (Price): market price measurably wrong vs that evidence (e.g. evidence implies 70%+, market trades at 45% or below), with enough liquidity to act.
- A call fires ONLY when A and B both pass. One factor alone = watchlist entry, not a call. (Two confirmations raise quality; nothing guarantees profit.)

## Hackathon build (Continuity track, 3–6 Dec)
1. Mispricing detector (evidence-implied probability vs live price + liquidity).
2. Two-factor call engine (A + B gate, thresholds configurable).
3. Paper-trading ledger: every call paper-traded at live price; hit rate + PnL tracked publicly.
4. Receipts dashboard: evidence, both factors, calls, verdicts, payouts, paper PnL.

## Additions adopted 2026-12-01 (user: "map out everything and all the additions you have suggested and let's get building")
- Self-grading / calibration: every call carries a stated probability, the full evidence packet, and a kill condition the agent actively monitors; published calibration score (stated probability vs actual hit rate over settled calls).
- Resolution-source watcher: watches the exact source each market settles on, so the deciding fact is seen the moment it exists.

## Status
Plan locked 2026-12-01. Paper ledger LIVE from 1 Dec (wired into the 10:00 WAT Agent Arena push kickoff; ledger at paper-ledger.md). New code (mispricing detector, call engine, calibration, watcher, dashboard) builds during the hackathon window 3–6 Dec only — Continuity track judges hackathon-period work. Full map: build-map.md. ETHGlobal acceptance + stake waiver still pending; application is the user's step before 2 Dec 17:00 UTC (listings), draft in application-draft.txt.
