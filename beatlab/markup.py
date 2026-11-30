"""Inline markup used in the content files.

  [btn:SEQ]       a panel button          [knob:KNOB 2]  a knob
  [w:5]           white key 5             [b:1]          black key B1
  [scr:KEY C]     words on the FM-1 screen
  [act:hold]      an action tag (TAP / PRESS / HOLD / TURN / LOOK)
  **bold**  *italic*  <br>  <small>…</small>   (a little HTML is allowed)
"""
import re
from .data import ACTIONS

TOKEN = re.compile(r'\[(btn|knob|w|b|scr|act):([^\]]+)\]')


def _token(m, strings):
    kind, val = m.group(1), m.group(2).strip()
    if kind == 'btn':
        return f'<b class="btn">{val.replace("-", "−")}</b>'
    if kind == 'knob':
        return f'<b class="knob"><i></i>{val}</b>'
    if kind == 'w':
        return f'<b class="wk">{val}</b>'
    if kind == 'b':
        return f'<b class="bk">B{val}</b>'
    if kind == 'scr':
        return f'<span class="scr">{val}</span>'
    if kind == 'act':
        return act_tag(val, strings)
    return m.group(0)


def act_tag(a, strings):
    return f'<span class="act" style="--c:{ACTIONS[a]}">{strings["actions"][a]}</span>'


def inline(text, strings):
    if text is None:
        return ''
    s = str(text).strip()
    s = TOKEN.sub(lambda m: _token(m, strings), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    return s


def paras(text, strings):
    """Blank-line separated paragraphs -> <p> elements."""
    if text is None:
        return ''
    parts = [x for x in re.split(r'\n\s*\n', str(text).strip()) if x.strip()]
    return ''.join(f'<p>{inline(x, strings)}</p>' for x in parts)
