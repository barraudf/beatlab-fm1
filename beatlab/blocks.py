"""Turns the blocks in content/<lang>/*.yaml into HTML. See CONTRIBUTING.md for the block list."""
import base64, os, re
from .markup import inline, paras, act_tag
from .panel import fm1, BLACK_NAMES
from . import data as D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, 'assets', 'sloop')
_uri_cache = {}


def asset_uri(name):
    if name not in _uri_cache:
        p = os.path.join(ASSETS, name if name.endswith('.png') else name + '.png')
        if not os.path.exists(p):
            raise SystemExit(f'Missing screen image {p}. Run: python tools/fetch_assets.py')
        with open(p, 'rb') as f:
            _uri_cache[name] = 'data:image/png;base64,' + base64.b64encode(f.read()).decode()
    return _uri_cache[name]


class Ctx:
    def __init__(self, strings):
        self.s = strings

    def i(self, t):
        return inline(t, self.s)

    def p(self, t):
        return paras(t, self.s)


# ---------- colours ----------
NAMED = {'blue': '#2F7BFF', 'green': '#19B36B', 'yellow': '#E0A800', 'orange': '#FF6A1A',
         'purple': '#B84DFF', 'pink': '#FF3D6E', 'violet': '#7A3CF5'}


def colour(c):
    c = str(c)
    if c.startswith('#'): return c
    if c in NAMED: return NAMED[c]
    if c in D.ACTIONS: return D.ACTIONS[c]
    if c.startswith('track'): return D.TRACK_COLOURS[int(c[5:])]
    if c.startswith('grid:'): return D.GRID_SOUNDS[c[5:]][1]
    raise ValueError(f'unknown colour {c}')


# ---------- the FM-1 picture ----------
MARK = re.compile(r'^\s*(\d+)\s+(\S+)\s+(\w+)(?:\s*@\s*(-?\d+)\s*,\s*(-?\d+))?\s*$')


def parse_mark(m):
    if isinstance(m, (list, tuple)):
        return tuple(m)
    g = MARK.match(m)
    if not g:
        raise ValueError(f'bad panel mark "{m}" (want "1 SEQ tap" or "2 W5 press @382,600")')
    n, ctrl, act, x, y = g.groups()
    return (int(n), ctrl, act, (int(x), int(y))) if x else (int(n), ctrl, act)


def panel_svg(spec, c):
    kw = {}
    kw['marks'] = [parse_mark(m) for m in spec.get('marks', [])]
    kw['view'] = spec.get('view', 'full')
    if spec.get('screen'): kw['screen'] = asset_uri(spec['screen'])
    kw['key_numbers'] = spec.get('key_numbers', False)
    kw['show_tags'] = spec.get('tags', False)
    kw['dim'] = spec.get('dim', False)
    kw['labels'] = c.s['actions']
    lit = spec.get('lit')
    if lit == 'drums':
        kw['lit'] = {f'W{i+1}': D.DRUM_COLOURS[i] for i in range(16)}
    elif lit == 'grid':
        kw['lit'] = {f'B{i+1}': D.GRID_SOUNDS[s][1] for i, s in enumerate(D.BLACK_KEY_SOUND)}
    elif lit:
        kw['lit'] = {k: colour(v) for k, v in lit.items()}
    kt = spec.get('key_text')
    if kt == 'black-numbers':
        kw['key_text'] = {f'B{i+1}': f'B{i+1}' for i in range(11)}
    elif kt:
        kw['key_text'] = kt
    bl = spec.get('black_labels')
    kw['black_labels'] = {f'B{i+1}': n for i, n in enumerate(D.BLACK_KEY_SHORT)} if bl == 'grid' else bl
    wl = spec.get('white_labels')
    kw['white_labels'] = {f'W{i+1}': n for i, n in enumerate(D.DRUM_SHORT)} if wl == 'drums' else wl
    if spec.get('callouts'):
        kw['callouts'] = [(ctrl, text, (x, y), anchor) for ctrl, text, x, y, anchor in spec['callouts']]
    return fm1(**kw)


