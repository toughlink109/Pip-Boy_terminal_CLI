﻿<#
.SYNOPSIS
    Pip-Boy 3000 Terminal CLI Installer - Vault-Tec Edition
.DESCRIPTION
    Installs the Pip-Boy terminal theme, PowerShell prompt, and CLI tool.
#>

$ProjectDir = Split-Path -Parent $PSScriptRoot

Write-Host @"

        __      __   _          ______    ___
        \ \    / /  | |        |  ____|  / _ \
         \ \  / /   | |        | |__    | | | |
          \ \/ /    | |        |  __|   | | | |
           \  /     | |____    | |      | |_| |
            \/      |______|   |_|       \___/

"@ -ForegroundColor Green

Write-Host "╔══════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║         PIP-BOY 3000 TERMINAL INSTALLER         ║" -ForegroundColor Green
Write-Host "║            ""Prepare for the Future""             ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

# 1. Check prerequisites
Write-Host "► Checking prerequisites..." -ForegroundColor Cyan
$hasPython = $true
try { python --version | Out-Null } catch { $hasPython = $false }
$hasWinget = $true
try { winget --version | Out-Null } catch { $hasWinget = $false }

if (-not $hasPython) {
    Write-Host "  ✗ Python not found. Please install Python 3.10+." -ForegroundColor Red
    exit 1
}
Write-Host "  ✓ Python detected" -ForegroundColor Green

if (-not $hasWinget) {
    Write-Host "  ⚠ winget not found. Some features (font, Oh-My-Posh) need manual install." -ForegroundColor Yellow
}

# 2. Install JetBrainsMono Nerd Font (optional)
$installFont = $true
if ($hasWinget) {
    $choice = Read-Host "Install JetBrainsMono Nerd Font? (Y/n)"
    if ($choice -eq "" -or $choice -eq "y" -or $choice -eq "Y") {
        Write-Host "  Installing JetBrainsMono Nerd Font..." -ForegroundColor Cyan
        winget install --id DEVCOM.JetBrainsMonoNerdFont --silent --accept-package-agreements 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  ✓ Font installed" -ForegroundColor Green
        } else {
            Write-Host "  ⚠ Font install may need admin rights. Install manually if needed." -ForegroundColor Yellow
        }
    } else {
        Write-Host "  Skipping font installation." -ForegroundColor Yellow
    }
} else {
    Write-Host "  ⚠ Install JetBrainsMono Nerd Font manually from Nerd Fonts site." -ForegroundColor Yellow
}

# 3. Merge Windows Terminal settings
Write-Host "► Configuring Windows Terminal..." -ForegroundColor Cyan
$mergeScript = Join-Path $ProjectDir "terminal\merge-wt-settings.ps1"
if (Test-Path $mergeScript) {
    & $mergeScript -ProjectDir $ProjectDir
    Write-Host "  ✓ Windows Terminal configured" -ForegroundColor Green
} else {
    Write-Host "  ✗ merge-wt-settings.ps1 not found at $mergeScript" -ForegroundColor Red
}

# 4. Install Python CLI
Write-Host "► Installing pipboy CLI command..." -ForegroundColor Cyan
$cliDir = Join-Path $ProjectDir "cli"
try {
    Push-Location $cliDir
    python -m pip install -e . 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✓ pipboy command installed" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ pip install had issues, try: pip install -e '$cliDir'" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ⚠ Could not install pipboy. Run manually: pip install -e '$cliDir'" -ForegroundColor Yellow
} finally {
    Pop-Location
}

# 5. Add conditional Pip-Boy prompt to PowerShell profile
# The theme only activates when PIPBOY_THEME=1 (set by the Pip-Boy 3000 WT profile)
Write-Host "► Adding Pip-Boy prompt to PowerShell profile..." -ForegroundColor Cyan
$profilePath = $PROFILE
$promptScript = Join-Path $ProjectDir "prompt\pip-boy-prompt.ps1"

# 6. Oh-My-Posh (optional, asked first so we can build the complete block)
$installOmp = $false
$choice = Read-Host "Install Oh-My-Posh for enhanced prompt? (y/N)"
if ($choice -eq "y" -or $choice -eq "Y") {
    if ($hasWinget) {
        Write-Host "  Installing Oh-My-Posh..." -ForegroundColor Cyan
        winget install --id JanDeDobbeleer.OhMyPosh --silent --accept-package-agreements 2>$null
        Write-Host "  ✓ Oh-My-Posh installed" -ForegroundColor Green
        $installOmp = $true
    } else {
        Write-Host "  ⚠ winget not available. Install Oh-My-Posh manually from https://ohmyposh.dev" -ForegroundColor Yellow
    }
}

# Build the conditional prompt block
$conditionalBlock = @"

if (`$env:PIPBOY_THEME -eq "1") {
    . '$promptScript'
"@

if ($installOmp) {
    $ompThemePath = Join-Path $ProjectDir "prompt\oh-my-posh\pip-boy.omp.json"
    $conditionalBlock += "`n    oh-my-posh init pwsh --config `"$ompThemePath`" | Invoke-Expression"
}

$conditionalBlock += "`n}"

if (-not (Test-Path $profilePath)) {
    New-Item -Path $profilePath -Force | Out-Null
}

$profileContent = Get-Content $profilePath -Raw -ErrorAction SilentlyContinue
if ($profileContent -and $profileContent.Contains($promptScript)) {
    Write-Host "  ✓ Pip-Boy prompt already in profile" -ForegroundColor Green
} else {
    Add-Content $profilePath "`n$conditionalBlock"
    Write-Host "  ✓ Added conditional Pip-Boy prompt to $profilePath" -ForegroundColor Green
    if ($installOmp) {
        Write-Host "  ✓ Oh-My-Posh Pip-Boy theme included (Pip-Boy 3000 profile only)" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "╔══════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║              INSTALLATION COMPLETE!              ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  1. Open Windows Terminal" -ForegroundColor White
Write-Host "  2. Select 'Pip-Boy 3000' from the profile dropdown" -ForegroundColor White
Write-Host "  3. Run: pipboy" -ForegroundColor Green
Write-Host "  4. Or try: pipboy status, pipboy inv, pipboy data" -ForegroundColor Green
Write-Host ""
Write-Host "Vault-Tec thanks you for your cooperation." -ForegroundColor Cyan
