# Assets

Personal images and covers that other repositories load through `https://raw.githubusercontent.com/fnayou/assets/master/<type>/<file>`. The repository is public: keep secrets and private data out of it.

## Layout

- **Asset type directories** (`podsync/`, ...): each has a `README.md` with its guidelines, a `guidelines.yml` with the rules `task check` enforces, and optionally `templates/` (one folder per style) and `sources/` (an editable SVG per asset). The `guidelines.yml` keys are described in the root `README.md`.
- **Tooling directories**: `brand/` (this repository's own logo and banner), `fonts/` (shared fonts), `scripts/`. `scripts/check_assets.py` lists them in `TOOLING`; every other top-level directory is checked as an asset type.

## Working rules

- A file's path is its public URL. Add new files freely; rename, delete or replace an existing asset only when the user asks, because whatever displays it changes or breaks.
- Run `task check` after any change; it needs Docker and runs the tools in a one-shot container. Done when it reports `ok` for every asset type and `brand assets are current`.
- Edit brand artwork in `brand/src` or `brand/data`, then run `task brand:generate`. `brand/generated` is output.

## Adding an asset

Read the type's `README.md` and `guidelines.yml`, and its `AGENTS.md` when it has one, then follow them. Show the user the result before saving it in the repository.

## Adding an asset type

1. Create `<type>/` with a `README.md` (usage, colors, titles, size, format, layout) and a `guidelines.yml`, asking the user for every rule the request leaves open.
2. Add `templates/<style>/` only when new assets of this type should share a layout; render it in a one-shot container as `podsync/templates/render.sh` does.
3. Add the type to the table in the root `README.md`, then run `task check`.
