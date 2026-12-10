#!/usr/bin/env python3
"""Build the Proof of Edge receipts dashboard (distinct from the TapeOut bench).

Reads ledger.json (regenerated from paper-ledger.md by gen_ledger_json.py in
the demo-bench folder) and renders a standalone index.html: calibration
scoreboard, scanned-vs-fired discipline, and one evidence-receipt card per call
(details collapsible to keep the page scannable). No X Layer branding; paper
only, no real money.
"""
import html
import json
import os
import sys
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = "/home/hatch/workspace/xlayer-tapeout/demo-bench/ledger.json"
WAT = timezone(timedelta(hours=1))

LOGO_SVG = '<img src="logo.png" alt="Proof of Edge logo" width="58" height="58" style="border-radius:14px; display:block;">'


def esc(s):
    return html.escape(str(s or ""))


def _settlement(status, direction, agent_pct=None):
    """(is_settled, outcome_yes_no_or_None, agent_correct_or_None) from a status line.

    Correctness is derived from the numbers first: the agent's modal direction
    is the side its Yes probability points to (over 50 Yes, under 50 No), scored
    against the outcome. A "direction correct" label that contradicts the
    entry's own numbers (Brighton Withdean: agent Yes 35-40%, outcome Yes)
    must not inflate the scoreboard. The label is only a fallback when the
    numbers are missing or exactly 50/50.
    """
    import re as _re
    s = str(status or "")
    if "open" in s.lower():
        return False, None, None
    mo = _re.search(r"outcome (Yes|No)\b", s)
    outcome = mo.group(1).upper() if mo else None
    correct = None
    if outcome and agent_pct is not None:
        try:
            ay = float(agent_pct)
        except (TypeError, ValueError):
            ay = None
        if ay is not None:
            if (direction or "").upper() == "NO":
                ay = 100 - ay
            if ay > 50:
                correct = (outcome == "YES")
            elif ay < 50:
                correct = (outcome == "NO")
    if correct is None:
        low = s.lower()
        if "direction correct" in low:
            correct = True
        elif "direction wrong" in low:
            correct = False
        elif outcome and (direction or "").upper() in ("YES", "NO"):
            correct = outcome == (direction or "").upper()
    return True, outcome, correct


def prob_bar(agent_pct, market_pct, direction=None, fired=True, status=""):
    try:
        a = max(0, min(100, float(agent_pct)))
        m = max(0, min(100, float(market_pct)))
    except (TypeError, ValueError):
        return ""
    side = (direction or "").upper()
    if side not in ("YES", "NO"):
        side = ""
    # Both bars are shown for the agent's chosen side, so the gap reads at a glance.
    m_side = m if side != "NO" else 100 - m
    side_txt = f" · {side}" if side else ""
    is_settled, outcome, correct = _settlement(status, direction, agent_pct)
    if is_settled and outcome:
        verdict = ("agent called it right" if correct else
                   "agent called it wrong" if correct is False else "agent lean recorded")
        lean = f'<div class="lean-line">Settled <strong>{outcome}</strong> · {verdict}</div>'
    elif is_settled:
        lean = '<div class="lean-line">Settled</div>'
    elif side and fired:
        lean = f'<div class="lean-line">Agent leans <strong>{side}</strong></div>'
    elif side:
        lean = f'<div class="lean-line">Agent leans <strong>{side}</strong> · awaiting full conditions to be met</div>'
    else:
        lean = ""
    return f"""
  <div class="bars">
    {lean}
    <div class="bar-row"><span class="bar-label">Agent{side_txt}</span><div class="bar"><i style="width:{a:.0f}%"></i></div><span class="bar-val">{a:.0f}%</span></div>
    <div class="bar-row"><span class="bar-label">Market{side_txt}</span><div class="bar market"><i style="width:{m_side:.0f}%"></i></div><span class="bar-val">{m_side:.0f}%</span></div>
  </div>"""


def load_crosscheck():
    path = os.path.join(HERE, "crosscheck.json")
    try:
        with open(path) as fh:
            return json.load(fh).get("entries", {})
    except (OSError, ValueError):
        return {}


