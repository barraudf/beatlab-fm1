"""SVG illustration of the M-VAVE FM-1 panel (traced from a top-down photo),
with LEGO-instruction style numbered markers.

Coordinates are in the photo's 1000x1000 space (device spans x 80-920, y 250-750).
Control ids: MASTER SELECT PRESETS ALGORITHM K1-K4, buttons FX SEL ENV LFO EDIT GLO
HOME SAVE ARP SEQ PLAY REC OCT- OCT+, white keys W1-W16, black keys B1-B11, SCREEN.
"""

ACT = {  # action -> (colour, label)
    'tap':  ('#FF3D6E', 'TAP'),
    'press': ('#FF3D6E', 'PRESS'),
    'hold': ('#7A3CF5', 'HOLD'),
    'turn': ('#0FA3E6', 'TURN'),
    'look': ('#12B76A', 'LOOK'),
}

INK = '#1f2126'
DARK = '#2e3036'
BODY = '#eef0f3'
BED = '#d6d9df'

KNOBS = {'MASTER': (147, 327), 'SELECT': (237, 327), 'PRESETS': (147, 413),
         'ALGORITHM': (237, 413), 'K1': (553, 327), 'K2': (648, 327),
         'K3': (743, 327), 'K4': (838, 327)}
KNOB_LABEL = {'MASTER': 'MASTER', 'SELECT': 'SELECT', 'PRESETS': 'PRESETS',
              'ALGORITHM': 'ALGORITHM', 'K1': 'KNOB1', 'K2': 'KNOB2',
              'K3': 'KNOB3', 'K4': 'KNOB4'}
BTN_X = [565, 618, 671, 723, 776, 829]
ROW1 = ['FX', 'SEL', 'ENV', 'LFO', 'EDIT', 'GLO']
ROW2 = ['HOME', 'SAVE', 'ARP', 'SEQ', 'PLAY', 'REC']
BUTTONS = {n: (BTN_X[i], 420) for i, n in enumerate(ROW1)}
BUTTONS.update({n: (BTN_X[i], 473) for i, n in enumerate(ROW2)})
BUTTONS['OCT-'] = (164, 485)
BUTTONS['OCT+'] = (231, 485)
WHITE_X = [145 + i * 47.53 for i in range(16)]
# black keys: between white keys (index of left white key, 0-based)
BLACK_NAMES = ['F#3', 'G#3', 'A#3', 'C#4', 'D#4', 'F#4', 'G#4', 'A#4', 'C#5', 'D#5', 'F#5']
BLACK_LEFT = [0, 1, 2, 4, 5, 7, 8, 9, 11, 12, 14]
BLACK_X = {n: (WHITE_X[i] + WHITE_X[i + 1]) / 2 for n, i in zip(BLACK_NAMES, BLACK_LEFT)}
WY, BY = 668, 585   # key centres


def norm(ctrl):
    """Accept B1..B11 as aliases for the black keys."""
    if len(ctrl) > 1 and ctrl[0] == 'B' and ctrl[1:].isdigit():
        return BLACK_NAMES[int(ctrl[1:]) - 1]
    return ctrl


def pos(ctrl):
    ctrl = norm(ctrl)
    if ctrl in KNOBS: return KNOBS[ctrl]
    if ctrl in BUTTONS: return BUTTONS[ctrl]
    if ctrl.startswith('W'): return (WHITE_X[int(ctrl[1:]) - 1], WY)
    if ctrl in BLACK_X: return (BLACK_X[ctrl], BY)
    if ctrl == 'SCREEN': return (395, 385)
    raise KeyError(ctrl)


def badge_default(ctrl):
    ctrl = norm(ctrl)
    x, y = pos(ctrl)
    if ctrl in ('MASTER', 'SELECT', 'K1', 'K2', 'K3', 'K4'): return (x, 226)
    if ctrl == 'PRESETS': return (62, 413)
    if ctrl == 'ALGORITHM': return (274, 448)
    if ctrl in ('OCT-', 'OCT+'): return (x, 522)
    if ctrl in ROW1: return (x, 371)
    if ctrl in ROW2: return (x, 522)
    if ctrl.startswith('W'): return (x, 782)
    if ctrl in BLACK_X: return (x, 527)
    if ctrl == 'SCREEN': return (395, 226)
    return (x, y - 40)


def _pill(x, y, w, h, fill, stroke=None, sw=0, rx=None):
    rx = h / 2 if rx is None else rx
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x - w/2:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}/>'