# ---------- blocks ----------
def b_steps(v, c):
    if isinstance(v, list):
        v = {'items': v}
    n = v.get('start', 1)
    cls = 'small' if v.get('small') else ''
    out = [f'<ol class="steps {cls}">']
    for it in v['items']:
        it = dict(it)
        n = it.pop('n', n)
        (act, text), = it.items()
        act = None if act == 'say' else act
        col = D.ACTIONS[act] if act else '#1f2126'
        tag = act_tag(act, c.s) if act else ''
        out.append(f'<li><span class="num" style="background:{col}">{n}</span><div>{tag} {c.i(text)}</div></li>')
        n += 1
    out.append('</ol>')
    return ''.join(out)


def _box(kind, v, c):
    if isinstance(v, str):
        v = {'body': v}
    title = v.get('title', c.s['box'][kind])
    return f'<div class="box {kind}"><div class="bt">{c.i(title)}</div>{c.p(v.get("body"))}</div>'


def b_mission(v, c):
    li = ''.join(f'<li><span class="cb"></span>{c.i(x)}</li>' for x in v['items'])
    return (f'<div class="mission"><div class="mt"><span class="star">★</span> {c.s["mission"]}: '
            f'{c.i(v["title"])}</div><ul>{li}</ul></div>')


def b_screen(v, c):
    return (f'<figure class="screen" style="width:{v.get("width", "52mm")}"><img src="{asset_uri(v["img"])}">'
            f'<figcaption>{c.i(v.get("caption"))}</figcaption></figure>')


def b_panel(v, c):
    cap = f'<figcaption>{c.i(v["caption"])}</figcaption>' if v.get('caption') else ''
    return f'<figure class="panel" style="width:{v.get("width", "100%")}">{panel_svg(v, c)}{cap}</figure>'


def b_cols(v, c):
    ratio = v.get('ratio', '')
    return (f'<div class="two {ratio}"><div>{render_blocks(v.get("left", []), c)}</div>'
            f'<div>{render_blocks(v.get("right", []), c)}</div></div>')


def b_cols3(v, c):
    return '<div class="three">' + ''.join(f'<div>{render_blocks(col, c)}</div>' for col in v) + '</div>'


def b_cards(v, c):
    return '<div class="cards">' + ''.join(
        f'<div class="card"><h3>{c.i(x["title"])}</h3>{c.p(x["body"])}</div>' for x in v) + '</div>'


def b_table(v, c):
    style = v.get('style', 'mini')
    rows = ''.join('<tr>' + ''.join(f'<td>{c.i(cell)}</td>' for cell in r) + '</tr>' for r in v['rows'])
    return f'<table class="{style}">{rows}</table>'


def b_grid(v, c):
    rows = v['rows'] if isinstance(v, dict) else v
    first = v.get('first', 1) if isinstance(v, dict) else 1
    o = ['<table class="grid">', f'<tr><th class="lab">{c.s["grid_label"]}</th>']
    for i in range(16):
        o.append(f'<th class="h b{(i // 4) % 2}">{first + i}</th>')
    o.append('</tr>')
    for r in rows:
        name, on = r[0], set(r[1])
        gh = set(r[2]) if len(r) > 2 else set()
        bk, col = D.GRID_SOUNDS[name]
        o.append(f'<tr><td class="lab"><span class="sw" style="background:{col}"></span>{name} <b class="bk">B{bk}</b></td>')
        for i in range(16):
            s = first + i
            if s in on:
                g = ' g' if s in gh else ''
                o.append(f'<td class="c b{(i // 4) % 2}"><span class="on{g}" style="--c:{col}">{i + 1}</span></td>')
            else:
                o.append(f'<td class="c b{(i // 4) % 2}"><span class="off"></span></td>')
        o.append('</tr>')
    o.append('</table>')
    return ''.join(o)


def b_keylist(v, c):
    rows = v['rows'] if isinstance(v, dict) else v
    out = []
    for r in rows:
        name, on = r[0], r[1]
        gh = set(r[2]) if len(r) > 2 else set()
        ks = ' '.join(f'<b class="wk">{s if s <= 16 else s - 16}</b>' + (f'<sup>{c.s["soft"]}</sup>' if s in gh else '') for s in on)
        out.append(f'<div class="kl"><b>{name}</b> <b class="bk">B{D.GRID_SOUNDS[name][0]}</b> → {ks}</div>')
    return '<div class="keylist">' + ''.join(out) + '</div>'


def meta(bpm, kit, c, row=False):
    return (f'<div class="meta"><span class="pill tempo">{c.s["tempo"]} <b>{bpm}</b></span>'
            f'<span class="pill kit">{c.s["kit"]} <b>{kit}</b></span></div>')


