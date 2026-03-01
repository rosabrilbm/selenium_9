@echo off
:: Script de instalación y ejecución para Windows
:: Sistema de Inventario - Pruebas con Selenium

echo.
echo ============================================================
echo   SISTEMA DE INVENTARIO - INSTALACION AUTOMATICA
echo ============================================================
echo.

:: Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado
    echo Por favor instala Python 3.8 o superior desde python.org
    pause
    exit /b 1
)

echo [OK] Python detectado
python --version
echo.

:: Instalar dependencias
echo ============================================================
echo   INSTALANDO DEPENDENCIAS
echo ============================================================
echo.

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] Hubo un problema al instalar las dependencias
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   INSTALACION COMPLETADA
echo ============================================================
echo.
echo Dependencias instaladas:
echo   - Flask 3.0
echo   - Selenium 4.16
echo   - webdriver-manager
echo.
echo ============================================================
echo.
echo Para ejecutar el proyecto:
echo.
echo   1. Iniciar aplicacion: python app.py
echo   2. Ejecutar pruebas:   cd tests ^&^& python run_tests_with_report.py
echo.
echo O ejecuta: python start.py
echo.
echo ============================================================
echo.

pause
