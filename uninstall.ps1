<#
.SYNOPSIS
    Pip-Boy 3000 Terminal CLI Uninstaller
#>

$ProjectDir = Split-Path -Parent $PSScriptRoot

Write-Host "Pip-Boy 3000 Uninstaller" -ForegroundColor Yellow
Write-Host "This will remove Pip-Boy configurations." -ForegroundColor Yellow
$confirm = Read-Host "Continue? (y/N)"
if ($confirm -ne "y" -and $confirm -ne "Y") {
    Write-Host "Cancelled." -ForegroundColor Cyan
    exit
}

# Remove prompt from PowerShell profile
$profilePath = $PROFILE
$promptScript = Join-Path $ProjectDir "prompt\pip-boy-prompt.ps1"
$promptLine = ". '$promptScript'"

if (Test-Path $profilePath) {
    $content = Get-Content $profilePath -Raw
    $newContent = $content -replace [regex]::Escape($promptLine), ""
    $newContent = $newContent -replace [regex]::Escape("`noh-my-posh init pwsh --config"), ""
    Set-Content $profilePath $newContent.Trim() -NoNewline
    Write-Host "  ✓ Removed Pip-Boy prompt from PowerShell profile" -ForegroundColor Green
}

# Uninstall pipboy package
try {
    pip uninstall pipboy-cli -y 2>$null
    Write-Host "  ✓ Uninstalled pipboy-cli" -ForegroundColor Green
} catch {
    Write-Host "  ⚠ pipboy-cli not found or could not be uninstalled" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Uninstall complete. Windows Terminal settings were not modified." -ForegroundColor Cyan
Write-Host "To remove the Pip-Boy profile from Windows Terminal, edit settings manually." -ForegroundColor Yellow
