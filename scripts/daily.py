#!/usr/bin/env python3
"""The daily session's memory: what to do today, and whether the last changes to the procedure helped.

    python3 scripts/daily.py            today's brief: the measures, what to review, the track that is due
    python3 scripts/daily.py record --track P --reviewed a,b --defect 'a|number|0.3 should be 0.03' [--slip '...']
    python3 scripts/daily.py sweep      the sweeping sentences (only, needs, cannot ...) in the places changed today
    python3 scripts/daily.py check      the ledger and the procedure keep their own rules (also run by the tests)

The procedure is content/quantummap-daily.md; §B13 says how it changes itself. The ledger is content/daily.json:
  cadence   days between two runs of each track (§B4)
  runs      one entry per session: track, places reviewed, defects found, slips in the work, measures at the end
  changes   changes to the procedure on trial, each with the measure that decides whether it stays
"""
import argparse
import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build as qmap  # noqa: E402

LEDGER = ROOT / 'content' / 'daily.json'
PROCEDURE = ROOT / 'content' / 'quantummap-daily.md'
TRACKS = 'EDRLPCFTQ'
KINDS = ['fact', 'number', 'source', 'wording', 'link', 'road', 'layout']   # what a defect can be
VERDICTS = [None, 'kept', 'reverted']
MEASURES = {   # name: (what it counts, which way is better)
    'places': ('places on the map', 1),
    'pages': ('written place pages', 1),
    'path_cover': ('% of the steps before a place, over all learning paths, that have a written page', 1),
    'near': ('% of topics whose nearest topic is a learning neighbour', 1),
    'open_subfields': ('subfields not yet judged complete', -1),
    'loose_pages': ('site pages on no place', -1),
    'crowded': ('labels hidden by crowding', -1),
    'defect_rate': ('defects per 10 places reviewed, last 28 days', -1),
}
PROCEDURE_MAX = 26000            # bytes: the procedure is read whole every day, so it may not only grow
OPEN_MAX = 3                     # changes on trial at once; with more, no measure says which one helped
TRIAL_DAYS = (7, 35)
FIXED = ('<!-- fixed -->', '<!-- /fixed -->')   # the part only the site owner changes, and its fingerprint
FIXED_SHA = 'c17e8b424730f960'


def load():
    return json.loads(LEDGER.read_text())


def save(ledger):
    """One run and one change per line, so a day's diff is a line."""
    rows = lambda xs: '[' + ','.join('\n    ' + json.dumps(x, ensure_ascii=False) for x in xs) + ('\n  ]' if xs else ']')
    LEDGER.write_text(f'{{\n  "cadence": {json.dumps(ledger["cadence"])},\n  "runs": {rows(ledger["runs"])},\n'
                      f'  "changes": {rows(ledger["changes"])}\n}}\n')


def day(text):
    return date.fromisoformat(text)


# --- the map, measured ---

def paths(m):
    """The learning path of every place that has one, as the map lights it (map.js, trailOf): target -> steps."""
    P = m.places
    size = qmap.importance(m)
    lead = {x for p in P.values() for x in p.get('prereqs', [])}
    field = {x: m.continent(x) for x in P}
    memo = {}

    def chain(x, home):
        if (x, home) not in memo:
            before = [(p, chain(p, home)) for p in P[x].get('prereqs', [])]
            before.sort(key=lambda b: (-len(b[1]), field[b[0]] != home, -size.get(b[0], 0), P[b[0]]['name'].lower()))
            memo[x, home] = (before[0][1] if before else ()) + (x,)
        return memo[x, home]

    needs = {}
    def need(x):
        if x not in needs:
            needs[x] = {x}.union(*(need(p) for p in P[x].get('prereqs', [])))
        return needs[x]

    def topics(x):
        for c in m.children[x]:
            if P[c]['kind'] == 'topic':
                yield c
            yield from topics(c)

    out = {}
    for x, p in P.items():
        if p['kind'] == 'continent':
            continue
        base = x
        if p['kind'] == 'subfield':
            base = min(topics(x), key=lambda t: (-size[t], len(need(t)), t), default=None)
        else:
            while base and not P[base].get('prereqs') and base not in lead:
                base = P[base].get('parent')
        if not base or P[base]['kind'] in ('continent', 'subfield'):
            continue
        out[x] = chain(base, field[base]) + ((x,) if base != x and p['kind'] != 'subfield' else ())
    return out