def b_recipe_head(v, c):
    return (f'<div class="rhead"><div><div class="rk">{c.i(v["kicker"])}</div><h1>{c.i(v["title"])}</h1>'
            f'<p class="sub2">{c.i(v.get("sub"))}</p></div>{meta(v["bpm"], v["kit"], c)}</div>')


def b_howto(v, c):
    return f'<div class="howto">{c.i(c.s["howto"].format(bpm=v["bpm"], kit=v["kit"]))}</div>'


def b_minirec(v, c):
    note = f'<p class="note">{c.i(v["note"])}</p>' if v.get('note') else ''
    return (f'<div class="minirec"><div class="mrh"><h2>{c.i(v["title"])}</h2>{meta(v["bpm"], v["kit"], c)}</div>'
            f'{b_grid(v["rows"], c)}{note}</div>')


def b_legend(v, c):
    return ''.join(f'<div class="lg"><span class="num" style="background:{D.ACTIONS[a]}">1</span>'
                   f'{act_tag(a, c.s)}<span>{c.i(t)}</span></div>' for a, t in v.items())


def b_notation(v, c):
    return ''.join(f'<div class="lg"><span>{c.i(a)}</span><span>{c.i(b)}</span></div>' for a, b in v)


def b_road(v, c):
    items = ''.join(f'<span style="--c:{D.PART_COLOURS[i + 1]}">{c.i(x)}</span>' for i, x in enumerate(v['items']))
    return f'<div class="map"><h3>{c.i(v["title"])}</h3><div class="road">{items}</div>{c.p(v.get("body"))}</div>'


def b_tracks(v, c):
    return '<div class="tracks">' + ''.join(
        f'<div style="--c:{D.TRACK_COLOURS[i + 1]}"><b>{i + 1}</b><span>{c.i(t["name"])}</span>{c.i(t["kind"])}<br>'
        f'<small>{c.i(t["hint"])}</small></div>' for i, t in enumerate(v)) + '</div>'


def b_bigcard(v, c):
    inner = render_blocks(v['blocks'], c) if 'blocks' in v else c.p(v.get('body'))
    return (f'<div class="bigcard" style="--c:{colour(v.get("colour", "yellow"))}">'
            f'<div class="bct">{c.i(v["title"])}</div>{inner}</div>')


def b_drumtable(v, c):
    return '<div class="drumtable">' + ''.join(
        f'<div><span style="background:{D.DRUM_COLOURS[i]}">{i + 1}</span>{n}</div>' for i, n in enumerate(D.DRUMS)) + '</div>'


def b_fxkeys(v, c):
    return '<div class="fxkeys">' + ''.join(f'<div><span>{i + 1}</span>{n}</div>' for i, n in enumerate(D.PUNCH_FX)) + '</div>'


def b_soundtab(v, c):
    head = ''.join(f'<th style="--c:{D.TRACK_COLOURS[i + 1]}">{c.i(h)}</th>' for i, h in enumerate(v['head']))
    rows = ''.join(f'<tr><td>{c.i(r[0])}</td>' + ''.join(
        '<td>' + ' '.join(f'<span class="scr">{snd}</span>' for snd in cell) + '</td>' for cell in r[1:]) + '</tr>'
                   for r in v['rows'])
    return f'<table class="soundtab"><tr><th></th>{head}</tr>{rows}</table>'


def b_prog(v, c):
    return '<div class="prog">' + ''.join(f'<div><b><b class="wk">{k}</b></b><span>{c.i(n)}</span></div>' for k, n in v) + '</div>'


SEC_COL = {'A': '#2F7BFF', 'B': '#19B36B', 'C': '#FF6A1A', 'D': '#B84DFF'}


def b_sections(v, c):
    return '<div class="secs">' + ''.join(
        f'<div style="--c:{SEC_COL[x["letter"]]}"><b>{x["letter"]}</b>{c.i(x["name"])}<small>{c.i(x["hint"])}</small></div>'
        for x in v) + '</div>'


def b_songline(v, c):
    return '<div class="songline">' + ''.join(
        f'<span style="--c:{SEC_COL[s]}">{s}<small>{c.i(b)}</small></span>' for s, b in v) + '</div>'


