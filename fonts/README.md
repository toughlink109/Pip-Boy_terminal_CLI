# Pip-Boy Font Installation

The Pip-Boy terminal theme looks best with a Nerd Font that supports powerline symbols and programming ligatures.

## Recommended: JetBrainsMono Nerd Font

### Via winget (easiest)
```powershell
winget install DEVCOM.JetBrainsMonoNerdFont
```

### Manual download
1. Go to https://www.nerdfonts.com/font-downloads
2. Download JetBrainsMono Nerd Font
3. Extract and right-click → Install for all users

## Alternative: Cascadia Code (built into Windows Terminal)

If you don't want to install a new font, Windows Terminal ships with Cascadia Code, which works well:
- Set font face to "Cascadia Code" in Windows Terminal settings
- Slightly less authentic but still good

## Font Requirements

The Oh-My-Posh theme uses Nerd Font icons. Without a Nerd Font installed:
- Oh-My-Posh icons will show as missing glyphs (boxes)
- The basic PowerShell prompt (pip-boy-prompt.ps1) works with any monospace font
