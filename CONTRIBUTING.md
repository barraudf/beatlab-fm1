# Contributing to BEAT LAB

Thanks for helping! The most useful things right now:

1. **Check steps on a real FM-1.** Work through a page and report anything that doesn't do what the book says ([issue template](.github/ISSUE_TEMPLATE/wrong-step.md)). Say which SLOOP version you're on (hold HOME → SYSTEM → ABOUT).
2. **Fix and improve pages.** Clearer words, better recipes, more missions.
3. **Translate it.** See [Adding a language](#adding-a-language).

Keep the voice: short sentences, talking to a 10-year-old, fun, never condescending. One idea per step.

## Editing a page

Everything a reader sees is in `content/en/*.yaml`. Each file is one part of the book and holds a list of `pages`. A typical page:

```yaml
- title: Record a bassline
  lead: Your beat plays, you play bass over it.
  blocks:
  - panel:
      screen: tracks-rec
      marks: ["1 ALGORITHM turn", "2 PLAY tap", "3 REC tap"]
  - steps:
    - turn: "[knob:ALGORITHM] to track **1** (blue)."
    - tap: "[btn:PLAY] your beat."
    - tap: "[btn:REC] right on the **1**."
```

Build with `python -m beatlab en --html-only` and open `dist/beatlab-en.html` to check, or run without `--html-only` for the PDF.

**YAML tip:** a text that starts with `[`, or contains `: `, must be in quotes. For long text use `>-` (folds lines into one paragraph) or `|` (keeps blank lines as paragraph breaks).

### Inline markup

| Write | You get |
|---|---|
| `[btn:SEQ]` | a button chip. Use `OCT-` for OCT−. |
| `[knob:KNOB 2]`, `[knob:PRESETS]` | a knob chip |
| `[w:5]` | white key 5 (keys are 1–16, left to right) |
| `[b:1]` | black key B1 (B1–B11, left to right) |
| `[scr:KEY C]` | words as they appear on the FM-1 screen |
| `[act:hold]` | an action tag (tap, press, hold, turn, look) |
| `**bold**`, `*italic*`, `<br>`, `<small>…</small>` | as you'd expect |

### Pages

Every page has an optional `kicker` (small label above the title), `title`, `lead` (big intro sentence) and `blocks`. Special layouts:

- `layout: cover`, `layout: opener` (a part's title page with a `learn:` list)
- `layout: recipe`: a beat recipe page. Give `title`, `sub`, `bpm`, `kit`, `rows`, `vibe`, `level_up`, `mission`. See `02-beats.yaml`.

### Blocks

Each block is one `type: value` item.

| Block | Value |
|---|---|
| `p`, `lead`, `note`, `h2`, `h3`, `url` | a line of text |
| `text` | several paragraphs (separate with a blank line) |
| `steps` | a list of `- <action>: text` items, numbered automatically. Actions: `tap press hold turn look`, or `say` for a step with no action. For options use `{start: 5, small: true, items: [...]}`. |
| `tip`, `oops` | text, or `{title, body}` |
| `mission` | `{title, items: [...]}`: tick-box challenges |
| `panel` | a drawing of the FM-1 (see below) |
| `screen` | `{img, caption, width}`: a SLOOP screen image (names: `assets/sloop/`) |
| `cols` | `{ratio: w55 / w45 / w60, left: [blocks], right: [blocks]}` |
| `cols3` | a list of three block lists |
| `cards` | a list of `{title, body}` |
| `table` | `{style: mini / mini big / help / cs, rows: [[a, b], ...]}` |
| `grid`, `keylist` | a drum grid: rows of `[SOUND, [steps], [soft steps]]`. Sounds: KICK SNARE RIM CLAP HAT, OPEN HAT, TOMS CRASH RIDE SHAKER COWBELL |
| `minirec` | a small recipe: `{title, bpm, kit, rows, note}` |
| `recipe_head`, `howto` | the parts of a recipe page, for custom recipe pages like the Amen one |
| `notetable` | `{head, rows}`. A number shows as a white key, a list as step numbers. |
| `brec` | a bassline card: `{title, colour, meta, intro, table, after}` |
| `bigcard` | `{title, colour, body}` or `{title, colour, blocks}` |
| one-offs | `legend notation road tracks drumtable fxkeys soundtab prog sections songline plan slots cert tempos fixes`: see where they're used for their format |

### The FM-1 drawing (`panel`)

```yaml
- panel:
    view: full            # full, top (knobs and buttons), keys, labels
    screen: drums-grid    # optional SLOOP screen shown in the display
    marks:                # "number control action", optionally "@x,y" to move the dot
    - "1 ALGORITHM turn"
    - "2 SEQ tap"
    - "3 W5 press @382,600"
    lit: {W1: orange, W5: orange}   # colour keys/buttons (or lit: drums / lit: grid)
    key_numbers: true     # numbers on the white keys
    key_text: black-numbers          # B1..B11 on the black keys
    black_labels: grid    # drum names above the black keys
    white_labels: drums   # drum names under the white keys
    tags: true            # show TAP/HOLD words next to the dots
    width: 80%
    caption: Some text under the picture.
```

**Control names:** `MASTER SELECT PRESETS ALGORITHM K1 K2 K3 K4`, buttons `FX SEL ENV LFO EDIT GLO HOME SAVE ARP SEQ PLAY REC OCT- OCT+`, white keys `W1`–`W16`, black keys `B1`–`B11`, and `SCREEN`.

**Dot positions** use the drawing's own coordinates. The FM-1 spans x 80–920 and y 250–750. Dots go above the knobs (y≈226), between the rows of buttons (y≈371 and 522), and under the keys (y≈782). If two dots land on the same spot, move one with `@x,y`.

**Colours:** `blue green yellow orange purple pink violet`, an action name (`tap`, `hold`…), `track1`–`track4`, `grid:KICK`, or `#hex`.

## Adding a language

1. Copy `content/en` to `content/<code>` (for example `content/fr`, `content/pl`).
2. Translate the text, including `strings.yaml`. **Don't** translate:
   - anything inside `[scr:…]`, `[btn:…]` or `[knob:…]`. That's what the FM-1 shows, in English.
   - sound and kit names (`KICK`, `JUNGLE`, `ACID 303`), panel `marks`, `rows`, `bpm`, `kit`, `lit`.
   - the action keys of steps (`- turn:` stays `- turn:`). Their on-page words come from `strings.yaml` → `actions`.
3. Run `python tools/check_translation.py <code>`. It checks `strings.yaml` keys/placeholders and lists any place where your copy's structure or device facts drifted from English.
4. Build with `python -m beatlab <code>`.

**Fonts:** `theme/fonts/` bundles `latin` and `latin-ext` subsets, so most European languages (French, Polish, German, Spanish, Czech, etc.) work out of the box. Languages using other scripts (such as Cyrillic, Japanese, Korean or Arabic) will need matching font files added to `theme/fonts/` and `beatlab/build.py`.

When the English book changes, translations need the same change. Run the checker to find where.

## When SLOOP releases a new version

1. Read SLOOP's release notes and GUIDE.md for changes to buttons, layers and page names.
2. Fix the affected pages. `grep` for the button or screen word, for example `grep -rn "SAVE pages" content/`.
3. If SLOOP's screenshots changed, update `commit=` in `SLOOP_VERSION` to the new SLOOP commit and run `python tools/fetch_assets.py`. The crops in `fetch_assets.py` assume SLOOP's current composite images, so check the results in `assets/sloop/`.
4. Update `version=` in `SLOOP_VERSION` and the version mentioned on the cover and grown-ups page.

## Releases

Pushing a tag like `v1.1` makes GitHub Actions build the PDF and attach it to a release. Every pull request also builds the book, so a broken YAML file fails the check.