def b_plan(v, c):
    out = []
    for f in v:
        if isinstance(f, list):
            out.append(f'<div class="pl"><b>{c.i(f[0])}</b><span></span><b>{c.i(f[1])}</b><span class="s"></span></div>')
        else:
            out.append(f'<div class="pl"><b>{c.i(f)}</b><span></span></div>')
    return '<div class="plan">' + ''.join(out) + '</div>'


def b_slots(v, c):
    return '<div class="slots">' + ''.join(
        f'<div><small>{i + 1}</small><span></span><em>{c.i(v["label"])}</em></div>' for i in range(v['count'])) + '</div>'


def b_cert(v, c):
    return f'<div class="cert"><div>{c.i(v["title"])}</div><span>{c.i(v["line"])}</span></div>'


def b_tempos(v, c):
    return '<div class="tempos">' + ''.join(f'<div><b>{t}</b>{c.i(s)}</div>' for s, t in v) + '</div>'


def _cell(x, c):
    if isinstance(x, list):
        return ' '.join(f'<span class=st>{s}</span>' for s in x)
    if isinstance(x, int):
        return f'<b class="wk">{x}</b>'
    return c.i(x)


def b_notetable(v, c):
    head = ''.join(f'<th>{c.i(h)}</th>' for h in v['head'])
    rows = ''.join('<tr>' + ''.join(f'<td>{_cell(x, c)}</td>' for x in r) + '</tr>' for r in v['rows'])
    return f'<table class="bt {v.get("style", "")}"><tr>{head}</tr>{rows}</table>'


def b_brec(v, c):
    intro = c.p(v.get('intro'))
    table = b_notetable(v['table'], c) if v.get('table') else ''
    after = f'<p class="tw">{c.i(v["after"])}</p>' if v.get('after') else ''
    return (f'<div class="brec" style="--c:{colour(v["colour"])}"><h2>{c.i(v["title"])}</h2>'
            f'<p>{c.i(v.get("meta"))}</p>{intro}{table}{after}</div>')


def b_fixes(v, c):
    out = []
    for f in v:
        out.append(f'<div class="fix"><div class="ft">{c.i(f["title"])}</div>{b_panel(f["panel"], c)}{c.p(f["body"])}</div>')
    return '<div class="fixes">' + ''.join(out) + '</div>'


BLOCKS = {
    'p': lambda v, c: f'<p>{c.i(v)}</p>',
    'lead': lambda v, c: f'<p class="lead">{c.i(v)}</p>',
    'note': lambda v, c: f'<p class="note">{c.i(v)}</p>',
    'h2': lambda v, c: f'<h2>{c.i(v)}</h2>',
    'h3': lambda v, c: f'<h3>{c.i(v)}</h3>',
    'text': lambda v, c: c.p(v),
    'url': lambda v, c: f'<p class="url">{c.i(v)}</p>',
    'steps': b_steps, 'tip': lambda v, c: _box('tip', v, c), 'oops': lambda v, c: _box('oops', v, c),
    'mission': b_mission, 'screen': b_screen, 'panel': b_panel, 'cols': b_cols, 'cols3': b_cols3,
    'cards': b_cards, 'table': b_table, 'grid': b_grid, 'keylist': b_keylist, 'recipe_head': b_recipe_head,
    'howto': b_howto, 'minirec': b_minirec, 'legend': b_legend, 'notation': b_notation, 'road': b_road,
    'tracks': b_tracks, 'bigcard': b_bigcard, 'drumtable': b_drumtable, 'fxkeys': b_fxkeys,
    'soundtab': b_soundtab, 'prog': b_prog, 'sections': b_sections, 'songline': b_songline, 'plan': b_plan,
    'slots': b_slots, 'cert': b_cert, 'tempos': b_tempos, 'notetable': b_notetable, 'brec': b_brec,
    'fixes': b_fixes,
}


def render_blocks(blocks, c):
    out = []
    for b in blocks or []:
        if not isinstance(b, dict) or len(b) != 1:
            raise ValueError(f'each block must be a single "type: value" item, got: {b!r}')
        (kind, v), = b.items()
        if kind not in BLOCKS:
            raise ValueError(f'unknown block type "{kind}". Known: {", ".join(sorted(BLOCKS))}')
        out.append(BLOCKS[kind](v, c))
    return ''.join(out)
