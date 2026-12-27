<#
.SYNOPSIS
  Install Obsidian Knowledge System skills, junctions, and optional empty vault skeleton on Windows.
#>
param(
  [string]$VaultPath = "$env:USERPROFILE\Desktop\Obsidian",
  [switch]$SkipVault
)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$AgentsSkills = Join-Path $env:USERPROFILE '.agents\skills'
$ClaudeSkills = Join-Path $env:USERPROFILE '.claude\skills'

New-Item -ItemType Directory -Force -Path $AgentsSkills, $ClaudeSkills | Out-Null

# 1. Install core skills into ~/.agents/skills and link into ~/.claude/skills
Get-ChildItem (Join-Path $RepoRoot 'skills') -Directory | ForEach-Object {
  $src = $_.FullName
  $dst = Join-Path $AgentsSkills $_.Name
  if (Test-Path $dst) { Remove-Item $dst -Recurse -Force }
  Copy-Item $src $dst -Recurse -Force

  $link = Join-Path $ClaudeSkills $_.Name
  if (Test-Path $link) { Remove-Item $link -Recurse -Force }
  New-Item -ItemType Junction -Path $link -Target $dst | Out-Null
  Write-Host "[OK] Skill installed & linked: $($_.Name)"
}

# 2. Optionally initialize vault skeleton (never overwrites existing user notes)
if (-not $SkipVault) {
  $dirs = @(
    '00-Inbox', '00-Inbox\Raw', '10-Projects', '20-Areas', '30-MOC', '40-Archives', '90 Attachments'
  )
  foreach ($d in $dirs) {
    New-Item -ItemType Directory -Force -Path (Join-Path $VaultPath $d) | Out-Null
  }
  Get-ChildItem (Join-Path $RepoRoot 'vault') -File -Force | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $VaultPath $_.Name) -Force
  }
  foreach ($tpl in @('!Treasure.md', '!Index-Raw.md')) {
    $target = Join-Path $VaultPath "00-Inbox\$tpl"
    if (-not (Test-Path $target)) {
      Copy-Item (Join-Path $RepoRoot "templates\$tpl") $target
    }
  }
  Write-Host "[OK] Vault system docs & templates ready at: $VaultPath"
}

Write-Host "`nDone. Run unit tests to verify:"
Write-Host "  python -B -m unittest discover -s `"$AgentsSkills\nb-obsidian-tender\evals`" -v"
