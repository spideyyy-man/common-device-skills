$ErrorActionPreference = 'Stop'
& 'C:\Python313\python.exe' 'D:\spideyy\_engineering-os\scripts\audit-mcp-configs.py'
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
