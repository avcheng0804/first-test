#!/usr/bin/env python3
"""Prepare an offline fixture run. Never calls models or records human replies."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse
import run_tools as rt
import prepare_intake as intake

CASES = ('normal', 'missing-applicant-rule', 'closed-offer', 'relationship-conflict')


def public_sources(case):
    index = rt.read(case / 'public-sources.json')
    rt.require(index.get('fixture') is True, 'Public source index must declare fixture')
    pages, seen = [], set()
    for entry in index['pages']:
        url = entry['url']
        rt.require(urlparse(url).scheme == 'https' and urlparse(url).netloc == 'example.org', 'Fixture URLs must use https://example.org')
        rt.require(url not in seen, 'Duplicate fixture URL')
        seen.add(url)
        path = rt.inside(case / entry['file'], case / 'public')
        rt.require(path.suffix == '.html' and entry['content_type'] == 'text/html' and entry['status'] == 200, 'Expected successful HTML fixture')
        content = path.read_text(encoding='utf-8')
        pages.append({**entry, 'sha256': hashlib.sha256(content.encode()).hexdigest(), 'body': content})
    rt.require(pages, 'Empty fixture corpus')
    return {'mode': 'offline_fixture', 'as_of': index['as_of'], 'pages': pages,
            'limits': ['Invented static pages. Read body as the source; never fetch these URLs.',
                       'Successful source retrieval means reading the fixture body, not live web verification.',
                       'Count inspected fixture pages in open_attempts; no web queries are performed.',
                       'This corpus is the full bounded test universe, not evidence of real-world search coverage.']}


def prepare(case_name, run_name, fresh_agents=False, host='Deterministic fixture host', interactive=False):
    rt.require(case_name in CASES, 'Unknown test case')
    rt.require(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}', run_name), 'Use a simple unique run name')
    root = rt.ROOT
    case = root / 'test-data' / case_name
    data = rt.read(case / 'intake.json')
    rt.require(data['retrieval']['mode'] == 'mock' and data['context']['availability'] == 'mock', 'Test intake must be mock')
    rt.require(data['context'] == rt.read(case / 'context.json'), 'Standalone context differs from intake')
    rt.require(data['public_brief']['text'] == (case / 'public-brief.md').read_text(), 'Standalone brief differs from intake')
    corpus = public_sources(case)
    run = root / 'work/runs' / run_name
    dest = root / 'work/pilot-inputs' / run_name
    rt.require(not run.exists() and not dest.exists(), 'Run or intake name already exists; choose a new name')
    rt.tracker_snapshot(case / 'tracker.csv', corpus['as_of'])
    receipt = intake.prepare(case / 'intake.json', dest)
    rt.require(receipt['status'] != 'blocked', 'Fixture intake has blockers')
    caps = dest / 'capabilities.json'
    caps.write_text(json.dumps({'fresh_agents': fresh_agents, 'web': False, 'host': host,
                               'enforcement': 'instruction-based', 'offline_fixture': True})+'\n')
    rt.init(run, dest / 'public-brief.md', case / 'tracker.csv', caps, dest / 'context.json',
            fixture=True, date=corpus['as_of'], applicant_id='mock-applicant', title=data['title'])
    manifest = rt.read(run / 'manifest.json')
    manifest['fixture_public_sources'] = corpus
    manifest['test_case'] = case_name
    manifest['review_mode'] = 'interactive' if interactive else 'scripted'
    manifest['test_limits'] = ['Fictional data; no real funding-workflow completion or live web research.',
                               'Fresh model execution must be evidenced by actual host receipts.']
    rt.store(run, 'manifest.json', manifest)
    return {'run': str(run.relative_to(root)), 'mode': 'fixture', 'case': case_name,
            'review_mode': manifest['review_mode'],
            'next': f'python3 scripts/run_tools.py prepare work/runs/{run_name} prospect-finder'}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('case', choices=CASES)
    p.add_argument('--run', required=True)
    p.add_argument('--fresh-agents', action='store_true', help='Host can actually dispatch fresh workers')
    p.add_argument('--host', default='Deterministic fixture host')
    p.add_argument('--interactive', action='store_true', help='Wait for user replies; reject scripted approval events')
    a = p.parse_args()
    try:
        print(json.dumps(prepare(a.case, a.run, a.fresh_agents, a.host, a.interactive), indent=2))
    except (rt.Blocked, intake.IntakeError, OSError, ValueError, KeyError) as exc:
        p.exit(2, f'Test run not prepared: {exc}\n')