def crosscheck_line(entry, xc):
    """Honest cross-venue reading for an open entry; never a signal."""
    if "open" not in str(entry.get("status", "")).lower():
        return ""
    key = entry.get("marketUuid") or ("title:" + entry.get("title", ""))
    rec = xc.get(key)
    if not rec:
        return '<p class="r-xc"><span class="k">Cross-check</span> not run yet for this entry.</p>'
    parts = []
    for venue in ("polymarket", "manifold"):
        m = rec.get(venue)
        name = "Polymarket" if venue == "polymarket" else "Manifold"
        if m:
            liq = m.get("liquidityUsd")
            liq_txt = f" · liquidity ${float(liq):,.0f}" if liq is not None else " · liquidity unavailable"
            depth = f" · {m['depthNote']}" if m.get("depthNote") else ""
            parts.append(f"{name}: {m['yesPct']}% Yes{liq_txt}{depth}")
        else:
            parts.append(f"{name}: no matching market")
    return (f'<p class="r-xc"><span class="k">Cross-check</span> '
            f'{" · ".join(parts)} <span class="xc-note">(checked {esc(rec.get("checkedAt"))}; '
            f'a cross-venue price is a second-opinion reading, not a signal)</span></p>')


def novelty_line(entry):
    fa = str(entry.get("factorA", ""))
    verdict = "PASS" if fa.strip().lower().startswith("yes") else "see Factor A record"
    return (f'<p><span class="k">Novelty gate — fact not already priced or widely published</span><br>'
            f'{verdict}: the Factor A record above is the freshness evidence (a primary-source '
            f'reading pulled at logging, not a widely published fact). A fired call must pass '
            f'novelty as well as both factors.</p>')


def brier_scores(settled):
    """Brier (mean squared error) of agent Yes prob vs market Yes price."""
    import re as _re
    a_sq, m_sq, n = [], [], 0
    for e in settled:
        s = str(e.get("status", ""))
        mo = _re.search(r"outcome (Yes|No)\b", s)
        if not mo or e.get("agentProbabilityPct") is None or e.get("marketYesPct") is None:
            continue
        outcome = 1.0 if mo.group(1) == "Yes" else 0.0
        agent_yes = float(e["agentProbabilityPct"]) if e.get("direction") == "YES" else 100 - float(e["agentProbabilityPct"])
        a_sq.append((agent_yes / 100 - outcome) ** 2)
        m_sq.append((float(e["marketYesPct"]) / 100 - outcome) ** 2)
        n += 1
    if not n:
        return None
    return sum(a_sq) / n, sum(m_sq) / n, n


