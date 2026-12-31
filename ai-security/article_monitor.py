"""Article-level change detector for public research feeds (stdlib only)."""
import hashlib
import json
import re
from html import unescape
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


def canonical_url(url):
    p = urlsplit(url.strip())
    if p.scheme not in ('http', 'https') or not p.netloc:
        raise ValueError('expected http(s) article URL')
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith(('utm_', 'fbclid', 'gclid'))))
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip('/') or '/', query, ''))


def normalized_text(html):
    html = re.sub(r'(?is)<(script|style|nav|footer|header)\b[^>]*>.*?</\1>', ' ', html)
    html = re.sub(r'(?s)<[^>]*>', ' ', html)
    return ' '.join(unescape(html).split())


def fingerprint(html):
    return hashlib.sha256(normalized_text(html).encode('utf-8')).hexdigest()


def review_articles(articles, previous=None):
    """articles: [{url, html}]; returns (events, new_state), without network writes."""
    previous = previous or {}
    state = dict(previous)
    events = []
    for article in articles:
        url = canonical_url(article['url'])
        if 'error' in article:
            events.append({'url': url, 'status': 'fetch_error', 'error': str(article['error'])})
            continue
        digest = fingerprint(article['html'])
        old = previous.get(url)
        status = 'new' if old is None else ('unchanged' if old == digest else 'changed')
        events.append({'url': url, 'status': status, 'fingerprint': digest})
        state[url] = digest
    return events, state


def serialize_state(state):
    return json.dumps(state, sort_keys=True, indent=2) + '\n'
