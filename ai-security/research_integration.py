"""Offline-compatible article-level research monitor integration.

No automatic publishing. Source pages are discovery signals; article URLs are
explicit inputs to avoid mistaking navigation changes for research findings.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
from article_monitor import canonical_url, review_articles
from workflow_status import update_status


def run_review(articles, previous=None, checked_at=None):
    checked_at = checked_at or datetime.now(timezone.utc).isoformat()
    events, state = review_articles(articles, previous)
    output = []
    for event in events:
        status = event['status']
        output.append({**event, 'checked_at': checked_at,
                       'review_status': 'needs-human-review' if status in ('new', 'changed') else 'none',
                       'publication_status': 'not-published'})
    return output, state


def review_to_files(articles, state_file, review_file, status_file, checked_at=None):
    state_file, review_file = Path(state_file), Path(review_file)
    previous = json.loads(state_file.read_text()) if state_file.exists() else {}
    events, state = run_review(articles, previous, checked_at)
    # Preserve prior fingerprints on individual errors, and never publish findings.
    state_file.parent.mkdir(parents=True, exist_ok=True)
    review_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, sort_keys=True, indent=2) + '\n')
    review_file.write_text(json.dumps(events, sort_keys=True, indent=2) + '\n')
    update_status(status_file, 'article_research_review', 'failed' if any(e['status']=='fetch_error' for e in events) else 'passed',
                  [{'articles': len(events), 'review_required': sum(e['review_status'] == 'needs-human-review' for e in events)}])
    return events
