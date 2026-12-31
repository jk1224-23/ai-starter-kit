"""Publish only aggregate counts from a complete research report."""
import json
from pathlib import Path


def totals(report):
    coverage = report['coverage']
    if report['errors'] or not coverage or any(row['status'] != 'live' for row in coverage):
        raise ValueError('Incomplete collection')
    pending = report['pending']
    return (len(coverage), len(report['events']),
            sum(len(row.get('proposals', [])) for row in pending.values()), len(pending))


if __name__ == '__main__':
    report = json.loads(Path(__file__).with_name('research_review.json').read_text())
    print('figures=' + '/'.join(map(str, totals(report))))