def fm1(marks=(), lit=None, screen=None, view='full', key_numbers=False,
        callouts=(), width='100%', dim=False, black_labels=None, white_labels=None,
        key_text=None, show_tags=False, labels=None):
    """marks: list of (n, ctrl, act) or (n, ctrl, act, (bx, by))
    lit: {ctrl: colour} fill keys/buttons in a colour (patterns)
    key_text: {ctrl: text} text printed on a key (overrides numbers)
    callouts: list of (ctrl, text, (lx, ly), anchor) name labels with leader lines
    """
    labels = labels or {}
    lit = {norm(k): v for k, v in (lit or {}).items()}
    key_text = {norm(k): v for k, v in (key_text or {}).items()}
    black_labels = {norm(k): v for k, v in black_labels.items()} if black_labels else None
    white_labels = {norm(k): v for k, v in white_labels.items()} if white_labels else None
    marks = [(m[0], norm(m[1])) + tuple(m[2:]) for m in marks]
    callouts = [(norm(c[0]),) + tuple(c[1:]) for c in callouts]
    marked = {m[1]: m for m in marks}
    views = {'full': (40, 200, 920, 605), 'keys': (95, 500, 810, 310),
             'top': (40, 200, 920, 345), 'keysonly': (100, 530, 800, 200),
             'cover': (70, 240, 860, 520), 'labels': (-250, 175, 1490, 625)}
    vx, vy, vw, vh = views[view]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {vw} {vh}" width="{width}" '
         f'font-family="Space Mono, monospace">']
    o.append('<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="130%">'
             '<feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.18"/></filter></defs>')
    # body
    o.append(f'<rect x="80" y="250" width="840" height="500" rx="34" fill="{BODY}" stroke="{INK}" stroke-width="3.5" filter="url(#sh)"/>')
    # beds
    o.append(f'<rect x="125" y="465" width="133" height="41" rx="8" fill="{BED}" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<rect x="528" y="388" width="338" height="118" rx="12" fill="{BED}" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<rect x="107" y="535" width="786" height="188" rx="16" fill="{BED}" stroke="{INK}" stroke-width="1.5"/>')
    for ctrl, text, (lx, ly), anchor in callouts:
        x, y = pos(ctrl)
        o.append(f'<line x1="{x}" y1="{y}" x2="{lx}" y2="{ly}" stroke="{INK}" stroke-width="2"/>')
    # landmark dots between white keys 4|5, 8|9, 12|13 (between key rows)
    for i in (3, 7, 11):
        x = (WHITE_X[i] + WHITE_X[i + 1]) / 2
        o.append(f'<circle cx="{x:.1f}" cy="627" r="2.6" fill="{INK}"/>')
    # screen
    o.append(f'<rect x="296" y="285" width="199" height="200" rx="22" fill="#15161a" stroke="{INK}" stroke-width="2"/>')
    if screen:
        o.append(f'<image href="{screen}" x="318" y="306" width="157" height="157" preserveAspectRatio="xMidYMid slice"/>')
    else:
        o.append('<rect x="318" y="306" width="157" height="157" rx="4" fill="#050506"/>')
        o.append('<text x="396.5" y="392" text-anchor="middle" font-size="22" fill="#3a3d44" font-weight="700">SLOOP</text>')

    def ring(ctrl, shape, x, y, w, h):
        if ctrl not in marked: return ''
        col = ACT[marked[ctrl][2]][0]
        if shape == 'c':
            return f'<circle cx="{x}" cy="{y}" r="{w}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="5"/>'
        return _pill(x, y, w, h, col + '38', col, 5, rx=12)

    # knobs
    for k, (x, y) in KNOBS.items():
        ly = y - 39
        o.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-size="12.5" fill="{INK}">{KNOB_LABEL[k]}</text>')
        o.append(ring(k, 'c', x, y, 27, 0))
        o.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{DARK}" stroke="{INK}" stroke-width="1.5"/>')
        o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#3b3e45"/>')
        o.append(f'<line x1="{x}" y1="{y}" x2="{x - 7}" y2="{y + 11}" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')
    # buttons
    for b, (x, y) in BUTTONS.items():
        w, h = (46, 40) if not b.startswith('OCT') else (60, 30)
        o.append(ring(b, 'r', x, y, w + 14, h + 14))
        fill = lit.get(b, DARK)
        o.append(_pill(x, y, w, h, fill, INK, 1.5, rx=8))
        if b == 'PLAY':
            o.append(f'<text x="{x}" y="{y - 3}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">PLAY</text>')
            o.append(f'<line x1="{x - 13}" y1="{y + 0.5}" x2="{x + 13}" y2="{y + 0.5}" stroke="#fff" stroke-width="1"/>')
            o.append(f'<text x="{x}" y="{y + 11}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">STOP</text>')
        else:
            o.append(f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="{12 if len(b) < 4 else 11}" font-weight="700" fill="#fff">{b.replace("-", "−")}</text>')
    # black keys
    for n, x in BLACK_X.items():
        o.append(ring(n, 'r', x, BY, 50, 88))
        fill = lit.get(n, DARK)
        o.append(_pill(x, BY, 36, 74, fill, INK, 1.5, rx=18))
        if n in key_text:
            o.append(f'<text x="{x:.1f}" y="{BY + 5}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">{key_text[n]}</text>')
        else:
            o.append(f'<rect x="{x - 2:.1f}" y="{BY - 22}" width="4" height="38" rx="2" fill="#f4f4f4"/>')
        if black_labels:
            o.append(f'<text x="{x:.1f}" y="{BY - 44}" text-anchor="middle" font-size="11" fill="{INK}" font-weight="700">{black_labels.get(n, "")}</text>')
    # white keys
    for i, x in enumerate(WHITE_X):
        c = f'W{i + 1}'
        o.append(ring(c, 'r', x, WY, 52, 94))
        fill = lit.get(c, DARK)
        o.append(_pill(x, WY, 38, 80, fill, INK, 1.5, rx=19))
        t = key_text.get(c, str(i + 1) if key_numbers else None)
        if t is not None:
            fs = 19 if len(str(t)) < 3 else 14
            o.append(f'<text x="{x:.1f}" y="{WY + 7}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">{t}</text>')
        else:
            o.append(f'<rect x="{x - 2:.1f}" y="{WY - 24}" width="4" height="42" rx="2" fill="#f4f4f4"/>')
        if white_labels:
            o.append(f'<text x="{x:.1f}" y="{WY + 66}" text-anchor="middle" font-size="11" fill="{INK}" font-weight="700">{white_labels.get(c, "")}</text>')
    if dim:
        o.append(f'<rect x="80" y="250" width="840" height="500" rx="34" fill="#fff" fill-opacity="0.35"/>')

    # callouts (names)
    for ctrl, text, (lx, ly), anchor in callouts:
        x, y = pos(ctrl)
        o.append(f'<circle cx="{lx}" cy="{ly}" r="4" fill="{INK}"/>')
        tx = lx + (10 if anchor == 'start' else -10 if anchor == 'end' else 0)
        ty = ly + 8 if anchor != 'middle' else ly - 10
        o.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}" font-size="30" font-weight="600" fill="{INK}" font-family="Fredoka, sans-serif">{text}</text>')

    # badges
    for m in marks:
        n, ctrl, act = m[0], m[1], m[2]
        bx, by = m[3] if len(m) > 3 else badge_default(ctrl)
        col, lab = ACT[act][0], labels.get(act, ACT[act][1])
        x, y = pos(ctrl)
        if (abs(bx - x) + abs(by - y)) > 40:
            o.append(f'<line x1="{x}" y1="{y}" x2="{bx}" y2="{by}" stroke="{col}" stroke-width="3.5" stroke-dasharray="1 0"/>')
        o.append(f'<circle cx="{bx}" cy="{by}" r="19" fill="{col}" stroke="#fff" stroke-width="3.5"/>')
        o.append(f'<text x="{bx}" y="{by + 7.5}" text-anchor="middle" font-size="22" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">{n}</text>')
        if show_tags:
            tw = len(lab) * 8.6 + 14
            right = bx < 880
            tx = bx + 21 + tw / 2 if right else bx - 21 - tw / 2
            o.append(_pill(tx, by, tw, 20, '#fff', col, 2.2))
            o.append(f'<text x="{tx}" y="{by + 4.6}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{col}" font-family="Fredoka, sans-serif">{lab}</text>')
    o.append('</svg>')
    return ''.join(o)


if __name__ == '__main__':
    marks = [(1, 'ALGORITHM', 'turn'), (2, 'SEQ', 'tap'), (3, 'F#3', 'press'),
             (4, 'W1', 'press'), (5, 'W5', 'press'), (6, 'PLAY', 'tap'), (7, 'K2', 'turn'), (8, 'EDIT', 'hold'), (9, 'PRESETS', 'turn'), (10, 'OCT-', 'tap')]
    html = f'''<html><head><style>@font-face{{font-family:Fredoka;src:url(fonts/fredoka-latin-600-normal.woff2)}}
@font-face{{font-family:"Space Mono";src:url(fonts/space-mono-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:"Space Mono";src:url(fonts/space-mono-latin-400-normal.woff2);font-weight:400}}</style></head>
<body style="margin:0;background:#fff;width:1000px">{fm1(marks, screen="live-tracks.png")}{fm1(view="keys", key_numbers=True)}</body></html>'''
    open('/home/claude/book/test.html', 'w').write(html)
