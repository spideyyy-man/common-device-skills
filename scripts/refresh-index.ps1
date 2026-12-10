$ErrorActionPreference = 'Stop'
$roots = @(
  @{ Agent = 'shared'; Path = 'C:\Users\GOD\.agents\skills' },
  @{ Agent = 'claude'; Path = 'C:\Users\GOD\.claude\skills' },
  @{ Agent = 'gemini'; Path = 'C:\Users\GOD\.gemini\skills' },
  @{ Agent = 'workspace-claude'; Path = 'D:\spideyy\.claude\skills' },
  @{ Agent = 'workspace-agents'; Path = 'D:\spideyy\.agents\skills' }
)
$items = @()
foreach ($root in $roots) {
  if (-not (Test-Path $root.Path)) { continue }
  Get-ChildItem -LiteralPath $root.Path -Directory -Force | Where-Object { $_.Name -notmatch '(?i)(backup|archive)' } | ForEach-Object {
    $skillFile = Join-Path $_.FullName 'SKILL.md'
    if (-not (Test-Path $skillFile)) { return }
    $content = Get-Content -LiteralPath $skillFile -Raw
    $nameMatch = [regex]::Match($content, '(?m)^name:\s*(.+?)\s*$')
    $descMatch = [regex]::Match($content, '(?ms)^description:\s*(?:>\-?|\|)\s*\r?\n((?:[ \t]+.*(?:\r?\n|$))+ )')
    $description = ''
    if ($descMatch.Success) {
      $description = (($descMatch.Groups[1].Value -replace '(?m)^\s+', ' ') -replace '\s+', ' ').Trim()
    } else {
      $simpleDesc = [regex]::Match($content, '(?m)^description:\s*(.+?)\s*$')
      if ($simpleDesc.Success) { $description = $simpleDesc.Groups[1].Value.Trim('"',"'") }
    }
    if ($description.Length -gt 700) { $description = $description.Substring(0,700) }
    $skillName = if ($nameMatch.Success) { $nameMatch.Groups[1].Value.Trim('"',"'") } else { $_.Name }
    $items += [pscustomobject]@{
      name = $skillName
      folder = $_.Name
      agentLocation = $root.Agent
      path = $_.FullName
      skillFile = $skillFile
      sha256 = (Get-FileHash -LiteralPath $skillFile -Algorithm SHA256).Hash
      description = $description
    }
  }
}
$groups = $items | Group-Object name | Sort-Object Name
$skills = foreach ($group in $groups) {
  [pscustomobject]@{
    name = $group.Name
    description = ($group.Group | Where-Object description | Select-Object -First 1).description
    locations = @($group.Group | ForEach-Object {
      [pscustomobject]@{ agent = $_.agentLocation; path = $_.path; sha256 = $_.sha256 }
    })
    identicalCopies = (($group.Group.sha256 | Select-Object -Unique).Count -le 1)
    copyCount = $group.Count
  }
}
$out = [pscustomobject]@{
  generatedAt = (Get-Date).ToString('o')
  canonicalDirectory = 'C:\Users\GOD\.agents\skills'
  claudeDirectory = 'C:\Users\GOD\.claude\skills'
  geminiDirectory = 'C:\Users\GOD\.agents\skills'
  chatgptAccess = 'on-demand through connected device/files; not native auto-discovery'
  totalSkillFiles = $items.Count
  uniqueSkillNames = @($skills).Count
  conflicts = @($skills | Where-Object { -not $_.identicalCopies })
  skills = @($skills)
}
$registry = 'D:\spideyy\_engineering-os\registry'
New-Item -ItemType Directory -Force -Path $registry | Out-Null
$out | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $registry 'skills-index.json') -Encoding utf8
Write-Output ("Indexed {0} SKILL.md files across {1} unique names; {2} conflicting names." -f $items.Count, @($skills).Count, @($out.conflicts).Count)

