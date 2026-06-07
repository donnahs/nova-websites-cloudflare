#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SITES = ROOT / 'sites'

required_assets = {
    'customer-support-agent': ['support_agent.logic.js'],
}

errors = []
for site in sorted([p for p in SITES.iterdir() if p.is_dir()]):
    index = site / 'index.html'
    if not index.exists():
        errors.append(f'{site.name}: missing index.html')
        continue
    html = index.read_text(errors='ignore')
    if '<html' not in html.lower() and '<!doctype' not in html.lower():
        errors.append(f'{site.name}: index.html does not look like HTML')
    for asset in required_assets.get(site.name, []):
        if not (site / asset).exists():
            errors.append(f'{site.name}: missing required asset {asset}')

if errors:
    print('FAIL')
    for e in errors:
        print('-', e)
    sys.exit(1)

print(f'OK: {len([p for p in SITES.iterdir() if p.is_dir()])} deployable site folders validated')
for site in sorted([p for p in SITES.iterdir() if p.is_dir()]):
    print(f'- {site.name}: {site.relative_to(ROOT)}/index.html')
