param([switch]$Seed)
# Starts ParkSpot locally. Code and template changes reload automatically while it runs.
#   .\scripts\run.ps1          start the app
#   .\scripts\run.ps1 -Seed    wipe the database and load demo data first
Set-Location (Split-Path $PSScriptRoot)
if (-not (Test-Path "venv\Scripts\python.exe")) { python -m venv venv }
$hash = (Get-FileHash requirements.txt).Hash
$stamp = "venv\.requirements.hash"
if (-not (Test-Path $stamp) -or (Get-Content $stamp) -ne $hash) {
    venv\Scripts\python.exe -m pip install -r requirements.txt
    Set-Content $stamp $hash
}
if ($Seed) {
    $ok = Read-Host "This DELETES all data in app.db. Type YES to continue"
    if ($ok -eq "YES") { venv\Scripts\python.exe scripts\seed_data.py } else { Write-Host "Seeding skipped." }
}
$env:FLASK_DEBUG = "1"
Write-Host "Open http://127.0.0.1:8000  (Ctrl+C to stop)"
venv\Scripts\python.exe wsgi.py
