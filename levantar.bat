@echo off
REM Levanta GearTrace en desarrollo (Windows): PostgreSQL local, migraciones, datos de demostracion,
REM API :8000, front :3000 y LED simulado :8100. Ctrl+C detiene todo. Se puede abrir con doble clic.
REM Opciones: --sin-bd --sin-demo --sin-navegador --instalar
setlocal
chcp 65001 >nul
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
) else (
    where py >nul 2>nul && (set "PYTHON=py -3.13") || (set "PYTHON=python")
)
%PYTHON% herramientas\levantar_desarrollo.py %*
if errorlevel 1 pause
endlocal
