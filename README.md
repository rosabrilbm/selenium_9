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

## 🚀 Instalación y Configuración

### Requisitos Previos

1. **Python 3.8 o superior**
   ```bash
   python --version
   ```

2. **Google Chrome** instalado
   - Descargar desde: https://www.google.com/chrome/

3. **ChromeDriver** (se instala automáticamente con webdriver-manager)

### Paso 1: Clonar o Descargar el Proyecto

```bash
cd c:\Users\rabri\Desktop\QA\s9
```

### Paso 2: Crear Entorno Virtual (Recomendado)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

### Paso 3: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- Flask (framework web)
- Selenium (automatización de navegador)
- webdriver-manager (gestión automática de drivers)

## 🎮 Uso del Sistema

### 1. Iniciar la Aplicación Web

```bash
python app.py
```

La aplicación estará disponible en: **http://127.0.0.1:5000**

Verás algo como:
```
============================================================
🚀 SERVIDOR DE INVENTARIO INICIADO
============================================================
📦 Productos en inventario: 3
🌐 URL: http://127.0.0.1:5000
============================================================
```

### 2. Usar la Interfaz Web

Abre tu navegador y ve a `http://127.0.0.1:5000`

**Operaciones disponibles:**

#### ➕ Crear Producto
1. Llena el formulario "Agregar Nuevo Producto"
2. Campos requeridos: Nombre, Cantidad, Precio
3. Campo opcional: Descripción
4. Click en "Agregar Producto"

#### 📖 Ver Productos
- La tabla muestra todos los productos con:
  - ID único
  - Nombre
  - Cantidad disponible
  - Precio
  - Descripción
  - Fecha de creación
  - Botones de acción

#### ✏️ Actualizar Producto
1. Click en el botón "✏️ Editar" del producto
2. El formulario se llena automáticamente
3. Modifica los campos deseados
4. Click en "Actualizar Producto"

#### 🗑️ Eliminar Producto
1. Click en el botón "🗑️ Eliminar" del producto
2. Confirma en el diálogo que aparece
3. El producto se elimina permanentemente

## 🧪 Ejecutar Pruebas Automatizadas

### Opción 1: Pruebas Básicas

```bash
cd tests
python test_inventory.py
```

Esto ejecutará todas las pruebas y mostrará resultados en consola.

### Opción 2: Pruebas con Reporte HTML (Recomendado)

```bash
cd tests
python run_tests_with_report.py
```

Esto:
1. Ejecuta todas las pruebas
2. Genera un reporte HTML detallado
3. Guarda el reporte como `test_report_YYYYMMDD_HHMMSS.html`

**Abrir el reporte:**
- Encuentra el archivo `.html` generado
- Ábrelo en tu navegador
- Verás estadísticas, gráficas y detalles de cada prueba

### Configuración de Pruebas

En `test_inventory.py` puedes ajustar:

```python
class TestInventorySystem(unittest.TestCase):
    BASE_URL = "http://127.0.0.1:5000"  # URL de la aplicación
    IMPLICIT_WAIT = 10  # Espera implícita en segundos
    EXPLICIT_WAIT = 15  # Espera explícita en segundos
```

### Modo Headless (Sin ventana visible)

En `test_inventory.py`, descomenta la línea:

```python
chrome_options.add_argument('--headless')
```

## 📊 Casos de Prueba Detallados

### CASO 1: CREATE - Crear Producto

**Objetivo:** Verificar que se puede crear un nuevo producto correctamente

**Pasos:**
1. Llenar formulario con datos válidos
2. Enviar formulario
3. Verificar mensaje de éxito
4. Verificar producto en tabla

**Datos de Prueba:**
- Nombre: "Producto Test Selenium"
- Cantidad: 25
- Precio: 99.99
- Descripción: "Producto creado por Selenium"

**Verificaciones:**
- ✅ Contador de productos aumenta en 1
- ✅ Producto aparece en la tabla
- ✅ Datos mostrados son correctos

---

### CASO 2: READ - Leer Productos

**Objetivo:** Verificar que los productos se muestran correctamente

**Pasos:**
1. Cargar página principal
2. Verificar tabla de productos visible
3. Verificar estructura de columnas
4. Verificar botones de acción

**Verificaciones:**
- ✅ Tabla de productos existe
- ✅ Productos precargados se muestran
- ✅ Columnas correctas (ID, Nombre, Cantidad, etc.)
- ✅ Botones Editar y Eliminar presentes

---

### CASO 3: UPDATE - Actualizar Producto

**Objetivo:** Verificar que se puede actualizar un producto existente

**Pasos:**
1. Crear producto de prueba
2. Click en botón "Editar"
3. Modificar datos en formulario
4. Enviar actualización
5. Verificar cambios

**Datos de Prueba:**
- Original: "Producto Para Actualizar"
- Actualizado: "Producto ACTUALIZADO"

