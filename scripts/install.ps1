$ErrorActionPreference = "Stop"

$RepoUrl = "https://githubusercontent.com"
$InstallDir = "$env:USERPROFILE\.aider-bot\bin"
$ScriptFile = "$InstallDir\aider-bot.py"
$BatFile = "$InstallDir\aider-bot.bat"

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null

Write-Host "Downloading aider-bot CLI from GitHub..."
Invoke-WebRequest -Uri "$RepoUrl/src/installer.py" -OutFile $ScriptFile

$BatContent = "@echo off`r`npython `"%~dp0aider-bot.py`" %*"
Set-Content -Path $BatFile -Value $BatContent -Encoding ASCII

$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($UserPath -notlike "*$InstallDir*") {
    [Environment]::SetEnvironmentVariable("Path", "$UserPath;$InstallDir", "User")
    Write-Host "Added $InstallDir to User PATH. Restart your terminal to use 'aider-bot'."
}

Write-Host "Installed successfully."
