@echo off
title AcademIA - App movil MVP
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo.
  echo [ERROR] No se encontro Python. Instala Python 3.10+ desde python.org
  echo         y marcado "Add Python to PATH" durante la instalacion.
  echo.
  pause
  exit /b 1
)

if not exist "venv\Scripts\python.exe" (
  echo Creando entorno virtual...
  python -m venv venv
)

call "venv\Scripts\activate.bat"

echo Instalando dependencias...
python -m pip install -q --upgrade pip
python -m pip install -q -r requirements.txt

start "" powershell -NoProfile -Command "Start-Sleep -Seconds 3; Start-Process 'http://127.0.0.1:8000'"

echo.
echo  ============================================
echo   AcademIA listo en http://127.0.0.1:8000
echo   Cierra esta ventana para detener el servidor
echo  ============================================
echo.

python -m uvicorn main:app --host 127.0.0.1 --port 8000
pause