def main():
    with open(LEDGER) as fh:
        data = json.load(fh)
    entries = data.get("entries", [])
    xc = load_crosscheck()
    discipline = data.get("discipline", {})
    fired = [e for e in entries if e.get("fired")]
    watch = [e for e in entries if not e.get("fired")]
    settled = [e for e in entries if "open" not in str(e.get("status", "")).lower()]
    now = datetime.now(WAT).strftime("%d %b %Y, %H:%M WAT")

    import re as _re
    def _correct(e):
        # Same numbers-first rule as _settlement: derive from the agent's own
        # probabilities, fall back to the label only when they are missing.
        _, _, correct = _settlement(e.get("status"), e.get("direction"),
                                    e.get("agentProbabilityPct"))
        return correct

    def _pnl(e):
        m = _re.search(r"paper pnl[:\s]*([+-]?)\$?([\d,]+(?:\.\d+)?)", str(e.get("status", "")), _re.I)
        if not m:
            return None
        val = float(m.group(2).replace(",", ""))
        return -val if m.group(1) == "-" else val

    scored = [e for e in settled if _correct(e) is not None]
    total_pnl = sum(_pnl(e) or 0 for e in settled if e.get("fired"))
    if scored:
        hits = sum(1 for e in scored if _correct(e))
        calib = f"{hits} of {len(scored)} settled calls correct ({round(100 * hits / len(scored))}%)."
    else:
        calib = "No settled calls yet. The scoreboard arms at first settlement."
    pnl_label = f"{'+' if total_pnl > 0 else ''}${total_pnl:,.2f}" if settled else "$100"

    bs = brier_scores(settled)
    if bs:
        brier_html = (f'<p style="margin-top:8px;"><strong>Brier score</strong> over the {bs[2]} settled calls: '
                      f'agent <strong>{bs[0]:.3f}</strong> vs market price at logging <strong>{bs[1]:.3f}</strong> '
                      f'(lower is better; a constant 50% forecaster scores 0.250). '
                      f'Small sample — shown with its size, not as a proven edge.</p>')
    else:
        brier_html = ""

    cards = []
    for e in entries:
        is_fired = bool(e.get("fired"))
        is_settled, outcome, correct = _settlement(e.get("status"), e.get("direction"),
                                                    e.get("agentProbabilityPct"))
        if is_fired and is_settled:
            badge = '<span class="badge fired">FIRED · SETTLED</span>'
        elif is_fired:
            badge = '<span class="badge fired">FIRED</span>'
        elif is_settled:
            badge = '<span class="badge watch">WATCHLIST · SETTLED</span>'
        else:
            badge = '<span class="badge watch">WATCHLIST</span>'
        call_text = str(e.get("call") or "")
        if not is_settled and not is_fired and call_text.startswith("Watchlist-only") and "not yet met" not in call_text:
            call_text = call_text.replace("Watchlist-only", "Watchlist-only (held — fire conditions not yet met)", 1)
        question_text = _re.sub(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2} WAT — ", "", str(e.get("question") or ""))
        if is_settled and outcome:
            lean_word = "as the agent leaned" if correct else "against the agent lean" if correct is False else "agent lean on record"
            if is_fired:
                call_text = f"{call_text} Settled {outcome}, {lean_word}."
            else:
                call_text = (f"Watchlist-only (never fired — fire conditions not met). "
                             f"Settled {outcome}, {lean_word}. No paper position.")
        cards.append(f"""
<article class="receipt {'is-fired' if is_fired else ''}">
  <div class="r-top">
    {badge}
    <span class="r-status">{esc(e.get('status'))}</span>
  </div>
  <h3>{esc(question_text)}</h3>
  <p class="r-meta"><a href="{esc(e.get('marketUrl'))}">View market</a> · {esc(e.get('title'))}</p>
  {prob_bar(e.get('agentProbabilityPct'), e.get('marketYesPct'), e.get('direction'), is_fired, e.get('status'))}
  <p class="r-call"><span class="k">Call</span> {esc(call_text)}</p>
  {crosscheck_line(e, xc)}
  <details>
    <summary>Evidence receipt and reasoning</summary>
    <div class="r-detail">
      <p><span class="k">Evidence receipt</span><br>{esc(e.get('evidence'))}</p>
      <p><span class="k">Factor A — fresh primary evidence</span><br>{esc(e.get('factorA'))}</p>
      <p><span class="k">Factor B — mispriced market</span><br>{esc(e.get('factorB'))}</p>
      {novelty_line(e)}
      <p><span class="k">Kill condition</span><br>{esc(e.get('killCondition'))}</p>
    </div>
  </details>
</article>""")

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proof of Edge — live receipts ledger</title>
<style>
  :root {{ --paper:#f7f3ea; --ink:#1c1917; --green:#14532d; --green-deep:#0c3a1f; --amber:#b45309; --card:#ffffff; --line:#e9e2cf; --muted:#6b6455; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--paper); color:var(--ink); font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; }}
  .band {{ background:linear-gradient(135deg,var(--green) 0%,var(--green-deep) 100%); color:#f5f0e6; }}
  .band-inner {{ max-width:920px; margin:0 auto; padding:34px 20px 30px; display:flex; gap:20px; align-items:center; flex-wrap:wrap; }}
  h1 {{ margin:0; font-family:Georgia,'Times New Roman',serif; font-size:38px; letter-spacing:.4px; }}
  .tag {{ margin:6px 0 0; max-width:560px; line-height:1.5; color:#d9e8dc; font-size:15.5px; }}
  .live-pill {{ margin-left:auto; text-align:right; }}
  .live-pill .pill {{ display:inline-block; background:#fbbf24; color:#1c1917; font-weight:700; font-size:12px; letter-spacing:1px; padding:5px 12px; border-radius:999px; }}
  .live-pill .when {{ display:block; margin-top:8px; font-size:13px; color:#bcd6c2; }}
  .wrap {{ max-width:920px; margin:0 auto; padding:26px 20px 64px; }}
  .stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:14px; margin:4px 0 20px; }}
  .stat {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px; box-shadow:0 1px 3px rgba(28,25,23,.05); }}
  .stat .n {{ font-family:Georgia,serif; font-size:34px; font-weight:700; color:var(--green); line-height:1; }}
  .stat .l {{ margin-top:6px; font-size:13px; color:var(--muted); }}
  .panels {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin-bottom:8px; }}
  @media (max-width:680px) {{ .panels {{ grid-template-columns:1fr; }} h1 {{ font-size:30px; }} }}
  .panel {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:20px; box-shadow:0 1px 3px rgba(28,25,23,.05); }}
  .panel h2 {{ margin:0 0 8px; font-family:Georgia,serif; font-size:19px; color:var(--green); }}
  .panel p {{ margin:0; line-height:1.6; color:#3f3a30; }}
  h2.section {{ font-family:Georgia,serif; color:var(--green); font-size:24px; margin:30px 0 4px; }}
  .howto {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin:14px 0 6px; }}
  @media (max-width:680px) {{ .howto {{ grid-template-columns:1fr; }} }}
  .step {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px 20px; box-shadow:0 1px 3px rgba(28,25,23,.05); }}
  .step .sn {{ display:inline-block; background:var(--green); color:#fff; font-weight:700; font-size:12px; letter-spacing:1px; padding:3px 10px; border-radius:999px; margin-bottom:8px; }}
  .step h3 {{ margin:0 0 6px; font-family:Georgia,serif; font-size:17px; color:var(--green); }}
  .step p {{ margin:0; line-height:1.6; color:#3f3a30; font-size:14.5px; }}
  .howto-note {{ background:#efe8d3; border:1px solid var(--line); border-radius:14px; padding:16px 20px; margin:6px 0 0; line-height:1.65; color:#3f3a30; font-size:14.5px; }}
  details.fold {{ margin:26px 0 0; }}
  details.fold > summary {{ cursor:pointer; font-family:Georgia,serif; color:var(--green); font-size:22px; font-weight:700; list-style:none; display:flex; align-items:center; gap:10px; }}
  details.fold > summary::-webkit-details-marker {{ display:none; }}
  details.fold > summary::after {{ content:"+"; margin-left:auto; font-size:22px; color:var(--amber); font-weight:700; }}
  details.fold[open] > summary::after {{ content:"\2013"; }}
  details.fold .fold-body {{ margin-top:12px; }}
  .section-sub {{ color:var(--muted); margin:0 0 8px; font-size:14.5px; }}
  .receipt {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:22px; margin:16px 0; box-shadow:0 1px 3px rgba(28,25,23,.05); }}
  .receipt.is-fired {{ border-left:6px solid var(--green); }}
  .r-top {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; }}
  .badge {{ font-size:11.5px; font-weight:700; letter-spacing:1px; padding:4px 11px; border-radius:999px; }}
  .badge.fired {{ background:var(--green); color:#fff; }}
  .badge.watch {{ background:#efe8d3; color:#6b6455; }}
  .r-status {{ font-size:13px; color:var(--muted); font-style:italic; }}
  .receipt h3 {{ margin:0 0 6px; font-family:Georgia,serif; font-size:20px; line-height:1.35; }}
  .r-meta {{ font-size:13px; color:var(--muted); margin:0 0 14px; }}
  .r-meta a {{ color:var(--amber); font-weight:600; text-decoration:none; }}
  .r-meta a:hover {{ text-decoration:underline; }}
  .bars {{ margin:6px 0 14px; }}
  .lean-line {{ font-size:13px; font-weight:700; color:var(--gold); margin-bottom:6px; letter-spacing:.3px; }}
  .bar-row {{ display:flex; align-items:center; gap:10px; margin:5px 0; }}
  .bar-label {{ width:104px; font-size:12px; font-weight:700; letter-spacing:.4px; color:var(--muted); text-transform:uppercase; white-space:nowrap; }}
  .bar {{ flex:1; height:10px; background:#efe8d3; border-radius:999px; overflow:hidden; }}
  .bar i {{ display:block; height:100%; background:var(--green); border-radius:999px; }}
  .bar.market i {{ background:#c9bfa3; }}
  .bar-val {{ width:44px; text-align:right; font-weight:700; font-size:14px; }}
  .r-call {{ margin:0 0 6px; line-height:1.55; }}
  .r-xc {{ margin:4px 0 6px; line-height:1.55; font-size:14px; }}
  .xc-note {{ color:var(--muted); font-size:12.5px; }}
  .k {{ font-size:11px; font-weight:700; letter-spacing:.8px; text-transform:uppercase; color:var(--amber); }}
  details {{ margin-top:10px; border-top:1px dashed var(--line); padding-top:12px; }}
  summary {{ cursor:pointer; font-weight:600; color:var(--green); font-size:14.5px; }}
  .r-detail p {{ line-height:1.65; margin:12px 0; color:#3f3a30; }}
  footer {{ margin-top:40px; font-size:13px; line-height:1.6; color:var(--muted); border-top:1px solid var(--line); padding-top:16px; }}
</style>
</head>
<body>
<div class="band">
  <div class="band-inner">
    {LOGO_SVG}
    <div>
      <h1>Proof of Edge</h1>
      <p class="tag">An autonomous prediction agent that only fires when fresh primary evidence and a mispriced market agree. Every call carries its receipt.</p>
      <p class="tag" style="margin-top:10px; font-weight:700; color:#fbbf24;">No trades placed. No wallet connections. Every final decision stays with the trader.</p>
    </div>
    <div class="live-pill"><span class="pill">LIVE LEDGER</span><span class="when">updated {now}</span></div>
  </div>
</div>
<div class="wrap">
<section class="stats">
  <div class="stat"><div class="n">{len(fired)}</div><div class="l">calls fired (paper)</div></div>
  <div class="stat"><div class="n">{len(watch)}</div><div class="l">watchlist only</div></div>
  <div class="stat"><div class="n">{len(settled)}</div><div class="l">settled</div></div>
  <div class="stat"><div class="n">{pnl_label}</div><div class="l">{"paper PnL (fired calls)" if settled else "flat paper stake per fired call"}</div></div>
</section>

<section class="panels">
  <div class="panel">
    <h2>Calibration scoreboard</h2>
    <p>{esc(calib)} Stated probability is scored against actual outcomes as markets settle, never retro-edited.</p>
    {brier_html}
  </div>
  <div class="panel">
    <h2>Published discipline</h2>
    <p>{esc(discipline.get('marketsOnBoardPerScan', '—'))} markets on the board per scan, {len(entries)} shortlisted with receipts, {len(fired)} fired. One factor alone never fires.</p>
  </div>
</section>

<details class="fold"><summary>How Proof of Edge works</summary><div class="fold-body">
<p class="section-sub">Two independent factors must agree before the agent takes a paper position. One factor alone never fires.</p>
<div class="howto">
  <div class="step"><span class="sn">STEP 1</span><h3>Scan and read</h3><p>Every three hours the agent reads every open market on the board and pulls fresh readings from primary sources: river gauges, official weather forecasts, release listings, live counters, and public registers. No headlines, no second-hand statistics.</p></div>
  <div class="step"><span class="sn">STEP 2</span><h3>Factor A: the evidence</h3><p>Does a fresh primary-source reading point clearly one way, at 70% probability or higher? The reading, its value, and its timestamp are written into the receipt before any outcome is known.</p></div>
  <div class="step"><span class="sn">STEP 3</span><h3>Factor B: the mispricing</h3><p>Is the market measurably wrong? The agent's side must be priced at 45% or below while the evidence says 70% or more, a gap of at least 25 points (or the mirror image). A strong view at a fair price is not an edge.</p></div>
  <div class="step"><span class="sn">STEP 4</span><h3>Fire, or watchlist</h3><p>Both factors pass: the call fires with a flat $100 paper stake at the logged price. Only one passes: the market goes on the watchlist with no position, and a kill condition is recorded that would invalidate the view.</p></div>
</div>
<p class="howto-note"><strong>How paper PnL works:</strong> a fired win pays +100 &times; (1 &minus; entry price) / entry price; a loss is &minus;$100. Watchlist entries never earn or lose paper money; they exist so anyone can check the agent's stated probabilities against outcomes. <strong>How to verify any call:</strong> every receipt below links the market and the primary source, the entry price and both factor verdicts were logged before settlement, and each settlement cites the primary resolution source. The ledger is append-only; nothing is retro-edited.</p>
</div></details>

<details class="fold"><summary>New here? A 60-second walkthrough</summary><div class="fold-body">
<p class="section-sub">No trading knowledge needed. Here is how to read this page like a judge.</p>
<div class="howto">
  <div class="step"><span class="sn">START</span><h3>1. Check the scoreboard</h3><p>The top cards show how many calls fired, how many settled, and the paper profit or loss. Paper means pretend money: the agent risks nothing real while it proves itself.</p></div>
  <div class="step"><span class="sn">READ</span><h3>2. Open any receipt</h3><p>Each card is one market. The two bars compare what the agent believed (green) with what the market charged (grey) at the moment of the call. A big gap between them is the edge.</p></div>
  <div class="step"><span class="sn">VERIFY</span><h3>3. Tap the evidence</h3><p>Expand a receipt to see the primary-source reading behind the call: the actual gauge value, forecast, or release listing, with its source and timestamp. You can open the source yourself and check the number.</p></div>
  <div class="step"><span class="sn">JUDGE</span><h3>4. Watch it settle</h3><p>When a market resolves, the receipt is marked correct or wrong from the primary resolution source, and fired calls update the paper PnL. Nothing is edited after the fact, so the record you see is the record the agent earned.</p></div>
</div>
<p class="howto-note"><strong>Why two factors?</strong> Evidence alone can be right but already priced in; a cheap price alone can just be a bad market. Requiring both is what keeps the agent from betting on noise. <strong>What is a kill condition?</strong> Each receipt states in advance what fact would prove the view wrong, so a call can be invalidated publicly instead of quietly forgotten.</p>
</div></details>

<details class="fold"><summary>How a trader uses this</summary><div class="fold-body">
<p class="section-sub">Say you trade prediction markets and want to use this agent. Here is the whole routine, from opening the page to placing your own prediction.</p>
<div class="howto">
  <div class="step"><span class="sn">1</span><h3>Open the page</h3><p>The scoreboard at the top shows every call the agent has fired and how each one resolved. There is no hidden record: the same ledger sits in the public repository, and anyone can read it.</p></div>
  <div class="step"><span class="sn">2</span><h3>Check today's fired calls</h3><p>A fired call means both factors passed: strong fresh evidence (70% or higher) and a market price at least 25 points away from that evidence. Each call shows the market, the direction, our assessed probability next to the market price, and the evidence behind it.</p></div>
  <div class="step"><span class="sn">3</span><h3>Read the evidence receipt</h3><p>Every call carries the actual measurement, for example a river gauge reading with a timestamp, linked to its primary source. You can check the fact yourself instead of trusting the agent.</p></div>
  <div class="step"><span class="sn">4</span><h3>Decide for yourself</h3><p>The agent publishes calls and grades itself in public. It never touches your money, never places a trade for you, and never asks you to connect a wallet. If a call convinces you, you open the market yourself (today Delphi; more venues later) and place your own prediction at the market price. The final decision is always yours.</p></div>
  <div class="step"><span class="sn">5</span><h3>Watch the watchlist</h3><p>Markets that nearly fired sit on the watchlist with the blocking factor named. When readings move, a watchlist market can fire later. The Rhine example: fired on 1 Dec with a 37-point gap, blocked the next morning when the gap shrank to 17.</p></div>
  <div class="step"><span class="sn">6</span><h3>After resolution, check the grade</h3><p>Each settlement is recorded against the primary resolution source and the scoreboard updates: total calls, settled, correct. The calibration record is the product's reputation, and nobody can quietly edit it.</p></div>
</div>
<p class="howto-note"><strong>One honest line:</strong> this is a signal and accountability tool, not a guarantee. A fired call can still lose; the scoreboard shows the real win rate. <strong>The selling point:</strong> Proof of Edge never makes trades and never asks for a wallet connection. It publishes evidence-backed calls with receipts and grades itself in public, so the trader keeps full control of every decision and every coin.</p>
</div></details>

<h2 class="section">Evidence receipts</h2>
<p class="section-sub">Tap a receipt to see the primary-source evidence, both factor verdicts, and the kill condition written before settlement.</p>
{''.join(cards)}

<footer>Proof of Edge runs on paper only: no real money, no real trades, no user funds moved. Probabilities are the agent's stated beliefs at logging time. Built for ETHGlobal Agentic Markets (Continuity Track).</footer>
</div>
</body>
</html>"""

    out = os.path.join(HERE, "index.html")
    with open(out, "w") as fh:
        fh.write(page)
    print(f"wrote {out} ({len(page)} bytes, {len(entries)} receipts, {len(fired)} fired)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
