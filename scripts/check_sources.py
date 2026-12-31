#!/usr/bin/env python3
"""Look up the cited works of the given places in Crossref and arXiv, and print those whose record does not match.

    python3 scripts/check_sources.py bohr-model supersymmetry

A match means that the work exists as cited: title, volume, first page or article number, and year. It does not mean that
the work says what the place says; that takes reading. Books and proceedings often need a look by hand. Needs the network,
so no test runs it; only the citations are sent.
"""
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build as qmap  # noqa: E402


def get(url):
    for wait in (3, 6, 12, 0):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'reference-check/1.0'}), timeout=20).read().decode()
        except (OSError, urllib.error.URLError) as e:
            error = e
            time.sleep(wait)
    raise error


def plain(text):
    text = unicodedata.normalize('NFD', re.sub('<[^>]*>', '', text)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', text).strip()


def journal(source, items):
    """Whether one of Crossref's hits is the cited work, and the hits in words."""
    m = re.search(r'(\S+), (\S+) \((\d{4})\)', source)
    hits = []
    for i in items:
        title, volume = (i.get('title') or [''])[0], i.get('volume', '')
        page = i.get('article-number') or i.get('page', '').split('-')[0]
        year = (i.get('published') or {'date-parts': [[0]]})['date-parts'][0][0] or 0
        if m and page and page.lstrip('0') == re.split('[–-]', m[2])[0].lstrip('0') and abs(int(m[3]) - year) <= 1:
            named = plain(title) and (plain(title)[:45] in plain(source) or plain(title)[:45].split(' ', 1)[-1] in plain(source))
            if m[1] == volume or (named and not volume):   # volume, page and year fix a paper, however its title is typeset
                return True, []
        hits.append(f'{title[:90]} | {(i.get("container-title") or [""])[0]} {volume}, {page} ({year})')
    return False, hits


def look(source):
    try:
        arxiv = re.search(r'arXiv:([\w.\-/]+\d)', source)
        if arxiv:
            found = re.findall(r'<title>(.*?)</title>', get('https://export.arxiv.org/api/query?id_list=' + arxiv[1]), re.S)[1:]
            return source, bool(found) and plain(found[0])[:60] in plain(source), found
        url = 'https://api.crossref.org/works?rows=4&select=title,volume,page,article-number,published,container-title&query.bibliographic='
        return (source, *journal(source, json.loads(get(url + urllib.parse.quote(source)))['message']['items']))
    except (OSError, ValueError) as e:
        return source, False, [f'not looked up: {e!r}']


def main(ids):
    m = qmap.load()
    if not ids or any(x not in m.places for x in ids):
        sys.exit('usage: check_sources.py PLACE-ID ...  (unknown: ' + ', '.join(x for x in ids if x not in m.places) + ')')
    with ThreadPoolExecutor(2) as pool:   # what Crossref asks of anonymous callers
        found = list(pool.map(look, dict.fromkeys(s for x in ids for s in m.places[x].get('sources', []))))
    for source, ok, hits in found:
        if not ok:
            print('LOOK', source, *('     ~ ' + ' '.join(h.split()) for h in hits[:3]), sep='\n')
    print(f'{len(found)} works, {sum(ok for _, ok, _ in found)} match')


if __name__ == '__main__':
    main(sys.argv[1:])
