@echo off
REM Construye levantar_geartrace.exe (Windows) con PyInstaller a partir de herramientas\levantar_desarrollo.py.
REM Ejecutar una vez desde la raiz del repositorio, en Windows, con el .venv creado (levantar.bat lo crea).
REM El .exe queda en la raiz del repositorio; no se sube a Git.
setlocal
cd /d "%~dp0.."
if not exist ".venv\Scripts\python.exe" (
    echo Primero ejecute levantar.bat para crear el entorno .venv
    pause
    exit /b 1
)
".venv\Scripts\python.exe" -m pip install "pyinstaller>=6,<7" || goto :error
".venv\Scripts\python.exe" -m PyInstaller --onefile --console --clean --name levantar_geartrace --distpath . --workpath build\pyinstaller --specpath build\pyinstaller herramientas\levantar_desarrollo.py || goto :error
echo.
echo Listo: levantar_geartrace.exe (en la raiz del repositorio)
pause
exit /b 0
:error
echo Fallo la construccion del .exe
pause
exit /b 1
