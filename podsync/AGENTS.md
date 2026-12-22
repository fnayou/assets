# Making a podsync cover

Read `README.md` in this directory for the guidelines and layout, and `guidelines.yml` for the rules `task check` enforces. Covers made before the template keep their own style; leave them as they are.

## Inputs

Collect these four values from the user's request before rendering:

- **Title**: the podcast name, in upper case Latin letters (`BOLCHEGEEK`).
- **Subtitle**: a short tag (`YT`).
- **Accent**: the main color as `#RRGGBB`. When the user names a color but no exact value, sample it from the main image's logo so the frame matches the logo.
- **Main image**: square, 1400 px or more. For a YouTube channel, use the channel's profile picture (see below).

## Steps

1. **Fetch the main image** into the session's scratch directory, outside the repository. Done when you have viewed the file and it is square and at least 1400 px.
2. **Render** from the repository root:

   ```sh
   task podsync:render -- --image <image> --title '<TITLE>' --subtitle '<SUBTITLE>' --accent '#RRGGBB' --out <scratch>/<id>.png
   ```

   A title too wide for the frame stops the render with `is too wide`. Shorten it, using the name the user gave as the guide.
3. **Review** the PNG by opening it as an image. Done when the title box sits clear of the main image's own logo text and the text reads cleanly.
4. **Show the user**, then copy the file to `podsync/<id>.png` once they approve it, and run `task check`. Done when it reports `podsync/ ok`. A new id gets a new file. Replacing an existing cover changes what live feeds show, so do that only when the user asks for it.

## YouTube profile picture

YouTube serves a cookie-consent wall to browsers, but the channel page's HTML carries the picture's URL in `og:image`:

```sh
curl -sL -A "Mozilla/5.0" -H "Cookie: SOCS=CAI" "https://www.youtube.com/@<handle>" \
  | grep -oE '<meta property="og:image" content="[^"]+"'
```

The URL ends in a size such as `=s900-c-k-...`. Change `s900` to `s1400` to download it at 1400 px.

## Changing the template

The layout lives in `template/cover.svg`; `template/render.py` holds the matching font sizes and box padding as constants. Change both together, render a cover and review it as in step 3. The fonts are `fonts/Anton-Regular.ttf` (title) and `fonts/IBMPlexSans-Regular.ttf` (subtitle) at the repository root. Any replacement font must carry a licence that allows redistribution, because it is committed and copied into the container.
