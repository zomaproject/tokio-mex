# Tokio Mex

Dark theme plugin for JetBrains IDEs, published on JetBrains Marketplace. A small Python generator renders the
theme from one palette; the plugin itself contains only JSON, XML and SVG.

**Size:** S. **Stack:** Python (`uv`, standard library only), Ruff, pytest.

## Commands

`just install` · `just test` · `just lint` · `just build` (jar in `dist/`) · `just ci` · `just release <bump>`

## Gotchas

- Bundled language plugins hard-code colors for the Darcula parent scheme, and those beat `DEFAULT_*` keys.
  `tests/bundled_keys.json` lists them; every one must be defined in `syntax.py`. Refresh it for new IDE versions.
- C# in Rider uses `ReSharper.CSHARP_*` keys, with older shared `ReSharper.*` keys next to them. Define both.
- `ui.py` overrides the named color ramps of the parent theme "Islands Dark" (hence `since-build` 253).
- Never change the plugin id or the `themeProvider` id after publishing.
- Update `change-notes` in `resources/plugin.xml` on every release.

## Deviations from the global guide

| Guide says | Here | Why |
|---|---|---|
| Python pinned to the production runtime | `>=3.13` | Build-time tool only; nothing runs in production |
| Never override `user.email` | Repo-local GitHub noreply address | Public repo: keeps the personal address out of the history |
