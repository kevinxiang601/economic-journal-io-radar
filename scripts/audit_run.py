#!/usr/bin/env python3
"""Check work completion separately from Markdown formatting; never infer completion from a file."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def audit(state):
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    track = state.get('track')
    require(track in ('economics', 'management'), 'Set the research track')
    expected = ({'AER','JPE','QJE','JET','IIO','RAND J','Econometrica','ReStud','NBER'}
                if track == 'economics' else
                {x['code'] for x in json.loads((Path(__file__).parent.parent/'references/management-journals.json').read_text())})
    channels = state.get('channels', {})
    for code in sorted(expected):
        row = channels.get(code, {})
        require(len(set(row.get('independent_sources', []))) >= 2, f'{code}: check two independent channels')
        require(bool(row.get('reconciliation')), f'{code}: record channel differences and outcome')
        require(bool(row.get('evidence')), f'{code}: record channel evidence')
    require(state.get('history_checked') is True, 'Finish cross-track and cross-version historical deduplication')
    require(state.get('laureates_checked') is True, 'Finish relevant laureate-author omission check')
    inventory = set(state.get('inventory', []))
    manifests = state.get('inventory_files', [])
    require(bool(manifests), 'Link original candidate manifests, including NBER when applicable')
    discovered = set()
    def scan(value):
        if isinstance(value, list):
            for x in value: scan(x)
        elif isinstance(value, dict):
            ident = value.get('doi') or value.get('DOI') or value.get('id')
            if isinstance(ident, str) and (ident.lower().startswith(('10.','https://doi.org/')) or re.fullmatch(r'w\d+',ident,re.I)):
                ident = ident.lower().removeprefix('https://doi.org/')
                discovered.add(ident.removeprefix('10.3386/') if ident.startswith('10.3386/w') else ident)
            for key in ('candidates','results','journals','items','openalex_only'):
                if key in value: scan(value[key])
    for file in manifests:
        try:
            scan(json.loads(Path(file).read_text()))
        except (OSError,ValueError) as exc:
            errors.append(f'Read original candidate manifest {file}: {exc}')
    require(discovered == inventory, 'Reconcile inventory against complete original candidate manifests')
    require(state.get('inventory_frozen') is True, 'Finish discovery and freeze the candidate union')
    decisions = state.get('decisions', {})
    pending = []
    for ident in sorted(inventory):
        row = decisions.get(ident, {})
        status = row.get('status')
        require(status in ('include','exclude','duplicate','unverified'), f'{ident}: finish screening')
        require(bool(row.get('reason')), f'{ident}: record evidence-based screening reason')
        if status == 'include':
            require(all(row.get(k) for k in ('metadata_evidence','abstract_evidence','method_evidence')), f'{ident}: verify metadata, full abstract and method')
            require(row.get('translation_checked') is True and row.get('explanation_checked') is True, f'{ident}: finish reading-content review')
        if status == 'unverified':
            pending.append(ident)
            require(len(set(row.get('attempts', []))) >= 2 and bool(row.get('gap')), f'{ident}: investigate alternatives and specify remaining evidence gap')
    require(not (set(decisions)-inventory), 'Reconcile decisions missing from candidate inventory')
    require(state.get('differences_closed') is True, 'Finish or evidence-bound all channel differences')
    report = Path(state.get('report', ''))
    require(report.is_file(), 'Write the complete same-date report')
    if report.is_file():
        text = report.read_text()
        require('（已下载）' not in text, 'Remove download-status markers')
        main = text.split('## 已收录清单')[0].casefold()
        for ident, row in decisions.items():
            if row.get('status') == 'include':
                require(ident.casefold() in main, f'{ident}: write retained entry into report')
        r = subprocess.run([sys.executable,str(Path(__file__).with_name('audit_digest.py')),str(report)], capture_output=True,text=True)
        require(r.returncode == 0, 'Fix digest audit: '+r.stdout.strip())
        if r.returncode == 0:
            n = sum(x.get('status') == 'include' and x.get('placement') != 'observation' for x in decisions.values())
            require(json.loads(r.stdout)['main_entries'] == n, 'Reconcile written entries with included decisions')
    require(state.get('cumulative_checked') is True, 'Rebuild and verify unique cumulative records')
    require(state.get('active_jobs') == [], 'Wait for active collection/tool jobs')
    return {'ok':not errors,'status':'incomplete' if errors else 'complete_with_source_gaps' if pending else 'complete',
            'next_action':errors[0] if errors else 'Deliver report; disclose material source gaps briefly if needed',
            'errors':errors,'unverified':pending}


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',type=Path,required=True)
    p.add_argument('--output',type=Path)
    a=p.parse_args()
    result=audit(json.loads(a.state.read_text()))
    if a.output:
        a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result['ok'] else 1)
