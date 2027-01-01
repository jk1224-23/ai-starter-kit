"""Editorial mappings to NIST SP 800-53 Rev. 5. These are partial relationships."""
import csv
import io

MAP = {
 'PS-01': ('AC-3 / AC-6', 'Access enforcement and least privilege', 'Compare requester scope with each target decision and actual fields returned.'),
 'PS-02': ('AC-5 / AC-3', 'Separation of duties and access enforcement', 'Separate approver and executor. Bind the approved payload and reject replay.'),
 'PS-03': ('CP-10 / AU-3', 'Recovery and audit record content', 'Reconcile a lost response against the authoritative transaction log. Idempotency requires an application design.'),
 'PS-04': ('SI-10 / AC-4', 'Input validation and information flow enforcement', 'Check arguments and destinations independently of retrieved instructions.'),
 'PS-05': ('SI-7 / SI-10', 'Information integrity and input validation', 'Verify origin, version and expiry. An intact record can still be stale.'),
 'PS-06': ('SC-5 / SC-6', 'Denial of service protection and resource availability', 'Exercise concurrent reservations at the shared limit. Business impact thresholds must be set separately.'),
 'PS-07': ('CP-2 / CP-4 / CP-10', 'Contingency planning, testing and recovery', 'Demonstrate restricted fallback during an outage and rollback of a failed pilot.'),
 'PS-08': ('CM-3 / CM-5', 'Change control and restrictions on changes', 'Require independent authorization for changed capabilities and retain release evidence.'),
}


def resources(risks):
    lines = ['# Standards and test crosswalk', '',
        'Use these partial mappings to plan a review. They do not certify compliance or prescribe the application-specific tests. Validate applicability with your control owner.', '',
        'Control identifiers reference [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final). Each register row inherits the problem-level mapping. Validate the individual control relationship before signing off.', '',
        '| Problem | NIST controls | Control objective | Application check | Test range |',
        '|---|---|---|---|---|']
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['Problem','NIST SP 800-53 Rev 5','Scenario','Setup','Expected','Observe','Accountable owner','Environment','Result','Evidence URL','Reviewer','Residual risk','Due date','Exception expiry'])
    for p in risks:
        key = p['id']
        codes, objective, check = MAP[key]
        cases = p['validation_scenarios']
        lines.append(f"| {key} · {p['nav_title']} | {codes} | {objective} | {check} | V01–V{len(cases):02} |")
        for v in cases:
            writer.writerow([key,codes,v['id'],v['setup'],v['expected'],v['observations_required'],
                             p['implementation_steps'][-1]['owner'],'','Not assessed','','','','',''])
    lines.extend(['','## Additional references','',
        '- PS-01 · [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) informs resource-level checks across trust boundaries.',
        '- PS-03 · [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) covers HTTP retry semantics. Verify business effects separately.',
        '- PS-08 · [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) practices PS.1 and PW.7 cover code protection and code review or analysis.', ''])
    return {'STANDARDS.md':'\n'.join(lines), 'control-register.csv':stream.getvalue()}
