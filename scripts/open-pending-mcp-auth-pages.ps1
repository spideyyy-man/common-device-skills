$ErrorActionPreference = 'Stop'
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if (-not (Test-Path $chrome)) { throw 'Chrome executable not found' }
$jobs = @(
  @{ Name='Supabase'; Log='D:\spideyy\_engineering-os\reports\supabase-oauth-attempt.log'; Pattern='https://api\.supabase\.com/v1/oauth/authorize\?\S+' },
  @{ Name='Vercel'; Log='D:\spideyy\_engineering-os\reports\vercel-oauth-attempt.log'; Pattern='https://vercel\.com/oauth/authorize\?\S+' }
)
foreach ($job in $jobs) {
  $raw = Get-Content -Raw $job.Log
  $clean = $raw.Replace([char]27, ' ').Replace([char]7, ' ')
  $match = [regex]::Match($clean, $job.Pattern)
  if (-not $match.Success) { Write-Output "$($job.Name): no live authorization URL"; continue }
  Start-Process -FilePath $chrome -ArgumentList @('--new-window', $match.Value)
  Write-Output "$($job.Name): opened directly in Chrome"
}
