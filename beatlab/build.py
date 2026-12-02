"""Build the manual: content/<lang>/*.yaml -> dist/beatlab-<lang>.html (+ .pdf)."""
import argparse, glob, os, sys
from pathlib import Path
import yaml
from .blocks import Ctx, render_blocks, asset_uri, panel_svg, ROOT
from .markup import inline
from . import data as D

LATIN = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
LATIN_EXT = 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
# (family, file stem, weight, style). Each has a latin and a latin-ext file in theme/fonts/.
FONTS = [('Fredoka', 'fredoka', 500, 'normal'), ('Fredoka', 'fredoka', 600, 'normal'), ('Fredoka', 'fredoka', 700, 'normal'),
         ('Space Mono', 'space-mono', 400, 'normal'), ('Space Mono', 'space-mono', 700, 'normal'),
         ('Poppins', 'poppins', 400, 'normal'), ('Poppins', 'poppins', 400, 'italic'),
         ('Poppins', 'poppins', 600, 'normal'), ('Poppins', 'poppins', 700, 'normal')]


def font_css(lang=None):
    out = []
    for fam, stem, w, st in FONTS:
        # Use a complete Czech typeface for headings and SVG labels. Fredoka's
        # Latin Extended subset omits Czech glyphs such as č, ř and ů.
        source_stem = 'poppins' if lang == 'cs' and stem == 'fredoka' else stem
        source_weight = 400 if source_stem != stem and w == 500 else w
        for sub, rng in (('latin', LATIN), ('latin-ext', LATIN_EXT)):
            out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};"
                       f"src:url(../theme/fonts/{source_stem}-{sub}-{source_weight}-{st}.woff2) format('woff2');unicode-range:{rng}}}")
    return ''.join(out)


def load(lang):
    d = os.path.join(ROOT, 'content', lang)
    if not os.path.isdir(d):
        raise SystemExit(f'No content for language "{lang}" (expected {d})')
    with open(os.path.join(d, 'strings.yaml'), encoding='utf-8') as f:
        strings = yaml.safe_load(f)
    pages = []
    for fn in sorted(glob.glob(os.path.join(d, '[0-9]*.yaml'))):
        with open(fn, encoding='utf-8') as f:
            doc = yaml.safe_load(f) or {}
        for pg in doc.get('pages', []):
            pg.setdefault('part', doc.get('part', 0))
            pg['_file'] = os.path.basename(fn)
            pages.append(pg)
    return strings, pages


def page_cover(pg, c):
    return f'''<div class="cover">
  <img class="logo" src="{asset_uri('sloop-logo-t')}">
  <h1>{c.i(pg['title'])}</h1>
  <p class="tag">{c.i(pg.get('tagline'))}</p>
  <div class="cfig">{panel_svg({'screen': pg.get('screen'), 'view': 'cover'}, c)}</div>
  <div class="owner">{c.i(pg.get('owner'))} <span></span></div>
  <p class="small">{c.i(pg.get('footer'))}</p></div>'''


def page_opener(pg, c):
    li = ''.join(f'<li>{c.i(x)}</li>' for x in pg.get('learn', []))
    return f'''<div class="opener"><div class="pn">{c.s['part_word']} {pg['part']}</div>
      <h1 class="huge">{c.i(pg['title'])}</h1><p class="sub">{c.i(pg.get('sub'))}</p>
      <div class="learn"><div class="lt">{c.s['learn_title']}</div><ul>{li}</ul></div></div>'''


def page_recipe(pg, c):
    blocks = [{'recipe_head': {'kicker': pg.get('kicker', c.s['recipe_kicker']), 'title': pg['title'],
                               'sub': pg.get('sub'), 'bpm': pg['bpm'], 'kit': pg['kit']}},
              {'lead': pg['vibe']}, {'grid': pg['rows']}, {'keylist': pg['rows']},
              {'howto': {'bpm': pg['bpm'], 'kit': pg['kit']}}]
    blocks += pg.get('blocks', [])
    blocks.append({'cols': {'left': [{'tip': {'title': c.s['level_up'], 'body': pg['level_up']}}],
                            'right': [{'mission': pg['mission']}]}})
    return render_blocks(blocks, c)


