# 📦 Sistema de Inventario - Pruebas Automatizadas con Selenium

Sistema completo de gestión de inventario con CRUD en memoria, interfaz web y suite completa de pruebas automatizadas con Selenium WebDriver.

## 🎯 Características

### Aplicación Web
- ✅ **CRUD Completo**: Create, Read, Update, Delete
- 💾 **Base de datos en memoria**: Sin necesidad de configuración adicional
- 🎨 **Interfaz**: Diseño responsive con gradientes y animaciones
- 📊 **Estadísticas en tiempo real**: Contador de productos
- ✨ **Validación de formularios**: HTML5 + JavaScript
- 🔔 **Mensajes de retroalimentación**: Confirmaciones visuales

### Suite de Pruebas
- 🧪 **5 Casos de prueba completos**:
  1. CREATE - Crear nuevo producto
  2. READ - Leer productos existentes
  3. UPDATE - Actualizar producto
  4. DELETE - Eliminar producto
  5. VALIDACIÓN - Validación de formularios
- ⏱️ **Esperas implícitas y explícitas**: Manejo robusto de sincronización
- ✔️ **Aserciones detalladas**: Verificación exhaustiva de resultados
- 📸 **Screenshots automáticos**: Capturas en caso de error
- 📊 **Reportes HTML**: Visualización detallada de resultados

## 📁 Estructura del Proyecto

```
s9/
│
├── app.py                          # Aplicación Flask principal
├── requirements.txt                # Dependencias del proyecto
├── README.md                       # Documentación
│
├── templates/
│   └── index.html                  # Interfaz web
│
└── tests/
    ├── __init__.py                 # Paquete de pruebas
    ├── test_inventory.py           # Suite de pruebas Selenium
    └── run_tests_with_report.py    # Generador de reportes HTML
```
