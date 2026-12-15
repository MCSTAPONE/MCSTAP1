$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
$oldPath = $env:Path
try {
    $scripts = Join-Path $PSScriptRoot ".venv-fastapi\Scripts"
    $env:Path = "$scripts;$oldPath"
    if (!(Test-Path "frontend/.next/BUILD_ID")) {
        npm.cmd --prefix frontend run build
        if ($LASTEXITCODE) { throw "Next.js build failed" }
    }
    $backend = Start-Process -FilePath "$scripts\python.exe" -ArgumentList "-m","uvicorn","api.main:app","--host","127.0.0.1","--port","8000" -WindowStyle Hidden -PassThru
    for ($attempt = 0; $attempt -lt 40; $attempt++) {
        if ($backend.HasExited) { throw "FastAPI failed to start. Check port 8000 and Python dependencies." }
        try {
            $health = Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -TimeoutSec 1
            if ($health.framework -eq "OK") { break }
        } catch { Start-Sleep -Milliseconds 250 }
    }
    if ($health.framework -ne "OK") { throw "FastAPI health check failed" }
    Write-Host "Open http://127.0.0.1:3000/dashboard"
    npm.cmd --prefix frontend run start
} finally {
    if ($backend -and !$backend.HasExited) { Stop-Process -InputObject $backend }
    $env:Path = $oldPath
    Pop-Location
}
