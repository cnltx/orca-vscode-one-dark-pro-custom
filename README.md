# VS Code One Dark Pro (Custom) for Orca

纯数据（`execution: "data"`）Orca 主题插件：完整移植本机 VS Code 的 `One Dark Pro` 背景与界面配色（非 vivid 版，`#282c34` 编辑器背景、`#21252b` 侧边栏、`#1d1f23` 输入框、`#3e4452` 边框）以及 `settings.json` 中的 `editor.tokenColorCustomizations` / `editor.semanticTokenColorCustomizations` 语法配色，并附带匹配的终端配色。

由于是纯数据插件，**不含任何可执行代码**，在任意电脑（Windows / macOS / Linux）安装时都**无需安全审批（`--approve`）**。

## 配色来源

- 背景与 UI：`One Dark Pro`（`oneDarkPro.vivid: false`）
  - 编辑器 / 终端背景：`#282c34`
  - 侧边栏 / 卡片 / 弹窗：`#21252b`
  - 输入框 / 次级弱背景：`#1d1f23`
  - 前景：`#abb2bf`
- 语法高亮（合并自 `editor.tokenColorCustomizations` 与 `editor.semanticTokenColorCustomizations`）：
  - 注释：`#6A9955`（斜体）
  - 关键字 / 存储类型 / 修饰符 / 常量 / `this` / `self` / `delete`：`#569CD6`
  - 宏 / 命名空间 / `new`：`#C586C0`
  - 字符串 / 字符常量：`#CE9178`
  - 数字：`#B5CEA8`
  - 类型 / 类 / 接口 / 枚举：`#4EC9B0`
  - 函数 / 方法 / 成员：`#DCDCAA`
  - 变量 / 属性 / 参数：`#9CDCFE`
  - 常量变量 / 枚举成员：`#4FC1FF`
  - 运算符：`#D4D4D4`

## 换电脑同步使用（两种方式）

### 方式一：推送到个人 Git 仓库（推荐）

首次在本机推送到自己的 GitHub / GitLab / Gitee 仓库后：

```bash
cd ~/orca-plugins/vscode-one-dark-pro-custom
git remote add origin https://github.com/<你的用户名>/orca-vscode-one-dark-pro-custom.git
git push -u origin main
```

换到任何新电脑后，只需一条命令即可安装：

```bash
orca plugin install https://github.com/<你的用户名>/orca-vscode-one-dark-pro-custom.git
```

### 方式二：离线复制文件夹

把整个 `vscode-one-dark-pro-custom` 目录复制到新电脑：

- **Windows (PowerShell)**：`.\install.ps1`
- **macOS / Linux**：`bash ./install.sh`

安装后在 Orca **Settings → Appearance** 中选择：

- App theme (Dark)：`VS Code One Dark Pro (Custom)`
- Terminal theme (Dark)：`VS Code One Dark Pro (Custom)`

## 配套文档插件

- PDF：Orca 已内置原生 PDF 阅读器，无需额外安装插件。
- Word (`.docx`)：官方插件，新电脑执行一条命令即可安装：

```bash
orca plugin install stablyai.orca-docx
```
