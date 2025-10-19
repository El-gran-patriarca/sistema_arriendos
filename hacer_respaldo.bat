@echo off
echo ============================================
echo   RESPALDO DE BASE DE DATOS
echo ============================================
echo.

set fecha=%date:~-4%%date:~3,2%%date:~0,2%
set hora=%time:~0,2%%time:~3,2%
set hora=%hora: =0%

set archivo_respaldo=respaldo_%fecha%_%hora%.db

echo Creando respaldo de la base de datos...

if not exist "respaldos" mkdir respaldos

copy "instance\arriendos.db" "respaldos\%archivo_respaldo%"

if %errorlevel% == 0 (
    echo.
    echo ✅ RESPALDO EXITOSO
    echo.
    echo Archivo guardado como: respaldos\%archivo_respaldo%
    echo.
) else (
    echo.
    echo ❌ ERROR AL CREAR RESPALDO
    echo.
)

echo Presione cualquier tecla para cerrar...
pause > nul
