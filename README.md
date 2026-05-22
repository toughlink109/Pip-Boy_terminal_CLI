# ⚡ Pip-Boy 3000 Terminal CLI

> **Brought to you by Vault-Tec** — "Prepared for the Future"

Transform your Windows Terminal into a Pip-Boy 3000 interface from the *Fallout* series. Features a green monochrome CRT aesthetic, scanline overlays, glassmorphism effects, and a fully interactive Pip-Boy dashboard.

[English](README.md) | [中文](README.zh-CN.md)

---

## Table of Contents

- [Features](#features)
- [System Requirements](#system-requirements)
- [Quick Start](#quick-start)
  - [Option 1: One-Click Install (Recommended)](#option-1-one-click-install-recommended)
  - [Option 2: Manual Installation](#option-2-manual-installation)
- [Uninstallation](#uninstallation)
- [Usage](#usage)
  - [Command Line Mode](#command-line-mode)
  - [Interactive Dashboard](#interactive-dashboard)
- [Module Reference](#module-reference)
  - [STATUS - Status Dashboard](#status---status-dashboard)
  - [ITEMS - File Browser](#items---file-browser)
  - [DATA - System Information](#data---system-information)
  - [RADIO - Radio Scanner](#radio---radio-scanner)
  - [MAP - Directory Map](#map---directory-map)
  - [QUESTS - Quest Log](#quests---quest-log)
- [Customization](#customization)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## Features

| Feature | Description |
|---------|-------------|
| **Windows Terminal Theme** | Green monochrome color scheme, scanline overlay, glassmorphism CRT effects |
| **PowerShell Prompt** | Pip-Boy style two-line prompt (displays vault ID, path, time) |
| **Oh-My-Posh Theme** | Optional enhanced version with git branch, battery, execution time |
| **Interactive Dashboard** | 6 switchable screens, Tab navigation, real-time refresh |
| **Gamified System Stats** | CPU → HP, Memory → AP, Disk → RAD and more |

---

## System Requirements

| Component | Requirement |
|-----------|-------------|
| **OS** | Windows 10 or Windows 11 |
| **Terminal** | Windows Terminal ([Microsoft Store](https://apps.microsoft.com/detail/9n0dx20hk701)) |
| **Python** | 3.10 or higher |
| **PowerShell** | PowerShell 5.1 or higher |
| **winget** (optional) | For automatic font and Oh-My-Posh installation |

### Environment Check

Open PowerShell and run these commands to verify your setup:

```powershell
# Check Python
python --version

# Check Windows Terminal installation path
Test-Path "$env:LOCALAPPDATA\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json"

# Check winget (optional)
winget --version
```

Required Python packages (handled automatically by install script):

| Package | Purpose |
|---------|---------|
| `rich` | Terminal UI rendering (panels, tables, progress bars) |
| `typer` | CLI command framework |
| `psutil` | System metrics collection (CPU, memory, disk) |
| `prompt_toolkit` | Interactive TUI keyboard event handling |

---

## Quick Start

### Option 1: One-Click Install (Recommended)

**Step 1**: Open PowerShell as **Administrator** and navigate to the project directory

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI
```

**Step 2**: Run the install script

```powershell
.\install.ps1
```

Installation prompts explained:

```
1. Install JetBrainsMono Nerd Font? (Y/n)
   → Type Y to automatically install the optimal font for Pip-Boy

2. Install Oh-My-Posh enhanced prompt? (y/N)
   → Type y to optionally install, provides git/battery/time info
```

**Step 3**: Open Windows Terminal and select "**Pip-Boy 3000**" from the dropdown menu

**Step 4**: Launch the Pip-Boy dashboard

```powershell
pipboy
```

### Option 2: Manual Installation

If the one-click install fails, follow these manual steps.

**Step 1: Install Python CLI**

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI\cli
pip install -e .
```

Verify installation:

```powershell
pipboy --help
```

**Step 2: Configure Windows Terminal Color Scheme**

Open Windows Terminal settings (`Ctrl + ,`), click "Open JSON file" in the bottom left, add the contents of `terminal/pip-boy-scheme.json` to the `schemes` array, and add the contents of `terminal/pip-boy-profile.json` to the `profiles.list` array.

> Note: Replace `__PROJECT_DIR__` in the profile with your actual absolute project path.

**Step 3: Configure PowerShell Prompt**

```powershell
# Edit PowerShell profile
notepad $PROFILE

# Add the following at the end of the file
. "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"
```

**Step 4: Install Font (Optional but Recommended)**

```powershell
winget install DEVCOM.JetBrainsMonoNerdFont
```

Set the font to `JetBrainsMono Nerd Font` in Windows Terminal settings.

**Step 5: Install Oh-My-Posh (Optional)**

```powershell
winget install JanDeDobbeleer.OhMyPosh

# Add to PowerShell profile
oh-my-posh init pwsh --config "C:\path\to\Pip-Boy_terminal_CLI\prompt\oh-my-posh\pip-boy.omp.json" | Invoke-Expression
```

---

## Uninstallation

```powershell
cd C:\path\to\Pip-Boy_terminal_CLI
.\uninstall.ps1
```

The uninstall script will:
- Remove Pip-Boy prompt from PowerShell profile
- Uninstall the `pipboy` Python CLI command
- Keep Windows Terminal settings unchanged (manual removal required)

For complete cleanup of Windows Terminal settings, open the Windows Terminal JSON config file and manually delete the `"Pip-Boy Green"` color scheme and `"Pip-Boy 3000"` profile.

---

## Usage

### Command Line Mode

All commands support piping and scripting.

```powershell
# View system status snapshot
pipboy status

# Browse current directory files
pipboy inv

# Browse specific directory
pipboy inv C:\Projects

# View system information
pipboy data

# Scan WiFi signals
pipboy radio

# View directory tree
pipboy map

# View directory tree for specific path
pipboy map C:\Projects

# View git commit history (quest log)
pipboy quests

# Print Vault Boy ASCII art
pipboy ascii

# View help
pipboy --help
```

### Interactive Dashboard

Run `pipboy` directly to enter fullscreen interactive mode.

```powershell
pipboy
```

**Keyboard Shortcuts:**

| Key | Function |
|-----|----------|
| `Tab` | Switch to next screen |
| `Shift + Tab` | Switch to previous screen |
| `R` | Refresh data |
| `Q` / `Esc` | Exit dashboard |

**Screen Order:** STATUS → ITEMS → DATA → RADIO → MAP → QUESTS

---

## Module Reference

### STATUS - Status Dashboard

The main screen of the Pip-Boy, displaying gamified system core metrics.

```
┌────── VAULT-TEC PIP-BOY 3000 MK IV ──────┐
│  HP  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓········  47/100      │
│  AP  ▓▓▓▓▓▓▓▓··············  27/100      │
│  RAD ▓▓▓▓▓▓▓▓▓▓▓···········  39/100      │
├──────────┬────────────────────────────────┤
│ STATUS ◄ │ CONDITION: Limb Status         │
│ ITEMS    │ STATUS EFFECTS: Active Effects │
│ DATA     │ VITALS: Level/XP/Caps/Uptime   │
│ RADIO    │                                │
│ MAP      │        (Vault Boy stands by)   │
│ QUESTS   │                                │
└──────────┴────────────────────────────────┘
```

**System Metric Mappings:**

| System Metric | Pip-Boy Attribute | Calculation | Description |
|--------------|-------------------|-------------|-------------|
| CPU Usage | HP (Hit Points) | `(1 - cpu%) × 100` | Lower CPU = Healthier |
| Memory Available | AP (Action Points) | `mem_avail% × 100` | More memory = More action |
| Disk Usage | RAD (Radiation) | `disk_used%` | Fuller disk = Higher radiation |
| Uptime | XP / Level | Level up every 4 hours | Longer runtime = Higher level |
| Battery (Laptop) | Fusion Core | Direct percentage | Core energy remaining |
| Process Count | Settlers | `len(pids)` | Number of residents |
| CPU Temperature | Core Temp | Sensor reading | Warning if too high |

**Status Effects:**

| Effect | Trigger Condition | Color |
|--------|-------------------|-------|
| Well Rested | Uptime < 8 hours | Green |
| Encumbered | Disk usage > 80% | Orange |
| Radiation Poisoning | Memory usage > 90% | Red |
| Overheating | CPU temp > 80°C | Red |
| High CPU Load | CPU usage > 80% | Orange |

---

### ITEMS - File Browser

Browse files and directories in Pip-Boy inventory style.

- **Left Panel**: Directory listing (folders first)
- **Right Columns**:
  - `NAME` — Filename
  - `WT` — File size (weight)
  - `VAL` — Modified date (value)
- **Top**: ENCUMBRANCE bar (total directory size)
- **Limit**: Max 50 items, shows "... and N more items" if exceeded

---

### DATA - System Information

Display system data in "holotape" style.

**Panel Information:**

| Panel | Content |
|-------|---------|
| SYSTEM INFORMATION | OS, hostname, platform, processor, uptime |
| ACTIVE PROCESSES | Top 10 processes by CPU usage (PID, name, CPU%, MEM%) |
| MEMORY | Total, used, available (GB) |
| STORAGE | Total, used, free (GB) |

---

### RADIO - Radio Scanner

Simulate wasteland radio stations through WiFi network interfaces.

**Preset Station Names:**
- Galaxy News Radio
- Enclave Radio
- Radio Free Wasteland
- Vault 101 Beacon
- Mojave Music Radio
- And more...

Each entry displays: Station name, Frequency (MHz), Signal strength bar chart.

---

### MAP - Directory Map

Display directory tree in "wasteland map" style.

- Root directory shown as `[ProjectName]`
- Subdirectories and files in tree indentation
- Files display size (B/K/M)
- Default traversal depth of 2 levels
- Max 15 subdirectories and 15 files per directory

---

### QUESTS - Quest Log

Display Git commits or custom tasks as Pip-Boy quests.

**Data Sources (by priority):**
1. Read `.pipboy-quests.json` in current directory
2. If in a Git repository, show last 5 commits
3. If neither exists, show creation guide

**`.pipboy-quests.json` Format:**

```json
[
    {
        "title": "Complete project documentation",
        "desc": "Write README and API docs",
        "done": false,
        "reward": "500 XP"
    },
    {
        "title": "Fix login bug",
        "desc": "Resolve user login issues",
        "done": true,
        "reward": "1000 Caps"
    }
]
```

---

## Customization

Edit `config/pipboy-config.json`:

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

| Setting | Description | Default |
|---------|-------------|---------|
| `vault_number` | Vault ID number | 101 |
| `player_name` | Player name (auto-reads system username) | Auto |
| `refresh_interval_seconds` | Data refresh interval | 2 |
| `theme` | Current theme | green |

Themes support color scheme switching (`green`/`amber`/`blue`), currently requires manual config file editing.

---

## Project Structure

```
Pip-Boy_terminal_CLI/
├── install.ps1                    # One-click install script
├── uninstall.ps1                  # Uninstall script
├── README.md                      # This document
├── README.zh-CN.md                # Chinese version
│
├── cli/                           # Python CLI tool
│   ├── pyproject.toml             # Package config
│   └── pipboy_cli/
│       ├── __main__.py            # Python module entry
│       ├── main.py                # CLI entry + interactive dashboard
│       ├── theme.py               # Rich theme colors
│       ├── render.py              # UI rendering components
│       ├── stats.py               # System metrics collection
│       ├── player.py              # Player status
│       ├── ascii_art.py           # ASCII art
│       └── screens/               # Interface screens
│           ├── status.py          # Status dashboard
│           ├── inventory.py       # File browser
│           ├── data.py            # System information
│           ├── radio.py           # Radio scanner
│           ├── map.py             # Directory map
│           └── quests.py          # Quest log
│
├── terminal/                      # Windows Terminal config
│   ├── pip-boy-scheme.json        # Color scheme
│   ├── pip-boy-profile.json       # Profile config
│   └── merge-wt-settings.ps1      # Settings merge script
│
├── prompt/                        # Shell prompt
│   ├── pip-boy-prompt.ps1         # PowerShell functions
│   └── oh-my-posh/
│       └── pip-boy.omp.json       # Oh-My-Posh theme
│
├── assets/
│   └── pip-boy-scanlines.png      # CRT scanline overlay
│
├── config/
│   └── pipboy-config.json         # User config
│
└── fonts/
    └── README.md                  # Font installation guide
```

---

## Troubleshooting

### 1. GBK Encoding Error when running pipboy

```
UnicodeEncodeError: 'gbk' codec can't encode character
```

**Cause**: Windows console default GBK encoding cannot render Unicode characters.

**Solution**:

```powershell
# Temporary: Set console to UTF-8
$env:PYTHONIOENCODING='utf-8'
pipboy status

# Permanent: Add to PowerShell profile
notepad $PROFILE
# Add line: $env:PYTHONIOENCODING='utf-8'
```

### 2. Windows Terminal Color Scheme Not Applied

**Cause**: Install script may lack write permissions.

**Solution**:
1. Run install script as Administrator
2. Or manually edit Windows Terminal settings file:
    - Open Windows Terminal → `Ctrl + ,` → "Open JSON file" in bottom left
    - Manually add contents of `terminal/pip-boy-scheme.json` to `schemes` array

### 3. `pipboy` Command Not Found

```powershell
# Check if installed
pip list | findstr pipboy

# Reinstall
cd C:\path\to\Pip-Boy_terminal_CLI\cli
pip install -e .
```

### 4. PowerShell Prompt Not Applied

```powershell
# Manual load
. "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"

# Check profile
notepad $PROFILE
# Ensure it contains: . "C:\path\to\Pip-Boy_terminal_CLI\prompt\pip-boy-prompt.ps1"
```

### 5. Oh-My-Posh Icons Show as Boxes

**Cause**: Nerd Font not installed.

**Solution**:

```powershell
winget install DEVCOM.JetBrainsMonoNerdFont
```

Then set font to `JetBrainsMono Nerd Font` in Windows Terminal settings.

### 6. Interactive Mode Fails to Start

```powershell
# Ensure prompt_toolkit is installed
pip install prompt_toolkit
```

### 7. Scanline PNG Not Displaying

**Cause**: Incorrect path in Windows Terminal config.

**Solution**: Check `backgroundImage` path in `terminal/pip-boy-profile.json` points to the correct `assets/pip-boy-scanlines.png` file.

---

## License

This project is an officially licensed Vault-Tec terminal emulator.

> _"Prepared for the Future" — Vault-Tec Corporation_
