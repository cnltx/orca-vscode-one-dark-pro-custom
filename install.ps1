$ErrorActionPreference = "Stop"
$pluginDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Write-Host "Installing VS Code One Dark Pro (Custom) from $pluginDir ..."
orca plugin install $pluginDir --json
if ($LASTEXITCODE -ne 0) {
  throw "orca plugin install failed with exit code $LASTEXITCODE"
}
Write-Host "Installed! In Orca Settings -> Appearance, select:"
Write-Host "  App theme (Dark):      VS Code One Dark Pro (Custom)"
Write-Host "  Terminal theme (Dark): VS Code One Dark Pro (Custom)"
