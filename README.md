# Tokio Mex

A dark theme for JetBrains IDEs (Rider, WebStorm, RustRover, DataGrip and the rest, 2025.3 or newer) with
language-aware syntax highlighting. Inspired by Tokyo Night.

- Explorer, editor and tabs share one background.
- A variable, a method or a type looks the same in every language.
- Only colors: the plugin contains no code.

## Install

1. Run `just install` and `just build`; the plugin is written to `dist/`.
2. In the IDE: **Settings | Plugins | ⚙ | Install Plugin from Disk…** and pick the `.jar`.
3. **Settings | Appearance & Behavior | Appearance | Theme**: choose **Tokio Mex**.

## Change a color

Edit `src/tokio_mex/palette.py` (the hues) or `src/tokio_mex/syntax.py` (which element uses each hue), then run
`just ci` and reinstall the `.jar`.
