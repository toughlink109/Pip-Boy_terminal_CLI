function prompt {
    $e = [char]27
    $green = "${e}[38;2;26;255;26m"
    $dim = "${e}[38;2;10;94;10m"
    $bright = "${e}[38;2;32;255;32m"
    $reset = "${e}[0m"

    $path = $PWD.Path.Replace($HOME, "~")
    $time = Get-Date -Format "HH:mm:ss"

    # Git branch detection
    $gitBranch = ""
    try {
        $branch = git branch --show-current 2>$null
        if ($branch) {
            $gitBranch = "${dim} [$branch]${green}"
        }
    } catch {}

    # Admin check
    $vaultId = "Vault 101"
    $isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
    if ($isAdmin) {
        $vaultId = "Vault 0"
    }

    # First line: border + location + time
    "${green}┌[${bright}$vaultId${green}]${gitBranch}──[${bright}$path${green}]──[${bright}$time${green}]${reset}`n"
    # Second line: prompt
    "${green}└> ${reset}"
}
