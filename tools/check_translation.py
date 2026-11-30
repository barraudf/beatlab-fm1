#!/usr/bin/env python3
"""Check that a translation has the same structure as the English book.

Text may differ (that's the point). What must match:
- strings.yaml keys (and {bpm}/{kit} placeholders in howto)
- page count, layout, part and block types/order
- device facts the reader copies onto the FM-1: panel marks, beat grids,
  synth preset names, note/key numbers, tempos, kits, and step action keys.

    python tools/check_translation.py fr
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from beatlab.build import load

# Keys whose entire value is a device fact or layout setting (must match en verbatim)
FACTS = {
    'marks', 'bpm', 'kit', 'lit', 'view', 'screen', 'img', 'start', 'n', 'count',
    'layout', 'part', 'class', 'style', 'ratio', 'colour', 'letter',
    'key_numbers', 'key_text', 'black_labels', 'white_labels', 'tags', 'dim',
    'first', 'small', 'grid', 'keylist',
}


def shape(x, path='', parent='', out=None):
    """Flatten a page into (path, signature) pairs: structure + device facts, words left out."""
    out = [] if out is None else out
    if isinstance(x, dict):
        keys = sorted(k for k in x if not k.startswith('_'))
        out.append((path or '$', 'keys:' + ','.join(keys)))
        page_kind = x.get('layout', '') if path == '' else parent
        for k in keys:
            v = x[k]
            p = f'{path}.{k}'
            if k == 'screen' and isinstance(v, dict):
                # a screen block: the image is a fact, the caption is text
                out.append((p, repr((sorted(v), v.get('img'), v.get('width')))))
            elif k in FACTS:
                out.append((p, repr(v)))
            elif k == 'rows':
                if page_kind in ('recipe', 'minirec'):
                    out.append((p, repr(v)))
                elif parent == 'table':
                    out.append((p, repr([len(r) for r in v])))
                elif parent == 'soundtab':
                    out.append((p, repr([r[1:] for r in v])))
                elif parent in ('notetable', 'table_notes'):
                    out.append((p, repr([[c if isinstance(c, (int, list)) else 'TEXT' for c in r] for r in v])))
                else:
                    shape(v, p, k, out)
            elif k == 'table' and parent == 'brec':
                shape(v, p, 'table_notes', out)
            elif k == 'prog':
                out.append((p, repr([r[0] for r in v])))
            elif k == 'callouts':
                out.append((p, repr([(c[0], c[2], c[3], c[4]) for c in v])))
            elif k == 'songline':
                out.append((p, repr([s[0] for s in v])))
            elif k == 'tempos':
                out.append((p, repr([t[1] for t in v])))
            elif k == 'plan':
                out.append((p, repr([len(f) if isinstance(f, list) else 1 for f in v])))
            else:
                shape(v, p, k, out)
    elif isinstance(x, list):
        out.append((path, f'list[{len(x)}]'))
        for i, v in enumerate(x):
            shape(v, f'{path}[{i}]', parent, out)
    return out


def check_strings(en_s, tr_s, lang):
    """Ensure strings.yaml has the same keys as en and keeps required placeholders."""
    problems = 0

    def walk(a, b, path=''):
        nonlocal problems
        if isinstance(a, dict):
            if not isinstance(b, dict):
                print(f'strings.yaml {path or "$"}: expected mapping, got {type(b).__name__}')
                problems += 1
                return
            for k in sorted(set(a) | set(b), key=str):
                p = f'{path}.{k}' if path else str(k)
                if k not in b:
                    print(f'strings.yaml missing key: {p}')
                    problems += 1
                elif k not in a:
                    print(f'strings.yaml extra key: {p}')
                    problems += 1
                else:
                    walk(a[k], b[k], p)

    walk(en_s, tr_s)
    howto = tr_s.get('howto', '')
    for ph in ('{bpm}', '{kit}'):
        if ph not in str(howto):
            print(f'strings.yaml howto ({lang}) is missing placeholder {ph}')
            problems += 1
    return problems


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    lang = sys.argv[1]
    en_s, en = load('en')
    tr_s, tr = load(lang)
    problems = check_strings(en_s, tr_s, lang)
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
