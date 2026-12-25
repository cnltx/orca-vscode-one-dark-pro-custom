"""Generate the Orca theme file from the user's VS Code One Dark Pro settings.

Palette sources:
- One Dark Pro (non-vivid, #282c34 surfaces) for UI + terminal tokens.
- The user's VS Code editor.tokenColorCustomizations and
  editor.semanticTokenColorCustomizations for code colors.

Orca reduces every TextMate scope to one of 24 token types. In Orca's theme
format, tokenColors are matched against the mapped scope of each token type, so
the rules below deliberately include the mapped scopes (comment, string,
constant.numeric, keyword, keyword.control, keyword.operator, entity.name.type,
entity.name.function, variable, variable.parameter, support.variable,
punctuation, ...) as well as the TextMate scopes used by the bundled C/C++
grammars.
"""
import json
import os

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEME_PATH = os.path.join(PLUGIN, "themes", "vscode-one-dark-pro-custom.json")

tokens = {
    "--background": "#282c34",
    "--editor-surface": "#282c34",
    "--card": "#21252b",
    "--popover": "#21252b",
    "--primary": "#404754",
    "--secondary": "#30333d",
    "--muted": "#1d1f23",
    "--input": "#1d1f23",
    "--accent": "#2c313a",
    "--border": "#3e4452",
    "--sidebar": "#21252b",
    "--sidebar-border": "#181a1f",
    "--foreground": "#abb2bf",
    "--popover-foreground": "#abb2bf",
    "--secondary-foreground": "#c0bdbd",
    "--muted-foreground": "#abb2bf",
    "--accent-foreground": "#abb2bf",
    "--ring": "#555a67",
    "--sidebar-foreground": "#abb2bf",
    "--primary-foreground": "#b4b5b8",
    "--sidebar-primary-foreground": "#b4b5b8",
    "--sidebar-ring": "#4f5562",
    "--worktree-sidebar-ring": "#4f5562",
}

token_colors = [
    # Comments: italic green, matching One Dark Pro with oneDarkPro.italic = true.
    {
        "scope": [
            "comment",
            "comment.block",
            "comment.line",
            "punctuation.definition.comment",
        ],
        "settings": {"foreground": "#6A9955", "fontStyle": "italic"},
    },
    # Strings and escape characters.
    {
        "scope": [
            "string",
            "string.quoted",
            "string.template",
            "string.quoted.double",
            "string.quoted.single",
            "constant.character",
            "constant.character.escape",
            "meta.embedded.assembly",
        ],
        "settings": {"foreground": "#CE9178"},
    },
    {
        "scope": ["string.regexp", "string.regex"],
        "settings": {"foreground": "#D16969"},
    },
    # Numbers.
    {
        "scope": [
            "constant.numeric",
            "constant.numeric.decimal",
            "constant.numeric.hexadecimal",
            "constant.numeric.binary",
            "constant.numeric.octal",
            "constant.numeric.unit",
            "meta.preprocessor.numeric",
        ],
        "settings": {"foreground": "#B5CEA8"},
    },
    # Constant language keywords (true, false, null in C++ and other languages).
    {
        "scope": ["constant.language"],
        "settings": {"foreground": "#569CD6"},
    },
    # Enum constants / read-only constants: #4FC1FF from the VS Code semantic rules.
    {
        "scope": [
            "constant",
            "constant.other.enum",
            "variable.other.constant",
            "variable.other.enummember",
            "support.constant",
        ],
        "settings": {"foreground": "#4FC1FF"},
    },
    # Keywords and storage modifiers.
    {
        "scope": [
            "keyword",
            "keyword.control",
            "keyword.other",
            "keyword.other.typedef",
            "keyword.other.static_assert",
            "keyword.declaration",
            "storage",
            "storage.type",
            "storage.modifier",
            "storage.type.struct",
            "storage.type.union",
            "storage.type.enum",
            "storage.type.built-in.primitive",
        ],
        "settings": {"foreground": "#569CD6"},
    },
    # Operators: the One Dark Pro keyword.operator.c/.cpp color (#C678DD).
    {
        "scope": ["keyword.operator"],
        "settings": {"foreground": "#C678DD"},
    },
    # Function names and calls.
    {
        "scope": [
            "entity.name.function",
            "support.function",
            "variable.function",
            "meta.function-call",
            "meta.function",
        ],
        "settings": {"foreground": "#DCDCAA"},
    },
    # Types.
    {
        "scope": [
            "entity.name.type",
            "entity.name.class",
            "support.type",
            "support.class",
            "entity.other.inherited-class",
            "storage.type.built-in",
            "support.type.built-in",
            "support.type.posix-reserved",
        ],
        "settings": {"foreground": "#4EC9B0"},
    },
    # Variables, fields and properties.
    {
        "scope": [
            "variable",
            "variable.other",
            "variable.other.readwrite",
            "variable.other.object",
            "variable.other.property",
            "variable.other.member",
            "variable.c",
            "variable.object",
            "meta.definition.variable",
            "support.variable.object",
        ],
        "settings": {"foreground": "#9CDCFE"},
    },
    # Parameters: italic light blue, like One Dark Pro's italic setting.
    {
        "scope": ["variable.parameter"],
        "settings": {"foreground": "#9CDCFE", "fontStyle": "italic"},
    },
    # Predefined variables and C macros: #C586C0 from the VS Code semantic rules.
    {
        "scope": ["support.variable"],
        "settings": {"foreground": "#C586C0"},
    },
    # Punctuation.
    {
        "scope": ["punctuation"],
        "settings": {"foreground": "#ABB2BF"},
    },
    # Markdown / tags / misc kept from the One Dark Pro port.
    {
        "scope": ["entity.name.tag", "meta.tag"],
        "settings": {"foreground": "#569CD6"},
    },
    {
        "scope": ["entity.other.attribute-name"],
        "settings": {"foreground": "#D19A66"},
    },
    {
        "scope": ["invalid", "invalid.illegal", "invalid.broken", "token.error-token"],
        "settings": {"foreground": "#F44747"},
    },
    {
        "scope": ["emphasis", "markup.italic"],
        "settings": {"foreground": "#C586C0", "fontStyle": "italic"},
    },
    {
        "scope": ["strong", "markup.bold", "markup.heading"],
        "settings": {"foreground": "#569CD6", "fontStyle": "bold"},
    },
    {
        "scope": ["markup.underline"],
        "settings": {"fontStyle": "underline"},
    },
    {
        "scope": ["markup.strikethrough"],
        "settings": {"fontStyle": "strikethrough"},
    },
]

theme = {
    "schemaVersion": 1,
    "base": "dark",
    "tokens": tokens,
    "tokenColors": token_colors,
}

with open(THEME_PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(theme, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(THEME_PATH, os.path.getsize(THEME_PATH), "bytes")
