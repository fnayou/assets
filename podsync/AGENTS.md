# Making a podsync cover

Read `README.md` in this directory for the styles, colors, fonts and sources, and `guidelines.yml` for the rules `task check` enforces.

## Inputs

Collect these from the user's request before rendering:

- **Style**: `framed`, `blast`, `brush` or `pattern`. Pick the one the user names, or the one used by the show's existing covers; ask when neither settles it.
- **Title**, and for `framed` and `blast` a **subtitle** or **tag**.
- **Image**: the main image, 1400 px or more on its short side; `pattern` uses its own background. For a YouTube channel, use the channel's profile picture (see below).
- **Colors**: each style has defaults (`--help` lists them). For `framed`, take the accent from the image's logo so the frame matches it.

## Steps

1. **Fetch the image** into the session's scratch directory, outside the repository. Done when you have viewed the file and it is at least 1400 px on its short side.
2. **Render** from the repository root, writing the PNG and its SVG to scratch:

   ```sh
   task podsync:render -- --style <style> --image <image> --title '<TITLE>' ... --out <scratch>/<id>.png --svg
   ```

   A title too wide for its box stops the render with `is too wide`: shorten it, or for `blast` break it with `|`. `brush` and `pattern` need the Waseem font that ships with macOS; elsewhere they stop with `font Waseem.ttc is missing`.
3. **Review** the PNG by opening it as an image. Done when the title sits clear of the image's own logo or text and reads cleanly.
4. **Show the user**, then once they approve it copy the PNG to `podsync/<id>.png` and the SVG to `podsync/sources/<id>.svg`, and run `task check`. Done when it reports `podsync/ ok`. A new id gets a new file. Replacing an existing cover changes what live feeds show, so do that only when the user asks for it.

## YouTube profile picture

YouTube serves a cookie-consent wall to browsers, but the channel page's HTML carries the picture's URL in `og:image`:

```sh
curl -sL -A "Mozilla/5.0" -H "Cookie: SOCS=CAI" "https://www.youtube.com/@<handle>" \
  | grep -oE '<meta property="og:image" content="[^"]+"'
```

The URL ends in a size such as `=s900-c-k-...`. Change `s900` to `s1400` to download it at 1400 px.

## Changing a style

A style is `templates/<style>/cover.svg` (layout, with double-brace tokens) and `templates/<style>/style.py` (its options, and the font sizes and paddings that match the layout); `templates/render.py` is shared. Change `cover.svg` and `style.py` together, render a cover and review it as in step 3. Fonts in `fonts/` must carry a licence that allows redistribution, because they are committed and copied into the container; a font licensed with macOS goes in `HOST_FONTS` in `templates/render.sh` instead.
