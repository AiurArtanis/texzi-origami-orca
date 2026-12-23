"""Generate the Texzi Origami Glass plugin for Orca from the Texzi design DNA.

Single source of truth: design/v050-themes-tokens.json (from upstream Texzi
v0.5.0 design tokens). Re-run after the DNA changes:

    python -I tools/build.py [path/to/v050-themes-tokens.json]

Outputs (all overwritten):
    themes/<palette>-<mode>.json     Orca app + code themes (5 x 2)
    panel/palettes.json              DNA tokens the Texzi panel paints itself with
    terminal/<palette>-<mode>.json   Terminal palettes (5 x 2)
    icons/                           "Texzi file chips" icon themes (light, dark)
    orca-plugin.json                 contributes section rewritten
    design/contrast-report.md        WCAG check of every text/background pair
"""

from __future__ import annotations

import colorsys
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = ROOT / "design" / "v050-themes-tokens.json"

MODES = ("light", "dark")
MODE_LABEL = {"light": "Light", "dark": "Dark"}
PALETTE_EN = {
    "soft-ribbon": ("Soft Ribbon", "Mist lavender wash, warm apricot-pearl fold, and airy satin paper"),
    "indigo-sea": ("Indigo Sea", "Midnight indigo and glacial cyan wash with cobalt fold accents"),
    "autumn-glow": ("Autumn Glow", "Warm cream paper and amber sunlight with pale jade and sage folds"),
    "burgundy-amber": ("Burgundy Amber", "Deep burgundy with honey gold and warm amber highlights"),
    "mist-white": ("Mist White", "Pure pearl white and calm slate blue-grey for minimal distraction"),
}


def english_meta(pid: str) -> tuple[str, str]:
    """Require explicit non-empty English metadata so new palettes never silently fall back to Chinese."""
    entry = PALETTE_EN.get(pid)
    if not entry or not entry[0].strip() or not entry[1].strip():
        raise ValueError(
            f"Missing English translation in PALETTE_EN for palette {pid!r}. "
            "Add (en_name, en_tagline) to tools/build.py before building."
        )
    return entry[0].strip(), entry[1].strip()

# ---------------------------------------------------------------------------
# Color math
# ---------------------------------------------------------------------------

RGBA_RE = re.compile(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)")


def parse(c: str) -> tuple[float, float, float, float]:
    c = c.strip()
    if c.startswith("#"):
        h = c[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return r, g, b, a
    m = RGBA_RE.fullmatch(c)
    if not m:
        raise ValueError(f"unsupported color {c!r}")
    r, g, b = (float(m.group(i)) for i in (1, 2, 3))
    a = float(m.group(4)) if m.group(4) is not None else 1.0
    return r, g, b, a


def hexc(rgb) -> str:
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in rgb[:3])


def over(top: str, bottom: str) -> str:
    """Composite `top` (may be translucent) over an opaque `bottom`."""
    tr, tg, tb, ta = parse(top)
    br, bg, bb, _ = parse(bottom)
    return hexc((tr * ta + br * (1 - ta), tg * ta + bg * (1 - ta), tb * ta + bb * (1 - ta)))


def alpha(color: str, a: float) -> str:
    r, g, b, _ = parse(color)
    return f"rgba({round(r)}, {round(g)}, {round(b)}, {a})"


def mix(a: str, b: str, t: float) -> str:
    """t=0 -> a, t=1 -> b."""
    ar, ag, ab, _ = parse(a)
    br, bg, bb, _ = parse(b)
    return hexc((ar + (br - ar) * t, ag + (bg - ag) * t, ab + (bb - ab) * t))


def luminance(c: str) -> float:
    def ch(v: float) -> float:
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b, _ = parse(c)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(fg: str, bg: str) -> float:
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------------------
# 132deg mica-wash frame image (pure-Python PNG, ordered dither vs. banding)
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# DNA -> Orca mapping
# ---------------------------------------------------------------------------


def surfaces(t: dict, mode: str) -> dict:
    """Solid stand-ins for Texzi's P0-P2 materials.

    Orca tokens are flat colors, so the continuous 132deg mica-wash frame is
    sampled along its own axis: the worktree sidebar (top-left) sits on the
    warm `wash-start`, the tab bar / title strip on `wash-mid`, the right
    sidebar on the cool `wash-end`. Each sample is the matching Mica tint
    composited over its wash stop, exactly as Texzi's P0 shell renders.
    """
    s = {
        "paper": t["paper"],
        "shell_left": over(t["mica-sidebar"], t["wash-start"]),
        "shell_top": over(t["mica-shell"], t["wash-mid"]),
        "shell_right": over(t["mica-sidebar"], t["wash-end"]),
    }
    # P2 local glass in its solid (reduced-transparency) form.
    s["glass"] = t["tab-active-bg"] if mode == "light" else mix(t["tab-active-bg"], t["ink-1"], 0.025)
    return s


def code_tint(t: dict, base: str, mode: str) -> str:
    """apricot-soft analogue: the palette's warm readable hue at low alpha."""
    return over(alpha(t["number-readable"], 0.13 if mode == "light" else 0.14), base)


