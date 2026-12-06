> Updated for this community fork. Original upstream authorship and applicable notices are preserved.

# Community Apps instructions

Contains community Pixlet/Starlark apps in `apps/`.

- Validate modified apps with `pixlet check apps/<app>` and `python3 .github/scripts/lint-styleguide.py apps/<app>`. Generate previews with `pixlet render -z 9` (and `-2` for 2x).
- Starlark rules not caught statically:
  - Return `[]` (never `None`) from `main` to skip rendering; there is no `try/catch`.
  - Set `secret = True` on sensitive schema fields (API keys, tokens, passwords).
  - For 2x apps, use integer division (`//`) when scaling (floats are rejected), halve `render.Marquee` delay, and use `hold_frames` if embedded `render.Image` animations speed up.
- Downstream & PR policy: open PRs against `main` (never push directly to `main`); preserve original authors, licenses, asset provenance, and existing app IDs/settings; do not claim compatibility from schema checks or sample output alone.
