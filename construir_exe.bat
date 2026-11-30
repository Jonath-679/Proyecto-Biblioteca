@echo off
REM ==========================================================
REM  Sistema de Biblioteca - Equipo 4
REM  Genera una version .EXE que NO necesita Python instalado.
REM  Resultado: carpeta dist\Biblioteca  (copia esa carpeta completa)
REM ==========================================================
title Construir ejecutable - Biblioteca
pushd "%~dp0" >nul 2>nul || (
    echo [ERROR] No se pudo acceder a la carpeta del proyecto.
    pause
    exit /b 1
)

set "PY="
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>nul && set "PY=.venv\Scripts\python.exe"
)
if not defined PY if exist "venv\Scripts\python.exe" (
    "venv\Scripts\python.exe" -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>nul && set "PY=venv\Scripts\python.exe"
)
if not defined PY (
    py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>nul && set "PY=py -3"
)
if not defined PY (
    python -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>nul && set "PY=python"
)
if not defined PY (
    echo [ERROR] Se necesita Python 3.9 o superior para construir el ejecutable.
    pause
    popd >nul 2>nul
    exit /b 1
)

echo Instalando herramientas de construccion...
%PY% -c "import sys; sys.exit(0 if sys.prefix != sys.base_prefix else 1)" >nul 2>nul
if not errorlevel 1 (
    %PY% -m pip install -r requirements.txt pyinstaller
) else (
    %PY% -m pip install --user -r requirements.txt pyinstaller
    if errorlevel 1 %PY% -m pip install -r requirements.txt pyinstaller
)

echo.
echo Construyendo ejecutable, puede tardar unos minutos...
%PY% -m PyInstaller --noconfirm --clean --windowed --name Biblioteca main.py
if errorlevel 1 (
    echo [ERROR] Fallo la construccion.
    pause
    popd >nul 2>nul
    exit /b 1
)

REM los datos (base de datos, portadas, sonidos) van junto al .exe
REM para que se puedan modificar y respaldar facilmente
echo Copiando base de datos y recursos...
if exist biblioteca.db copy /Y biblioteca.db dist\Biblioteca\ >nul
xcopy /E /I /Y recursos dist\Biblioteca\recursos >nul

echo.
echo ==========================================================
echo  LISTO. El programa quedo en:  dist\Biblioteca\Biblioteca.exe
echo  Copia la carpeta dist\Biblioteca completa a la otra PC.
echo ==========================================================
pause
popd >nul 2>nul
exit /b 0
