#!/usr/bin/env python3
"""Review-only source fingerprint monitor. Never publishes guidance automatically."""
import hashlib
import shutil
import subprocess
import tempfile
from urllib.error import URLError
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


def render_article(url):
    """Render the pinned public article in a disposable, sandboxed browser."""
    browser = shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        raise RuntimeError("Chrome unavailable")
    with tempfile.TemporaryDirectory() as profile:
        result = subprocess.run(
            [browser, "--headless", "--disable-extensions", "--disable-background-networking",
             "--user-data-dir=" + profile, "--dump-dom", url],
            capture_output=True, timeout=40, check=True, env={"HOME": profile, "PATH": "/usr/bin:/bin"})
        return result.stdout


def fetch_page(url):
    if not url.startswith("https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/"):
        return direct(url)
    try:
        return direct(url, attempts=1)
    except HTTPError as exc:
        if exc.code not in (502, 503, 504) or exc.headers.get("Retry-After"):
            raise
        reason = str(exc)
    except (TimeoutError, URLError) as exc:
        reason = str(exc)
    print("Direct request failed:", reason, "Trying Chrome for", url)
    data = render_article(url)
    from article_monitor import normalized_text
    body = normalized_text(data.decode("utf8", "replace"))
    if len(body) < 3000 or "agentic" not in body.lower():
        raise ValueError("Browser returned no verified article after " + reason)
    return data


def direct(url, attempts=2):
    request = urllib.request.Request(url, headers={
        "Accept": "text/html, application/xhtml+xml, application/rss+xml, application/xml, */*;q=0.5",
        "Accept-Language": "en-US,en;q=0.9",
    })
    if not url.startswith(("https://www.bcg.com/", "https://www.mckinsey.com/")):
        request = urllib.request.Request(url, headers={"User-Agent": "AI-Security-Research-Review/0.2"})
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return response.read(2_000_000)
        except HTTPError as exc:
            if attempt + 1 == attempts or exc.code not in (502, 503, 504) or exc.headers.get("Retry-After"):
                raise
            sleep(2)


def main():
    from collect import collect
    result = collect(ROOT, fetch_page)
    print(len(result['events']), 'items,', len(result['errors']), 'source errors')
    for row in result['coverage']:
        print(row['source'], row['status'], row['count'])
    print('Pending human review:', len(result['pending']))
    for failure in result['errors']:
        print(failure['source'], repr(failure['error'])[:180])
    if result['errors']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
