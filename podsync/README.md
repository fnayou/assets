# Podsync covers

Podcast covers for [podsync](https://github.com/mxpv/podsync) feeds, one file per feed. A feed reads its cover through the raw URL:

```text
https://raw.githubusercontent.com/fnayou/assets/master/podsync/<id>.png
```

The measurable rules (name, format, size) are in [`guidelines.yml`](guidelines.yml) and checked by `task check`.

## Rules for every cover

| | Rule |
|---|---|
| File | `<id>.png`, where `<id>` is the feed id: lower case letters and digits only |
| Format | PNG, RGB |
| Size | 1400 x 1400 px, square |
| Source | An editable SVG in [`sources/`](sources), named `<id>.svg`, whenever the cover's images allow it |

## Styles

Every new cover starts from one of four styles in [`templates/`](templates). Each style folder holds a `cover.svg` (the layout) and a `style.py` (its options).

| Style | Covers | Layout | Colors | Fonts |
|---|---|---|---|---|
| `framed` | bolchegeek | 30 px accent frame around a square image; title box and subtitle tag at bottom-left | accent from the image's logo; tag `#F2F2F2`, text white and `#141414` | Anton 140 px, IBM Plex Sans 95 px |
| `blast` | blastlepeuple, blastlesportraits, blastlempirenajamaisprisfin | 30 px frame; title box at 75 % opacity growing upward from y=1170, one 140 px line at a time; tag under it | `#FC5244` frame and box, tag `#F1F1F1`, text `#2B2222` | Anton 128 px (any case), IBM Plex Sans 60 px |
| `brush` | taachabchay | full-bleed photo; two-tone brush stroke near the top holding the title | brush `#FF5E73`, shadow `#BE2136`, title white | Waseem 240 px |
| `pattern` | hadoutaarabiya, hadoutamasriya, hadoutatorkiya, hadoutasouriya | arabesque tile background; title on the cream area, right edge at x=1392 | background cream `#FFF1E4`, title `#00C8D7`; hadoutamasriya recolors the tiles and title to the Egyptian flag (red `#CE1126`, black, gold `#C09300`); hadoutatorkiya: Turkish flag (red `#E30A17` in three shades); hadoutasouriya: Syrian flag (green `#007A3D`, black, red `#CE1126`) | Waseem 240 px |

Render a cover with `task podsync:render`. `--svg` also writes the filled, editable SVG next to the PNG, ready for `sources/`:

```sh
task podsync:render -- --style framed --image avatar.jpg --title BOLCHEGEEK --subtitle YT --accent '#C20605' --out bolchegeek.png --svg
task podsync:render -- --style blast --image art.png --title 'LE PEUPLE A|SES RAISONS' --out blastlepeuple.png --svg
task podsync:render -- --style brush --image photo.jpg --title 'تعاشَّب شاي' --out taachabchay.png --svg
task podsync:render -- --style pattern --title 'حدوتة عربية' --out hadoutaarabiya.png --svg
task podsync:render -- --style blast --help   # a style's options and defaults
```

A title too wide for its box stops the render with `is too wide`. In the blast style, `|` breaks the title into lines.

## Sources

| Cover | Source | Rebuilt from |
|---|---|---|
| bolchegeek | [`sources/bolchegeek.svg`](sources/bolchegeek.svg) | the `framed` style and the channel's profile picture |
| hadoutaarabiya | [`sources/hadoutaarabiya.svg`](sources/hadoutaarabiya.svg) | the `pattern` style |
| hadoutamasriya | [`sources/hadoutamasriya.svg`](sources/hadoutamasriya.svg) | the `pattern` style, over its background recolored to the Egyptian flag |
| hadoutasouriya | [`sources/hadoutasouriya.svg`](sources/hadoutasouriya.svg) | the `pattern` style, over its background recolored to the Syrian flag |
| hadoutatorkiya | [`sources/hadoutatorkiya.svg`](sources/hadoutatorkiya.svg) | the `pattern` style, over its background recolored to the Turkish flag |
| sadma, salam | [`sources/sadma.svg`](sources/sadma.svg), [`sources/salam.svg`](sources/salam.svg) | the published cover with its title erased, title as live Diwan Thuluth text |
| sassayassoussou, taachabchay | [`sources/sassayassoussou.svg`](sources/sassayassoussou.svg), [`sources/taachabchay.svg`](sources/taachabchay.svg) | the original Figma file: clean photo, boxes, brush shapes, live text |
| the 3 blast covers | none | their title box is see-through, so the picture under it survives only in the original artwork |

Text in a source stays live: open it in Figma, Inkscape or any SVG editor, change it, and export a 1400 x 1400 PNG.

## Fonts

| Font | Used by | Where it comes from |
|---|---|---|
| Anton, IBM Plex Sans | `framed`, `blast` | [`fonts/`](../fonts), SIL Open Font License |
| IBM Plex Sans Arabic | sassayassoussou tag | [`fonts/`](../fonts), SIL Open Font License |
| Waseem | `brush`, `pattern` | ships with macOS; `render.sh` copies it from this Mac into the container, and never commits it |
| Diwan Thuluth | sadma, salam | ships with macOS |
| ATF Beisan ExtraBold | sassayassoussou title | commercial; install it to edit that title, otherwise the source falls back to IBM Plex Sans Arabic |

## Changing a cover

A feed shows whatever file sits at its URL, so renaming or deleting a cover breaks that feed, and replacing one changes what listeners see. Podcast apps may keep the old image cached for a while.
