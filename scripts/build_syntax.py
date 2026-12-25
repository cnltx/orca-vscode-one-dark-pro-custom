"""Build the C/C++ syntax packs for the VS Code One Dark Pro (Custom) Orca plugin.

The TextMate grammars come from the local Visual Studio Code installation
(MIT-licensed, from the built-in cpp and python extensions). This script prunes
unresolved internal includes and remaps a few scopes so Orca's 24-token reducer
maps them to the same color groups VS Code shows with the user's settings.

Usage: python scripts/build_syntax.py [vscode-install-dir]
"""
import json
import os
import re
import sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VSCODE = sys.argv[1] if len(sys.argv) > 1 else r"D:\App\Microsoft VS Code"
SYNTAX_DIR = os.path.join(PLUGIN, "syntaxes")
os.makedirs(SYNTAX_DIR, exist_ok=True)


def find_vscode_resources(root):
    direct = os.path.join(root, "resources", "app", "extensions")
    if os.path.isdir(direct):
        return direct
    for name in os.listdir(root):
        candidate = os.path.join(root, name, "resources", "app", "extensions")
        if os.path.isdir(candidate):
            return candidate
    raise SystemExit(f"cannot find VS Code extensions under {root}")


EXTENSIONS = find_vscode_resources(VSCODE)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


def prune_broken(node, repo, dropped):
    if isinstance(node, dict):
        inc = node.get("include")
        if isinstance(inc, str) and inc.startswith("#") and inc[1:] not in repo:
            dropped.add(inc)
            return None
        out = {}
        for k, v in node.items():
            pv = prune_broken(v, repo, dropped)
            if pv is not None or k != "patterns":
                out[k] = pv
        return out
    if isinstance(node, list):
        out = []
        for item in node:
            pi = prune_broken(item, repo, dropped)
            if pi is not None:
                out.append(pi)
        return out
    return node


def rename_scope_text(text, rules):
    if not isinstance(text, str):
        return text
    parts = text.split(" ")
    out = []
    for part in parts:
        new = part
        for pat, rep in rules:
            if pat.match(new):
                new = pat.sub(rep, new)
                break
        out.append(new)
    return " ".join(out)


def walk_rename(node, rules):
    if isinstance(node, dict):
        for k, v in list(node.items()):
            if k in ("name", "contentName") and isinstance(v, str):
                node[k] = rename_scope_text(v, rules)
            else:
                walk_rename(v, rules)
    elif isinstance(node, list):
        for x in node:
            walk_rename(x, rules)


def preprocess(grammar, rename_rules):
    repo = set(grammar.get("repository", {}).keys())
    dropped = set()
    grammar = prune_broken(grammar, repo, dropped)
    walk_rename(grammar, rename_rules)
    return grammar, dropped


def make_rename_rules(ext):
    return [
        (re.compile(r"^storage\.type\.built-in\." + ext + r"$"), r"support.type.built-in." + ext),
        (re.compile(r"^constant\.language(\.|$)"), r"support.variable.language\1"),
        (re.compile(r"^keyword\.other\.unit(\.|$)"), r"constant.numeric.unit\1"),
        (re.compile(r"^entity\.name\.function\.preprocessor\." + ext + r"$"), r"support.variable.macro.preprocessor." + ext),
        (re.compile(r"^entity\.name\.other\.preprocessor\.macro\.predefined\."), r"support.variable.macro.predefined."),
    ]


# ---------- C grammar ----------
c = load(os.path.join(EXTENSIONS, "cpp", "syntaxes", "c.tmLanguage.json"))
c, dropped_c = preprocess(c, make_rename_rules("c"))

# C: bool is a macro in C (stdbool.h); struct/union/enum names are types.
st = c["repository"]["storage_types"]
st["patterns"] = [
    {"match": r"(?<!\w)bool(?!\w)", "name": "support.variable.builtin.c"},
    {
        "match": r"\b(enum|struct|union)\s+([A-Za-z_]\w*)",
        "captures": {
            "1": {"name": "storage.type.$1.c"},
            "2": {"name": "entity.name.type.$1.c"},
        },
    },
] + st["patterns"]

