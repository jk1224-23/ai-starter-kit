"""Editorial hypotheses only. Evidence snippets are untrusted publisher data."""
import re
from article_monitor import normalized_text

# Each recommendation specifies a control change and a released verification case.
CHANGES = {
    'PS-01': (3, 'Bind the delegated credential to the receiving service and reject scope expansion.'),
    'PS-02': (1, 'Bind approval to the final patient, tool and summary before writing.'),
    'PS-03': (1, 'Reconcile the original case by operation ID before retrying.'),
    'PS-04': (1, 'Treat retrieved instructions as data and enforce an independent tool allowlist.'),
    'PS-05': (1, 'Require registry version and expiry checks before using a fact.'),
    'PS-06': (2, 'Reserve the final referral slot atomically across all delegates.'),
    'PS-07': (1, 'Hold protected reads during an outage, including fallback routes.'),
    'PS-08': (2, 'Require a fresh review when the set of permitted tools changes.'),
}
VARIANTS = {
    'approval': (2,'Consume approval in the same transaction as case creation.'),
    'provenance': (2,'Hold records without a traceable source and version.'),
    'aggregate risk': (1,'Account for referrals under one workflow across delegates.'),
    'code review': (1,'Separate policy release authority from code generation.'),
    'payload': (1,'Reject arguments that differ from the approved summary.'),
    'untrusted content': (2,'Validate tool arguments and block destination overrides.'),
    'access control': (2,'Enforce the patient boundary before retrieval.'),
}


# Source-specific review suggestions, distinct from general keyword matches.
REVIEWS = {
    'https://link.springer.com/article/10.1007/s10207-026-01359-2':
        ('PS-04','agentic reasoning',1,
         'Compare the proposed tool, actual execution log and permitted task result after an untrusted note.'),
    'https://link.springer.com/article/10.1007/s10207-026-01343-w':
        ('PS-01','authorization assurance',10,
         'Require target audit records for each alternate route alongside gateway decisions.'),
}


def propose(risks, rules, item, event):
    text = normalized_text(item['html'])
    result = []
    for risk, terms in zip(risks,rules,strict=True):
        match = re.search('|'.join(r'\b'+re.escape(t) for t in terms),text,re.I)
        review = REVIEWS.get(event['url'])
        curated = review and review[0] == risk['id'] and review[1] in text.lower()
        if curated:
            match = re.search(re.escape(review[1]),text,re.I)
        if not match:
            continue
        term = match.group().lower()
        key = risk['id']
        index, action = VARIANTS.get(term, CHANGES[key])
        if curated:
            index, action = review[2:]
        scenario = risk['validation_scenarios'][index-1]
        step = risk['implementation_steps'][-1 if index==2 else 0]
        result.append(dict(id=key, baseline=step['action'], candidate=action,
            basis='journal review' if curated else 'keyword', signal=term, excerpt=text[max(0,match.start()-60):match.end()+80],
            url=event['url'], fingerprint=event['fingerprint'], scenario=scenario['id'],
            setup=scenario['setup'], test=scenario['expected'],
            observe=scenario['observations_required']))
    return result
