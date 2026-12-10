from pathlib import Path

refresh = Path(r"D:\spideyy\_engineering-os\scripts\refresh-index.ps1")
sync = Path(r"D:\spideyy\_engineering-os\scripts\sync-global-skills.ps1")

text = refresh.read_text(encoding="utf-8-sig")
text = text.replace(
    "Get-ChildItem -LiteralPath $root.Path -Directory -Force | ForEach-Object {",
    "Get-ChildItem -LiteralPath $root.Path -Directory -Force | Where-Object { $_.Name -notmatch '(?i)(backup|archive)' } | ForEach-Object {"
)
refresh.write_text(text, encoding="utf-8-sig")

text = sync.read_text(encoding="utf-8-sig")
text = text.replace(
    "Where-Object { $_.Name -ne '.trash' }",
    "Where-Object { $_.Name -ne '.trash' -and $_.Name -notmatch '(?i)(backup|archive)' }"
)
sync.write_text(text, encoding="utf-8-sig")

print("Updated index and sync filters to exclude backup/archive folders.")
