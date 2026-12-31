#!/usr/bin/env python3
"""Review-only source fingerprint monitor. Never publishes guidance automatically."""
import hashlib
import json
import pathlib
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent


def classify_change(previous, digest):
    """Classify a fingerprint without mutating the prior review state."""
    if previous is None:
        return "new"
    return "unchanged" if previous == digest else "changed"


def review_sources(config, state, fetch, checked_at):
    """Return events and updated state; preserve old fingerprints on fetch errors."""
    updated = dict(state)
    events = []
    for source in config["sources"]:
        url = source["url"]
        try:
            digest = hashlib.sha256(fetch(url)).hexdigest()
            status = classify_change(state.get(url, {}).get("sha256"), digest)
            updated[url] = {"sha256": digest, "checked_at": checked_at, "source": source["name"]}
            events.append({"source": source["name"], "url": url, "status": status,
                           "checked_at": checked_at,
                           "review_status": "needs-human-review" if status != "unchanged" else "none"})
        except Exception as exc:
            events.append({"source": source["name"], "url": url, "status": "fetch-error",
                           "error": str(exc), "checked_at": checked_at,
                           "review_status": "none"})
    return events, updated


def fetch_page(url):
    request = urllib.request.Request(url, headers={"User-Agent": "AI-Security-Research-Review/0.2"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read(2_000_000)


def main():
    config = json.loads((ROOT / "research_sources.json").read_text())
    state_path = ROOT / "research_state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    now = datetime.now(timezone.utc).isoformat()
    events, updated = review_sources(config, state, fetch_page, now)
    state_path.write_text(json.dumps(updated, indent=2, sort_keys=True) + "\n")
    (ROOT / "research_review.json").write_text(json.dumps(events, indent=2) + "\n")
    print(json.dumps(events, indent=2))


if __name__ == "__main__":
    main()
