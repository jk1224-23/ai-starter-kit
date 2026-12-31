"""Render the offline guide and GitHub catalog from the same released IDs."""
from pathlib import Path
import json
from standards import MAP, resources
from base64 import b64encode
from html import escape

ROOT = Path(__file__).resolve().parent


def render():
    risks = json.loads((ROOT/'catalog.json').read_text())
    files = resources(risks)
    files['architecture-review.md'] = (ROOT/'architecture-review.md').read_text()
    options = []
    catalog = ['# Eight security problems', '', 'Based on Field Guide 0.2.0 (12 December 2026). These IDs supersede the provisional PR categories. Source mappings are editorial. PASSED_SYNTHETIC records a local simulation only. See test_matrix.py and the latest PR workflow for execution evidence.', '']
    for i, p in enumerate(risks):
        options.append(f'<option value="{i}">{p["id"]} · {escape(p["nav_title"])}</option>')
        catalog.extend([f'## {p["id"]} · {p["title"]}', '', p['problem_statement'], '', *p['business_effect'], '', '### Implementation and evidence', ''])
        catalog.extend([f"NIST SP 800-53 Rev. 5 · {MAP[p['id']][0]} · [Mapping rationale](STANDARDS.md)",''])
        for step in p['implementation_steps']:
            catalog.append(f'- **{step["owner"]}** — {step["action"]} {step["evidence"]}')
        catalog.extend(['', '### Validation targets', ''])
        for case in p['validation_scenarios']:
            catalog.append(f'- {case["id"]} · {case["setup"]} **{case["expected"]}** ({case["status"]})')
        catalog.extend(['', '### Sources', ''])
        for s in p['sources']:
            catalog.append(f'- [{s["title"]}]({s["url"]}) — {s["date"]}')
        catalog.append('')
    html = (ROOT/'guide.template').read_text().replace('@options@',''.join(options)).replace('@data@',json.dumps(risks,ensure_ascii=False).replace('<',r'\u003c'))
    html = html.replace('@matrix@',json.dumps(MAP))
    for name,body in files.items():
        mime = 'text/csv' if name.endswith('.csv') else 'text/markdown'
        html = html.replace('@'+name+'@','data:'+mime+';charset=utf-8;base64,'+b64encode(body.encode()).decode())
    return {**files, 'index.html':html, 'PROBLEM_STATEMENTS.md':'\n'.join(catalog)}


if __name__ == '__main__':
    for name, content in render().items():
        (ROOT/name).write_text(content)