# Heuristics: cast types, declaration types, macros, then a variable fallback so
# identifiers the stock grammar leaves plain still get VS Code's #9CDCFE.
c["patterns"] = [p for p in c["patterns"] if not (isinstance(p, dict) and p.get("include") == "#string_context")] + [
    {"match": r"(?<=\()([A-Za-z_]\w*)(?=\s*\)\s*[A-Za-z_(&*!~])", "name": "entity.name.type.c"},
    {"match": r"(?<![\w.])([A-Za-z_]\w*)(?=\s+(?:\*\s*)?[A-Za-z_]\w*\s*(?:[;=,\[)]|$))", "name": "entity.name.type.c"},
    {"match": r"\b(?:[A-Z][A-Z0-9_]+|[a-z][a-z0-9]*[A-Z][A-Z0-9_]+)\b", "name": "support.variable.macro.c"},
    {"match": r"\b[A-Za-z_]\w*\b", "name": "variable.other.c"},
]
dump(os.path.join(SYNTAX_DIR, "c.tmLanguage.json"), c)
print("c: dropped", sorted(dropped_c), "patterns", len(c["patterns"]))

# ---------- C++ grammar ----------
cpp = load(os.path.join(EXTENSIONS, "cpp", "syntaxes", "cpp.tmLanguage.json"))
cpp, dropped_cpp = preprocess(cpp, make_rename_rules("cpp"))
cpp_heuristics = [
    {"match": r"(?<=\()([A-Za-z_]\w*)(?=\s*\)\s*[A-Za-z_(&*!~])", "name": "entity.name.type.cpp"},
    {"match": r"(?<![\w.])([A-Za-z_]\w*)(?=\s+(?:\*\s*)?[A-Za-z_]\w*\s*(?:[;=,\[)]|$))", "name": "entity.name.type.cpp"},
    {"match": r"\b(?:[A-Z][A-Z0-9_]+|[a-z][a-z0-9]*[A-Z][A-Z0-9_]+)\b", "name": "support.variable.macro.cpp"},
]
for context in ("evaluation_context", "ternary_operator"):
    patterns = cpp["repository"].get(context, {}).get("patterns", [])
    unknown = [i for i, p in enumerate(patterns) if isinstance(p, dict) and p.get("include") == "#unknown_variable"]
    if unknown:
        patterns[unknown[0]:unknown[0]] = cpp_heuristics

# Make every all-caps unknown identifier (the grammar's $4 capture) a macro.
def rename_unknown_caps(node):
    if isinstance(node, dict):
        for k, v in list(node.items()):
            if k in ("name", "contentName") and isinstance(v, str):
                node[k] = v.replace("variable.other.unknown.$4.cpp", "support.variable.macro.$4.cpp")
            else:
                rename_unknown_caps(v)
    elif isinstance(node, list):
        for x in node:
            rename_unknown_caps(x)

rename_unknown_caps(cpp)
dump(os.path.join(SYNTAX_DIR, "cpp.tmLanguage.json"), cpp)
print("cpp: dropped", sorted(dropped_cpp), "patterns", len(cpp["patterns"]))

# ---------- C++ embedded macro grammar ----------
macro = load(os.path.join(EXTENSIONS, "cpp", "syntaxes", "cpp.embedded.macro.tmLanguage.json"))
macro, dropped_macro = preprocess(macro, make_rename_rules("cpp"))
dump(os.path.join(SYNTAX_DIR, "cpp.embedded.macro.tmLanguage.json"), macro)
print("macro: dropped", sorted(dropped_macro), "patterns", len(macro["patterns"]))

# ---------- regexp python grammar (for C++ raw regex literals) ----------
reg = load(os.path.join(EXTENSIONS, "python", "syntaxes", "MagicRegExp.tmLanguage.json"))
dump(os.path.join(SYNTAX_DIR, "regexp-python.tmLanguage.json"), reg)
print("regexp scope", reg.get("scopeName"))

# ---------- language configuration ----------
raw_cfg = load(os.path.join(EXTENSIONS, "cpp", "language-configuration.json"))
cfg = {}
if "comments" in raw_cfg:
    cfg["comments"] = raw_cfg["comments"]
if "brackets" in raw_cfg:
    cfg["brackets"] = raw_cfg["brackets"]
if "autoClosingPairs" in raw_cfg:
    cfg["autoClosingPairs"] = [{"open": p["open"], "close": p["close"]} for p in raw_cfg["autoClosingPairs"]]
if "surroundingPairs" in raw_cfg:
    cfg["surroundingPairs"] = [{"open": p[0], "close": p[1]} for p in raw_cfg["surroundingPairs"]]
block = cfg.get("comments", {}).get("blockComment")
if block and "brackets" in cfg:
    cfg["brackets"] = [p for p in cfg["brackets"] if list(p) != list(block)]
dump(os.path.join(SYNTAX_DIR, "cpp.language-configuration.json"), cfg)
print("config keys", list(cfg.keys()))
