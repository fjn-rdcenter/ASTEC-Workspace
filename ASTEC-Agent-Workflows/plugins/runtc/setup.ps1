# One-shot setup for the runtc plugin (Windows, no admin needed).
# Usage (from anywhere):
#   powershell -ExecutionPolicy Bypass -File <repo>\ASTEC-Agent-Workflows\plugins\runtc\setup.ps1 [-Web] [-Venv <dir>]
#   -Web   also install web testing (robotframework-browser + Node.js + Playwright browsers, ~1 GB)
#   -Venv  where to create the Robot venv (default: %USERPROFILE%\runtc-venv)
# Safe to run again: existing pieces are kept.
param([switch]$Web, [string]$Venv = "$env:USERPROFILE\runtc-venv")
$ErrorActionPreference = 'Stop'

function Update-SessionPath {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
}
function Test-Cmd($name) { [bool](Get-Command $name -ErrorAction SilentlyContinue) }
function Invoke-Step($what, [scriptblock]$cmd) {
    Write-Host "==> $what" -ForegroundColor Cyan
    & $cmd
    if ($LASTEXITCODE -ne 0) { throw "Failed: $what (exit $LASTEXITCODE)" }
}

# 1. uv (brings its own Python, so no separate Python install is needed)
if (-not (Test-Cmd uv)) {
    Invoke-Step 'Install uv' { winget install --id astral-sh.uv -e --accept-source-agreements --accept-package-agreements }
    Update-SessionPath
    if (-not (Test-Cmd uv)) { throw 'uv installed but not on PATH yet: open a new PowerShell and run this script again.' }
}

# 2. Robot venv for desktop testing
Invoke-Step "Create venv $Venv" { uv venv $Venv --python 3.12 --allow-existing }
Invoke-Step 'Install Robot Framework, FlaUI, openpyxl' { uv pip install --python $Venv robotframework robotframework-flaui openpyxl }

# 3. Optional: web testing
if ($Web) {
    if (-not (Test-Cmd node)) {
        Invoke-Step 'Install Node.js LTS' { winget install --id OpenJS.NodeJS.LTS -e --accept-source-agreements --accept-package-agreements }
        Update-SessionPath
    }
    Invoke-Step 'Install robotframework-browser' { uv pip install --python $Venv robotframework-browser }
    Invoke-Step 'Download Playwright browsers (rfbrowser init)' { & "$Venv\Scripts\rfbrowser.exe" init }
}

# 4. Tell rtkit where the venv is
Write-Host "==> Set RUNTC_VENV=$Venv" -ForegroundColor Cyan
[Environment]::SetEnvironmentVariable('RUNTC_VENV', $Venv, 'User')
$env:RUNTC_VENV = $Venv

# 5. Windows-MCP (lets Claude see and drive the desktop) + the plugin itself
$workspace = (Resolve-Path "$PSScriptRoot\..\..\..").Path   # ASTEC-Workspace (declares the astec marketplace)
if (Test-Cmd claude) {
    $ErrorActionPreference = 'Continue'   # PS 5.1: redirected native stderr must not throw
    & claude mcp get windows-mcp *> $null
    $registered = ($LASTEXITCODE -eq 0)
    $ErrorActionPreference = 'Stop'
    if (-not $registered) {
        Invoke-Step 'Register Windows-MCP' { claude mcp add windows-mcp -s user '--' uvx --python 3.14 windows-mcp serve }
    } else { Write-Host '==> Windows-MCP already registered' -ForegroundColor Cyan }
    Push-Location $workspace
    try { Invoke-Step 'Install plugin runtc@astec' { claude plugin install runtc@astec --scope local } }
    finally { Pop-Location }
} else {
    Write-Warning 'claude CLI not found: install Claude Code, then run this script again for Windows-MCP and the plugin.'
}

# 6. Check
Invoke-Step 'Check Robot' { & "$Venv\Scripts\robot.exe" --version; if ($LASTEXITCODE -eq 251) { $global:LASTEXITCODE = 0 } }
Write-Host "`nDone. Restart Claude Code (opened in $workspace) so it picks up RUNTC_VENV and Windows-MCP." -ForegroundColor Green