def app_tokens(t: dict, mode: str) -> dict:
    s = surfaces(t, mode)
    paper, glass = s["paper"], s["glass"]
    L, T, R = s["shell_left"], s["shell_top"], s["shell_right"]
    tok = {
        # P1 paper: opaque, the hero surface.
        "--background": paper,
        "--editor-surface": paper,
        "--foreground": t["ink-1"],
        "--card": t["paper-subtle"],
        "--card-foreground": t["ink-1"],
        # P2 local glass (solid fallback form).
        "--popover": glass,
        "--popover-foreground": t["ink-1"],
        # Iris: focus, primary action, active state.
        "--primary": t["iris"],
        "--primary-foreground": t["on-primary"],
        "--ring": t["ring"],
        # Flat-by-default chrome (#47): recessed fills, not boxes.
        "--secondary": t["surface-recessed"],
        "--secondary-foreground": t["ink-1"],
        "--muted": t["paper-subtle"],
        "--muted-foreground": t["muted-readable"],
        "--accent": over(t["pill-hover"], paper),
        "--accent-foreground": t["ink-1"],
        # Hairlines and seams.
        "--border": over(t["seam"], paper),
        "--floating-border": over(t["seam-strong"], glass),
        "--menu-separator": over(t["divider-hairline"], glass),
        "--input": over(t["seam-strong"], paper),
        # Charts: iris, celadon, ribbon stops, macro violet.
        "--chart-1": t["iris"],
        "--chart-2": t["accent-secondary"],
        "--chart-3": t["ribbon-start"],
        "--chart-4": t["ribbon-end"],
        "--chart-5": t["syn-mac"],
        # P0 right sidebar = cool end of the 132deg wash.
        "--sidebar": R,
        "--sidebar-foreground": t["ink-1"],
        "--sidebar-primary": t["iris"],
        "--sidebar-primary-foreground": t["on-primary"],
        "--sidebar-accent": over(t["pill-active"], R),
        "--sidebar-accent-foreground": t["ink-1"],
        "--sidebar-border": over(t["seam"], R),
        "--sidebar-ring": t["ring"],
        # P0 worktree sidebar = warm start of the 132deg wash.
        "--worktree-sidebar": L,
        "--worktree-sidebar-foreground": t["ink-1"],
        "--worktree-sidebar-accent": over(t["pill-hover"], L),
        "--worktree-sidebar-accent-foreground": t["ink-1"],
        "--worktree-sidebar-border": over(t["seam"], L),
        "--worktree-sidebar-section-divider": over(t["divider-hairline"], L),
        "--worktree-sidebar-ring": t["ring"],
        "--worktree-sidebar-active": t["selected-bg"],
        "--worktree-sidebar-active-border": over(t["iris-border"], t["selected-bg"]),
        "--host-badge": over(t["iris-soft"], L),
        "--host-badge-foreground": t["iris-hover"],
        # P0 tab track = middle of the wash; active tab is the lifted sheet
        # with the z-ribbon (its 48% middle stop) as the indicator.
        "--tab-bar": T,
        "--tab-active": t["tab-active-bg"],
        "--tab-active-foreground": t["ink-1"],
        "--tab-active-indicator": t["ribbon-middle"],
        "--tab-inactive": T,
        "--tab-inactive-foreground": t["ink-2"],
        # The 5 DIP split gap shows the frame between two paper sheets.
        "--split-divider": T,
        "--split-divider-hover": t["iris"],
        # Chat reads like a Texzi document.
        "--chat-user-message": t["surface-recessed"],
        "--chat-bold-foreground": t["syn-h1"],
        "--chat-muted-foreground": t["muted-readable"],
        # Inline code is a recessed well like Texzi's keycap pills and code
        # fences. Apricot stays a signal colour (unsaved, find hit), so a
        # chat full of code spans no longer reads orange in every palette.
        "--chat-inline-code": t["surface-recessed"],
        "--chat-inline-code-foreground": t["ink-1"],
        "--chat-inline-code-border": "transparent",
        "--chat-code-block": t["paper-subtle"],
        "--chat-selection": t["selected-bg"],
        "--chat-selection-foreground": t["selected-text"],
        "--text-link": t["iris"],
        # Orca checks `--theme-accent-foreground` against `--text-link` (>= 4.5),
        # so it is the foreground printed on accent fills, not the accent itself.
        "--theme-accent-foreground": t["on-primary"],
        "--editor-selection": t["selected-bg"],
        # Diff: always green (`success-fg`) for added and red (`error-fg`) for
        # removed, including palettes whose `accent-secondary` is amber. Gutters
        # sit behind muted line numbers so they must be soft tints, never solids.
        "--diff-added": t["success-fg"],
        "--diff-added-background": over(alpha(t["success-fg"], 0.10 if mode == "light" else 0.14), paper),
        "--diff-added-emphasis": over(alpha(t["success-fg"], 0.22 if mode == "light" else 0.26), paper),
        "--diff-added-gutter": over(alpha(t["success-fg"], 0.16 if mode == "light" else 0.20), paper),
        "--diff-removed": t["error-fg"],
        "--diff-removed-background": over(alpha(t["error-fg"], 0.08 if mode == "light" else 0.12), paper),
        "--diff-removed-emphasis": over(alpha(t["error-fg"], 0.20 if mode == "light" else 0.24), paper),
        "--diff-removed-gutter": over(alpha(t["error-fg"], 0.14 if mode == "light" else 0.18), paper),
        # Git: dirty = apricot/warning, like Texzi's unsaved dot. Keep ignored
        # muted yet >= 3.0 on `--sidebar` so Orca's paint guard keeps it.
        "--git-decoration-added": t["success-fg"],
        "--git-decoration-modified": t["warning-fg"],
        "--git-decoration-deleted": t["error-fg"],
        "--git-decoration-renamed": t["syn-fn"],
        "--git-decoration-untracked": t["syn-str"],
        "--git-decoration-copied": t["syn-type"],
        "--git-decoration-ignored": _git_ignored(t["muted-readable"], paper, R),
    }
    return tok


def _git_ignored(muted: str, paper: str, sidebar: str) -> str:
    for weight in (0.28, 0.22, 0.16, 0.10, 0.0):
        cand = mix(muted, paper, weight)
        if contrast(cand, sidebar) >= 3.2 and contrast(cand, paper) >= 3.2:
            return cand
    return muted


