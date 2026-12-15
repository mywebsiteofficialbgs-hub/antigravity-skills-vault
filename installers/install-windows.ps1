<#
.SYNOPSIS
    Bootstraps Git clone/pull of the private antigravity-skills-vault repository and restores skills on Windows.
.EXAMPLE
    .\install-windows.ps1 -DryRun
.EXAMPLE
    .\install-windows.ps1 -RepoUrl "https://github.com/<your-user>/antigravity-skills-vault.git"
#>
[CmdletBinding()]
param(
    [string]$RepoUrl = "https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git",
    [string]$CheckoutDir,
    [switch]$DryRun,
    [switch]$UpdateExisting,
    [ValidateSet("All", "Psychology", "ContentCreation", "Coding", "Other")]
    [string]$Collection = "All",
    [switch]$SkipPlugins
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "Git is not installed or not on PATH. Install Git for Windows first, authenticate with GitHub, then re-run."
}

$UserHome = [Environment]::GetFolderPath("UserProfile")
if (-not $CheckoutDir) {
    $ScriptParent = Split-Path -Parent $PSScriptRoot
    if ((Test-Path (Join-Path $ScriptParent ".git")) -and (Test-Path (Join-Path $ScriptParent "manifests\skills-manifest.json"))) {
        $CheckoutDir = $ScriptParent
    } else {
        $CheckoutDir = Join-Path $UserHome "antigravity-skills-vault"
    }
}

Write-Host "=== Antigravity Skills Vault Bootstrap (Windows) ===" -ForegroundColor Cyan
Write-Host "Repository  : $RepoUrl"
Write-Host "CheckoutDir : $CheckoutDir"

if (Test-Path (Join-Path $CheckoutDir ".git")) {
    Write-Host "Existing checkout detected. Checking remote connectivity..."
    if ($DryRun) {
        Write-Host "[DRY-RUN] Would run: git -C `"$CheckoutDir`" pull --ff-only"
    } else {
        git -C $CheckoutDir pull --ff-only
    }
} else {
    if ($DryRun) {
        Write-Host "[DRY-RUN] Would test auth and clone: git clone `"$RepoUrl`" `"$CheckoutDir`""
        git ls-remote $RepoUrl HEAD | Out-Null
    } else {
        git clone $RepoUrl $CheckoutDir
    }
}

$RestoreScript = Join-Path $CheckoutDir "installers\restore-windows.ps1"
if (-not (Test-Path $RestoreScript)) {
    $RestoreScript = Join-Path $PSScriptRoot "restore-windows.ps1"
}

$RestoreArgs = @{ Collection = $Collection }
if ($DryRun) { $RestoreArgs["DryRun"] = $true }
if ($UpdateExisting) { $RestoreArgs["UpdateExisting"] = $true }
if ($SkipPlugins) { $RestoreArgs["SkipPlugins"] = $true }

& $RestoreScript @RestoreArgs
Write-Host "`nDone. Restart or reload Antigravity to pick up any newly restored skills." -ForegroundColor Green
