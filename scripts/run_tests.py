#!/usr/bin/env python3
"""Run every test in tests/, several processes at a time: the same tests as `python3 -m unittest discover -s tests`, sooner.

The tests are found by unittest itself, so a new one is never left out, and are divided into groups of whole classes, a
long class into several. The budgets (test_map_budgets) time the drawing, so they run alone, after the rest.

    python3 scripts/run_tests.py
"""
import re
import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKERS = 4   # each may run its own browser
LONGEST = 5   # tests in one group
ALONE = 'test_map_budgets'


def flat(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from flat(test)
        else:
            yield test.id()


def run(group):
    name, ids = group
    start = time.time()
    done = subprocess.run([sys.executable, '-m', 'unittest', *ids], cwd=ROOT / 'tests', capture_output=True, text=True)
    output = done.stdout + done.stderr
    ran = re.search(r'^Ran (\d+) test', output, re.M)
    skipped = re.search(r'skipped=(\d+)', output)
    ok = done.returncode == 0 and ran and int(ran[1]) == len(ids)
    print(f'{"ok    " if ok else "FAILED"} {time.time() - start:4.0f} s  {len(ids):3} tests  {name}'
          + (f' ({skipped[1]} skipped)' if skipped else ''), flush=True)
    return ok, name, output


def main():
    loader = unittest.TestLoader()
    ids = list(flat(loader.discover(str(ROOT / 'tests'))))
    if loader.errors or not ids:
        sys.exit('\n'.join(loader.errors) or 'no tests found')
    classes = {}
    for test in ids:
        classes.setdefault(test.rsplit('.', 1)[0], []).append(test)
    groups, alone = [], []
    for name, tests in classes.items():
        if name.startswith(ALONE):
            alone.append((name, tests))
            continue
        parts = -(-len(tests) // LONGEST)
        groups += [(name + (f' {i + 1}/{parts}' if parts > 1 else ''), tests[i::parts]) for i in range(parts)]
    groups.sort(key=lambda g: -len(g[1]))
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(run, groups))
    results += [run(group) for group in alone]
    failed = [(name, output) for ok, name, output in results if not ok]
    for name, output in failed:
        print(f'\n=== {name} ===\n' + '\n'.join(output.splitlines()[-40:]))
    print(f'{len(ids)} tests, {"all passed" if not failed else f"{len(failed)} groups failed"}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