def token_colors(t: dict) -> list:
    """TextMate scopes from Texzi's #54 syntax tokens.

    No italics anywhere: Texzi renders mixed CJK/Latin text and slanted CJK
    is unreadable. Emphasis comes from hue and weight only.
    """

    def rule(scope, fg=None, style=None):
        settings = {}
        if fg:
            settings["foreground"] = fg
        if style is not None:
            settings["fontStyle"] = style
        return {"scope": scope, "settings": settings}

    heads = [
        rule(
            [f"markup.heading.{i}", f"heading.{i}.markdown", f"heading.{i}.markdown entity.name.section.markdown", f"markup.heading.{i}.markdown"],
            t[f"syn-h{i}"],
            "bold",
        )
        for i in range(1, 7)
    ]
    return [
        rule(["comment", "punctuation.definition.comment", "string.comment"], t["comment-readable"], ""),
        rule(["keyword", "storage", "storage.type", "storage.modifier", "keyword.control", "variable.language", "entity.name.tag", "constant.language.boolean"], t["syn-kw"]),
        rule(["keyword.operator", "punctuation", "meta.brace", "punctuation.separator", "punctuation.terminator", "punctuation.accessor", "punctuation.definition.tag"], t["ink-2"]),
        rule(["entity.name.function", "support.function", "meta.function-call", "variable.function", "support.type.property-name", "meta.object-literal.key"], t["syn-fn"]),
        rule(["string", "string.quoted", "string.template", "markup.inline.raw.string"], t["syn-str"]),
        rule(["string.regexp", "constant.character.escape", "entity.name.function.macro", "support.function.macro", "meta.preprocessor", "meta.attribute", "meta.decorator", "entity.name.function.decorator", "punctuation.definition.attribute", "storage.modifier.lifetime", "entity.name.lifetime"], t["syn-mac"]),
        rule(["constant", "constant.numeric", "constant.language", "constant.other", "constant.character", "support.constant", "variable.other.constant", "variable.other.enummember", "keyword.other.unit"], t["number-readable"]),
        rule(["entity.name.type", "entity.name.class", "entity.name.struct", "entity.name.enum", "entity.name.interface", "entity.name.namespace", "support.type", "support.class", "entity.other.inherited-class", "entity.other.attribute-name", "storage.type.primitive"], t["syn-type"]),
        rule(["variable", "variable.parameter", "variable.other", "support.variable", "meta.definition.variable"], t["ink-1"]),
        rule(["invalid", "invalid.illegal", "message.error"], t["error-fg"]),
        rule(["markup.heading"], t["syn-h1"], "bold"),
        *heads,
        rule(["punctuation.definition.heading.markdown", "punctuation.definition.list.begin.markdown", "punctuation.definition.quote.begin.markdown", "punctuation.definition.markdown", "punctuation.definition.raw.markdown", "meta.separator"], t["muted-readable"]),
        rule(["markup.bold", "markup.strong"], t["syn-h1"], "bold"),
        rule(["markup.italic", "emphasis"], t["syn-h5"], ""),
        rule(["markup.strikethrough"], t["muted-readable"], "strikethrough"),
        rule(["markup.underline.link", "string.other.link", "markup.link", "constant.other.reference.link"], t["iris"], "underline"),
        rule(["markup.inline.raw", "markup.raw.inline", "markup.fenced_code.block"], t["syn-str"]),
        rule(["markup.quote"], t["muted-readable"]),
        rule(["markup.list", "beginning.punctuation.definition.list.markdown"], t["iris"]),
        rule(["markup.inserted", "meta.diff.header.to-file"], t["success-fg"]),
        rule(["markup.deleted", "meta.diff.header.from-file"], t["syn-del"]),
        rule(["markup.changed"], t["warning-fg"]),
        rule(["meta.diff.range", "meta.diff.header"], t["syn-mac"]),
        rule(["entity.name.tag.yaml", "support.type.property-name.toml", "keyword.key.toml"], t["syn-fn"]),
    ]


# Palettes whose syntax tokens intentionally stay warm/monochrome still need
# true blue and cyan in ANSI terminal slots so CLI tools remain legible.
TERMINAL_ANSI_OVERRIDES = {
    ("autumn-glow", "light"): {"blue": "#2B5B94", "brightBlue": "#376DB0", "cyan": "#266778", "brightCyan": "#1F7A8C"},
    ("autumn-glow", "dark"): {"blue": "#7DAEE6", "brightBlue": "#9AC2F0", "cyan": "#78C4CE", "brightCyan": "#92D5DE"},
    ("burgundy-amber", "light"): {"blue": "#2E5A94", "brightBlue": "#3B6DB0", "cyan": "#1E6B75", "brightCyan": "#247D89"},
    ("burgundy-amber", "dark"): {"blue": "#7BAEE8", "brightBlue": "#9BC2F2", "cyan": "#68C9D2", "brightCyan": "#86DAE2"},
}


def _bright_ansi(color: str, mode: str, paper: str, min_ratio: float = 4.5) -> str:
    r, g, b, _ = parse(color)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if mode == "dark":
        rr, gg, bb = colorsys.hsv_to_rgb(h, max(0.20, s * 0.86), min(1.0, v + 0.08))
        cand = hexc((rr * 255, gg * 255, bb * 255))
        return cand if contrast(cand, paper) >= min_ratio else mix(color, "#FFFFFF", 0.16)
    for dv, ds in ((0.08, 0.06), (0.05, 0.04), (-0.06, 0.05)):
        rr, gg, bb = colorsys.hsv_to_rgb(h, max(0.20, min(0.95, s + ds)), max(0.25, min(0.92, v + dv)))
        cand = hexc((rr * 255, gg * 255, bb * 255))
        if cand != color and contrast(cand, paper) >= min_ratio:
            return cand
    return color


def terminal_palette(t: dict, mode: str, pid: str = "") -> dict:
    paper = t["paper"]
    ov = TERMINAL_ANSI_OVERRIDES.get((pid, mode), {})
    red = t["error-fg"]
    green = t["success-fg"]
    yellow = t["warning-fg"]
    blue = ov.get("blue", t["syn-fn"])
    magenta = t["syn-mac"]
    cyan = ov.get("cyan", t["syn-type"])

    bright_green = t["syn-str"] if t["syn-str"].upper() != green.upper() else _bright_ansi(green, mode, paper)
    bright_blue = ov.get(
        "brightBlue",
        t["iris"] if pid in ("soft-ribbon", "indigo-sea") else _bright_ansi(blue, mode, paper),
    )
    brights = {
        "brightRed": _bright_ansi(red, mode, paper),
        "brightGreen": bright_green,
        "brightYellow": _bright_ansi(yellow, mode, paper),
        "brightBlue": bright_blue,
        "brightMagenta": _bright_ansi(magenta, mode, paper),
        "brightCyan": ov.get("brightCyan", _bright_ansi(cyan, mode, paper)),
    }
    if mode == "light":
        base = {
            "black": t["ink-1"],
            "white": t["muted-readable"],
            "brightBlack": t["ink-2"],
            "brightWhite": mix(t["muted-readable"], paper, 0.20),
        }
    else:
        base = {
            "black": t["surface-recessed"],
            "white": t["ink-2"],
            "brightBlack": mix(t["comment-readable"], paper, 0.22),
            "brightWhite": t["ink-1"],
        }
    return {
        "foreground": t["ink-1"],
        "background": paper,
        "cursor": t["iris"],
        "cursorAccent": paper,
        "selectionBackground": t["selected-bg"],
        "selectionForeground": t["selected-text"],
        "black": base["black"],
        "red": red,
        "green": green,
        "yellow": yellow,
        "blue": blue,
        "magenta": magenta,
        "cyan": cyan,
        "white": base["white"],
        "brightBlack": base["brightBlack"],
        **{k: brights[k] for k in ("brightRed", "brightGreen", "brightYellow", "brightBlue", "brightMagenta", "brightCyan")},
        "brightWhite": base["brightWhite"],
    }


