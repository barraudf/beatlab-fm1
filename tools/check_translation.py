#!/usr/bin/env python3
"""Check that a translation has the same structure as the English book.

Text may differ (that's the point). What must match: the pages, the block types in
order, and the things the reader copies onto the FM-1: panel marks, beat grids,
note tables, tempos and kits.

    python tools/check_translation.py fr
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from beatlab.build import load

# keys whose values are device facts, not words: they must be identical across languages
FACTS = {'marks', 'rows', 'bpm', 'kit', 'lit', 'view', 'screen', 'img', 'start', 'n', 'count', 'prog', 'layout', 'part'}


def shape(x, path='', out=None):
    """Flatten a page into (path, value) pairs: structure + facts, words left out."""
    out = [] if out is None else out
    if isinstance(x, dict):
        for k, v in x.items():
            if k.startswith('_'):
                continue
            if k in FACTS:
                out.append((f'{path}.{k}', repr(v)))
            else:
                shape(v, f'{path}.{k}', out)
    elif isinstance(x, list):
        out.append((path, f'list[{len(x)}]'))
        for i, v in enumerate(x):
            shape(v, f'{path}[{i}]', out)
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    lang = sys.argv[1]
    _, en = load('en')
    _, tr = load(lang)
    problems = 0
    if len(en) != len(tr):
        print(f'page count: en has {len(en)}, {lang} has {len(tr)}')
        problems += 1
    for i, (a, b) in enumerate(zip(en, tr), 1):
        sa, sb = dict(shape(a)), dict(shape(b))
        for k in sorted(set(sa) | set(sb)):
            if sa.get(k) != sb.get(k):
                print(f'page {i} ({a.get("title", a.get("layout"))!s:.30}) {k}: en={sa.get(k)} {lang}={sb.get(k)}')
                problems += 1
    print('OK: same structure as en' if not problems else f'{problems} difference(s)')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
