import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

from tokio_mex import build, palette, syntax, ui

BUNDLED_KEYS = json.loads((Path(__file__).parent / "bundled_keys.json").read_text())
HEX = re.compile(r"#[0-9a-f]{6}([0-9a-f]{2})?", re.IGNORECASE)


def test_explorer_editor_tabs_and_console_share_one_background():
    chrome = ui.ui()
    keys = ("Editor.background", "EditorTabs.background", "ToolWindow.background", "Tree.background")
    backgrounds = {chrome[key] for key in keys}
    backgrounds |= {syntax.EDITOR["TEXT"].bg, syntax.COLORS["CONSOLE_BACKGROUND_KEY"], ui.colors()["gray-10"]}
    assert backgrounds == {palette.BG}
    assert chrome["Island.toolWindowAlpha"] == 0


@pytest.mark.parametrize("color", palette.SYNTAX)
def test_syntax_colors_are_readable(color):
    assert palette.contrast(color, palette.BG) >= 4.5


@pytest.mark.parametrize(
    ("prefix", "local", "parameter", "method", "type_"),
    [
        ("ReSharper.CSHARP_", "LOCAL_VARIABLE_IDENTIFIER", "PARAMETER_IDENTIFIER", "METHOD_IDENTIFIER",
         "CLASS_IDENTIFIER"),
        ("TS.", "LOCAL_VARIABLE", "PARAMETER", "GLOBAL_FUNCTION", "CLASS"),
        ("JS.", "LOCAL_VARIABLE", "PARAMETER", "GLOBAL_FUNCTION", "CLASS"),
        ("org.rust.", "MUT_BINDING", "PARAMETER", "FUNCTION_CALL", "STRUCT"),
        ("SQL_", "VARIABLE", "PARAMETER", "PROCEDURE", "TABLE"),
    ],
)  # fmt: skip
def test_a_role_looks_the_same_in_every_language(prefix, local, parameter, method, type_):
    found = [syntax.ATTRIBUTES[prefix + name].fg for name in (local, parameter, method, type_)]
    assert found == [palette.AMBER, palette.AMBER, palette.BLUE, palette.TURQUOISE]


def test_program_cs_elements_are_all_distinguishable():
    names = ("NAMESPACE", "LOCAL_VARIABLE", "PROPERTY", "METHOD", "EXTENSION_METHOD", "CLASS", "INTERFACE")
    colors = {syntax.CSHARP[f"ReSharper.CSHARP_{name}_IDENTIFIER"].fg for name in names}
    assert len(colors) == len(names)


def test_no_hard_coded_color_of_a_bundled_plugin_leaks_through():
    assert set(BUNDLED_KEYS) - set(syntax.ATTRIBUTES) == set()


def test_scheme_is_valid_and_complete():
    root = ET.fromstring(build.render_scheme())
    assert root.get("name") == build.NAME
    assert {o.get("name") for o in root.find("attributes")} == set(syntax.ATTRIBUTES)
    values = [o.get("value") for o in root.find("colors")]
    values += [o.get("value") for o in root.iter("option") if (o.get("name") or "").endswith(("GROUND", "_COLOR"))]
    assert all(HEX.fullmatch(f"#{value}") for value in values if value)


def test_named_ui_colors_are_hex_or_point_to_a_defined_ramp():
    colors = ui.colors()
    assert [v for v in colors.values() if not HEX.fullmatch(v) and v not in colors] == []


def test_jar_is_reproducible_and_contains_no_code(tmp_path):
    first, second = build.build(tmp_path / "a"), build.build(tmp_path / "b")
    assert first.read_bytes() == second.read_bytes()
    with zipfile.ZipFile(first) as archive:
        names = archive.namelist()
        plugin = ET.fromstring(archive.read("META-INF/plugin.xml"))
    assert {Path(name).suffix for name in names} == {".xml", ".svg", ".json", ""}
    assert plugin.findtext("version") == build.project_version()
    provider = plugin.find("extensions/themeProvider")
    assert provider.get("path").lstrip("/") in names
    assert json.loads(build.render_theme())["editorScheme"].lstrip("/") in names