def measures(m, ledger, today):
    trails = paths(m)
    steps = [s for x, t in trails.items() for s in t if s != x]
    pages, walk = qmap.catalogue(ROOT), qmap.crosswalk()
    attached = set(walk) | {qmap.page_key(r['href']) for p in m.places.values() for r in p.get('resources', [])}
    recent = [r for r in ledger['runs'] if day(r['date']) > today - timedelta(days=28)]
    read = sum(len(r['reviewed']) for r in recent)
    return {
        'places': len(m.places),
        'pages': sum(bool(p.get('page')) for p in m.places.values()),
        'path_cover': round(100 * sum(bool(m.places[s].get('page')) for s in steps) / len(steps), 1) if steps else 0,
        'near': qmap.layout_stats(m)['learning'],
        'open_subfields': sum(p['kind'] == 'subfield' and not p.get('children_complete') for p in m.places.values()),
        'loose_pages': sum(k not in attached for k in pages),
        'crowded': len(qmap.crowded(m)),
        'defect_rate': round(10 * sum(len(r['defects']) for r in recent) / read, 1) if read else None,
    }


# --- choosing the day's work ---

def last_runs(ledger):
    return {t: max((r['date'] for r in ledger['runs'] if t in r['track']), default=None) for t in TRACKS}


def due(m, ledger, now, today):
    """Tracks with work to do, the most overdue for its cadence first."""
    idle = {'D': not any(p['status'] == 'stub' for p in m.places.values()), 'C': not now['crowded'],
            'L': not now['loose_pages']}
    last = last_runs(ledger)
    wait = lambda t: (today - day(last[t])).days if last[t] else 365
    return sorted(((wait(t) / ledger['cadence'][t], wait(t), t) for t in TRACKS if not idle.get(t)), reverse=True)


def sample(m, ledger, today):
    """What to read today, drawn by the date so that nobody picks it: two places changed in the last session, two
    written pages and four summaries, those never read or read longest ago first. Where fewer were changed, or all of
    those were read the same day, more summaries make up the eight."""
    seen = {}
    for r in ledger['runs']:
        for x in r['reviewed']:
            seen[x] = r['date']
    rng = random.Random(today.isoformat())
    order = sorted(x for x, p in m.places.items() if p['kind'] != 'continent')
    rng.shuffle(order)
    order.sort(key=lambda x: seen.get(x, ''))
    newest = max((p.get('updated', '') for p in m.places.values()), default='')
    fresh = [x for x in order if m.places[x].get('updated') == newest and seen.get(x, '') < newest][:2]
    paged = [x for x in order if m.places[x].get('page') and x not in fresh][:2]
    plain = [x for x in order if not m.places[x].get('page') and x not in fresh][:8 - len(fresh + paged)]
    return fresh + paged + plain


SWEEPING = re.compile(r'\b(only|needs?|cannot|always|never|must|(?:is|are) called|every|impossible)\b', re.I)


def sweeping(m, today, root=ROOT):
    """The sentences with a sweeping word in the summaries and pages of the places updated today: the fault found most
    often is such a word with an exception."""
    out = []
    for x, p in sorted(m.places.items()):
        if p.get('updated') != today.isoformat():
            continue
        page = root / 'content' / 'pages' / f'{x}.md'
        for where, text in (('summary', p.get('summary') or ''), ('page', page.read_text() if p.get('page') else '')):
            out += [(x, where, ' '.join(s.split())) for s in re.split(r'(?<=[.;:?!])\s+|\n\n', text) if SWEEPING.search(s)]
    return out


