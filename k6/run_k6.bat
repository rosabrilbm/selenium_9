@echo off
setlocal

set BASE_URL=http://127.0.0.1:5000

if not "%~1"=="" (
  set SCENARIO=%~1
) else (
  set SCENARIO=load
)

if not exist k6\results (
  mkdir k6\results
)

echo.
echo ============================================================
echo   EJECUCION K6 - PRUEBA DE RENDIMIENTO
echo ============================================================
echo Escenario: %SCENARIO%
echo Base URL : %BASE_URL%
echo.

k6 run --out json=k6/results/%SCENARIO%_result.json -e BASE_URL=%BASE_URL% -e SCENARIO=%SCENARIO% k6/inventory_performance_test.js

if errorlevel 1 (
  echo.
  echo [ERROR] La ejecucion de k6 fallo.
  echo Verifica que:
  echo   1. La app Flask este corriendo en %BASE_URL%
  echo   2. k6 este instalado y disponible en PATH
  exit /b 1
)

echo.
echo [OK] Prueba finalizada.
echo Resultado JSON: k6\results\%SCENARIO%_result.json
echo Resumen JSON  : k6\results\summary.json

endlocal
