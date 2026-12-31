"""Read public feed entries and pinned publications. Never fetch feed-provided URLs."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime, timezone
from article_monitor import canonical_url, normalized_text
from research_integration import run_review
from workflow_status import update_status

RULES = [
    ('delegation','identity','authorization','privilege','access control'),
    ('approval','human oversight','payload','human in the loop'),
    ('retry','timeout','duplicate','idempoten'),
    ('prompt injection','untrusted content','indirect injection'),
    ('provenance','data quality','stale data','data poisoning'),
    ('cumulative','aggregate risk','budget','resource exhaustion'),
    ('outage','resilience','business continuity','failover'),
    ('code review','generated code','software supply chain','ci/cd'),
]


def entries(source, raw):
    if not raw or len(raw) >= 2_000_000:
        raise ValueError('Empty or truncated response')
    if 'title' in source:
        text = normalized_text(raw.decode('utf8','replace'))
        if len(text)<150 or source['marker'].lower() not in text.lower():
            raise ValueError('Unrecognized publication')
        yield dict(source,html=text)
        return
    tree = ET.fromstring(raw)
    rows = tree.findall('.//item') + tree.findall('{*}entry')
    if not rows:
        raise ValueError('No feed items')
    for row in rows[:100]:
        link = row.find('{*}link')
        url = (link.get('href') or link.text or '').strip() if link is not None else ''
        if not url.startswith('https://'):
            continue
        title = row.findtext('{*}title','').strip()
        date = row.findtext('{*}pubDate') or row.findtext('{*}published')
        body = row.findtext('{*}encoded') or row.findtext('{*}content') or row.findtext('{*}description') or row.findtext('{*}summary') or ''
        if title:
            yield dict(url=url,title=title,date=date,html=title+' '+body)


def collect(root, fetch):
    root = Path(root)
    now = datetime.now(timezone.utc).isoformat()
    ledger = root/'workflow_status.json'
    update_status(ledger,'collection','running')
    risks = json.loads((root/'catalog.json').read_text())
    state = root/'research_state.json'
    previous = json.loads(state.read_text()) if state.exists() else {}
    errors, batch, coverage = [], {}, []
    for source in json.loads((root/'research_sources.json').read_text())['sources']:
        try:
            rows = list(entries(source,fetch(source['url'])))
            if not rows:
                raise ValueError('No usable articles')
            coverage.append(dict(source=source['name'],status='live',count=len(rows)))
            for row in rows:
                batch.setdefault(canonical_url(row['url']),dict(row,source=source['name']))
        except Exception as exc:
            failure = dict(source=source['name'],url=source['url'],error=str(exc),checked_at=now)
            # A dated editorial note is never a live observation or a new fingerprint.
            if 'manual_reference' in source:
                failure['manual_reference'] = source['manual_reference']
            errors.append(failure)
            coverage.append(dict(source=source['name'],status='unavailable',count=0))
    events, hashes = run_review(batch.values(),previous.get('articles',{}),now)
    pending = previous.get('pending',{})
    for event in events:
        url = event['url']
        item = batch[url]
        text = normalized_text(item['html']).lower()
        ids = [p['id'] for p,terms in zip(risks,RULES,strict=True) if any(t in text for t in terms)]
        event.update(title=item['title'],published=item['date'],source=item['source'],ids=ids,
                     confidence='keyword match only' if ids else 'no match')
        if event['status']=='unchanged':
            continue
        pending.pop(url,None)
        if not ids:
            event['review_status']='unmapped'
        else:
            if not item['date']:
                event['review_status']='verify-date'
            event['proposals']=[dict(id=p['id'],baseline=p['implementation_steps'][0]['action'],
                candidate='Review whether to add a regression case for '+item['title'],
                test=p['validation_scenarios'][0]['expected']) for p in risks if p['id'] in ids]
            pending[url]=event
    for record in json.loads((root/'decisions.json').read_text()):
        if record['decision'] not in ('KEEP','EVOLVE','ADD','HOLD') or not all(record.get(k) for k in ('reviewer','reason','date','evidence','fingerprint','url')):
            raise ValueError('Incomplete review decision')
        if record['decision']!='HOLD' and pending.get(record['url'],{}).get('fingerprint')==record['fingerprint']:
            pending.pop(record['url'])
    report=dict(checked_at=now,coverage=coverage,events=events,errors=errors,pending=pending)
    for path, value in [(root/'research_review.json',report),(state,dict(articles=hashes,pending=pending))]:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(value,indent=2)+'\n')
        tmp.replace(path)
    update_status(ledger,'collection','failed' if errors else 'passed',
                  [dict(items=len(events),errors=len(errors),pending=len(pending))])
    return report
