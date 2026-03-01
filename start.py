"""
Script de Inicio Rápido - Sistema de Inventario
Ejecuta la aplicación web y las pruebas automatizadas
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def print_banner():
    """Muestra el banner de inicio"""
    print("\n" + "="*70)
    print("🚀 SISTEMA DE INVENTARIO - INICIO RÁPIDO")
    print("="*70)

def check_dependencies():
    """Verifica que las dependencias estén instaladas"""
    print("\n📦 Verificando dependencias...")
    
    try:
        import flask
        print("  ✅ Flask instalado")
    except ImportError:
        print("  ❌ Flask no instalado")
        return False
    
    try:
        import selenium
        print("  ✅ Selenium instalado")
    except ImportError:
        print("  ❌ Selenium no instalado")
        return False
    
    return True

def install_dependencies():
    """Instala las dependencias del proyecto"""
    print("\n📥 Instalando dependencias...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error al instalar dependencias")
        return False

def start_app():
    """Inicia la aplicación Flask"""
    print("\n🌐 Iniciando aplicación web...")
    print("📌 URL: http://127.0.0.1:5000")
    print("💡 Presiona Ctrl+C para detener el servidor\n")
    
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n\n⛔ Servidor detenido")

def run_tests():
    """Ejecuta las pruebas automatizadas"""
    print("\n🧪 Ejecutando pruebas automatizadas...")
    print("⚠️  Asegúrate de que la aplicación esté corriendo en otra terminal\n")
    
    input("Presiona Enter cuando la aplicación esté corriendo, o Ctrl+C para cancelar...")
    
    os.chdir("tests")
    try:
        subprocess.run([sys.executable, "run_tests_with_report.py"])
    except KeyboardInterrupt:
        print("\n\n⛔ Pruebas canceladas")
    finally:
        os.chdir("..")

def main_menu():
    """Muestra el menú principal"""
    while True:
        print("\n" + "="*70)
        print("📋 MENÚ PRINCIPAL")
        print("="*70)
        print("1. ✅ Verificar e instalar dependencias")
        print("2. 🌐 Iniciar aplicación web")
        print("3. 🧪 Ejecutar pruebas automatizadas")
        print("4. 📖 Ver documentación (README.md)")
        print("5. ❌ Salir")
        print("="*70)
        
        choice = input("\n➤ Selecciona una opción (1-5): ").strip()
        
        if choice == '1':
            if not check_dependencies():
                print("\n❌ Faltan dependencias. ¿Deseas instalarlas? (s/n): ", end="")
                if input().lower() == 's':
                    install_dependencies()
            else:
                print("\n✅ Todas las dependencias están instaladas")
        
        elif choice == '2':
            start_app()
        
        elif choice == '3':
            run_tests()
        
        elif choice == '4':
            if os.path.exists("README.md"):
                print("\n📖 Abriendo README.md...")
                if sys.platform == 'win32':
                    os.startfile("README.md")
                else:
                    subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", "README.md"])
            else:
                print("\n❌ README.md no encontrado")
        
        elif choice == '5':
            print("\n👋 ¡Hasta luego!")
            sys.exit(0)
        
        else:
            print("\n❌ Opción inválida. Por favor selecciona 1-5.")

if __name__ == '__main__':
    print_banner()
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("app.py"):
        print("\n❌ Error: No se encuentra app.py")
        print("💡 Asegúrate de ejecutar este script desde el directorio del proyecto")
        sys.exit(1)
    
    main_menu()