def page_standard(pg, c):
    h = ''
    if pg.get('kicker'):
        h += f'<div class="rk">{c.i(pg["kicker"])}</div>'
    if pg.get('title'):
        h += f'<h1>{c.i(pg["title"])}</h1>'
    if pg.get('lead'):
        h += f'<p class="lead">{c.i(pg["lead"])}</p>'
    return h + render_blocks(pg.get('blocks'), c)


LAYOUTS = {'cover': ('cv', page_cover), 'opener': ('op', page_opener), 'recipe': ('rec', page_recipe),
           'standard': ('', page_standard)}


def build_html(lang):
    strings, pages = load(lang)
    c = Ctx(strings)
    css = open(os.path.join(ROOT, 'theme', 'style.css'), encoding='utf-8').read()
    fonts = font_css(lang)
    out = [f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{strings["book_title"]}</title>'
           f'<style>{fonts}{css}</style></head><body>']
    for n, pg in enumerate(pages, 1):
        layout = pg.get('layout', 'standard')
        cls, fn = LAYOUTS[layout]
        cls = ' '.join(x for x in [cls, pg.get('class', '')] if x)
        part = pg['part']
        col = D.PART_COLOURS[part]
        try:
            body = fn(pg, c)
        except Exception as e:
            raise SystemExit(f'{pg["_file"]}, page "{pg.get("title", n)}": {e}')
        head = f'<div class="ph"><span>{strings["parts"][part]}</span></div>' if part and layout not in ('opener', 'cover') else ''
        foot = f'<div class="pf"><span>{n}</span></div>' if layout != 'cover' else ''
        out.append(f'<section class="page {cls}" style="--pc:{col}">{head}<div class="pb">{body}</div>{foot}</section>')
    out.append('</body></html>')
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    path = os.path.join(ROOT, 'dist', f'beatlab-{lang}.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(''.join(out))
    return path, len(pages)


# Grows each page's content to fill the A4 page (up to 140%), or shrinks it until it fits.
FIT_JS = '''() => { const out=[];
 document.querySelectorAll('.page:not(.op):not(.cv) .pb').forEach((pb,i)=>{
  const inner=document.createElement('div'); inner.className='fit';
  while(pb.firstChild) inner.appendChild(pb.firstChild); pb.appendChild(inner);
  const W=pb.clientWidth, H=pb.clientHeight;
  const h=s=>{inner.style.width=(W/s)+'px'; inner.style.zoom=s; return inner.getBoundingClientRect().height;};
  let lo=0.7, hi=1.4;
  if(h(hi)<=H){lo=hi}else{ for(let k=0;k<18;k++){const m=(lo+hi)/2; if(h(m)<=H) lo=m; else hi=m;} }
  h(lo); out.push(Math.round(lo*100)); });
 return out; }'''


def build_pdf(html_path):
    import asyncio
    from playwright.async_api import async_playwright
    pdf = html_path[:-5] + '.pdf'

    async def run():
        async with async_playwright() as p:
            chrome = os.environ.get('BEATLAB_CHROME')
            b = await p.chromium.launch(**({'executable_path': chrome} if chrome else {}))
            pg = await b.new_page()
            await pg.emulate_media(media='print')
            await pg.goto(Path(html_path).resolve().as_uri())
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(500)
            scales = await pg.evaluate(FIT_JS)
            small = [i for i, s in enumerate(scales) if s < 90]
            if small:
                print(f'  warning: {len(small)} page(s) had to shrink below 90%: content may be too long')
            await pg.pdf(path=pdf, format='A4', print_background=True, prefer_css_page_size=True)
            await b.close()
    asyncio.run(run())
    return pdf


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python -m beatlab', description='Build the BEAT LAB manual')
    ap.add_argument('langs', nargs='*', help='language folders under content/ (default: all)')
    ap.add_argument('--html-only', action='store_true', help='skip the PDF step')
    a = ap.parse_args(argv)
    content_dir = os.path.join(ROOT, 'content')
    langs = a.langs or sorted(
        d for d in os.listdir(content_dir)
        if not d.startswith('.') and os.path.isdir(os.path.join(content_dir, d))
    )
    for lang in langs:
        path, n = build_html(lang)
        print(f'{lang}: {n} pages -> {os.path.relpath(path, ROOT)}')
        if not a.html_only:
            pdf = build_pdf(path)
            print(f'{lang}: -> {os.path.relpath(pdf, ROOT)}')


if __name__ == '__main__':
    main()
