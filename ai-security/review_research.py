#!/usr/bin/env python3
"""Review-only source fingerprint monitor. Never publishes guidance automatically."""
import hashlib
import json
import pathlib
import urllib.request
from urllib.error import HTTPError
from time import sleep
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
    request = urllib.request.Request(url, headers={
        "Accept": "text/html, application/xhtml+xml, application/rss+xml, application/xml, */*;q=0.5",
        "Accept-Language": "en-US,en;q=0.9",
    })
    if not url.startswith("https://www.bcg.com/"):
        request = urllib.request.Request(url, headers={"User-Agent": "AI-Security-Research-Review/0.2"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=45 if url.startswith("https://link.springer.com/") else 20) as response:
                return response.read(2_000_000)
        except HTTPError as exc:
            if attempt or exc.code not in (502, 503, 504) or exc.headers.get("Retry-After"):
                raise
            sleep(2)


def main():
    from collect import collect
    result = collect(ROOT, fetch_page)
    print(len(result['events']), 'items,', len(result['errors']), 'source errors')
    for row in result['coverage']:
        print(row['source'], row['status'], row['count'])
    print('Pending human review:', len(result['pending']))
    print('Unmapped triage:', len(result['triage']))
    print('Evidence proposals:',sum(len(x.get('proposals',[])) for x in result['pending'].values()))
    for failure in result['errors']:
        print(failure['source'],str(failure['error'])[:160])
    if result['errors']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
