$ErrorActionPreference = 'Stop'
$root = 'D:\spideyy\_engineering-os\repos'
$catalogRoot = 'D:\spideyy\_engineering-os\registry'
New-Item -ItemType Directory -Force -Path $catalogRoot | Out-Null

function Get-RepoRecord([string]$path, [string]$kind) {
  if (-not (Test-Path $path)) { return $null }
  $remote = (& git -C $path remote get-url origin 2>$null | Select-Object -First 1)
  $branch = (& git -C $path branch --show-current 2>$null | Select-Object -First 1)
  $commit = (& git -C $path rev-parse --short HEAD 2>$null | Select-Object -First 1)
  $status = @(& git -C $path status --porcelain 2>$null)
  $license = Get-ChildItem -LiteralPath $path -File -Force -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match '^(LICENSE|LICENCE)(\.|$)' } |
    Select-Object -First 1 -ExpandProperty Name
  $readme = @('README.md','README.MD','README.rst','README.txt') | Where-Object { Test-Path (Join-Path $path $_) } | Select-Object -First 1
  $skillCount = @(Get-ChildItem -LiteralPath $path -Filter 'SKILL.md' -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '\\(\.git|node_modules|dist|build|\.venv|target|tests\\oracle)\\' }).Count
  $hasNpm = Test-Path (Join-Path $path 'package.json')
  $hasPython = (Test-Path (Join-Path $path 'pyproject.toml')) -or (Test-Path (Join-Path $path 'requirements.txt'))
  [pscustomobject]@{
    name = (Split-Path $path -Leaf)
    path = $path
    kind = $kind
    remote = $remote
    branch = $branch
    commit = $commit
    dirty = ($status.Count -gt 0)
    dirtyEntries = $status.Count
    licenseFile = $license
    readme = $readme
    skillFileCount = $skillCount
    hasPackageJson = $hasNpm
    hasPythonManifest = $hasPython
    sourceCheckoutOnly = $true
  }
}
$records = @()
Get-ChildItem -LiteralPath $root -Directory -Force | ForEach-Object {
  if (Test-Path (Join-Path $_.FullName '.git')) {
    $records += Get-RepoRecord $_.FullName 'source-vault'
  }
}
$existing = @(
  @{Path='D:\spideyy\OpenMontage';Kind='pre-existing local repo'},
  @{Path='D:\spideyy\awesome-free-llm-apis';Kind='pre-existing local repo'},
  @{Path='D:\spideyy\Automation and Agents\claude-setup';Kind='pre-existing local repo'}
)
foreach ($entry in $existing) {
  $records += Get-RepoRecord $entry.Path $entry.Kind
}
$out = [pscustomobject]@{
  generatedAt = (Get-Date).ToString('o')
  sourceVault = $root
  sourceVaultRepoCount = @($records | Where-Object kind -eq 'source-vault').Count
  preExistingRepoCount = @($records | Where-Object kind -eq 'pre-existing local repo').Count
  note = 'A source checkout is not the same as a fully installed application or a project dependency. Each repo is classified separately before activation.'
  repositories = @($records | Sort-Object kind,name)
}
$out | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $catalogRoot 'repository-catalog.json') -Encoding utf8

$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add('# Repository Source Catalog')
$lines.Add('')
$lines.Add("Generated: $($out.generatedAt)")
$lines.Add('')
$lines.Add("Source vault checkouts: **$($out.sourceVaultRepoCount)**")
$lines.Add("Pre-existing local repos included: **$($out.preExistingRepoCount)**")
$lines.Add('')
$lines.Add('A clone is a source/reference copy, not proof that an application has been installed or dependencies configured.')
$lines.Add('')
$lines.Add('| Repository folder | Kind | Commit | License file | Skills | Dirty |')
$lines.Add('|---|---|---:|---|---:|---|')
foreach ($repo in $out.repositories) {
  $license = if ($repo.licenseFile) { $repo.licenseFile } else { 'Not found at root' }
  $dirty = if ($repo.dirty) { "Yes ($($repo.dirtyEntries))" } else { 'No' }
  $lines.Add("| $($repo.name) | $($repo.kind) | $($repo.commit) | $license | $($repo.skillFileCount) | $dirty |")
}
$lines | Set-Content -LiteralPath (Join-Path $catalogRoot 'repository-catalog.md') -Encoding utf8
Write-Output "Catalog written: $($out.sourceVaultRepoCount) source checkouts + $($out.preExistingRepoCount) pre-existing local repos."
