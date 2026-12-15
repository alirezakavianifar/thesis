<#
.SYNOPSIS
    Switches the active Antigravity workspace skill-set profile (.agents/skills.json).
.EXAMPLE
    .\.agents\switch_profile.ps1 -Profile writing
    .\.agents\switch_profile.ps1 -Profile full
#>
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("writing", "authoring", "build", "full")]
    [string]$Profile
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $scriptDir "profiles\skills.$Profile.json"
$dst = Join-Path $scriptDir "skills.json"

if (-not (Test-Path $src)) {
    Write-Error "Profile manifest not found: $src"
    exit 1
}

Copy-Item -Path $src -Destination $dst -Force
Write-Host "[OK] Switched active skill profile to '$Profile' -> $dst" -ForegroundColor Green
Get-Content $dst
