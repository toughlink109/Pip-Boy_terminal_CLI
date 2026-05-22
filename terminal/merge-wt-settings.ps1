param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectDir
)

$wtSettingsPath = "$env:LOCALAPPDATA\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json"
if (-not (Test-Path $wtSettingsPath)) {
    Write-Host "Windows Terminal settings.json not found at: $wtSettingsPath" -ForegroundColor Red
    exit 1
}

# Backup
$backupPath = "$wtSettingsPath.pipboy-backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
Copy-Item $wtSettingsPath $backupPath
Write-Host "Backup created: $backupPath" -ForegroundColor Green

$settings = Get-Content $wtSettingsPath -Raw | ConvertFrom-Json

# Load scheme
$schemePath = Join-Path $ProjectDir "terminal\pip-boy-scheme.json"
$scheme = Get-Content $schemePath -Raw | ConvertFrom-Json

# Add or update scheme
$schemes = $settings.schemes
if (-not $schemes) {
    $schemes = @()
}

$existingScheme = $schemes | Where-Object { $_.name -eq "Pip-Boy Green" }
if ($existingScheme) {
    $index = $schemes.IndexOf($existingScheme)
    $schemes[$index] = $scheme
    Write-Host "Updated existing 'Pip-Boy Green' color scheme" -ForegroundColor Yellow
} else {
    $schemes += $scheme
    Write-Host "Added 'Pip-Boy Green' color scheme" -ForegroundColor Green
}
$settings | Add-Member -MemberType NoteProperty -Name "schemes" -Value $schemes -Force

# Load profile
$profilePath = Join-Path $ProjectDir "terminal\pip-boy-profile.json"
$profileTemplate = Get-Content $profilePath -Raw
$profileJson = $profileTemplate.Replace("__PROJECT_DIR__", $ProjectDir.Replace("\", "\\"))
$profile = $profileJson | ConvertFrom-Json

# Add or update profile
$profilesList = $settings.profiles.list
$existingProfile = $profilesList | Where-Object { $_.name -eq "Pip-Boy 3000" }
if ($existingProfile) {
    $index = $profilesList.IndexOf($existingProfile)
    $profilesList[$index] = $profile
    Write-Host "Updated existing 'Pip-Boy 3000' profile" -ForegroundColor Yellow
} else {
    $profilesList += $profile
    Write-Host "Added 'Pip-Boy 3000' terminal profile" -ForegroundColor Green
}

$settings.profiles.list = $profilesList

# Write back
$settings | ConvertTo-Json -Depth 10 | Set-Content $wtSettingsPath
Write-Host "Windows Terminal settings updated successfully!" -ForegroundColor Green
Write-Host "Open Windows Terminal and select 'Pip-Boy 3000' from the profile dropdown." -ForegroundColor Cyan
