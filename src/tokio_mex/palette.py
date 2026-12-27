"""Single source of truth for every color in the theme."""

BG = "#1a1b26"
BG_DARK = "#15161f"  # window frame between the islands
BG_RAISED = "#212332"  # popups, dialogs' raised controls
BG_LINE = "#202230"  # caret row
SELECTION = "#2e3c64"
BORDER = "#292c3d"

TEXT = "#c0caf5"
MUTED = "#9aa5ce"
COMMENT = "#7f88b2"
GUTTER = "#565d80"
PUNCTUATION = "#a9b1d6"

AMBER = "#e0af68"  # variables
BLUE = "#7aa2f7"  # methods and functions
SKY = "#7dcfff"  # extension methods, macros
TURQUOISE = "#2ac3de"  # classes, structs, tables
AQUA = "#73daca"  # interfaces, traits, type parameters
PURPLE = "#bb9af7"  # keywords
GREEN = "#9ece6a"  # strings
ORANGE = "#ff9e64"  # numbers, constants
RED = "#f7768e"  # this/self, markup tags, errors
CYAN = "#89ddff"  # operators

# Every hue the syntax may use as a foreground. Tests check their contrast against BG.
SYNTAX = (
    TEXT, MUTED, COMMENT, PUNCTUATION, AMBER, BLUE, SKY, TURQUOISE, AQUA, PURPLE, GREEN, ORANGE, RED, CYAN,
)  # fmt: skip


def mix(color: str, base: str, amount: float) -> str:
    """Blend `amount` (0..1) of `color` over `base`."""
    channels = zip(_rgb(color), _rgb(base), strict=True)
    return "#" + "".join(f"{round(c * amount + b * (1 - amount)):02x}" for c, b in channels)


def contrast(a: str, b: str) -> float:
    """WCAG 2 contrast ratio."""
    high, low = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def _rgb(color: str) -> tuple[int, int, int]:
    return int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)


def _luminance(color: str) -> float:
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (v / 255 for v in _rgb(color))]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]
