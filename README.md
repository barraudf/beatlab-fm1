# SLOOP FM-1 BEAT LAB

**A hands-on manual for kids (and anyone new to music-making) for the M-VAVE FM-1 running the [SLOOP](https://github.com/isod89/sloop-fm1) firmware.**

<p align="center">
  <img src="assets/cover.png" alt="BEAT LAB manual cover" width="540">
</p>

48 illustrated A4 pages that take you from switching the FM-1 on to finishing a whole track: beats, the step grid, effects, basslines, chords, wobble bass and songs. Every page has a drawing of the FM-1 with numbered, colour-coded dots, like a LEGO instruction book. It includes beat recipes to punch in (techno, dubstep, drum & bass, an amen-style break, house, trap and breakbeat), a mission at the end of each section, a fix-it page and a cheat sheet.

**[Download the latest PDF →](../../releases/latest)**. Print it at 100% scale ("actual size") on A4.

Written for **SLOOP 2.8.5**. See [`SLOOP_VERSION`](SLOOP_VERSION).

> ⚠️ The steps follow SLOOP's guide, but not every page has been checked on a real FM-1 yet. If a step doesn't work on yours, please [open an issue](../../issues/new?template=wrong-step.md) with the page number and your SLOOP version.

## Languages

PDFs for all languages are attached to the [latest release](../../releases/latest):

- **English (`en`)** — `beatlab-en.pdf`
- **Čeština (`cs`)** — `beatlab-cs.pdf` (translated by [@youngfirestarter](https://github.com/youngfirestarter))
- **Dansk (`da`)** — `beatlab-da.pdf` (translated by [@jsmpereira](https://github.com/jsmpereira))
- **Português do Brasil (`pt-BR`)** — `beatlab-pt-BR.pdf` (translated by [@itsmegrave](https://github.com/itsmegrave))

Want to add your language? See [Adding a language](CONTRIBUTING.md#adding-a-language).

## How it's made

The book is generated from plain text, so anyone can fix a step, add a recipe or translate it.

```
content/en/          the words and steps, one YAML file per part (this is what you edit)
  strings.yaml       labels used on many pages (part names, TAP/HOLD, MISSION…)
  00-front.yaml … 06-help.yaml
beatlab/             the builder (Python): YAML → HTML → PDF
  panel.py           the FM-1 drawing and its numbered dots
  data.py            device facts (drum names, effect names, colours)
theme/               style.css and fonts (OFL)
tools/
  fetch_assets.py    downloads SLOOP's screen images (pinned in SLOOP_VERSION)
  check_translation.py  checks a translation matches the English structure
```

## Build it yourself

Needs Python 3.10+.

```sh
python3 -m venv .venv
source .venv/bin/activate               # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium   # the browser used to make the PDF
python tools/fetch_assets.py            # SLOOP screen images -> assets/sloop/
python -m beatlab                       # -> dist/beatlab-<lang>.html and .pdf
```

If you already have Chrome or Chromium installed, you can skip the `playwright install` step and point `BEATLAB_CHROME` at its binary (for example, on macOS: `BEATLAB_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" python -m beatlab`).

`python -m beatlab en --html-only` skips the PDF and is much faster: open `dist/beatlab-en.html` in Chrome to preview (the layout is A4 pages). Each page's content is scaled to fill the page when the PDF is made, so the HTML preview looks a little smaller than the PDF.

## Contributing

Fixes, new recipes and translations are very welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)**: it explains the text format (`[btn:SEQ]`, `[w:5]`…), the page blocks, how to point at controls on the FM-1 drawing, how to add a language, and what to check when SLOOP releases a new version.

## Credits and licences

- Text and illustrations: [CC BY-SA 4.0](LICENSE-content.md). Builder code: [MIT](LICENSE).
- SLOOP is free, open-source firmware by **isod89**, based on **Felucca** by Leo Kuroshita / Hügelton Instruments. The screen images in the book come from the SLOOP repository and are not stored here; `tools/fetch_assets.py` downloads them at build time.
- Fonts: Fredoka, Poppins and Space Mono, all under the SIL Open Font License (see `theme/fonts/`).
- M-VAVE and FM-1 are trademarks of their owners. This project isn't affiliated with M-VAVE or SLOOP.
