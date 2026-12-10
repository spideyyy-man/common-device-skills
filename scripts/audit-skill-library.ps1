param(
  [string]$CanonicalRoot = "$env:USERPROFILE\.agents\skills",
  [string]$ClaudeRoot = "$env:USERPROFILE\.claude\skills",
  [string]$IndexPath = "D:\spideyy\_engineering-os\registry\skills-index.json",
  [string]$OutputJson = "D:\spideyy\_engineering-os\registry\skills-audit.json",
  [string]$OutputMarkdown = "D:\spideyy\_engineering-os\registry\skills-audit.md"
)
$ErrorActionPreference = 'Stop'
function Get-SkillRecords([string]$Root, [string]$HostName) {
  if (-not (Test-Path -LiteralPath $Root)) { return @() }
  $records = @()
  Get-ChildItem -LiteralPath $Root -Directory | ForEach-Object {
    $skillFile = Join-Path $_.FullName 'SKILL.md'
    if (Test-Path -LiteralPath $skillFile -PathType Leaf) {
      $raw = Get-Content -LiteralPath $skillFile -Raw
      $name = $null; $description = $null
      if ($raw -match '(?ms)^---\s*\r?\n(.*?)\r?\n---') {
        $fm = $Matches[1]
        if ($fm -match '(?m)^name:\s*["'']?([^\r\n"'']+)') { $name = $Matches[1].Trim() }
        $descMatch = [regex]::Match($fm, '(?m)^description:\s*(.*)$')
        if ($descMatch.Success) {
          $rawDescription = $descMatch.Groups[1].Value.Trim()
          if ($rawDescription -match '^[|>][+-]?$') {
            $afterDescription = $fm.Substring($descMatch.Index + $descMatch.Length)
            $descriptionLines = [regex]::Matches($afterDescription, '(?m)^[ \t]+(.*)$') | ForEach-Object { $_.Groups[1].Value.Trim() }
            $description = ($descriptionLines -join ' ').Trim()
          } else {
            $description = $rawDescription.Trim('"').Trim("'")
          }
        }
      }
      $hash = (Get-FileHash -LiteralPath $skillFile -Algorithm SHA256).Hash
      $lines = (Get-Content -LiteralPath $skillFile | Measure-Object -Line).Lines
      $records += [pscustomobject]@{
        host=$HostName; folder=$_.Name; name=$name; description=$description
        path=$skillFile; sha256=$hash; lines=$lines
        frontmatterValid=[bool]($name -and $description)
        nameMatchesFolder=([bool]$name -and ($name -eq $_.Name))
        descriptionLength=if($description){$description.Length}else{0}
      }
    }
  }
  return $records
}
$shared = @(Get-SkillRecords $CanonicalRoot 'shared')
$claude = @(Get-SkillRecords $ClaudeRoot 'claude')
$all = @($shared + $claude)
$sharedByName = @{}; foreach($s in $shared){$sharedByName[$s.name]=$s}
$claudeByName = @{}; foreach($s in $claude){$claudeByName[$s.name]=$s}
$names = @($sharedByName.Keys | Sort-Object)
$missingClaude = @($names | Where-Object {-not $claudeByName.ContainsKey($_)})
$missingShared = @($claudeByName.Keys | Where-Object {-not $sharedByName.ContainsKey($_)} | Sort-Object)
$hashMismatches = @($names | Where-Object {$claudeByName.ContainsKey($_) -and $sharedByName[$_].sha256 -ne $claudeByName[$_].sha256})
$duplicateHashes = @($shared | Group-Object sha256 | Where-Object {$_.Count -gt 1} | ForEach-Object {
  [pscustomobject]@{count=$_.Count; skills=@($_.Group.folder)}
})
$categories = [ordered]@{
  backend_api=@($shared | Where-Object {$_.name -match 'backend|api|fullstack|postgres|neon|database|sql|supabase|fastapi|express'})
  architecture_reliability=@($shared | Where-Object {$_.name -match 'architecture|system|production|observability|performance|debug|troubleshoot'})
  testing_quality=@($shared | Where-Object {$_.name -match 'test|qa|review|verification|debug|code-review|security'})
  frontend_design=@($shared | Where-Object {$_.name -match 'frontend|design|ui|ux|shadcn|react|accessibility|a11y|web-design'})
  ai_agents=@($shared | Where-Object {$_.name -match 'agent|mcp|rag|llm|memory|openjarvis|planning-with-files'})
  three_d=@($shared | Where-Object {$_.name -match 'blender|three|3d|webgl|babylon|godot|unity|unreal|sculpt|rig|texture|render'})
  dev_workflow=@($shared | Where-Object {$_.name -match 'git|worktree|plan|writing-plans|dispatching|subagent|skill-creator|writing-skills'})
}
$index = $null
if(Test-Path -LiteralPath $IndexPath){$index=Get-Content -Raw -LiteralPath $IndexPath | ConvertFrom-Json}
$result = [ordered]@{
  generatedAt=(Get-Date).ToString('o')
  canonicalRoot=$CanonicalRoot; claudeRoot=$ClaudeRoot
  counts=[ordered]@{canonical=$shared.Count;claude=$claude.Count;uniqueCanonicalNames=$names.Count;indexSkillFiles=$index.totalSkillFiles;indexUniqueNames=$index.uniqueSkillNames}
  frontmatterInvalid=@($shared | Where-Object {-not $_.frontmatterValid} | Select-Object folder,path)
  folderNameMismatches=@($shared | Where-Object {-not $_.nameMatchesFolder} | Select-Object folder,name,path)
  descriptionOver1024=@($shared | Where-Object {$_.descriptionLength -gt 1024} | Select-Object folder,descriptionLength)
  claudeMissingNames=$missingClaude; sharedMissingNames=$missingShared; hashMismatches=$hashMismatches
  duplicateContentGroups=$duplicateHashes
  categories=[ordered]@{}
  sampleInventory=@($shared | Select-Object name,description,lines,sha256)
}
foreach($key in $categories.Keys){$result.categories[$key]=@($categories[$key] | Select-Object -ExpandProperty name)}
$result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $OutputJson -Encoding utf8
$lines = @(
  '# Skill Library Audit',
  '',
  "Generated: $($result.generatedAt)",
  '',
  '## Counts',
  '',
  '| Metric | Count |',
  '|---|---:|',
  "| Canonical skills | $($shared.Count) |",
  "| Claude skills | $($claude.Count) |",
  "| Unique canonical names | $($names.Count) |",
  "| Previous index skill files | $($index.totalSkillFiles) |",
  "| Previous index unique names | $($index.uniqueSkillNames) |",
  '',
  '## Integrity',
  '',
  "| Check | Count |",
  '|---|---:|',
  "| Invalid/missing frontmatter | $(@($result.frontmatterInvalid).Count) |",
  "| Folder/name mismatches | $(@($result.folderNameMismatches).Count) |",
  "| Descriptions over 1024 chars | $(@($result.descriptionOver1024).Count) |",
  "| Missing in Claude | $($missingClaude.Count) |",
  "| Extra in Claude | $($missingShared.Count) |",
  "| Content hash mismatches | $($hashMismatches.Count) |",
  "| Exact duplicate content groups in canonical root | $($duplicateHashes.Count) |",
  '',
  '## Skill groups',
  ''
)
foreach($key in $categories.Keys){$items=@($categories[$key] | Select-Object -ExpandProperty name); $lines += "### $key ($($items.Count))"; $lines += ''; $lines += ($items -join ', '); $lines += ''}
$lines += '## Findings requiring review'
$lines += ''
$lines += 'No skill files were modified, moved, deleted, or installed by this audit.'
$lines | Set-Content -LiteralPath $OutputMarkdown -Encoding utf8
Write-Output "Canonical=$($shared.Count); Claude=$($claude.Count); unique=$($names.Count); invalidFrontmatter=$(@($result.frontmatterInvalid).Count); folderMismatch=$(@($result.folderNameMismatches).Count); descOver1024=$(@($result.descriptionOver1024).Count); ClaudeMissing=$($missingClaude.Count); ClaudeExtra=$($missingShared.Count); hashMismatch=$($hashMismatches.Count); duplicateHashGroups=$($duplicateHashes.Count)"
Write-Output "JSON=$OutputJson"
Write-Output "Markdown=$OutputMarkdown"
