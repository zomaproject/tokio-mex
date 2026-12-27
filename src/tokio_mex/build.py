"""Render the theme and pack it as an installable plugin jar."""

import json
import logging
import tomllib
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from tokio_mex import syntax, ui
from tokio_mex.syntax import Style

NAME = "Tokio Mex"
SCHEME_PATH = "/themes/TokioMex.xml"
THEME_PATH = "/themes/TokioMex.theme.json"
ROOT = Path(__file__).resolve().parents[2]
# Fixed so that the same sources always produce the same bytes.
TIMESTAMP = (2026, 1, 1, 0, 0, 0)

log = logging.getLogger(__name__)


def render_theme() -> str:
    theme = {
        "name": NAME,
        "dark": True,
        "author": "zomaproject",
        "parentTheme": "Islands Dark",
        "editorScheme": SCHEME_PATH,
        "colors": ui.colors(),
        "ui": ui.ui(),
    }
    return json.dumps(theme, indent=2) + "\n"


def render_scheme() -> str:
    root = ET.Element("scheme", name=NAME, version="142", parent_scheme="Darcula")
    colors = ET.SubElement(root, "colors")
    for name, value in sorted(syntax.COLORS.items()):
        ET.SubElement(colors, "option", name=name, value=_hex(value))
    attributes = ET.SubElement(root, "attributes")
    for name, style in sorted(syntax.ATTRIBUTES.items()):
        value = ET.SubElement(ET.SubElement(attributes, "option", name=name), "value")
        for key, setting in _settings(style).items():
            ET.SubElement(value, "option", name=key, value=setting)
    ET.indent(root)
    return ET.tostring(root, encoding="unicode") + "\n"


def render_plugin_xml(version: str) -> str:
    template = (ROOT / "resources" / "plugin.xml").read_text(encoding="utf-8")
    return template.replace("@VERSION@", version)


def project_version() -> str:
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]


def build(out_dir: Path) -> Path:
    version = project_version()
    files = {
        "META-INF/plugin.xml": render_plugin_xml(version),
        "META-INF/pluginIcon.svg": (ROOT / "resources" / "pluginIcon.svg").read_text(encoding="utf-8"),
        "META-INF/LICENSE": (ROOT / "LICENSE").read_text(encoding="utf-8"),
        THEME_PATH.lstrip("/"): render_theme(),
        SCHEME_PATH.lstrip("/"): render_scheme(),
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    jar = out_dir / f"tokio-mex-{version}.jar"
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, content in files.items():
            info = zipfile.ZipInfo(path, TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, content)
    return jar


def _settings(style: Style) -> dict[str, str]:
    settings = {
        "FOREGROUND": style.fg and _hex(style.fg),
        "BACKGROUND": style.bg and _hex(style.bg),
        "FONT_TYPE": str(style.font) if style.font else None,
        "EFFECT_COLOR": style.effect and _hex(style.effect),
        "EFFECT_TYPE": None if style.effect_type is None else str(style.effect_type),
        "ERROR_STRIPE_COLOR": style.stripe and _hex(style.stripe),
    }
    return {key: value for key, value in settings.items() if value is not None}


def _hex(color: str) -> str:
    return color.lstrip("#")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    jar = build(ROOT / "dist")
    log.info("plugin_built path=%s bytes=%d", jar, jar.stat().st_size)


if __name__ == "__main__":
    main()
