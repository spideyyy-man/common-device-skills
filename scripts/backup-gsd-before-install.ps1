$ErrorActionPreference = 'Stop'
$homeDir = 'C:\Users\GOD'
$backup = 'D:\spideyy\_engineering-os\backups\gsd-preinstall-20261127'
New-Item -ItemType Directory -Path $backup -Force | Out-Null

function Backup-Directory([string]$relativePath, [string]$destinationRelative) {
  $src = Join-Path $homeDir $relativePath
  if (Test-Path $src -PathType Container) {
    $dst = Join-Path $backup $destinationRelative
    New-Item -ItemType Directory -Path (Split-Path $dst) -Force | Out-Null
    Copy-Item $src $dst -Recurse -Force
  }
}

$skillSource = Join-Path $homeDir '.agents\skills'
$skillBackup = Join-Path $backup 'agents\skills'
New-Item -ItemType Directory -Path $skillBackup -Force | Out-Null
if (Test-Path $skillSource) {
  Get-ChildItem $skillSource -Directory -Filter 'gsd-*' | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $skillBackup $_.Name) -Recurse -Force
  }
}

$targets = @(
  '.claude.json',
  '.claude\settings.json',
  '.claude\settings.local.json',
  '.gemini\settings.json',
  '.gemini\GEMINI.md',
  '.gemini\antigravity\settings.json'
)
foreach ($rel in $targets) {
  $src = Join-Path $homeDir $rel
  if (Test-Path $src -PathType Leaf) {
    $dst = Join-Path $backup ('config\' + $rel)
    New-Item -ItemType Directory -Path (Split-Path $dst) -Force | Out-Null
    Copy-Item $src $dst -Force
  }
}

$dirs = @(
  '.claude\agents', '.claude\commands', '.claude\hooks',
  '.gemini\agents', '.gemini\commands', '.gemini\hooks',
  '.gemini\antigravity\agents', '.gemini\antigravity\commands',
  '.gemini\antigravity\hooks', '.gemini\antigravity\skills'
)
foreach ($rel in $dirs) {
  $src = Join-Path $homeDir $rel
  if (Test-Path $src -PathType Container) {
    $dst = Join-Path $backup ('config\' + $rel)
    New-Item -ItemType Directory -Path (Split-Path $dst) -Force | Out-Null
    Copy-Item $src $dst -Recurse -Force
  }
}

$skillCount = @(Get-ChildItem $skillBackup -Directory -ErrorAction SilentlyContinue).Count
$antSkills = Join-Path $backup 'config\.gemini\antigravity\skills'
$antCount = @(Get-ChildItem $antSkills -Directory -ErrorAction SilentlyContinue).Count
$fileCount = @(Get-ChildItem $backup -File -Recurse).Count
Write-Output "Backup complete: $backup"
Write-Output "Shared GSD skill directories backed up: $skillCount"
Write-Output "Antigravity skill directories backed up: $antCount"
Write-Output "Configuration/agent files backed up: $fileCount"
