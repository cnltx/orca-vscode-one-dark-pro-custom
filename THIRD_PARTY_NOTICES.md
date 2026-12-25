# Third-party notices

This plugin is a content-only (data) Orca plugin. Its files are derived from
the following MIT-licensed projects:

## One Dark Pro

- Project: https://github.com/Binaryify/OneDark-Pro
- Author: Binaryify / zhuangtongfa
- License: MIT
- Use here: UI color tokens, background surfaces, and terminal ANSI palette
  (`themes/vscode-one-dark-pro-custom.json`, `terminal/vscode-one-dark-pro-custom.json`).
  Code syntax colors were further replaced with the user's VS Code
  `editor.tokenColorCustomizations` and
  `editor.semanticTokenColorCustomizations`.

## Visual Studio Code C/C++ TextMate grammars

- Project: https://github.com/microsoft/vscode (`extensions/cpp/syntaxes`)
- Upstream grammar: https://github.com/jeff-hykin/better-cpp-syntax
- License: MIT
- Files:
  - `syntaxes/c.tmLanguage.json`
  - `syntaxes/cpp.tmLanguage.json`
  - `syntaxes/cpp.embedded.macro.tmLanguage.json`
  - `syntaxes/cpp.language-configuration.json`

## Visual Studio Code Python regular expression grammar

- Project: https://github.com/microsoft/vscode (`extensions/python/syntaxes/MagicRegExp.tmLanguage.json`)
- Upstream: MagicStack/MagicPython
- License: MIT
- File: `syntaxes/regexp-python.tmLanguage.json`

The grammars were processed by `scripts/build_syntax.py`: unresolved internal
rule references were pruned, and a few TextMate scopes were renamed so Orca's
24-token reducer maps them to the same color groups as VS Code. A small set of
C heuristic rules (types in declarations/casts, macro-style names, and a
variable fallback) was added for identifiers that VS Code colors with C/C++
semantic tokens.