def recurring(ledger, today, days=28):
    """Kinds of defect and slips met twice or more: each wants a guard (§B13)."""
    recent = [r for r in ledger['runs'] if day(r['date']) > today - timedelta(days=days)]
    count = Counter(d['kind'] for r in recent for d in r['defects'])
    return [(k, n) for k, n in count.most_common() if n > 1], [s for r in recent for s in r.get('slips', [])]


def value(measure, now, ledger, today, days=28):
    if measure.startswith('defects:'):   # defects of one kind per 10 places read
        recent = [r for r in ledger['runs'] if day(r['date']) > today - timedelta(days=days)]
        read = sum(len(r['reviewed']) for r in recent)
        return round(10 * sum(d['kind'] == measure[8:] for r in recent for d in r['defects']) / read, 1) if read else None
    return now[measure]


def brief(m, ledger, today):
    now = measures(m, ledger, today)
    before = next((r['measures'] for r in reversed(ledger['runs']) if r.get('measures')), {})
    out = [f'Daily brief, {today}', '', 'Measures (change since the last session)']
    for k, (what, _) in MEASURES.items():
        d = '' if now[k] is None or before.get(k) is None or now[k] == before[k] else f' ({now[k] - before[k]:+.4g})'
        out.append(f'  {k:15}{"-" if now[k] is None else now[k]:>7}{d:9} {what}')
    trial = [c for c in ledger['changes'] if not c['verdict']]
    out += ['', f'Changes on trial: {len(trial)} of {OPEN_MAX}']
    for c in trial:
        out.append(f'  {"DECIDE NOW" if day(c["due"]) <= today else "due " + c["due"]}  {c["id"]}: {c["measure"]} was '
                   f'{c["baseline"]}, is {value(c["measure"], now, ledger, today)}, should {c["expect"]}')
    kinds, slips = recurring(ledger, today)
    out += ['', 'Met twice or more in 28 days, so it wants a guard (§B13): ' +
            (', '.join(f'{k} {n}' for k, n in kinds) or 'nothing')] + [f'  slip: {s}' for s in slips[-6:]]
    out += ['', 'Review first (§B12):'] + [f'  {x}{" (page)" if m.places[x].get("page") else ""}  '
                                          f'{m.breadcrumb(x)}' for x in sample(m, ledger, today)]
    ranked = due(m, ledger, now, today)
    out += ['', 'Track, the most overdue first (days since it ran / its cadence):',
            '  ' + ', '.join(f'{t} {w if w < 365 else "never"}/{ledger["cadence"][t]}' for _, w, t in ranked)]
    count = Counter(s for x, t in paths(m).items() for s in t if s != x and not m.places[s].get('page'))
    out += ['', 'Track P: topics without a page that the most learning paths pass through',
            '  ' + ', '.join(f'{x} {n}' for x, n in count.most_common(10))]
    return '\n'.join(out)


# --- the rules the loop keeps about itself ---

def fixed_part(text):
    a, b = text.find(FIXED[0]), text.find(FIXED[1])
    return text[a:b] if 0 <= a < b else ''


