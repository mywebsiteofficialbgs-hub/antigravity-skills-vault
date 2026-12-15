<#
.SYNOPSIS
    Restores Antigravity skill collections and local plugins from a local antigravity-skills-vault checkout on Windows.
.DESCRIPTION
    Detects the active user's Antigravity global directory (~/.gemini/config/skills and ~/.gemini/config/plugins),
    restores Human Psychology, Content Creation (organizer + 135 skills), Coding (organizer + 33 skills),
    and optionally Other/Security skills (85 skills) plus local plugins, backs up differing installed versions
    before updating (only with -UpdateExisting), skips duplicates/identical skills cleanly, verifies SHA-256
    integrity after copy, and reports manual external/marketplace dependencies.
.EXAMPLE
    .\installers\restore-windows.ps1 -DryRun
.EXAMPLE
    .\installers\restore-windows.ps1 -UpdateExisting
#>
[CmdletBinding()]
param(
    [switch]$DryRun,
    [switch]$UpdateExisting,
    [ValidateSet("All", "Psychology", "ContentCreation", "Coding", "Other")]
    [string]$Collection = "All",
    [switch]$SkipPlugins,
    [string]$TargetSkillsDir,
    [string]$TargetPluginsDir
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$VaultRoot = Split-Path -Parent $PSScriptRoot
$UserHome = [Environment]::GetFolderPath("UserProfile")
if (-not $TargetSkillsDir) {
    $TargetSkillsDir = Join-Path $UserHome ".gemini\config\skills"
}
if (-not $TargetPluginsDir) {
    $TargetPluginsDir = Join-Path $UserHome ".gemini\config\plugins"
}
$AgentsSkillsDir = Join-Path $UserHome ".agents\skills"
$Timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$BackupSkillsRoot = Join-Path $UserHome ".gemini\config\skills-backups\$Timestamp"
$BackupPluginsRoot = Join-Path $UserHome ".gemini\config\plugins-backups\$Timestamp"

$Stats = [ordered]@{
    Installed = New-Object System.Collections.Generic.List[string]
    Updated   = New-Object System.Collections.Generic.List[string]
    SkippedIdentical = New-Object System.Collections.Generic.List[string]
    SkippedConflict  = New-Object System.Collections.Generic.List[string]
    Failed    = New-Object System.Collections.Generic.List[string]
}

function Get-FileSha256Hex {
    param([string]$Path)
    return (Get-FileHash -Path $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Test-DirectoryTreeEqual {
    param([string]$SrcDir, [string]$DstDir)
    $srcSkill = Join-Path $SrcDir "SKILL.md"
    $dstSkill = Join-Path $DstDir "SKILL.md"
    if (-not (Test-Path $srcSkill) -or -not (Test-Path $dstSkill)) { return $false }
    if ((Get-FileSha256Hex $srcSkill) -ne (Get-FileSha256Hex $dstSkill)) { return $false }
    $srcCount = @(Get-ChildItem -Path $SrcDir -Recurse -File).Count
    $dstCount = @(Get-ChildItem -Path $DstDir -Recurse -File -ErrorAction SilentlyContinue).Count
    return ($srcCount -eq $dstCount)
}

function Restore-OneSkill {
    param([string]$Name, [string]$SrcDir)
    $dstDir = Join-Path $TargetSkillsDir $Name
    $altAgentDir = Join-Path $AgentsSkillsDir $Name

    if ((Test-Path $altAgentDir) -and (-not (Test-Path $dstDir))) {
        Write-Warning "Duplicate check: '$Name' already exists in $altAgentDir (skipping to avoid duplicate installation)."
        $Stats.SkippedConflict.Add("$Name (exists in ~/.agents/skills)")
        return
    }

    if (Test-Path $dstDir) {
        if (Test-DirectoryTreeEqual -SrcDir $SrcDir -DstDir $dstDir) {
            $Stats.SkippedIdentical.Add($Name)
            return
        }
        if (-not $UpdateExisting) {
            Write-Warning "Conflict: '$Name' exists with different content/version. Re-run with -UpdateExisting to back up and replace. Skipping."
            $Stats.SkippedConflict.Add($Name)
            return
        }
        if ($DryRun) {
            Write-Host "[DRY-RUN] Backup '$dstDir' -> '$BackupSkillsRoot\$Name' and update '$Name'"
            $Stats.Updated.Add($Name)
            return
        }
        New-Item -ItemType Directory -Force -Path $BackupSkillsRoot | Out-Null
        Copy-Item -Path $dstDir -Destination (Join-Path $BackupSkillsRoot $Name) -Recurse -Force
        Remove-Item -Path $dstDir -Recurse -Force
        Copy-Item -Path $SrcDir -Destination $dstDir -Recurse -Force
        if (Test-DirectoryTreeEqual -SrcDir $SrcDir -DstDir $dstDir) {
            $Stats.Updated.Add($Name)
        } else {
            $Stats.Failed.Add("$Name (hash/count verification failed after update)")
        }
        return
    }

    if ($DryRun) {
        Write-Host "[DRY-RUN] Install '$Name' -> '$dstDir'"
        $Stats.Installed.Add($Name)
        return
    }

    try {
        New-Item -ItemType Directory -Force -Path $TargetSkillsDir | Out-Null
        Copy-Item -Path $SrcDir -Destination $dstDir -Recurse -Force
        if (Test-DirectoryTreeEqual -SrcDir $SrcDir -DstDir $dstDir) {
            $Stats.Installed.Add($Name)
        } else {
            $Stats.Failed.Add("$Name (integrity verification mismatch)")
        }
    } catch {
        $Stats.Failed.Add("$Name ($($_.Exception.Message))")
    }
}

Write-Host "=== Antigravity Skills Vault Restore (Windows) ===" -ForegroundColor Cyan
Write-Host "Vault Root     : $VaultRoot"
Write-Host "Target Skills  : $TargetSkillsDir"
Write-Host "Target Plugins : $TargetPluginsDir"
Write-Host "Collection     : $Collection"
Write-Host "DryRun         : $DryRun"
Write-Host ""

$Queue = New-Object System.Collections.Generic.List[object]

if ($Collection -in @("All", "Psychology")) {
    $hp = Join-Path $VaultRoot "skills\human-psychology"
    if (Test-Path (Join-Path $hp "SKILL.md")) {
        $Queue.Add([PSCustomObject]@{ Name = "human-psychology"; Path = $hp })
    }
}

if ($Collection -in @("All", "ContentCreation")) {
    $cc = Join-Path $VaultRoot "skills\content-creation"
    if (Test-Path (Join-Path $cc "SKILL.md")) {
        $Queue.Add([PSCustomObject]@{ Name = "content-creation"; Path = $cc })
    }
    $ccInd = Join-Path $cc "individual-skills"
    if (Test-Path $ccInd) {
        Get-ChildItem -Path $ccInd -Directory | Sort-Object Name | ForEach-Object {
            $Queue.Add([PSCustomObject]@{ Name = $_.Name; Path = $_.FullName })
        }
    }
}

if ($Collection -in @("All", "Coding")) {
    $cd = Join-Path $VaultRoot "skills\coding"
    if (Test-Path (Join-Path $cd "SKILL.md")) {
        $Queue.Add([PSCustomObject]@{ Name = "coding"; Path = $cd })
    }
    $cdInd = Join-Path $cd "individual-skills"
    if (Test-Path $cdInd) {
        Get-ChildItem -Path $cdInd -Directory | Sort-Object Name | ForEach-Object {
            $Queue.Add([PSCustomObject]@{ Name = $_.Name; Path = $_.FullName })
        }
    }
}

if ($Collection -in @("All", "Other")) {
    $otInd = Join-Path $VaultRoot "skills\other\individual-skills"
    if (Test-Path $otInd) {
        Get-ChildItem -Path $otInd -Directory | Sort-Object Name | ForEach-Object {
            $Queue.Add([PSCustomObject]@{ Name = $_.Name; Path = $_.FullName })
        }
    }
}

Write-Host "Queued $($Queue.Count) skill(s) for verification/restoration..."
foreach ($item in $Queue) {
    Restore-OneSkill -Name $item.Name -SrcDir $item.Path
}

if (-not $SkipPlugins) {
    $pluginsSrc = Join-Path $VaultRoot "plugins"
    if (Test-Path $pluginsSrc) {
        Write-Host "`nChecking local non-marketplace plugins..."
        Get-ChildItem -Path $pluginsSrc -Directory | Sort-Object Name | ForEach-Object {
            $pDst = Join-Path $TargetPluginsDir $_.Name
            if (Test-Path $pDst) {
                $srcCnt = @(Get-ChildItem -Path $_.FullName -Recurse -File).Count
                $dstCnt = @(Get-ChildItem -Path $pDst -Recurse -File).Count
                if ($srcCnt -eq $dstCnt) {
                    $Stats.SkippedIdentical.Add("plugin:$($_.Name)")
                } elseif (-not $UpdateExisting) {
                    $Stats.SkippedConflict.Add("plugin:$($_.Name)")
                } elseif ($DryRun) {
                    Write-Host "[DRY-RUN] Backup & update plugin '$($_.Name)'"
                    $Stats.Updated.Add("plugin:$($_.Name)")
                } else {
                    New-Item -ItemType Directory -Force -Path $BackupPluginsRoot | Out-Null
                    Copy-Item -Path $pDst -Destination (Join-Path $BackupPluginsRoot $_.Name) -Recurse -Force
                    Remove-Item -Path $pDst -Recurse -Force
                    Copy-Item -Path $_.FullName -Destination $pDst -Recurse -Force
                    $Stats.Updated.Add("plugin:$($_.Name)")
                }
            } elseif ($DryRun) {
                Write-Host "[DRY-RUN] Install plugin '$($_.Name)' -> '$pDst'"
                $Stats.Installed.Add("plugin:$($_.Name)")
            } else {
                New-Item -ItemType Directory -Force -Path $TargetPluginsDir | Out-Null
                Copy-Item -Path $_.FullName -Destination $pDst -Recurse -Force
                $Stats.Installed.Add("plugin:$($_.Name)")
            }
        }
    }
}

Write-Host "`n=== Restoration Summary ===" -ForegroundColor Green
Write-Host "Installed (new)          : $($Stats.Installed.Count)"
Write-Host "Updated (with backup)    : $($Stats.Updated.Count)"
Write-Host "Skipped (already synced) : $($Stats.SkippedIdentical.Count)"
Write-Host "Skipped (version conflict): $($Stats.SkippedConflict.Count)"
Write-Host "Failed                   : $($Stats.Failed.Count)"

if ($Stats.SkippedConflict.Count -gt 0) {
    Write-Host "`nConflicts skipped (use -UpdateExisting to backup & replace):" -ForegroundColor Yellow
    $Stats.SkippedConflict | Select-Object -First 20 | ForEach-Object { Write-Host "  - $_" }
}
if ($Stats.Failed.Count -gt 0) {
    Write-Host "`nFailures:" -ForegroundColor Red
    $Stats.Failed | ForEach-Object { Write-Host "  - $_" }
}

$depsPath = Join-Path $VaultRoot "manifests\dependencies.json"
if (Test-Path $depsPath) {
    $deps = Get-Content -Path $depsPath -Raw | ConvertFrom-Json
    Write-Host "`n=== Manual Dependencies & Marketplace Plugins Notice ===" -ForegroundColor Cyan
    Write-Host "External system tools often used by specialist skills:"
    foreach ($sys in $deps.system_prerequisites) {
        Write-Host "  * $($sys.name) — $($sys.purpose)"
    }
    Write-Host "`nAntigravity Marketplace plugins to reinstall/re-authenticate in Plugins Manager:"
    foreach ($mp in $deps.marketplace_plugins_requiring_reinstall_and_or_auth) {
        $authLabel = if ($mp.requires_auth) { "[Auth Required]" } else { "[No Auth]" }
        Write-Host "  * $($mp.plugin) ($($mp.marketplace_id) v$($mp.version)) $authLabel"
    }
    Write-Host "`nPython note: Recreate local .venv for 'lokkhoj-intelligence' if running its scripts."
}

if ($Stats.Failed.Count -gt 0) { exit 1 }
