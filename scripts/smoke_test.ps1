# Simple smoke test for KD backend
$env:PYTHONIOENCODING = "utf-8"

# Start server in background
Start-Job -ScriptBlock {
  Set-Location "$PSScriptRoot\..\backend"
  .\.venv\Scripts\Activate.ps1
  uvicorn app.main:app --reload
} | Out-Null

Start-Sleep -Seconds 3

# Health
$health = Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method GET
Write-Host "Health:" ($health | ConvertTo-Json)

# Chat
$resp = Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat/message" -Method POST -Body (@{ message = "I had a rough day" } | ConvertTo-Json) -ContentType 'application/json'
Write-Host "Chat:" ($resp | ConvertTo-Json)
