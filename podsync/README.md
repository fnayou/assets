# Podsync covers

Podcast covers for [podsync](https://github.com/mxpv/podsync) feeds, one file per feed. A feed reads its cover through the raw URL:

```text
https://raw.githubusercontent.com/fnayou/assets/master/podsync/<id>.png
```

The measurable rules (name, format, size) are in [`guidelines.yml`](guidelines.yml) and checked by `task check`.

## Guidelines

| | Rule |
|---|---|
| File | `<id>.png`, where `<id>` is the feed id: lower case letters and digits only |
| Format | PNG, RGB |
| Size | 1400 x 1400 px, square |
| Main color | One accent per cover, taken from the main image's logo so the frame matches it (Bolchegeek: `#C20605`) |
| Second color | `#F2F2F2`, the subtitle tag |
| Main title | Required. The podcast name in upper case Latin letters, white on the accent |
| Second title | Required. A short tag such as `YT`, dark (`#141414`) on the second color |
| Typography | Main title in Anton, second title in IBM Plex Sans Regular, both from [`fonts/`](../fonts); the blast covers use the same two fonts |
| Main image | Square, 1400 px or more. For a YouTube channel, the channel's profile picture |

## Layout

[`template/cover.svg`](template/cover.svg) is the frame every new cover starts from:

- a 30 px border in the main color around the main image, cropped to a square;
- the title box at bottom-left, 75 px from the left edge, sized to the title;
- the subtitle tag directly under it.

[`template/render.sh`](template/render.sh) fills the template and writes the PNG in a one-shot Docker container:

```sh
task podsync:render -- --image avatar.jpg --title BOLCHEGEEK --subtitle YT --accent '#C20605' --out podsync/bolchegeek.png
```

A title too wide for the frame stops the render with `is too wide`.

Covers made before the template (the Arabic and blast covers) keep their own style.

## Changing a cover

A feed shows whatever file sits at its URL, so renaming or deleting a cover breaks that feed, and replacing one changes what listeners see. Podcast apps may keep the old image cached for a while.
