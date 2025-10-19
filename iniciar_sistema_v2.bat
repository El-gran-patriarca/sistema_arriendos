@echo off
echo ============================================
echo   SISTEMA DE GESTION DE ARRIENDOS V2.0
echo ============================================
echo.
echo   NUEVAS FUNCIONALIDADES:
echo   - Mas tipos de inmuebles (Casa, Estudio, Loft, etc.)
echo   - Gestion de contratos con fechas
echo   - Subida de documentos
echo   - Modulo de ventas
echo   - Caracteristicas detalladas del inmueble
echo.
echo ============================================
echo.
echo Iniciando el sistema...
echo Por favor espere unos segundos...
echo.

cd /d "D:\Mama\sistema_arriendos"

timeout /t 2 /nobreak > nul

start "" http://localhost:5000

python app_v2.py

pause