**Verificaciones:**
- ✅ Formulario entra en modo edición
- ✅ Datos actuales se cargan en formulario
- ✅ Cambios se reflejan en tabla
- ✅ Producto original ya no existe

---

### CASO 4: DELETE - Eliminar Producto

**Objetivo:** Verificar que se puede eliminar un producto correctamente

**Pasos:**
1. Crear producto de prueba
2. Click en botón "Eliminar"
3. Confirmar eliminación
4. Verificar producto eliminado

**Datos de Prueba:**
- Producto: "Producto Para Eliminar"

**Verificaciones:**
- ✅ Diálogo de confirmación aparece
- ✅ Producto desaparece de tabla
- ✅ Contador de productos disminuye
- ✅ No quedan referencias al producto

---

### CASO 5: Validación de Formulario

**Objetivo:** Verificar validaciones del formulario

**Pasos:**
1. Intentar enviar formulario vacío
2. Verificar validación HTML5
3. Verificar restricciones numéricas

**Verificaciones:**
- ✅ Campos requeridos son obligatorios
- ✅ Cantidad mínima es 0
- ✅ Precio mínimo es 0

## 🎨 Tecnologías Utilizadas

### Backend
- **Flask 3.0**: Framework web ligero
- **Python 3.8+**: Lenguaje de programación

### Frontend
- **HTML5**: Estructura y validaciones
- **CSS3**: Estilos y animaciones (gradientes, transiciones)
- **JavaScript (Vanilla)**: Interactividad y AJAX

### Testing
- **Selenium WebDriver 4.16**: Automatización de navegador
- **unittest**: Framework de pruebas de Python
- **WebDriverWait**: Esperas explícitas
- **ChromeDriver**: Driver para Google Chrome

## 🔧 Solución de Problemas

### Error: "ChromeDriver not found"

**Solución:**
```bash
pip install webdriver-manager
```

El proyecto usa `webdriver-manager` que descarga automáticamente el driver correcto.

---

### Error: "Address already in use"

**Causa:** El puerto 5000 ya está en uso

**Solución:**
1. Cambiar puerto en `app.py`:
   ```python
   app.run(debug=True, port=5001)
   ```
2. Actualizar URL en `test_inventory.py`:
   ```python
   BASE_URL = "http://127.0.0.1:5001"
   ```

---

### Error: "Connection refused" en pruebas

**Causa:** La aplicación Flask no está corriendo

**Solución:**
1. En una terminal, ejecuta:
   ```bash
   python app.py
   ```
2. En otra terminal, ejecuta las pruebas:
   ```bash
   cd tests
   python test_inventory.py
   ```

---

### Pruebas muy lentas

**Causa:** Esperas muy largas

**Solución:** Reduce los tiempos de espera en `test_inventory.py`:
```python
IMPLICIT_WAIT = 5   # Reducir de 10 a 5
EXPLICIT_WAIT = 10  # Reducir de 15 a 10
```

---

### Screenshots no se generan

**Causa:** Permisos de escritura

**Solución:**
```bash
# Asegúrate de estar en el directorio tests/
cd tests
python test_inventory.py
```

## 📈 Mejoras Futuras

- [ ] Base de datos persistente (SQLite/PostgreSQL)
- [ ] Autenticación de usuarios
- [ ] API RESTful completa
- [ ] Paginación de productos
- [ ] Búsqueda y filtros
- [ ] Exportar a Excel/PDF
- [ ] Tests de integración con API
- [ ] Tests de rendimiento con Locust
- [ ] CI/CD con GitHub Actions
- [ ] Docker containerization

## 📝 Notas de Desarrollo

### Esperas en Selenium

El proyecto implementa **dos tipos de esperas**:

1. **Espera Implícita** (10 segundos):
   ```python
   self.driver.implicitly_wait(10)
   ```
   - Aplicada globalmente
   - Espera automática para todos los elementos

2. **Espera Explícita** (15 segundos):
   ```python
   WebDriverWait(self.driver, 15).until(
       EC.visibility_of_element_located((By.ID, "element"))
   )
   ```
   - Para elementos específicos
   - Más control y precisión

### Patrones de Diseño Utilizados

- **Page Object Model (simplificado)**: Métodos auxiliares para interactuar con elementos
- **DRY (Don't Repeat Yourself)**: Métodos reutilizables como `fill_product_form()`
- **AAA Pattern**: Arrange, Act, Assert en cada prueba

## 👨‍💻 Autor

Proyecto desarrollado como demostración de:
- Desarrollo web con Flask
- Pruebas automatizadas con Selenium
- Diseño de casos de prueba
- Generación de reportes

## 📄 Licencia

Este proyecto es de código abierto y está disponible para fines educativos.

---

## 🆘 Soporte

Si encuentras algún problema:

1. Verifica que todas las dependencias estén instaladas
2. Asegúrate de que Flask esté corriendo antes de ejecutar pruebas
3. Revisa los logs en consola para más detalles
4. Verifica los screenshots generados en caso de errores

---

**¡Disfruta probando el sistema! 🚀**
