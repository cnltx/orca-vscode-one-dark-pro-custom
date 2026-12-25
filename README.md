# VS Code One Dark Pro (Custom) for Orca

一个纯数据（`execution: "data"`，无任何可执行代码、无权限）的 Orca 插件：
把本机 VS Code 的 **One Dark Pro（非 vivid，`#282c34` 编辑器背景）** 与
`settings.json` 里的 `editor.tokenColorCustomizations` /
`editor.semanticTokenColorCustomizations` 语法配色完整移植到 Orca，并附带匹配的终端配色和 C/C++ TextMate 语法高亮。

## 安装

### 从 Orca 社区插件市场（推荐，跨电脑同步）

在 Orca 的 **Settings → Plugins** 中搜索 **VS Code One Dark Pro (Custom)** 安装，或：

```bash
orca plugin install cnltx.vscode-one-dark-pro-custom
```

然后到 **Settings → Appearance** 选择：

- App theme (Dark)：`VS Code One Dark Pro (Custom)`
- Terminal theme (Dark)：`VS Code One Dark Pro (Custom)`

### 从 Git / 本地目录安装

```bash
# Git 仓库（发布后）
orca plugin install https://github.com/cnltx/orca-vscode-one-dark-pro-custom.git

# 本地目录（Windows）
.\install.ps1

# 本地目录（macOS / Linux）
bash ./install.sh
```

因为 `execution: "data"`，安装/更新都不需要 `--approve` 审批。

## 包含内容

### 1. 界面与终端主题

颜色来自 VS Code `One Dark Pro`（`oneDarkPro.vivid: false`）：

| 元素 | 颜色 |
| --- | --- |
| 编辑器 / 终端背景 | `#282c34` |
| 侧边栏 / 卡片 / 弹层 | `#21252b` |
| 输入框 / 弱化背景 | `#1d1f23` |
| 边框 | `#3e4452` |
| 侧栏分隔线 | `#181a1f` |
| 前景文字 | `#abb2bf` |
| 终端 ANSI 16 色 | 与 One Dark Pro 终端配色逐一核对一致 |

### 2. 代码语法色（对齐 VS Code 配置与截图）

| 语法元素 | 颜色 | 说明 |
| --- | --- | --- |
| 注释 | `#6A9955` 斜体 | 同 One Dark Pro `italic: true` |
| 关键字 / 存储类型 / 预处理器指令 | `#569CD6` | `static`、`void`、`if`、`return`、`#include` 等 |
| 字符串 / 字符 | `#CE9178` | |
| 数字 | `#B5CEA8` | 含 `0x00` 等 |
| 类型 | `#4EC9B0` | `timerMsgT`、`*_t`、`struct`/`enum` 名、类型转换等 |
| 函数名 / 调用 | `#DCDCAA` | 函数定义、函数调用、成员函数调用 |
| 变量 / 字段 / 参数 | `#9CDCFE` | 参数斜体（同 One Dark Pro `italic: true`） |
| 宏 / 预定义名 / C 的 `bool` `true` `false` `NULL` | `#C586C0` | 对齐 VS Code 中 `macro` 语义色 |
| 枚举成员 / 只读常量（主题侧） | `#4FC1FF` | 见下方限制 |
| 运算符 | `#C678DD` | 对齐 VS Code 截图里的 `keyword.operator.c/.cpp` 颜色 |
| 标点 | `#ABB2BF` | |

### 3. C / C++ 语法高亮（解决“全是一个颜色”的根因）

Orca 内置 C/C++ 分词器会把几乎所有标识符都归为同一个 `identifier` 类型，因此无论主题怎么配，类型、函数、变量、宏都只能是同一种颜色。本插件附带 VS Code 的 TextMate 语法（`source.c`、`source.cpp`、`source.cpp.embedded.macro`、`source.regexp.python`），由 Orca 的语法包机制接管 `.c` / `.h` / `.cpp` 等文件：

- **C（`.c`、`.h`、`.i`）**：
  - 继承 VS Code 语法的函数定义/调用、`_t` 类型、`gXxx`/`sXxx` 命名约定等规则；
  - 增加 C 声明类型、类型转换、全大写/驼峰宏名（如 `TIMER_MSG_QUEUE_MAX`、`portMAX_DELAY`）等启发式规则；
  - 增加兜底变量规则，确保未被语法特别标记的标识符仍为变量浅蓝 `#9CDCFE`，而不是默认灰。
- **C++（`.cpp`、`.cc`、`.hpp` 等）**：使用 VS Code 的 C++ 语法，函数、类型、限定名、宏参数等按 VS Code 规则着色；同样加入声明/转换类型、全大写与驼峰宏名（含三目表达式内）启发式规则。
- `.h` 在本插件中按 **C** 语法处理（更适合当前嵌入式 C 工程）；`.hpp`/`.hh`/`.hxx` 按 C++ 处理。

## 已知限制（Orca 与 VS Code 的机制差异）

1. **Orca 会把语法作用域压缩成 24 种 token 类型**。主题只能给“类型 / 函数 / 变量 / 关键字 / 常量 / 宏”等大类上色，无法像 VS Code 的 C/C++ 语言服务那样按符号表区分每个标识符：
   - 全大写标识符同时可能是宏或枚举成员。本插件按 C 惯例把它们渲染为 **宏紫色 `#C586C0`**；因此像 `OSAL_RETURN_OK`、`HEALTH_TIMER` 这类枚举成员在 VS Code 语义高亮中是 `#4FC1FF`，在 Orca 中会显示为宏紫色。
   - C++ 文件的用户自定义类型/宏同样依赖上述语法启发式规则，无法像 VS Code 的 C/C++ 语言服务那样按工程符号表精确判断。
2. **VS Code 的括号彩虹配对（bracket pair colorization）**无法在 Orca 中复现：Orca 把所有标点归为同一 `delimiter` 类型，本插件统一用 `#ABB2BF`。
3. `#2a2c33` vs `#282c34`：VS Code 实际主题配置的 `editor.background` 是 `#282c34`；截图中 VsCode 的 `#2a2c33` 是截屏/显示色彩管理造成的偏移，本插件使用配置中的真实值 `#282c34`。

## 开发与重新生成

- `scripts/build_syntax.py [vscode-install-dir]`：从本机 VS Code 安装目录的 `cpp` / `python` 扩展读取语法，按 Orca 语法包规则裁剪坏引用、重映射作用域并加入 C 启发式规则。
- `scripts/build_theme.py`：生成主题 JSON（确保不超过 Orca 主题 16 KiB 限制）。

验证：

```bash
orca plugin validate .
orca plugin release-entry .
```

## 许可

MIT。第三方来源见 `THIRD_PARTY_NOTICES.md`。
