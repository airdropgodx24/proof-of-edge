#!/usr/bin/env python3
"""Refresh the Proof of Edge receipts dashboard on GitHub Pages.

Regenerates ledger.json from the paper ledger, rebuilds the distinct
Proof of Edge page, publishes index.html to airdropgodx24/proof-of-edge,
and verifies the live page. Only publishes when the ledger or build changed.
Logs to refresh-log.txt in this folder. Exit 0 = ok, 1 = failure.
"""
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = "/home/hatch/workspace/xlayer-tapeout/demo-bench/gen_ledger_json.py"
LEDGER = "/home/hatch/workspace/xlayer-tapeout/demo-bench/ledger.json"
GH_HELPER = "/home/hatch/workspace/custom-connectors/custom.github/bin/gh_api.py"
GH_REPO = "airdropgodx24/proof-of-edge"
LIVE_URL = "https://airdropgodx24.github.io/proof-of-edge/"
STATE_FILE = os.path.join(HERE, "refresh-state.json")
LOG_FILE = os.path.join(HERE, "refresh-log.txt")
WAT = timezone(timedelta(hours=1))


def log(msg):
    ts = datetime.now(WAT).strftime("%Y-%m-%d %H:%M:%S WAT")
    line = f"[{ts}] {msg}"
    print(line)
    with open(LOG_FILE, "a") as fh:
        fh.write(line + "\n")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {' '.join(cmd)}\n{r.stderr.strip()[-500:]}")
    return r.stdout


def gh_api(method, path, body_file=None):
    cmd = [sys.executable, GH_HELPER, method, path]
    if body_file:
        cmd.append("@" + body_file)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"gh_api {method} {path} failed: {r.stderr.strip()[-300:]}")
    return json.loads(r.stdout)


def content_hash():
    h = hashlib.sha256()
    for path in (LEDGER, os.path.join(HERE, "build_poe.py"), os.path.join(HERE, "refresh_poe.py"), os.path.join(HERE, "crosscheck.json")):
        if not os.path.exists(path):
            continue
        with open(path, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()


def load_state():
    try:
        with open(STATE_FILE) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def publish_file(name, dest=None):
    dest = dest or name
    with open(os.path.join(HERE, name), "rb") as fh:
        raw = fh.read()
    blob_sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    body = {"message": f"Refresh Proof of Edge receipts dashboard ({dest})",
            "content": base64.b64encode(raw).decode(), "branch": "main"}
    try:
        cur = gh_api("GET", f"/repos/{GH_REPO}/contents/{dest}?ref=main")
        if cur.get("sha") == blob_sha:
            log(f"unchanged, skip publish: {dest}")
            return None
        body["sha"] = cur["sha"]
    except RuntimeError:
        pass
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump(body, tf)
        tmp = tf.name
    try:
        out = gh_api("PUT", f"/repos/{GH_REPO}/contents/{dest}", tmp)
    finally:
        os.unlink(tmp)
    return out.get("commit", {}).get("sha")


def publish():
    commit = publish_file("logo.png")
    # Keep the build scripts versioned in the repo alongside the page they
    # generate, so the live page and its source always tally.
    publish_file("build_poe.py", "build/build_poe.py")
    publish_file("refresh_poe.py", "build/refresh_poe.py")
    page_commit = publish_file("index.html")
    return page_commit or commit


def verify_live():
    with open(LEDGER) as fh:
        entries = json.load(fh).get("entries", [])
    marker = entries[0]["question"][:40] if entries else "Proof of Edge"
    for attempt in range(6):
        try:
            req = urllib.request.Request(LIVE_URL, headers={"User-Agent": "proof-of-edge-refresh/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                page = resp.read().decode("utf-8", "replace")
            if marker in page and "Proof of Edge" in page:
                log(f"live check ok: Proof of Edge page serving current ledger ({len(entries)} entries)")
                return
        except Exception:  # noqa: BLE001 - retry while Pages builds
            pass
        time.sleep(20)
    raise RuntimeError("live page does not show the Proof of Edge dashboard yet")


def main():
    force = "--force" in sys.argv
    log("poe refresh started" + (" (forced)" if force else ""))
    run([sys.executable, GEN])
    # Cross-venue readings (read-only). Non-fatal: a failed cross-check must
    # never block the ledger refresh; the page then shows the last readings.
    try:
        run([sys.executable, os.path.join(HERE, "crosscheck.py")])
    except Exception as exc:  # noqa: BLE001
        log(f"crosscheck failed (non-fatal, keeping last readings): {exc}")
    new_hash = content_hash()
    state = load_state()
    if not force and state.get("hash") == new_hash:
        log(f"no change (hash {new_hash[:12]}); nothing to do")
        return 0
    run([sys.executable, os.path.join(HERE, "build_poe.py")])
    commit = publish()
    if not commit:
        raise RuntimeError("publish did not report a commit sha")
    log(f"published: {commit}")
    verify_live()
    with open(STATE_FILE, "w") as fh:
        json.dump({"hash": new_hash, "commit": commit,
                   "updated": datetime.now(WAT).isoformat()}, fh, indent=2)
    log("poe refresh complete: new build live")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        log(f"FAILED: {exc}")
        sys.exit(1)
