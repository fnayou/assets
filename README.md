<p align="center">
  <img src="brand/generated/readme-banner.svg" alt="assets: images and templates for my other repositories">
</p>

My own images, icons and covers, kept public so my other repositories, public or private, can load them by URL. Each type of asset lives in its own directory, with its guidelines and, when useful, a template for making new ones.

## Use an asset

Load a file through its raw address:

```text
https://raw.githubusercontent.com/fnayou/assets/master/<type>/<file>
```

Renaming or deleting a file breaks whatever displays it.

## Asset types

| Directory | Contents | Template |
|---|---|---|
| [`podsync/`](podsync) | Podcast covers, one per podsync feed | [`template/cover.svg`](podsync/template/cover.svg) |

Each asset type directory holds:

```text
<type>/
├── README.md        # guidelines: usage, colors, titles, size, format, layout
├── guidelines.yml   # the measurable rules, checked by `task check`
├── template/        # optional: frame and renderer for new assets
└── <assets>
```

### `guidelines.yml`

| Key | Meaning | Checked |
|---|---|---|
| `usage` | What the assets are for | present |
| `files.name` | Pattern for the file name without its extension | every file |
| `files.extension` | File extension, with its dot | every file |
| `files.format` | Image format, read from the file's bytes (`PNG`, `JPEG`, ...) | every file |
| `files.width`, `files.height` | Size in pixels; leave out when sizes vary | every file |
| `colors.main`, `colors.second` | `#RRGGBB`, `per-asset` or `none` | value |
| `titles.main`, `titles.second` | `required`, `optional` or `none` | value |
| `template` | Template path inside the directory | file exists |

## Tasks

The tasks need [Task](https://taskfile.dev) and Docker: every tool runs in a one-shot container.

| Command | Does |
|---|---|
| `task check` | Every check below; CI runs it on each push and pull request |
| `task check:assets` | Checks each asset type directory against its `guidelines.yml` |
| `task brand:generate` | Renders `brand/src` and `brand/data` into `brand/generated` |
| `task brand:check` | Fails when `brand/generated` is stale |
| `task podsync:render -- ...` | Renders a podsync cover from its template |

## Brand

This repository's own logo, banner and social preview live in [`brand/`](brand): templates in `src/`, values in `data/`, output in `generated/`. The palette is [Catppuccin Macchiato](https://catppuccin.com/palette) with lavender (`#b7bdf8`) as the accent. Lettering is drawn from [`fonts/`](fonts) Barlow Condensed Bold.

## License

My own work in this repository is under the [MIT License](LICENSE). Some covers include third-party logos or photos, such as a channel's profile picture; those stay with their owners. The fonts in [`fonts/`](fonts) are under the SIL Open Font License: [Anton](fonts/Anton-OFL.txt), [Barlow Condensed](fonts/BarlowCondensed-OFL.txt), [IBM Plex Sans](fonts/IBMPlexSans-OFL.txt).
