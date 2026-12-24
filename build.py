#!/usr/bin/env python3
"""Generate data.json from ~/workspace/goals/vc/files/brief-*.json
Papers: if papers-YYYY-MM-DD.json exists, it overrides brief papers (detailed version).
Usage: python3 build.py
"""
import json, glob, os, re
SRC = os.path.expanduser('~/workspace/goals/vc/files')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.json')
issues = []
for path in sorted(glob.glob(os.path.join(SRC, 'brief-*.json'))):
    m = re.search(r'brief-(\d{4}-\d{2}-\d{2})\.json$', path)
    if not m: continue
    date = m.group(1)
    with open(path, encoding='utf-8') as f: issue = json.load(f)
    issue.setdefault('date', date)
    papers_path = os.path.join(SRC, f'papers-{date}.json')
    if os.path.exists(papers_path):
        with open(papers_path, encoding='utf-8') as f: issue['papers'] = json.load(f)
    issues.append(issue)
issues.sort(key=lambda x: x['date'], reverse=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump({'issues': issues}, f, ensure_ascii=False, indent=2)
for i in issues:
    n = sum(len(i.get(k, [])) for k in ['highlights','sectorNews','financing','papers','viewpoints'])
    print(i['date'], n, 'items', {k: len(i.get(k, [])) for k in ['highlights','sectorNews','financing','papers','viewpoints']})
print('wrote', OUT)