def errors(ledger, text, ids=None):
    out = []
    cad = ledger['cadence']
    if sorted(cad) != sorted(TRACKS):
        out.append(f'cadence must name the tracks {TRACKS}')
    elif min(cad.values()) < 1 or sum(1 / v for v in cad.values()) > 1.001:
        out.append('cadence asks for more than one track a day; lengthen one before shortening another')
    if len(text.encode()) > PROCEDURE_MAX:
        out.append(f'the procedure is {len(text.encode())} bytes, over {PROCEDURE_MAX}: cut or merge a rule before adding one')
    if hashlib.sha256(fixed_part(text).encode()).hexdigest()[:16] != FIXED_SHA:
        out.append('the fixed part of the procedure (§B0) has changed; only the site owner changes it')
    dates = [r['date'] for r in ledger['runs']]
    if dates != sorted(dates):
        out.append('runs are not in order of date')
    for r in ledger['runs']:
        for d in r['defects']:
            if d['kind'] not in KINDS:
                out.append(f'{r["date"]}: unknown kind of defect {d["kind"]!r} (one of {", ".join(KINDS)})')
            if d['id'] not in r['reviewed']:
                out.append(f'{r["date"]}: defect in {d["id"]}, which is not among the places reviewed')
        for x in r['reviewed']:
            if ids is not None and x not in ids:
                out.append(f'{r["date"]}: reviewed {x}, which is not a place')
    opened = Counter(c['opened'] for c in ledger['changes'])
    out += [f'{d}: {n} changes opened in one day; one at a time' for d, n in opened.items() if n > 1]
    if sum(not c['verdict'] for c in ledger['changes']) > OPEN_MAX:
        out.append(f'more than {OPEN_MAX} changes on trial')
    for c in ledger['changes']:
        for k in ('id', 'opened', 'change', 'because', 'measure', 'baseline', 'expect', 'due'):
            if k not in c or c[k] == '':
                out.append(f'change {c.get("id")}: no {k}')
        if c.get('measure') not in MEASURES and c.get('measure') not in [f'defects:{k}' for k in KINDS]:
            out.append(f'change {c.get("id")}: {c.get("measure")!r} is not something this script measures')
        if c.get('verdict') not in VERDICTS or (c.get('verdict') and not c.get('result')):
            out.append(f'change {c.get("id")}: a verdict is kept or reverted, with its result')
        if 'due' in c and 'opened' in c and not TRIAL_DAYS[0] <= (day(c['due']) - day(c['opened'])).days <= TRIAL_DAYS[1]:
            out.append(f'change {c.get("id")}: a trial lasts {TRIAL_DAYS[0]} to {TRIAL_DAYS[1]} days')
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--date', type=day, default=date.today())
    sub = ap.add_subparsers(dest='command')
    sub.add_parser('brief')
    sub.add_parser('check')
    sub.add_parser('sweep')
    r = sub.add_parser('record')
    r.add_argument('--track', required=True, choices=list(TRACKS))
    r.add_argument('--reviewed', default='', help='ids read, separated by commas')
    r.add_argument('--defect', action='append', default=[], help='id|kind|what was wrong; kinds: ' + ', '.join(KINDS))
    r.add_argument('--slip', action='append', default=[], help='a mistake in the work itself, caught before the commit')
    args = ap.parse_args(argv)
    ledger, m = load(), qmap.load()
    if args.command == 'record':
        run = {'date': args.date.isoformat(), 'track': args.track, 'reviewed': [x for x in args.reviewed.split(',') if x],
               'defects': [dict(zip(('id', 'kind', 'what'), d.split('|', 2))) for d in args.defect], 'slips': args.slip}
        if any(len(d) < 3 for d in run['defects']):
            sys.exit("a defect is 'id|kind|what was wrong'")
        ledger['runs'].append(run)
        run['measures'] = measures(m, ledger, args.date)
    if args.command == 'sweep':
        print('\n'.join(f'{x} ({where}): {s}' for x, where, s in sweeping(m, args.date)) or 'No sweeping sentences.')
        return
    problems = errors(ledger, PROCEDURE.read_text(), m.places)
    if problems:
        sys.exit('\n'.join(problems) + ('\nNothing recorded.' if args.command == 'record' else ''))
    if args.command == 'record':
        save(ledger)
        print('Recorded', run['date'], run['track'], run['measures'])
    elif args.command == 'check':
        print('The daily ledger and the procedure keep their rules.')
    else:
        print(brief(m, ledger, args.date))


if __name__ == '__main__':
    main()
