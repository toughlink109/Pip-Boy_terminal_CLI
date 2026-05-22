# ⚡ Pip-Boy 3000 Terminal CLI

> **Vault-Tec 出品** — "为未来做好准备"

将 Windows Terminal 打造成《辐射》(Fallout) 系列中的 Pip-Boy 3000 终端界面。绿色单色 CRT 风格，扫描线叠加，毛玻璃效果，以及完整的 Pip-Boy 交互仪表盘。

[English](README.md) | [中文](README.zh-CN.md)

---

## 目录

- [功能概览](#功能概览)
- [系统要求](#系统要求)
- [快速部署](#快速部署)
  - [方式一：一键安装（推荐）](#方式一一键安装推荐)
  - [方式二：手动安装](#方式二手动安装)
- [卸载](#卸载)
- [使用说明](#使用说明)
  - [命令行模式](#命令行模式)
  - [交互式仪表盘](#交互式仪表盘)
- [各模块详解](#各模块详解)
  - [STATUS - 状态仪表盘](#status---状态仪表盘)
  - [ITEMS - 文件浏览器](#items---文件浏览器)
  - [DATA - 系统信息](#data---系统信息)
  - [RADIO - 无线电扫描](#radio---无线电扫描)
  - [MAP - 目录地图](#map---目录地图)
  - [QUESTS - 任务日志](#quests---任务日志)
- [自定义配置](#自定义配置)
- [项目结构](#项目结构)
- [故障排除](#故障排除)

---

## 功能概览

| 功能 | 说明 |
|------|------|
| **Windows Terminal 主题** | 绿色单色配色方案、扫描线叠加、毛玻璃 CRT 效果 |
| **PowerShell 提示符** | Pip-Boy 风格双行提示符（显示 vault ID、路径、时间） |
| **Oh-My-Posh 主题** | 可选增强版，显示 git 分支、电池、执行时间等 |
| **交互式仪表盘** | 6 个可切换屏幕，Tab 键切换，实时刷新 |
| **系统状态映射** | CPU → HP，内存 → AP，磁盘 → RAD 等游戏化显示 |

---

## 系统要求

| 组件 | 要求 |
|------|------|
| **操作系统** | Windows 10 或 Windows 11 |
| **终端** | Windows Terminal（[Microsoft Store](https://apps.microsoft.com/detail/9n0dx20hk701) 免费安装）|
| **Python** | 3.10 或更高版本 |
| **PowerShell** | PowerShell 5.1 或更高版本 |
| **winget**（可选）| 用于自动安装字体和 Oh-My-Posh |

### 依赖检查

打开 PowerShell，运行以下命令检查环境：

```powershell
# 检查 Python
python --version

# 检查 Windows Terminal 安装路径
Test-Path "$env:LOCALAPPDATA\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json"

# 检查 winget（可选）
winget --version
```

所需 Python 包（安装脚本会自动处理）：

| 包名 | 用途 |
|------|------|
| `rich` | 终端 UI 渲染（面板、表格、进度条） |
| `typer` | CLI 命令框架 |
| `psutil` | 系统信息采集（CPU、内存、磁盘） |
| `prompt_toolkit` | 交互式 TUI 键盘事件处理 |

---

## 快速部署

### 方式一：一键安装（推荐）

**步骤 1**：以**管理员身份**打开 PowerShell，进入项目目录

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI
```

**步骤 2**：运行安装脚本

```powershell
.\install.ps1
```

安装过程交互说明：

```
1. 安装 JetBrainsMono Nerd Font? (Y/n)
   → 输入 Y 自动安装 Pip-Boy 最佳字体

2. 安装 Oh-My-Posh 增强提示符? (y/N)
   → 输入 y 可选安装，提供 git/电池/时间等更多信息
```

**步骤 3**：打开 Windows Terminal，从下拉菜单中选择 "**Pip-Boy 3000**" 配置文件

**步骤 4**：运行 Pip-Boy 仪表盘

```powershell
pipboy
```

### 方式二：手动安装

如果一键安装失败，按以下步骤手动配置。

**步骤 1：安装 Python CLI**

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI\cli
pip install -e .
```

验证安装：

```powershell
pipboy --help
```

**步骤 2：配置 Windows Terminal 配色方案**

打开 Windows Terminal 设置（`Ctrl + ,`），点击左下角"打开 JSON 文件"，在 `schemes` 数组中添加 `terminal/pip-boy-scheme.json` 的内容，在 `profiles.list` 中添加 `terminal/pip-boy-profile.json` 的内容。

> 注意：profile 中的 `__PROJECT_DIR__` 需替换为项目的实际绝对路径。

**步骤 3：配置 PowerShell 提示符**

```powershell
# 编辑 PowerShell 配置文件
notepad $PROFILE

# 在文件末尾添加以下内容
. "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"
```

**步骤 4：安装字体（可选但推荐）**

```powershell
winget install DEVCOM.JetBrainsMonoNerdFont
```

在 Windows Terminal 设置中将字体设为 `JetBrainsMono Nerd Font`。

**步骤 5：安装 Oh-My-Posh（可选）**

```powershell
winget install JanDeDobbeleer.OhMyPosh

# 在 PowerShell 配置文件中添加
oh-my-posh init pwsh --config "C:\path\to\Pip-Boy_terminal_CLI\prompt\oh-my-posh\pip-boy.omp.json" | Invoke-Expression
```

---

## 卸载

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI
.\uninstall.ps1
```

卸载脚本会：
- 从 PowerShell 配置文件中移除 Pip-Boy 提示符
- 卸载 `pipboy` Python CLI 命令
- 保留 Windows Terminal 设置不变（手动删除配置）

如需完全清理 Windows Terminal 设置，打开 Windows Terminal JSON 配置文件，手动删除 `"Pip-Boy Green"` 配色方案和 `"Pip-Boy 3000"` 配置文件。

---

## 使用说明

### 命令行模式

所有命令支持管道和脚本中使用。

```powershell
# 查看系统状态快照
pipboy status

# 浏览当前目录文件
pipboy inv

# 浏览指定目录
pipboy inv C:\Projects

# 查看系统信息
pipboy data

# 扫描 WiFi 信号
pipboy radio

# 查看目录树
pipboy map

# 查看指定目录的目录树
pipboy map C:\Projects

# 查看 git 提交记录（任务日志）
pipboy quests

# 打印 Vault Boy ASCII 艺术字
pipboy ascii

# 查看帮助
pipboy --help
```

### 交互式仪表盘

直接运行 `pipboy` 进入全屏交互模式。

```powershell
pipboy
```

**键盘快捷键：**

| 按键 | 功能 |
|------|------|
| `Tab` | 切换到下一个屏幕 |
| `Shift + Tab` | 切换到上一个屏幕 |
| `R` | 刷新数据 |
| `Q` / `Esc` | 退出仪表盘 |

**屏幕顺序：** STATUS → ITEMS → DATA → RADIO → MAP → QUESTS

---

## 各模块详解

### STATUS - 状态仪表盘

Pip-Boy 的主屏幕，显示系统核心指标的游戏化映射。

```
┌────── VAULT-TEC PIP-BOY 3000 MK IV ──────┐
│  HP  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓········  47/100      │
│  AP  ▓▓▓▓▓▓▓▓··············  27/100      │
│  RAD ▓▓▓▓▓▓▓▓▓▓▓···········  39/100      │
├──────────┬────────────────────────────────┤
│ STATUS ◄ │ CONDITION: 肢体状况图          │
│ ITEMS    │ STATUS EFFECTS: 状态效果       │
│ DATA     │ VITALS: 等级/经验/瓶盖/运行时间 │
│ RADIO    │                                │
│ MAP      │        (Vault Boy 在一旁)       │
│ QUESTS   │                                │
└──────────┴────────────────────────────────┘
```

**系统指标映射关系：**

| 系统指标 | Pip-Boy 属性 | 计算方式 | 说明 |
|---------|-------------|---------|------|
| CPU 使用率 | HP（生命值） | `(1 - cpu%) × 100` | CPU 越低越健康 |
| 内存可用率 | AP（行动点） | `mem_avail% × 100` | 内存剩余越多行动力越强 |
| 磁盘使用率 | RAD（辐射值） | `disk_used%` | 磁盘越满辐射越高 |
| 运行时间 | XP / Level | 每 4 小时升 1 级 | 电脑运行越久等级越高 |
| 电池（笔记本） | Fusion Core | 直接百分比 | 核心能源剩余 |
| 进程数量 | Settlers | `len(pids)` | 居民人数 |
| CPU 温度 | 核心温度 | 传感器读数 | 温度过高显示警告 |

**状态效果：**

| 效果 | 触发条件 | 颜色 |
|------|---------|------|
| Well Rested | 运行时间 < 8 小时 | 绿色 |
| Encumbered | 磁盘使用 > 80% | 橙色 |
| Radiation Poisoning | 内存使用 > 90% | 红色 |
| Overheating | CPU 温度 > 80°C | 红色 |
| High CPU Load | CPU 使用 > 80% | 橙色 |

---

### ITEMS - 文件浏览器

以 Pip-Boy 物品栏风格浏览文件和目录。

- **左侧面板**：目录列表（文件夹优先）
- **右侧列**：
  - `NAME` — 文件名
  - `WT` — 文件大小（重量）
  - `VAL` — 修改日期（价值）
- **顶部**：ENCUMBRANCE 负重条（当前目录总大小）
- **限制**：最多显示 50 条，超出显示 "... and N more items"

---

### DATA - 系统信息

以"全息磁带"风格显示系统数据。

**分栏信息：**

| 面板 | 内容 |
|------|------|
| SYSTEM INFORMATION | 操作系统、主机名、平台、处理器、运行时间 |
| ACTIVE PROCESSES | 按 CPU 使用率排序的前 10 个进程（PID、名称、CPU%、MEM%） |
| MEMORY | 内存总量、已用、可用（GB） |
| STORAGE | 磁盘总量、已用、剩余（GB） |

---

### RADIO - 无线电扫描

将 WiFi 网络接口模拟为废土广播电台。

**预设电台名称：**
- Galaxy News Radio
- Enclave Radio
- Radio Free Wasteland
- Vault 101 Beacon
- Mojave Music Radio
- 以及更多...

每条记录显示：电台名称、频率（MHz）、信号强度条形图。

---

### MAP - 目录地图

以"废土地图"风格显示目录树。

- 根目录显示为 `[项目名]`
- 子目录和文件以树形缩进排列
- 文件显示大小（B/K/M）
- 默认遍历深度为 2 层
- 每个目录最多显示 15 个子目录和 15 个文件

---

### QUESTS - 任务日志

将 Git 提交记录或自定义任务显示为 Pip-Boy 任务。

**数据来源（按优先级）：**
1. 读取当前目录下的 `.pipboy-quests.json` 文件
2. 如果在 Git 仓库中，显示最近的 5 条提交
3. 以上都没有则显示创建指南

**`.pipboy-quests.json` 格式：**

```json
[
    {
        "title": "完成项目文档",
        "desc": "编写 README 和 API 文档",
        "done": false,
        "reward": "500 XP"
    },
    {
        "title": "修复登录 Bug",
        "desc": "解决用户无法登录的问题",
        "done": true,
        "reward": "1000 Caps"
    }
]
```

---

## 自定义配置

编辑 `config/pipboy-config.json`：

```json
{
    "vault_number": 101,
    "player_name": "Vault Dweller",
    "refresh_interval_seconds": 2,
    "theme": "green",
    "available_themes": {
        "green": { "name": "Pip-Boy Green", "foreground": "#1AFF1A", "background": "#0D1F0D" },
        "amber": { "name": "Amber", "foreground": "#FFB000", "background": "#1F0D00" },
        "blue": { "name": "Blue", "foreground": "#00BFFF", "background": "#00101F" }
    }
}
```

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `vault_number` | 避难所编号 | 101 |
| `player_name` | 玩家名称（自动读取系统用户名） | 自动 |
| `refresh_interval_seconds` | 数据刷新间隔 | 2 |
| `theme` | 当前主题 | green |

主题支持切换颜色方案（`green`/`amber`/`blue`），目前需手动修改配置文件。

---

## 项目结构

```
Pip-Boy_terminal_CLI/
├── install.ps1                    # 一键安装脚本
├── uninstall.ps1                  # 卸载脚本
├── README.md                      # 英文文档
├── README.zh-CN.md                # 中文文档
│
├── cli/                           # Python CLI 工具
│   ├── pyproject.toml             # 包配置
│   └── pipboy_cli/
│       ├── __main__.py            # Python 模块入口
│       ├── main.py                # CLI 入口 + 交互式仪表盘
│       ├── theme.py               # Rich 主题配色
│       ├── render.py              # UI 渲染组件
│       ├── stats.py               # 系统统计采集
│       ├── player.py              # 玩家状态
│       ├── ascii_art.py           # ASCII 艺术字
│       └── screens/               # 界面屏幕
│           ├── status.py          # 状态仪表盘
│           ├── inventory.py       # 文件浏览器
│           ├── data.py            # 系统信息
│           ├── radio.py           # 无线电
│           ├── map.py             # 目录地图
│           └── quests.py          # 任务日志
│
├── terminal/                      # Windows Terminal 配置
│   ├── pip-boy-scheme.json        # 配色方案
│   ├── pip-boy-profile.json       # 配置文件
│   └── merge-wt-settings.ps1      # 设置合并脚本
│
├── prompt/                        # Shell 提示符
│   ├── pip-boy-prompt.ps1         # PowerShell 函数
│   └── oh-my-posh/
│       └── pip-boy.omp.json       # Oh-My-Posh 主题
│
├── assets/
│   └── pip-boy-scanlines.png      # CRT 扫描线叠加图
│
├── config/
│   └── pipboy-config.json         # 用户配置
│
└── fonts/
    └── README.md                  # 字体安装说明
```

---

## 故障排除

### 1. 运行 pipboy 出现 GBK 编码错误

```
UnicodeEncodeError: 'gbk' codec can't encode character
```

**原因**：Windows 控制台默认 GBK 编码无法渲染 Unicode 字符。

**解决**：

```powershell
# 临时：设置控制台为 UTF-8
$env:PYTHONIOENCODING='utf-8'
pipboy status

# 永久：在 PowerShell 配置文件中添加
notepad $PROFILE
# 添加行：$env:PYTHONIOENCODING='utf-8'
```

### 2. Windows Terminal 配色未生效

**原因**：安装脚本可能缺少写入权限。

**解决**：
1. 以管理员身份运行安装脚本
2. 或手动编辑 Windows Terminal 设置文件：
    - 打开 Windows Terminal → `Ctrl + ,` → 左下角"打开 JSON 文件"
    - 手动将 `terminal/pip-boy-scheme.json` 添加到 `schemes` 数组

### 3. `pipboy` 命令未找到

```powershell
# 检查是否已安装
pip list | findstr pipboy

# 重新安装
cd C:\path\to\Pip-Boy_terminal_CLI\cli
pip install -e .
```

### 4. PowerShell 提示符未生效

```powershell
# 手动加载
. "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"

# 检查配置文件
notepad $PROFILE
# 确保包含：. "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"
```

### 5. Oh-My-Posh 图标显示方框

**原因**：未安装 Nerd Font。

**解决**：

```powershell
winget install DEVCOM.JetBrainsMonoNerdFont
```

然后在 Windows Terminal 设置中将字体设为 `JetBrainsMono Nerd Font`。

### 6. 交互模式启动失败

```powershell
# 确保 prompt_toolkit 已安装
pip install prompt_toolkit
```

### 7. 扫描线 PNG 不显示

**原因**：Windows Terminal 配置中的路径不正确。

**解决**：检查 `terminal/pip-boy-profile.json` 中的 `backgroundImage` 路径是否指向正确的 `assets/pip-boy-scanlines.png` 文件路径。

---

## 许可

本项目为 Vault-Tec 官方授权终端模拟器。

> _"为未来做好准备" — Vault-Tec Corporation_
