# Lanzador de la app movil AcademIA (PowerShell)
Set-Location -Path $PSScriptRoot

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] No se encontro Python. Instala Python 3.10+ y agregalo al PATH." -ForegroundColor Red
    exit 1
}

if (-not (Test-Path ".\venv\Scripts\python.exe")) {
    Write-Host "Creando entorno virtual..." -ForegroundColor Cyan
    python -m venv venv
}

& ".\venv\Scripts\python.exe" -m pip install -q --upgrade pip
& ".\venv\Scripts\python.exe" -m pip install -q -r requirements.txt

Start-Process powershell -ArgumentList '-NoProfile', '-Command', "Start-Sleep -Seconds 3; Start-Process 'http://127.0.0.1:8000'"

Write-Host "`n============================================" -ForegroundColor Green
Write-Host " AcademIA listo en http://127.0.0.1:8000" -ForegroundColor Green
Write-Host " Ctrl+C para detener el servidor" -ForegroundColor Green
Write-Host "============================================`n" -ForegroundColor Green

& ".\venv\Scripts\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8000
