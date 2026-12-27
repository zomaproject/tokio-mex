"""IDE chrome: explorer, tabs, popups, controls.

The parent theme (Islands Dark) derives nearly everything from named color ramps, so redefining the ramps
recolors the whole IDE, including parts added in future versions.
"""

from typing import Any

from tokio_mex import palette as p

# Darkest to lightest; step 10 is the shared explorer/editor background.
_GRAYS = (
    p.BG, "#1e202d", p.BG_RAISED, "#2b2f42", "#363b54", "#444a68", "#5a6187", "#737aa2", "#848cb5", p.MUTED,
    p.PUNCTUATION, "#b3bce3", p.TEXT, "#cdd5f8", "#dbe1fb", "#eef1fe",
)  # fmt: skip

_ACCENTS = {
    "blue": p.BLUE, "green": p.GREEN, "red": p.RED, "yellow": p.AMBER, "orange": p.ORANGE, "purple": p.PURPLE,
    "teal": p.AQUA,
}  # fmt: skip


def _accent_ramp(color: str) -> list[str]:
    dark = [p.mix(color, p.BG, a) for a in (0.08, 0.13, 0.18, 0.25, 0.33, 0.42, 0.52, 0.62, 0.82)]
    light = [p.mix("#ffffff", color, a) for a in (0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9)]
    return dark + light


def colors() -> dict[str, str]:
    ramps = {"gray": _GRAYS, **{name: _accent_ramp(color) for name, color in _ACCENTS.items()}}
    named = {f"{name}-{(i + 1) * 10}": c for name, ramp in ramps.items() for i, c in enumerate(ramp)}
    # "Gray1".."Gray14" is the older ramp of the grandparent theme, still used by many secondary panels.
    legacy = {f"Gray{i + 1}": color for i, color in enumerate((_GRAYS[0], *_GRAYS[2:15]))}
    return named | legacy | {
        "editor-text": p.TEXT,
        "text-secondary": "gray-90",
        "main-window-bg": p.BG_DARK,
        "main-window-bg-alt": p.BG_DARK,
        "tool-window-bg-alt": p.BG,
        "editor-border-alt": p.BORDER,
        "layer-0-border": p.BORDER,
        "tab-file-color-mask-bg": p.BG + "80",
        "search-match-bg": p.AMBER,
    }


def ui() -> dict[str, Any]:
    return {
        # Stated explicitly, not only through the ramps: this is the promise the theme makes.
        "Editor.background": p.BG,
        "EditorPane.background": p.BG,
        "EditorTabs.background": p.BG,
        "EditorTabs.underlinedBorderColor": p.BLUE,
        "ToolWindow.background": p.BG,
        "ToolWindow.Header.background": p.BG,
        "ToolWindow.Header.inactiveBackground": p.BG,
        "Tree.background": p.BG,
        # The IDE paints the project gradient over tool windows, which would tint the explorer but not the editor.
        "Island.toolWindowAlpha": 0.0,
        "Tree.selectionBackground": p.SELECTION,
        "Tree.selectionInactiveBackground": "gray-40",
        # Literal greys in the parent themes, out of reach of the ramps.
        **dict.fromkeys(("text", "textText", "controlText", "infoText"), p.TEXT),
        **dict.fromkeys(("window", "control"), p.BG),
        "textInactiveText": "gray-80",
        "Label.selectedForeground": p.TEXT,
        "OptionPane.messageForeground": p.TEXT,
        "TitledBorder.titleColor": p.TEXT,
        "MenuItem.acceleratorSelectionForeground": p.MUTED,
        "ComboBox.ArrowButton": {"iconColor": p.MUTED, "disabledIconColor": "gray-60"},
        "Slider": {"buttonColor": p.MUTED, "buttonBorderColor": p.BG, "tickColor": "gray-80", "trackColor": "gray-60"},
        "List.Tag": {"background": "gray-40", "foreground": p.MUTED},
        "MainWindow.Tab": {
            "background": p.BG_DARK, "selectedInactiveBackground": "gray-40", "hoverForeground": p.TEXT,
        },
        "ToolWindow.HeaderTab.selectedInactiveBackground": "gray-40",
        "NuGet.section": {"background": p.BG_RAISED, "hoverBackground": "gray-40"},
        "Editor.ToolTip.selectionBackground": "gray-40",
        "Review": {
            "Branch": {"Background": "gray-40", "Background.Hover": "gray-50"},
            "State": {"Background": "gray-50", "Foreground": p.MUTED},
        },
        "VersionControl": {
            "Log.Commit": {"unmatchedForeground": "gray-80", "Reference.foreground": "gray-90"},
            "GitLog": {"tagIconColor": p.AMBER, "otherIconColor": "gray-90"},
            "MarkerPopup.borderColor": p.BORDER,
        },
        "FileColor": {
            name: p.mix(color, p.BG, 0.1)
            for name, color in {
                "Yellow": p.AMBER, "Green": p.GREEN, "Orange": p.ORANGE, "Rose": p.RED, "Violet": p.PURPLE,
                "Blue": p.BLUE, "Gray": p.MUTED,
            }.items()
        },
        "Debugger.Variables": {
            "valueForeground": p.GREEN,
            "typeForeground": p.COMMENT,
            "collectingDataForeground": p.COMMENT,
            "evaluatingExpressionForeground": p.COMMENT,
            "changedValueForeground": p.AMBER,
            "modifyingValueForeground": p.BLUE,
        },
    }  # fmt: skip
