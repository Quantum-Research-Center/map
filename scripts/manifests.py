#!/usr/bin/env python3
"""Refresh the map's copies of the component repositories' manifests (content/components/<name>.json).

Each part of the site (news, courses, research, tools) lives in its own repository and publishes qrc.json: its pages,
the places of the map each one concerns, and for the courses their outlines. The map draws its layers from these
copies, so its build never needs the network. This reads each manifest from a checkout beside this repository, else
from the live site, and keeps the committed copy when a manifest cannot be read.

    python3 scripts/manifests.py [NAME ...]
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://quantumresearch.center'
# name: the folder the site serves the repository under.
COMPONENTS = {'education': 'education', 'news': 'news', 'research': 'research', 'software': 'software'}


def fetch(name):
    checkout = ROOT.parent / name / 'qrc.json'
    if checkout.is_file():
        text, source = checkout.read_text(), checkout
    else:
        source = f'{SITE}/{COMPONENTS[name]}/qrc.json'
        with urllib.request.urlopen(urllib.request.Request(source, headers={'User-Agent': 'qrc-component-build/1.0'}), timeout=30) as reply:
            text = reply.read().decode()
    manifest = json.loads(text)
    if manifest.get('contract') != 1 or manifest.get('mount') != COMPONENTS[name] or not isinstance(manifest.get('pages'), list):
        raise ValueError(f'{source} is not a contract-1 manifest for {name}')
    (ROOT / 'content/components').mkdir(exist_ok=True)
    (ROOT / f'content/components/{name}.json').write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + '\n')
    print(f'content/components/{name}.json: {len(manifest["pages"])} pages, from {source}')


def main(names):
    failed = []
    for name in names or sorted(COMPONENTS):
        try:
            fetch(name)
        except (OSError, ValueError) as problem:
            failed.append(name)
            print(f'{name}: kept the committed copy ({problem})', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
