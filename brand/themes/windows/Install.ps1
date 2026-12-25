# Install for the current user, then open Windows Personalization to apply it.
$ErrorActionPreference = 'Stop'
$destination = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Themes\Kalium'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'wallpaper.png') -Destination $destination -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'Kalium.theme') -Destination $destination -Force
Start-Process -FilePath (Join-Path $destination 'Kalium.theme')
