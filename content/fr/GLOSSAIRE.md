# Glossaire de traduction EN → FR (BEAT LAB)

Référentiel des termes clés. **À utiliser en priorité** dès qu'une phrase anglaise contient un de ces mots,
pour que tout le livre reste cohérent. Si un terme manque, l'ajouter ici avant de traduire.

## Ton et style

- On **tutoie** le lecteur (un enfant d'environ 10 ans). Phrases courtes, fun, jamais condescendant. Une idée par étape.
- Impératif à la 2ᵉ personne du singulier : « Tourne », « Appuie », « Maintiens ».
- Typographie française : espace insécable (U+00A0) avant `:` `;` `!` `?` ; guillemets « … » ; « … » (points de suspension) conservé.
- En YAML, une chaîne sur une ligne qui contient `: ` (deux-points + espace, donc toute phrase avec « : ») **doit être entre guillemets**.

## Ce qui ne se traduit JAMAIS

- Tout bloc `panel:` et ses enfants (`marks`, `callouts`, `lit`…) : copié de l'anglais sans rien changer, **sauf `caption`** (sous-titre de l'image), qui se traduit.
- Tout ce qui est dans `[scr:…]`, `[btn:…]`, `[knob:…]`, `[w:…]`, `[b:…]`, `[act:…]` (c'est ce qu'affiche le FM-1, en anglais).
- Noms de sons, de kits et de presets : `KICK`, `SNARE`, `HAT`, `OPEN HAT`, `JUNGLE`, `ACID 303`, `WOBBLE`, `RAVE STAB`…
- Noms de pages/paramètres de SLOOP cités dans le texte : TRACKS, FX, SLICER, INSERT, LFO DEST, DLY, REV, DST, CHO, CUT, RES, GATE, VLEAD, DIV, ATTACK, RELEASE, TUNE, DECAY, MODE, RATE, HOLD, SYNC, CHORD, SCALE, KEYS, NEW, TOOLS, PATTERN, SAVE, SONG…
- Noms de boutons et molettes cités sans balise : HOME, SEQ, OCT−, MASTER, KNOB 1…
- Clés YAML et valeurs « techniques » : `marks`, `rows` des recettes, `bpm`, `kit`, `lit`, `view`, `screen`, `img`, `start`, `layout`, `colour`, `letter`, `grid`, `keylist`, ancres `&amen` / `*amen`…
- Les clés d'action des étapes (`- tap:`, `- press:`, `- hold:`, `- turn:`, `- look:`, `- say:`).
- Les noms de styles musicaux : Techno, House, Dubstep, Trap, Drum & bass, Breakbeat, Hip hop, Jungle.

## Actions (pastilles de couleur, `strings.yaml` → `actions`)

| EN | FR |
|---|---|
| TAP / tap | TAPE / tape (appui bref) |
| PRESS / press | APPUIE / appuie |
| HOLD / hold | MAINTIENS / maintiens (garde le doigt dessus) |
| TURN / turn | TOURNE / tourne |
| LOOK / look | REGARDE / regarde |
| let go | lâche |

## L'appareil

| EN | FR |
|---|---|
| button | bouton |
| knob | molette |
| key (du clavier) | touche |
| white key / black key | touche blanche / touche noire |
| screen | écran |
| display dial (les 4 cadrans en bas d'écran) | cadran |
| layer | couche |
| lock (a layer) | verrouiller |
| page (of settings) | page |
| tile | case |
| light / lit | voyant / allumé |
| speaker | haut-parleur |
| headphones | casque |
| power switch | interrupteur |
| firmware | firmware |
| sound / preset | son / preset |
| favourite | favori |
| grown-up | adulte |

## Musique et production

| EN | FR |
|---|---|
| beat (le rythme, le morceau de batterie) | beat |
| beat (le temps, « beat 1 », « on the beat ») | temps (« temps 1 », « sur le temps ») |
| off-beat | contretemps |
| bar | mesure |
| step | pas |
| beat grid / grid | grille rythmique / grille |
| track (piste 1–4) | piste |
| track (un morceau, « dance track ») | morceau |
| song | morceau / chanson (mode : `song` → mode morceau) |
| loop | boucle |
| working loop | boucle de travail |
| section | section |
| slot | emplacement |
| song mode / loop mode | mode morceau / mode boucle |
| song order | ordre du morceau |
| tempo | tempo |
| tap tempo | tap tempo |
| swing | swing |
| count-in | décompte |
| click | clic (métronome) |
| record / recording | enregistrer / enregistrement |
| overdub / overdubbing | overdub (ajouter par-dessus) |
| undo / redo | annuler / rétablir |
| erase / clear / wipe | effacer / vider |
| mute / unmute | couper (mute) / remettre le son |
| solo | solo |
| mixer | mixeur |
| fill | fill (relance de batterie) |
| drum roll / roll | roulement |
| drum kit / kit | kit de batterie / kit |
| drums | batterie |
| drum (un son de batterie) | son de batterie / percu |
| kick | kick (grosse caisse) |
| snare | caisse claire |
| clap | clap |
| hat / hi-hat | charley |
| open hat | charley ouvert |
| ride / crash | ride / crash (cymbales) |
| rim | rim (bord de caisse) |
| ghost note | note fantôme |
| soft hit / hard hit | coup doux / coup FORT |
| groove | groove |
| synth | synthé |
| bass / bassline | basse / ligne de basse |
| chord | accord |
| chord mode | mode accords |
| progression | progression (suite d'accords) |
| melody / tune | mélodie |
| hook | refrain accrocheur / hook |
| lead (son) | lead |
| pad | pad |
| arp / arpeggiator | arpège / arpégiateur |
| key (tonalité) | tonalité (« en C » ; noms des notes : C = do, A♭ = la♭…) |
| scale | gamme |
| minor / major | mineur / majeur |
| home note | note maison |
| magic keys | touches magiques |
| octave | octave |
| note | note |
| pitch | hauteur |
| effect / FX | effet / effets |
| punch-in effects | effets instantanés |
| throw | lancer (« lancer de réverb ») |
| filter / sweep | filtre / balayer |
| echo / delay | écho |
| reverb | réverb |
| distortion | distorsion |
| duck / pump | duck / pomper |
| tape stop | tape stop (arrêt de bande) |
| wobble | wobble |
| build-up / build | montée |
| drop | drop |
| intro / outro / break | intro / outro / break |
| producer | producteur, productrice (« producteurs ») |
| punch in (a recipe) | entrer (la recette) — ne pas utiliser « taper », réservé à l'action TAP |
| tune (a drum, TUNE) | rendre plus aigu / plus grave — ne pas dire « accorder » (confusion avec « accord ») |

## Pages et encadrés du livre

| EN | FR |
|---|---|
| PART | PARTIE |
| HELP! | AU SECOURS ! |
| PRO TIP | ASTUCE DE PRO |
| OOPS! | OUPS ! |
| MISSION | MISSION |
| LEVEL UP | NIVEAU SUPÉRIEUR |
| BEAT RECIPE / recipe | RECETTE DE BEAT / recette |
| Cheat sheet | Antisèche |
| For grown-ups | Pour les adultes |
| IN THIS PART YOU WILL… | DANS CETTE PARTIE, TU VAS… |
| Mission items « Tick the box » | coche la case |