# ---------------------------------------------------------------------------
# Icon theme: Texzi file-kind micro chips
# ---------------------------------------------------------------------------

CHIP_FONT = "'Segoe UI Variable Text','Segoe UI','Microsoft YaHei UI',sans-serif"

# kind -> (label, extensions)
CHIPS = {
    "doc": [
        ("MD", ["md", "markdown", "mdx", "mdc"]),
        ("TXT", ["txt", "text", "log", "rst", "adoc", "org"]),
    ],
    "code": [
        ("RS", ["rs"]), ("TS", ["ts", "mts", "cts"]), ("TSX", ["tsx"]), ("JS", ["js", "mjs", "cjs"]),
        ("JSX", ["jsx"]), ("PY", ["py", "pyi", "pyw"]), ("GO", ["go"]), ("C", ["c"]), ("H", ["h", "hpp", "hh"]),
        ("C++", ["cpp", "cc", "cxx"]), ("C#", ["cs"]), ("JV", ["java"]), ("KT", ["kt", "kts"]), ("SW", ["swift"]),
        ("RB", ["rb"]), ("PHP", ["php"]), ("LUA", ["lua"]), ("ZIG", ["zig"]), ("DT", ["dart"]), ("EX", ["ex", "exs"]),
        ("HS", ["hs"]), ("ML", ["ml", "mli"]), ("SQL", ["sql"]), ("VUE", ["vue"]), ("SV", ["svelte"]),
        ("<>", ["html", "htm", "xml", "xhtml", "svg"]), ("CSS", ["css"]), ("SCS", ["scss", "sass", "less"]),
        (">_", ["sh", "bash", "zsh", "fish", "ps1", "psm1", "bat", "cmd", "nu"]),
    ],
    "data": [
        ("{}", ["json", "jsonc", "json5", "jsonl"]), ("YML", ["yaml", "yml"]), ("TML", ["toml"]),
        ("INI", ["ini", "cfg", "conf", "properties"]), ("ENV", ["env"]), ("CSV", ["csv", "tsv"]),
        ("LCK", ["lock"]),
    ],
    "media": [
        ("IMG", ["png", "jpg", "jpeg", "gif", "webp", "bmp", "ico", "avif"]), ("PDF", ["pdf"]),
        ("ZIP", ["zip", "gz", "tgz", "7z", "rar", "tar"]), ("VID", ["mp4", "mov", "webm"]),
        ("FNT", ["ttf", "otf", "woff", "woff2"]),
    ],
}

FILENAME_CHIPS = {
    # Instruction / design docs carry the z-ribbon, like Texzi's frontmatter card.
    "ribbon": [("MD", ["design.md", "agents.md", "claude.md", "gemini.md", "readme.md", "changelog.md", "contributing.md"])],
    "data": [("{}", ["package.json", "tsconfig.json", "orca-plugin.json", "deno.json", ".prettierrc", ".eslintrc"])],
    "code": [("RS", ["cargo.toml", "cargo.lock"]), (">_", ["dockerfile", "makefile", "justfile", ".bashrc", ".zshrc"])],
    "media": [("GIT", [".gitignore", ".gitattributes", ".gitmodules"]), ("LIC", ["license", "license.md", "license.txt", "copying"])],
    "env": [("ENV", [".env", ".env.local", ".env.example", ".editorconfig"])],
}

MUTED_FOLDERS = ["node_modules", ".git", "dist", "build", "target", "out", ".next", ".turbo", ".cache", "__pycache__", ".venv", "venv", "coverage"]


def chip_styles(t: dict, mode: str) -> dict:
    paper = t["paper"]
    return {
        "doc": (t["selected-bg"], t["selected-text"]),
        "code": (code_tint(t, paper, mode), t["warning-fg"]),
        "data": (over(t["iris-soft"], paper), t["iris"]),
        "media": (t["surface-recessed"], t["ink-2"]),
        "env": (code_tint(t, paper, mode), t["warning-fg"]),
    }


def chip_svg(label: str, bg: str, fg: str, ribbon: tuple[str, str, str] | None = None) -> str:
    n = len(label)
    size = 8.2 if n <= 2 else 6.6 if n == 3 else 5.6
    spacing = "0.02em" if n <= 2 else "-0.02em"
    ribbon_defs = ribbon_bar = ""
    if ribbon:
        s, m, e = ribbon
        ribbon_defs = (
            '<defs><linearGradient id="z" x1="0" y1="0" x2="1" y2="0.6">'
            f'<stop offset="0" stop-color="{s}"/><stop offset=".48" stop-color="{m}"/><stop offset="1" stop-color="{e}"/>'
            "</linearGradient></defs>"
        )
        ribbon_bar = '<rect x="2" y="13.2" width="12" height="1.6" rx=".8" fill="url(#z)"/>'
    y_rect, h_rect = (2.2, 10.6) if ribbon else (2.5, 11)
    text_y = y_rect + h_rect / 2 + size * 0.36
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'
        f"{ribbon_defs}"
        f'<rect x=".5" y="{y_rect}" width="15" height="{h_rect}" rx="3" fill="{bg}"/>'
        f'<text x="8" y="{text_y:.2f}" text-anchor="middle" font-family="{CHIP_FONT}" font-size="{size}" '
        f'font-weight="700" letter-spacing="{spacing}" fill="{fg}">{escape(label)}</text>'
        f"{ribbon_bar}</svg>"
    )


def escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def outline_svg(path_d: str, stroke: str, opacity: float = 1.0) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none" '
        f'stroke="{stroke}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}">'
        f'<path d="{path_d}"/></svg>'
    )


FILE_D = "M4.5 1.75h4.6l3.15 3.15v8.6a.75.75 0 0 1-.75.75H4.5a.75.75 0 0 1-.75-.75V2.5a.75.75 0 0 1 .75-.75ZM9 1.9V5h3.1"
FOLDER_D = "M1.75 4.25a1 1 0 0 1 1-1h3.1l1.4 1.5h6a1 1 0 0 1 1 1v6.75a1 1 0 0 1-1 1H2.75a1 1 0 0 1-1-1Z"
FOLDER_OPEN_D = "M1.75 12.25V4.25a1 1 0 0 1 1-1h3.1l1.4 1.5h5a1 1 0 0 1 1 1v1.25M1.75 12.25l1.6-4.6a1 1 0 0 1 .95-.65h9.2a.8.8 0 0 1 .76 1.05l-1.35 4.05a1 1 0 0 1-.95.65H2.75a1 1 0 0 1-1-.5Z"


def build_icons(palette: dict, out: Path) -> list:
    """One chip icon theme per mode, colored with the default palette."""
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("**/*"):
        if old.is_file():
            old.unlink()
    contributions = []
    for mode in MODES:
        t = palette[mode]
        styles = chip_styles(t, mode)
        d = out / mode
        d.mkdir(exist_ok=True)
        written: dict[str, str] = {}

        def put(name: str, svg: str) -> str:
            rel = f"icons/{mode}/{name}.svg"
            (d / f"{name}.svg").write_text(svg, encoding="utf-8")
            written[name] = rel
            return rel

        icons = {
            "file": put("file", outline_svg(FILE_D, t["ink-2"])),
            "folder": put("folder", outline_svg(FOLDER_D, t["ink-2"])),
            "folder-open": put("folder-open", outline_svg(FOLDER_OPEN_D, t["iris"])),
        }
        muted = put("folder-muted", outline_svg(FOLDER_D, t["ink-2"], 0.5))
        muted_open = put("folder-muted-open", outline_svg(FOLDER_OPEN_D, t["ink-2"], 0.5))

        def slug(kind: str, label: str) -> str:
            safe = {"<>": "markup", ">_": "shell", "{}": "braces", "C++": "cpp", "C#": "csharp"}.get(label, label.lower())
            return f"{kind}-{safe}"

        exts: dict[str, str] = {}
        for kind, entries in CHIPS.items():
            bg, fg = styles[kind]
            for label, ext_list in entries:
                rel = put(slug(kind, label), chip_svg(label, bg, fg))
                for e in ext_list:
                    exts[e] = rel

        names: dict[str, str] = {}
        ribbon = (t["ribbon-start"], t["ribbon-middle"], t["ribbon-end"])
        for kind, entries in FILENAME_CHIPS.items():
            for label, fnames in entries:
                if kind == "ribbon":
                    bg, fg = styles["doc"]
                    rel = put(slug("ribbon", label), chip_svg(label, bg, fg, ribbon))
                else:
                    bg, fg = styles[kind]
                    rel = put(slug(kind, label), chip_svg(label, bg, fg))
                for f in fnames:
                    names[f] = rel

        theme = {
            "schemaVersion": 1,
            "icons": icons,
            "fileNames": names,
            "fileExtensions": exts,
            "folderNames": {f: muted for f in MUTED_FOLDERS},
            "folderNamesExpanded": {f: muted_open for f in MUTED_FOLDERS},
        }
        (out / f"chips-{mode}.json").write_text(json.dumps(theme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        contributions.append({"id": f"texzi-chips-{mode}", "title": f"Texzi File Chips · {MODE_LABEL[mode]}", "path": f"icons/chips-{mode}.json"})
    return contributions


# ---------------------------------------------------------------------------
# Contrast audit (DNA: >= 4.5:1 for readable text on its real background)
# ---------------------------------------------------------------------------

TEXT_PAIRS = [
    ("--foreground", "--background", 4.5),
    ("--muted-foreground", "--background", 4.5),
    ("--muted-foreground", "--card", 4.5),
    ("--card-foreground", "--card", 4.5),
    ("--popover-foreground", "--popover", 4.5),
    ("--primary-foreground", "--primary", 4.5),
    ("--secondary-foreground", "--secondary", 4.5),
    ("--accent-foreground", "--accent", 4.5),
    ("--sidebar-foreground", "--sidebar", 4.5),
    ("--sidebar-accent-foreground", "--sidebar-accent", 4.5),
    ("--worktree-sidebar-foreground", "--worktree-sidebar", 4.5),
    ("--worktree-sidebar-accent-foreground", "--worktree-sidebar-active", 4.5),
    ("--host-badge-foreground", "--host-badge", 4.5),
    ("--tab-active-foreground", "--tab-active", 4.5),
    ("--tab-inactive-foreground", "--tab-inactive", 4.5),
    ("--chat-bold-foreground", "--background", 4.5),
    ("--chat-muted-foreground", "--background", 4.5),
    ("--foreground", "--chat-user-message", 4.5),
    ("--chat-inline-code-foreground", "--chat-inline-code", 4.5),
    ("--chat-selection-foreground", "--chat-selection", 4.5),
    ("--text-link", "--background", 4.5),
    ("--theme-accent-foreground", "--text-link", 4.5),
    ("--foreground", "--editor-selection", 4.5),
    ("--diff-added", "--diff-added-background", 4.5),
    ("--foreground", "--diff-added-emphasis", 4.5),
    ("--muted-foreground", "--diff-added-gutter", 4.5),
    ("--diff-removed", "--diff-removed-background", 4.5),
    ("--foreground", "--diff-removed-emphasis", 4.5),
    ("--muted-foreground", "--diff-removed-gutter", 4.5),
    ("--git-decoration-added", "--sidebar", 4.5),
    ("--git-decoration-modified", "--sidebar", 4.5),
    ("--git-decoration-deleted", "--sidebar", 4.5),
    ("--git-decoration-untracked", "--sidebar", 4.5),
    ("--git-decoration-ignored", "--sidebar", 3.0),
    ("--primary", "--background", 3.0),  # focus ring / non-text UI
    ("--tab-active-indicator", "--tab-active", 2.0),  # Orca mark guard >= 2.0
]

ANSI_TEXT = ["red", "green", "yellow", "blue", "magenta", "cyan", "brightRed", "brightGreen", "brightYellow", "brightBlue", "brightMagenta", "brightCyan"]

# ---------------------------------------------------------------------------
# Orca's paint guard (renderer chat-selection-mix / plugin-theme-css-fallbacks,
# Orca 1.4.291). Before painting a plugin theme Orca re-checks these pairs and
# silently drops tokens that fail, so a theme can pass our own pairs and still
# lose colors on screen. Ported verbatim so the report shows what Orca drops.
# ---------------------------------------------------------------------------

RGBA = tuple[float, float, float, float]


def _tint(token: str, light: float, dark: float) -> dict:
    return {"light": {"tint": token, "percent": light}, "dark": {"tint": token, "percent": dark}}


ORCA_FALLBACKS = {
    "--tab-bar": ["--card"],
    "--tab-active": {"light": ["--tab-bar"], "dark": {"mixForeground": 6, "into": "--tab-bar"}},
    "--tab-active-foreground": ["--foreground"],
    "--tab-active-indicator": ["--tab-active-foreground"],
    "--tab-inactive": {"light": {"mixForeground": 4, "into": "--tab-bar"}, "dark": ["--tab-bar"]},
    "--tab-inactive-foreground": ["--muted-foreground"],
    "--worktree-sidebar-active": _tint("--worktree-sidebar-foreground", 8, 10),
    "--host-badge": {"light": ["--accent"], "dark": {"tint": "--accent", "percent": 80}},
    "--host-badge-foreground": ["--muted-foreground"],
    "--diff-added": ["--git-decoration-added"],
    "--diff-removed": ["--git-decoration-deleted"],
    "--diff-added-background": _tint("--diff-added", 13, 16),
    "--diff-added-emphasis": _tint("--diff-added", 15, 20),
    "--diff-added-gutter": _tint("--diff-added", 26, 30),
    "--diff-removed-background": _tint("--diff-removed", 11, 18),
    "--diff-removed-emphasis": _tint("--diff-removed", 15, 20),
    "--diff-removed-gutter": _tint("--diff-removed", 22, 32),
    "--chat-diff-added": {"mixForeground": 30, "into": "--diff-added"},
    "--chat-diff-removed": {"mixForeground": 30, "into": "--diff-removed"},
    "--chat-link": {"mixForeground": 30, "into": "--text-link"},
    "--chat-canvas": {"light": ["--background"], "dark": {"mixForeground": 5}},
    "--chat-foreground": {"mixForeground": 88, "into": "--chat-canvas"},
    "--chat-foreground-strong": {"mixForeground": 98, "into": "--chat-canvas"},
    "--chat-user-message": {"light": {"mixForeground": 4, "into": "--chat-canvas"}, "dark": {"mixForeground": 7, "into": "--chat-canvas"}},
    "--chat-bold-foreground": ["--chat-foreground"],
    "--chat-muted-foreground": {"light": ["--muted-foreground"], "dark": {"tint": "--muted-foreground", "percent": 83, "into": "--chat-canvas"}},
    "--chat-code-foreground": {"mixForeground": 85, "into": "--chat-canvas"},
    "--chat-inline-code-foreground": ["--chat-code-foreground"],
    "--chat-inline-code-border": _tint("--foreground", 9, 8),
    "--chat-inline-code": {"light": {"mixForeground": 4, "into": "--chat-canvas"}, "dark": {"tint": "--foreground", "percent": 6}},
    "--chat-code-block": {"light": {"mixForeground": 2, "into": "--chat-canvas"}, "dark": {"tint": "--foreground", "percent": 3.5}},
    "--chat-selection": {"light": {"tint": "--text-link", "percent": 30, "into": "--chat-canvas"}, "dark": {"tint": "--text-link", "percent": 40, "into": "--chat-canvas"}},
    "--chat-selection-foreground": ["--foreground"],
    "--editor-selection": {"tint": "--ring", "percent": 30},
}

ORCA_BORDERS = ["--border", "--floating-border", "--menu-separator", "--input", "--sidebar-border", "--worktree-sidebar-border",
                "--worktree-sidebar-section-divider", "--worktree-sidebar-active-border", "--split-divider", "--split-divider-hover"]


def _orca_rules() -> list[dict]:
    def l(surface, text, **kw):
        return {"surface": surface, "text": text, "min": 4.5, **kw}

    def u(surface, text, drop=None, over=()):
        return l(surface, text, over=[*over, "--chat-canvas"], **({"drop": drop} if drop else {}))

    rules = [
        l("--background", "--foreground"), l("--background", "--muted-foreground"),
        l("--editor-surface", "--foreground"), l("--editor-surface", "--muted-foreground"),
        l("--card", "--card-foreground"), l("--popover", "--popover-foreground"), l("--primary", "--primary-foreground"),
        l("--secondary", "--secondary-foreground"), l("--muted", "--muted-foreground"), l("--accent", "--accent-foreground"),
        l("--sidebar", "--sidebar-foreground"), l("--sidebar-primary", "--sidebar-primary-foreground"),
        l("--sidebar-accent", "--sidebar-accent-foreground"), l("--worktree-sidebar", "--worktree-sidebar-foreground"),
        l("--worktree-sidebar-accent", "--worktree-sidebar-accent-foreground"),
        l("--worktree-sidebar-active", "--worktree-sidebar-foreground", drop=["--worktree-sidebar-active"], over="--worktree-sidebar"),
        l("--host-badge", "--host-badge-foreground", over="--worktree-sidebar"),
        l("--tab-active", "--tab-active-foreground"), l("--tab-active", "--tab-unfocused-active-foreground"),
        l("--tab-inactive", "--tab-inactive-foreground"), l("--tab-inactive", "--tab-active-foreground"),
        u("--chat-user-message", "--chat-foreground-strong", ["--chat-user-message"]),
    ]
    for e in ("added", "removed"):
        def t(kind, e=e):
            return l(f"--diff-{e}-{kind}", "--foreground", drop=[f"--diff-{e}-{kind}"], surfaceSource=f"--diff-{e}", over="--editor-surface")
        rules += [t("background"), t("emphasis"), {**t("background"), "text": f"--chat-diff-{e}", "over": "--chat-canvas"},
                  u(f"--diff-{e}-background", f"--chat-diff-{e}", ["--chat-code-block"], ["--chat-code-block"])]
    rules += [l("--chat-canvas", "--chat-bold-foreground"), l("--chat-canvas", "--chat-muted-foreground"),
              u("--chat-user-message", "--chat-bold-foreground", ["--chat-bold-foreground"])]
    for o in ([], ["--chat-user-message"]):
        rules += [u("--chat-inline-code", "--chat-inline-code-foreground", None, o), u("--chat-inline-code", "--chat-link", ["--chat-inline-code"], o)]
    rules += [u("--chat-code-block", "--chat-code-foreground", ["--chat-code-block"]), u("--chat-code-block", "--chat-foreground", ["--chat-code-block"])]
    rules += [{**u("--chat-code-block", "--chat-muted-foreground", [d]), "noWorseThanOver": True} for d in ("--chat-code-block", "--chat-muted-foreground")]
    for o in ([], ["--chat-user-message"], ["--chat-code-block"], ["--chat-inline-code"], ["--chat-inline-code", "--chat-user-message"]):
        rules.append(u("--chat-selection", "--chat-selection-foreground", None, o))
    rules += [l("--editor-surface", "--text-link", drop=["--text-link"]),
              l("--text-link", "--theme-accent-foreground", drop=["--theme-accent-foreground"]),
              l("--editor-selection", "--foreground", drop=["--editor-selection"], over="--editor-surface"),
              u("--chat-user-message", "--chat-link", ["--chat-user-message"])]
    rules += [{"surface": "--sidebar", "text": f"--git-decoration-{e}", "min": 3.0, "drop": [f"--git-decoration-{e}"]}
              for e in ("added", "modified", "deleted", "renamed", "untracked", "copied", "ignored")]
    return [{**r, "dropped": r.get("drop") or [r["surface"], r["text"]]} for r in rules]


ORCA_RULES = _orca_rules()
ORCA_MARKS = [("--ring", "--background"), ("--sidebar-ring", "--sidebar"), ("--worktree-sidebar-ring", "--worktree-sidebar"),
              ("--tab-active-indicator", "--tab-active"), ("--tab-unfocused-active-foreground", "--tab-active"), ("--tab-active-indicator", "--sidebar")]


def _rgba(c: str) -> RGBA:
    return (0.0, 0.0, 0.0, 0.0) if c.strip().lower() == "transparent" else parse(c)


def _comp(top: RGBA, bottom: RGBA) -> RGBA:
    a = top[3]
    return (top[0] * a + bottom[0] * (1 - a), top[1] * a + bottom[1] * (1 - a), top[2] * a + bottom[2] * (1 - a), 1.0)


def _mix(a: RGBA, b: RGBA, percent: float) -> RGBA:
    r = percent / 100
    return tuple(a[i] * r + b[i] * (1 - r) for i in range(4))  # type: ignore[return-value]


def _ratio(a: RGBA, b: RGBA) -> float:
    return contrast(hexc(a), hexc(b))


def orca_guard(tok: dict, mode: str) -> tuple[list[str], list[str]]:
    """Return (dropped tokens, failing pair descriptions) exactly as Orca's renderer decides."""
    live: dict[str, RGBA] = {}
    for k, v in tok.items():
        c = _rgba(v)
        if not (k in ORCA_BORDERS and c[3] < 0.05):
            live[k] = c

    def spec_of(name):
        rule = ORCA_FALLBACKS.get(name)
        return rule[mode] if isinstance(rule, dict) and "light" in rule else rule

    def resolve(name):
        if name in live:
            return live[name]
        spec = spec_of(name)
        if spec is None:
            return None
        if isinstance(spec, list):
            return next((c for c in map(resolve, spec) if c), None)
        if "tint" in spec:
            t = resolve(spec["tint"])
            if not t:
                return None
            if "into" not in spec:
                return (t[0], t[1], t[2], t[3] * spec["percent"] / 100)
            into = resolve(spec["into"])
            return _mix(t, into, spec["percent"]) if into else None
        fg, into = resolve("--foreground"), resolve(spec.get("into", "--background"))
        return _mix(fg, into, spec["mixForeground"]) if fg and into else None

    def under(over):
        acc = None
        for name in reversed([over] if isinstance(over, str) else list(over or [])):
            c = resolve(name)
            acc = _comp(c, acc) if c and acc and acc[3] == 1 else c
        return acc

    fails: list[str] = []
    changed = True
    while changed:
        changed = False
        for r in ORCA_RULES:
            dropped = list(r["dropped"])
            if r.get("surfaceSource") and r["surface"] not in tok:
                dropped.append(r["surfaceSource"])
            if not any(d in live for d in dropped):
                continue
            text, surf, base = resolve(r["text"]), resolve(r["surface"]), under(r.get("over"))
            if not surf or not text:
                continue
            painted = _comp(surf, base) if base and base[3] == 1 else surf
            need = r["min"]
            if r.get("noWorseThanOver") and base and base[3] == 1 and text[3] == 1:
                need = min(need, _ratio(base, text))
            ratio = _ratio(painted, text) if painted[3] == 1 and text[3] == 1 else 0.0
            if ratio < need:
                fails.append(f"`{r['text']}` on `{r['surface']}` {ratio:.2f} < {need:.2f} → drops {', '.join(f'`{d}`' for d in dropped if d in live)}")
                for d in dropped:
                    live.pop(d, None)
                changed = True
        for mark, surface in ORCA_MARKS:
            a, s = live.get(mark), resolve(surface)
            if a and s and _ratio(_comp(a, s), s) < 2:
                fails.append(f"`{mark}` on `{surface}` {_ratio(_comp(a, s), s):.2f} < 2 → drops `{mark}`")
                live.pop(mark)
                changed = True
    return sorted(k for k in tok if k not in live), fails


def audit(name: str, mode: str, tok: dict, term: dict, colors: list, lines: list) -> int:
    fails = 0
    rows = []
    for fg, bg, need in TEXT_PAIRS:
        r = contrast(tok[fg], tok[bg])
        ok = r >= need
        fails += not ok
        rows.append(f"| `{fg}` on `{bg}` | {r:.2f} | {need} | {'✅' if ok else '❌'} |")
    for key in ANSI_TEXT + ["foreground", "brightBlack", "white", "brightWhite"]:
        r = contrast(term[key], term["background"])
        need = 3.5 if (mode == "light" and key == "brightWhite") else 4.5
        ok = r >= need
        fails += not ok
        rows.append(f"| terminal `{key}` | {r:.2f} | {need} | {'✅' if ok else '❌'} |")
    sel_r = contrast(term["selectionForeground"], term["selectionBackground"])
    ok = sel_r >= 4.5
    fails += not ok
    rows.append(f"| terminal `selectionForeground` on `selectionBackground` | {sel_r:.2f} | 4.5 | {'✅' if ok else '❌'} |")
    for c in colors:
        fg = c["settings"].get("foreground")
        if not fg:
            continue
        r = contrast(fg, tok["--editor-surface"])
        ok = r >= 4.5
        fails += not ok
        if not ok:
            rows.append(f"| code `{c['scope'][0] if isinstance(c['scope'], list) else c['scope']}` | {r:.2f} | 4.5 | ❌ |")
    dropped, drop_reasons = orca_guard(tok, mode)
    fails += len(dropped)
    rows.append(f"| Orca paint-guard dropped tokens | {len(dropped)} | 0 | {'✅' if not dropped else '❌ ' + '; '.join(drop_reasons)} |")
    lines.append(f"\n### {name} — {'all pass' if not fails else f'{fails} below target'}\n")
    lines.append("| Pair | Ratio | Target | |\n| :-- | --: | --: | :-: |")
    lines.extend(rows)
    return fails


# ---------------------------------------------------------------------------


def main() -> int:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    dna = json.loads(src.read_text(encoding="utf-8"))
    palettes = sorted(dna["palettes"].items(), key=lambda kv: kv[1]["order"])
    en_catalog = {pid: english_meta(pid) for pid, _ in palettes}

    (ROOT / "panel").mkdir(exist_ok=True)
    for d in ("themes", "terminal"):
        p = ROOT / d
        p.mkdir(exist_ok=True)
        for old in p.glob("*.*"):
            old.unlink()

    themes, terms, report, total_fails = [], [], [], 0
    for pid, pal in palettes:
        en_name, _ = en_catalog[pid]
        for mode in MODES:
            t = pal[mode]
            key = f"{pid}-{mode}"
            title = f"Texzi {en_name} · {MODE_LABEL[mode]}"
            tok = app_tokens(t, mode)
            colors = token_colors(t)
            theme = {"schemaVersion": 1, "base": mode, "tokens": tok, "tokenColors": colors}
            (ROOT / "themes" / f"{key}.json").write_text(json.dumps(theme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            term = terminal_palette(t, mode, pid)
            (ROOT / "terminal" / f"{key}.json").write_text(
                json.dumps({"schemaVersion": 1, "mode": mode, "terminal": term}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            themes.append({"id": f"texzi-{key}", "title": title, "path": f"themes/{key}.json"})
            terms.append({"id": f"texzi-{key}", "title": title, "path": f"terminal/{key}.json"})
            total_fails += audit(title, mode, tok, term, colors, report)

    # Panel data: the subset of DNA tokens the Texzi panel draws with.
    keep = ["wash-start", "wash-mid", "wash-end", "paper", "paper-subtle", "surface-recessed", "ink-1", "ink-2",
            "muted-readable", "divider-hairline", "seam", "seam-strong", "pill-hover", "pill-active", "tab-active-bg",
            "iris", "iris-hover", "iris-soft", "iris-border", "on-primary", "ring", "ribbon-start", "ribbon-middle",
            "ribbon-end", "selected-bg", "success-fg", "warning-fg", "error-fg", "accent-secondary", "syn-h1",
            "syn-kw", "syn-fn", "syn-str", "syn-mac", "syn-type", "number-readable", "comment-readable"]
    panel = {
        "default": dna.get("preferenceModel", {}).get("recommended", {}).get("defaultPalette", "soft-ribbon"),
        "palettes": [
            {
                "id": pid,
                "name": en_catalog[pid][0],
                "nameZh": pal["displayName"],
                "tagline": en_catalog[pid][1],
                "taglineZh": pal.get("tagline", ""),
                "isDefault": bool(pal.get("isDefault")),
                "light": {k: pal["light"][k] for k in keep},
                "dark": {k: pal["dark"][k] for k in keep},
            }
            for pid, pal in palettes
        ],
    }
    (ROOT / "panel" / "palettes.json").write_text(json.dumps(panel, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    default = dict(palettes)["soft-ribbon"]
    icons = build_icons(default, ROOT / "icons")

    manifest_path = ROOT / "orca-plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["contributes"] = {
        "themes": themes,
        "terminalThemes": terms,
        "iconThemes": icons,
        **{k: v for k, v in manifest.get("contributes", {}).items() if k not in ("themes", "terminalThemes", "iconThemes")},
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    header = [
        "# Contrast report",
        "",
        f"Generated by `tools/build.py` from `{src.name}` (schema {dna.get('schemaVersion')}).",
        "Targets follow Texzi DESIGN.md: 4.5:1 for readable text, 3:1 for focus/non-text UI and ANSI accents.",
        "",
        f"**Total pairs below target: {total_fails}**",
    ]
    (ROOT / "design" / "contrast-report.md").write_text("\n".join(header + report) + "\n", encoding="utf-8")
    print(f"themes={len(themes)} terminals={len(terms)} iconThemes={len(icons)} contrastFails={total_fails}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
