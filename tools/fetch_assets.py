#!/usr/bin/env python3
"""Fetch the SLOOP screen images used in the manual into assets/sloop/.

They come from the SLOOP repo (github.com/isod89/sloop-fm1) at the commit pinned in
SLOOP_VERSION, and are cropped out of SLOOP's composite screenshots. They are not
committed here, because their licence is SLOOP's to give.

    python tools/fetch_assets.py            # uses the pinned commit
    python tools/fetch_assets.py --src ~/dev/sloop-fm1   # use a local checkout instead
"""
import argparse, os, subprocess, tempfile
from contextlib import nullcontext
from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'sloop')
REPO = 'https://github.com/isod89/sloop-fm1.git'

# Composite screenshot -> grid of named tiles: (file, x starts, y starts, tile size, names by row)
COMPOSITES = [
    ('sloop-screens.png', [36, 554, 1072], [36, 632, 1228], 480,
     [['drums-grid', 'drums-kit', 'seq-layer'], ['mix-layer', 'save-layer', 'phys'], ['fm6', 'sel-layer', 'visualiser']]),
    ('sloop-2.6-screens.png', [36, 554, 1072], [36, 632, 1228], 480,
     [['tracks-26', 'punch-26', 'insert-page'], ['lfo2-page', 'seq-step', 'texture-page'], ['midi-page', 'midi2-page', 'midi-learn']]),
    ('screens.png', [16, 392, 768, 1144], [16, 392, 768], 360,
     [['logo', 'tracks-rec', 'drums-techno', 'drums-kit-old'], ['presets', 'punch-layer', 'steps-old', 'key-old'],
      ['mix-old', 'erase-layer', 'free-take', 'fx-page']]),
]
SINGLES = ['live-tracks', 'live-grid', 'layer-steps', 'layer-punch-on']


def pinned():
    with open(os.path.join(ROOT, 'SLOOP_VERSION')) as f:
        vals = dict(line.split('=', 1) for line in f.read().split() if '=' in line)
    return vals['commit'], vals['version']


def checkout(commit, dest):
    run = lambda *a: subprocess.run(['git', *a], cwd=dest, check=True, stdout=subprocess.DEVNULL)
    run('init', '-q')
    run('remote', 'add', 'origin', REPO)
    run('fetch', '-q', '--depth', '1', 'origin', commit)
    run('checkout', '-q', 'FETCH_HEAD')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', help='a local SLOOP checkout to use instead of fetching')
    a = ap.parse_args()
    commit, version = pinned()
    ctx = nullcontext(os.path.expanduser(a.src)) if a.src else tempfile.TemporaryDirectory()
    with ctx as src:
        if not a.src:
            print(f'Fetching SLOOP {version} ({commit[:7]})…')
            checkout(commit, src)
        screens = os.path.join(src, 'assets', 'screens')
        os.makedirs(OUT, exist_ok=True)
        n = 0
        for fn, xs, ys, size, names in COMPOSITES:
            im = Image.open(os.path.join(screens, fn)).convert('RGB')
            for r, y in enumerate(ys):
                for col, x in enumerate(xs):
                    tile = im.crop((x, y, x + size, y + size))
                    if size != 480:
                        tile = tile.resize((480, 480), Image.LANCZOS)
                    tile.save(os.path.join(OUT, names[r][col] + '.png'))
                    n += 1
        for name in SINGLES:
            Image.open(os.path.join(screens, name + '.png')).convert('RGB').save(os.path.join(OUT, name + '.png'))
            n += 1
        # the sailboat logo, black made transparent for the dark cover
        logo = Image.open(os.path.join(src, 'assets', 'logo', 'sloop-logo.png')).convert('RGB')
        r, g, b = logo.split()
        alpha = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: min(255, int(v * 1.6)))
        logo.putalpha(alpha)
        logo.save(os.path.join(OUT, 'sloop-logo-t.png'))
        n += 1
    print(f'{n} images -> {os.path.relpath(OUT, ROOT)}/')


if __name__ == '__main__':
    main()
