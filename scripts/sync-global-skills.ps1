param([switch]$ArchiveGeminiDuplicates)
$ErrorActionPreference = 'Stop'
$shared = 'C:\Users\GOD\.agents\skills'
$claude = 'C:\Users\GOD\.claude\skills'
$gemini = 'C:\Users\GOD\.gemini\skills'
$timestamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backup = "D:\spideyy\_engineering-os\backups\skill-sync-$timestamp"
New-Item -ItemType Directory -Force -Path $shared,$claude,$backup | Out-Null
$actions = [System.Collections.Generic.List[string]]::new()
$conflicts = [System.Collections.Generic.List[string]]::new()

function Get-SkillHash([string]$Folder) {
  $file = Join-Path $Folder 'SKILL.md'
  if (-not (Test-Path -LiteralPath $file)) { return $null }
  return (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash
}
function Copy-SkillIfMissing([string]$Source,[string]$DestinationRoot,[string]$Name,[string]$SourceLabel) {
  $src = Join-Path $Source $Name
  $dst = Join-Path $DestinationRoot $Name
  if (-not (Test-Path (Join-Path $src 'SKILL.md'))) { return }
  if (-not (Test-Path $dst)) {
    Copy-Item -LiteralPath $src -Destination $dst -Recurse
    $actions.Add("COPIED $Name from $SourceLabel -> $DestinationRoot")
    return
  }
  $srcHash = Get-SkillHash $src
  $dstHash = Get-SkillHash $dst
  if ($srcHash -and $dstHash -and $srcHash -ne $dstHash) {
    $conflicts.Add("$Name : $SourceLabel differs from $DestinationRoot; left untouched")
  }
}
$roots = @(
  @{Label='CLAUDE';Path=$claude},
  @{Label='GEMINI';Path=$gemini}
)
# Merge agent-specific user skills into the portable canonical directory.
foreach ($root in $roots) {
  if (-not (Test-Path $root.Path)) { continue }
  Get-ChildItem -LiteralPath $root.Path -Directory -Force |
    Where-Object { $_.Name -ne '.trash' -and $_.Name -notmatch '(?i)(backup|archive)' } |
    ForEach-Object { Copy-SkillIfMissing $root.Path $shared $_.Name $root.Label }
}
# Mirror the portable skill set into Claude's native global skill directory.
if (Test-Path $shared) {
  Get-ChildItem -LiteralPath $shared -Directory -Force |
    Where-Object { $_.Name -ne '.trash' -and $_.Name -notmatch '(?i)(backup|archive)' } |
    ForEach-Object { Copy-SkillIfMissing $shared $claude $_.Name 'SHARED' }
}
if ($conflicts.Count -gt 0) {
  $conflicts | Set-Content -LiteralPath (Join-Path $backup 'conflicts.txt') -Encoding utf8
  Write-Warning "$($conflicts.Count) content conflicts were left untouched. Gemini's duplicate tree will not be archived."
} elseif ($ArchiveGeminiDuplicates -and (Test-Path $gemini)) {
  $archiveName = "skills.archive-$timestamp"
  Rename-Item -LiteralPath $gemini -NewName $archiveName
  $actions.Add("ARCHIVED $gemini -> C:\Users\GOD\.gemini\$archiveName")
}
$actions | Set-Content -LiteralPath (Join-Path $backup 'actions.txt') -Encoding utf8
if ($conflicts.Count -eq 0) {
  Write-Output "Skill sync complete. $($actions.Count) file-tree operations."
} else {
  Write-Output "Skill sync completed with $($conflicts.Count) conflicts preserved."
}
Write-Output "Backup/action log: $backup"

