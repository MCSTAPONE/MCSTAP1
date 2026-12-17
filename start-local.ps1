$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
$oldPath = $env:Path
try {
    $scripts = Join-Path $PSScriptRoot ".venv-fastapi\Scripts"
    $env:Path = "$scripts;$oldPath"
    $build = Get-Item -LiteralPath "frontend/.next/BUILD_ID" -ErrorAction SilentlyContinue
    $sources = @("frontend/app", "frontend/pages", "frontend/lib", "frontend/ui",
                 "frontend/middleware.ts", "frontend/next.config.mjs", "frontend/package-lock.json", "frontend/package.json")
    if (!$build -or (Get-ChildItem -LiteralPath $sources -Recurse -File |
        Where-Object { $_.LastWriteTimeUtc -gt $build.LastWriteTimeUtc } |
        Select-Object -First 1)) {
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
    Write-Host "Open http://127.0.0.1:3000/login"
    npm.cmd --prefix frontend run start
} finally {
    if ($backend -and !$backend.HasExited) { Stop-Process -InputObject $backend }
    $env:Path = $oldPath
    Pop-Location
}
