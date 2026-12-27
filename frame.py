"""The Quantum Research Center site's frame, which every page of this repository is built inside.

The site publishes its frame as assets/shell.json (contract 1): the head every page loads, the site bar and its
pieces (logo, navigation links), the footer, the MathJax tags, the six fields of the quantum map with their colours,
and the content versions of its shared scripts and stylesheets. {root} stands where a page puts the path up to the
site's root. The frame is read, in order, from the QRC_SHELL variable, a checkout of the site beside this repository,
or the live site.
This repository is served at <site>/map/. (Until 2026-12-27 the map was at /quantum-map/ and was the site's
home page; the site forwards the old pages.)
"""
import json
import os
import posixpath
import re
import urllib.request
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MOUNT = 'map'
CONTRACT = 1
SITE = 'https://quantumresearch.center'
SIBLING = ROOT.parent / 'quantumresearchcenter'


def _read(source):
    if re.match(r'https?://', source):
        request = urllib.request.Request(source, headers={'User-Agent': 'qrc-component-build/1.0'})
        with urllib.request.urlopen(request, timeout=60) as reply:
            return json.loads(reply.read().decode())
    return json.loads(Path(source).read_text())


@lru_cache(maxsize=None)
def shell():
    local = SIBLING / 'assets/shell.json'
    source = os.environ.get('QRC_SHELL') or (str(local) if local.is_file() else f'{SITE}/assets/shell.json')
    frame = _read(source)
    if frame.get('contract') != CONTRACT:
        raise SystemExit(f'{source}: shell contract {frame.get("contract")}, this build expects {CONTRACT}')
    return frame


def up(source):
    """The path from a page of this repository (a path inside it, e.g. computing/01-x.html) up to the site's root."""
    return '../' * (source.count('/') + 1)


def site_path(directory, url):
    """The site path a relative URL written in a page of `directory` points to (None if it leaves the site)."""
    directory = Path(directory).resolve()
    if not directory.is_relative_to(ROOT):
        return None  # a page built elsewhere (a test's temporary folder): its site path is unknown
    rel = posixpath.normpath(posixpath.join(MOUNT, directory.relative_to(ROOT).as_posix(), url))
    return None if rel.startswith('..') else rel


def site_files():
    """A checkout of the site's repository, for builds that copy its static files (a course's offline edition):
    QRC_SITE, or the checkout beside this repository."""
    path = Path(os.environ.get('QRC_SITE') or SIBLING)
    if not (path / 'styles.css').is_file():
        raise SystemExit(f'no checkout of the site at {path}; set QRC_SITE')
    return path

