#!/usr/bin/env python3
"""Dependency-free source change monitor; does not publish unreviewed guidance."""
import hashlib
import json
import pathlib
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent
config = json.loads((ROOT / "research_sources.json").read_text())
state_path = ROOT / "research_state.json"
state = json.loads(state_path.read_text()) if state_path.exists() else {}
now = datetime.now(timezone.utc).isoformat()
events = []
for source in config["sources"]:
    url = source["url"]
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "AI-Security-Research-Review/0.1"})
        with urllib.request.urlopen(request, timeout=20) as response:
            body = response.read(2_000_000)
        digest = hashlib.sha256(body).hexdigest()
        previous = state.get(url, {}).get("sha256")
        status = "new" if previous is None else ("changed" if previous != digest else "unchanged")
        state[url] = {"sha256": digest, "checked_at": now, "source": source["name"]}
        events.append({"source": source["name"], "url": url, "status": status, "checked_at": now,
                       "review_status": "needs-human-review" if status != "unchanged" else "none"})
    except Exception as exc:
        events.append({"source": source["name"], "url": url, "status": "fetch-error",
                       "error": str(exc), "checked_at": now})
state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
(ROOT / "research_review.json").write_text(json.dumps(events, indent=2) + "\n")
print(json.dumps(events, indent=2))
