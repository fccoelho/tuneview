# Desktop app wrapper

`flet build` packages this directory as the Python app behind the desktop
binaries ([`binaries.yml`](../.github/workflows/binaries.yml) builds it for
Linux, Windows and macOS on every GitHub release).

- `main.py` is the module Flet runs. It only starts `tuneview.app`, which the
  build installs into the bundle as a dependency (see `[tool.flet]` in
  `pyproject.toml`).
- `assets/icon.png` is the app icon Flet generates the platform icons from.
  Keep it identical to `src/tuneview/assets/icon.png`.

Build locally with `uv run flet build <linux|windows|macos>`; the result lands
in `build/<platform>/`. The first run downloads the Flutter SDK.
