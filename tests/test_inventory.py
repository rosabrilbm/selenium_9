"""
Test Suite para Sistema de Inventario
Pruebas automatizadas con Selenium WebDriver

Casos de Prueba:
1. CREATE - Crear nuevo producto
2. READ - Leer/Verificar productos existentes
3. UPDATE - Actualizar producto existente
4. DELETE - Eliminar producto
"""

import unittest
import time
import sys
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import json


class TestInventorySystem(unittest.TestCase):
    """Clase principal de pruebas para el sistema de inventario"""
    
    # Configuración de URLs y tiempos de espera
    BASE_URL = "http://127.0.0.1:5000"
    IMPLICIT_WAIT = 10  # segundos
    EXPLICIT_WAIT = 15  # segundos
    
    @classmethod
    def setUpClass(cls):
        """
        Configuración inicial antes de todas las pruebas
        - Inicializa el WebDriver
        - Configura opciones del navegador
        """
        print("\n" + "="*70)
        print("🚀 INICIANDO SUITE DE PRUEBAS - SISTEMA DE INVENTARIO")
        print("="*70)
        
        # Configurar opciones de Chrome
        chrome_options = Options()
        # chrome_options.add_argument('--headless')  # Descomentar para modo headless
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--disable-gpu')
        
        try:
            # Inicializar el driver
            cls.driver = webdriver.Chrome(options=chrome_options)
            cls.driver.implicitly_wait(cls.IMPLICIT_WAIT)
            
            # Inicializar WebDriverWait para esperas explícitas
            cls.wait = WebDriverWait(cls.driver, cls.EXPLICIT_WAIT)
            
            print(f"✅ WebDriver inicializado correctamente")
            print(f"⏱️  Espera implícita: {cls.IMPLICIT_WAIT}s")
            print(f"⏱️  Espera explícita: {cls.EXPLICIT_WAIT}s")
            print(f"🌐 URL Base: {cls.BASE_URL}")
            
        except Exception as e:
            print(f"❌ Error al inicializar WebDriver: {e}")
            print("💡 Asegúrate de tener ChromeDriver instalado")
            sys.exit(1)
    
    @classmethod
    def tearDownClass(cls):
        """
        Limpieza después de todas las pruebas
        - Cierra el navegador
        """
        if cls.driver:
            cls.driver.quit()
            print("\n✅ WebDriver cerrado correctamente")
            print("="*70)
    
    def setUp(self):
        """
        Configuración antes de cada prueba
        - Navega a la página principal
        - Limpia el inventario
        """
        print(f"\n▶️  Ejecutando: {self._testMethodName}")
        print("-" * 70)
        
        # Navegar a la página principal
        self.driver.get(self.BASE_URL)
        
        # Esperar a que la página cargue completamente
        self.wait_for_page_load()
        
        time.sleep(0.5)  # Pequeña pausa para estabilidad
    
    def tearDown(self):
        """
        Limpieza después de cada prueba
        """
        # Tomar screenshot si la prueba falla
        if self._outcome.errors and len(self._outcome.errors[-1][1]) > 0:
            screenshot_name = f"error_{self._testMethodName}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            self.driver.save_screenshot(screenshot_name)
            print(f"📸 Screenshot guardado: {screenshot_name}")
    
    # ==================== MÉTODOS AUXILIARES ====================
    
    def wait_for_page_load(self):
        """Espera a que la página cargue completamente"""
        try:
            self.wait.until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            print("✓ Página cargada")
        except TimeoutException:
            print("⚠️  Timeout esperando carga de página")
    
    def wait_for_element(self, by, value, timeout=None):
        """
        Espera explícita para que un elemento sea visible
        
        Args:
            by: Tipo de selector (By.ID, By.NAME, etc.)
            value: Valor del selector
            timeout: Tiempo máximo de espera (opcional)
        
        Returns:
            WebElement encontrado
        """
        wait_time = timeout if timeout else self.EXPLICIT_WAIT
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.visibility_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            print(f"⚠️  Timeout esperando elemento: {value}")
            raise
    
    def wait_for_clickable(self, by, value, timeout=None):
        """
        Espera explícita para que un elemento sea clickeable
        
        Args:
            by: Tipo de selector
            value: Valor del selector
            timeout: Tiempo máximo de espera (opcional)
        
        Returns:
            WebElement clickeable
        """
        wait_time = timeout if timeout else self.EXPLICIT_WAIT
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.element_to_be_clickable((by, value))
            )
            return element
        except TimeoutException:
            print(f"⚠️  Timeout esperando elemento clickeable: {value}")
            raise
    
    def fill_product_form(self, name, quantity, price, description=""):
        """
        Llena el formulario de producto
        
        Args:
            name: Nombre del producto
            quantity: Cantidad
            price: Precio
            description: Descripción (opcional)
        """
        # Esperar y llenar campo de nombre
        name_input = self.wait_for_element(By.ID, "name")
        name_input.clear()
        name_input.send_keys(name)
        print(f"  📝 Nombre: {name}")
        
        # Llenar cantidad
        quantity_input = self.driver.find_element(By.ID, "quantity")
        quantity_input.clear()
        quantity_input.send_keys(str(quantity))
        print(f"  📦 Cantidad: {quantity}")
        
        # Llenar precio
        price_input = self.driver.find_element(By.ID, "price")
        price_input.clear()
        price_input.send_keys(str(price))
        print(f"  💰 Precio: ${price}")
        
        # Llenar descripción si se proporciona
        if description:
            desc_input = self.driver.find_element(By.ID, "description")
            desc_input.clear()
            desc_input.send_keys(description)
            print(f"  📄 Descripción: {description}")
    
    def submit_form(self):
        """Envía el formulario y espera la confirmación"""
        submit_btn = self.wait_for_clickable(By.ID, "submit-btn")
        submit_btn.click()
        print("  ✓ Formulario enviado")
        
        # Esperar mensaje de éxito
        time.sleep(1)  # Pequeña pausa para que aparezca el mensaje
    
    def get_product_count(self):
        """
        Obtiene el número de productos en la tabla
        
        Returns:
            int: Número de productos
        """
        try:
            rows = self.driver.find_elements(By.CSS_SELECTOR, "#products-body tr")
            count = len(rows)
            print(f"  📊 Productos en tabla: {count}")
            return count
        except NoSuchElementException:
            print("  📊 Productos en tabla: 0 (tabla vacía)")
            return 0
    
    def find_product_row(self, product_name):
        """
        Encuentra una fila de producto por nombre
        
        Args:
            product_name: Nombre del producto a buscar
        
        Returns:
            WebElement: Fila del producto o None si no se encuentra
        """
        try:
            rows = self.driver.find_elements(By.CSS_SELECTOR, "#products-body tr")
            for row in rows:
                cells = row.find_elements(By.TAG_NAME, "td")
                if cells and product_name.lower() in cells[1].text.lower():
                    print(f"  ✓ Producto encontrado: {product_name}")
                    return row
            print(f"  ✗ Producto no encontrado: {product_name}")
            return None
        except Exception as e:
            print(f"  ⚠️  Error buscando producto: {e}")
            return None
    
    # ==================== CASOS DE PRUEBA ====================
    
    def test_01_create_product(self):
        """
        CASO DE PRUEBA 1: CREATE - Crear Nuevo Producto
        
        Objetivo:
            Verificar que se puede crear un nuevo producto correctamente
        
        Condiciones Previas:
            - La aplicación está corriendo
            - El navegador está abierto en la página principal
        
        Pasos:
            1. Llenar el formulario con datos válidos
            2. Hacer clic en "Agregar Producto"
            3. Verificar que aparece mensaje de éxito
            4. Verificar que el producto aparece en la tabla
        
        Datos de Entrada:
            - Nombre: "Producto Test Selenium"
            - Cantidad: 25
            - Precio: 99.99
            - Descripción: "Producto creado por Selenium"
        
        Resultados Esperados:
            - Mensaje de éxito visible
            - Producto aparece en la tabla
            - Datos del producto son correctos
        """
        print("\n📋 CASO DE PRUEBA 1: CREATE - Crear Nuevo Producto")
        print("-" * 70)
        
        # Datos de prueba
        test_product = {
            "name": "Producto Test Selenium",
            "quantity": 25,
            "price": 99.99,
            "description": "Producto creado por Selenium"
        }
        
        # Paso 1: Contar productos iniciales
        initial_count = self.get_product_count()
        print(f"Productos iniciales: {initial_count}")
        
        # Paso 2: Llenar formulario
        print("\n▸ Llenando formulario...")
        self.fill_product_form(
            test_product["name"],
            test_product["quantity"],
            test_product["price"],
            test_product["description"]
        )
        
        # Paso 3: Enviar formulario
        print("\n▸ Enviando formulario...")
        self.submit_form()
        
        # Paso 4: Esperar a que se recargue la página
        time.sleep(2)
        
        # Paso 5: Verificar que el producto fue creado
        print("\n▸ Verificando resultado...")
        new_count = self.get_product_count()
        
        # Aserción: Debe haber un producto más
        self.assertEqual(
            new_count, 
            initial_count + 1,
            f"❌ Error: Se esperaban {initial_count + 1} productos, pero hay {new_count}"
        )
        print(f"✅ ASERCIÓN 1 PASADA: Producto creado correctamente")
        
        # Aserción: El producto debe aparecer en la tabla
        product_row = self.find_product_row(test_product["name"])
        self.assertIsNotNone(
            product_row,
            f"❌ Error: Producto '{test_product['name']}' no encontrado en la tabla"
        )
        print(f"✅ ASERCIÓN 2 PASADA: Producto visible en la tabla")
        
        # Aserción: Verificar los datos del producto
        if product_row:
            cells = product_row.find_elements(By.TAG_NAME, "td")
            self.assertIn(test_product["name"], cells[1].text)
            self.assertEqual(str(test_product["quantity"]), cells[2].text)
            print(f"✅ ASERCIÓN 3 PASADA: Datos del producto correctos")
        
        print("\n✅ PRUEBA COMPLETADA EXITOSAMENTE")
    
    def test_02_read_products(self):
        """
        CASO DE PRUEBA 2: READ - Leer Productos Existentes
        
        Objetivo:
            Verificar que los productos se muestran correctamente en la tabla
        
        Condiciones Previas:
            - La aplicación tiene productos precargados
        
        Pasos:
            1. Navegar a la página principal
            2. Verificar que la tabla de productos es visible
            3. Verificar que hay productos en la tabla
            4. Verificar estructura de la tabla (columnas)
        
        Resultados Esperados:
            - Tabla de productos visible
            - Productos mostrados con todos sus campos
            - Columnas correctas (ID, Nombre, Cantidad, Precio, etc.)
        """
        print("\n📋 CASO DE PRUEBA 2: READ - Leer Productos Existentes")
        print("-" * 70)
        
        # Paso 1: Verificar que la tabla existe
        print("\n▸ Verificando existencia de tabla...")
        try:
            table = self.wait_for_element(By.ID, "products-table", timeout=5)
            self.assertIsNotNone(table, "❌ Error: Tabla de productos no encontrada")
            print("✅ ASERCIÓN 1 PASADA: Tabla de productos visible")
        except TimeoutException:
            # Si no hay tabla, verificar si hay mensaje de inventario vacío
            try:
                empty_state = self.driver.find_element(By.CLASS_NAME, "empty-state")
                print("ℹ️  Inventario vacío (esperado en primera ejecución)")
                return
            except NoSuchElementException:
                self.fail("❌ Error: No se encuentra ni tabla ni mensaje de vacío")
        
        # Paso 2: Verificar que hay productos
        print("\n▸ Verificando productos...")
        product_count = self.get_product_count()
        self.assertGreater(
            product_count, 
            0, 
            "❌ Error: No hay productos en la tabla"
        )
        print(f"✅ ASERCIÓN 2 PASADA: Se encontraron {product_count} productos")
        
        # Paso 3: Verificar estructura de la tabla (encabezados)
        print("\n▸ Verificando estructura de tabla...")
        expected_headers = ["ID", "Nombre", "Cantidad", "Precio", "Descripción", "Fecha Creación", "Acciones"]
        headers = self.driver.find_elements(By.CSS_SELECTOR, "thead th")
        header_texts = [h.text for h in headers]
        
        for expected_header in expected_headers:
            self.assertIn(
                expected_header,
                header_texts,
                f"❌ Error: Columna '{expected_header}' no encontrada"
            )
        print("✅ ASERCIÓN 3 PASADA: Estructura de tabla correcta")
        
        # Paso 4: Verificar que cada fila tiene botones de acción
        print("\n▸ Verificando botones de acción...")
        rows = self.driver.find_elements(By.CSS_SELECTOR, "#products-body tr")
        for i, row in enumerate(rows[:3]):  # Verificar primeras 3 filas
            edit_btn = row.find_elements(By.CLASS_NAME, "btn-edit")
            delete_btn = row.find_elements(By.CLASS_NAME, "btn-delete")
            
            self.assertTrue(
                len(edit_btn) > 0 and len(delete_btn) > 0,
                f"❌ Error: Fila {i+1} no tiene botones de acción"
            )
        print("✅ ASERCIÓN 4 PASADA: Botones de acción presentes")
        
        print("\n✅ PRUEBA COMPLETADA EXITOSAMENTE")
    
    def test_03_update_product(self):
        """
        CASO DE PRUEBA 3: UPDATE - Actualizar Producto Existente
        
        Objetivo:
            Verificar que se puede actualizar un producto correctamente
        
        Condiciones Previas:
            - Existe al menos un producto en el inventario
        
        Pasos:
            1. Crear un producto de prueba
            2. Hacer clic en "Editar"
            3. Modificar los datos del formulario
            4. Hacer clic en "Actualizar Producto"
            5. Verificar que los cambios se reflejan
        
        Datos de Entrada:
            - Producto Original: "Producto Para Actualizar"
            - Producto Actualizado: "Producto ACTUALIZADO"
        
        Resultados Esperados:
            - Formulario se llena con datos actuales
            - Datos actualizados aparecen en la tabla
            - Mensaje de éxito
        """
        print("\n📋 CASO DE PRUEBA 3: UPDATE - Actualizar Producto")
        print("-" * 70)
        
        # Paso 1: Crear un producto para actualizar
        print("\n▸ Creando producto inicial...")
        original_data = {
            "name": "Producto Para Actualizar",
            "quantity": 10,
            "price": 50.00,
            "description": "Versión original"
        }
        
        self.fill_product_form(
            original_data["name"],
            original_data["quantity"],
            original_data["price"],
            original_data["description"]
        )
        self.submit_form()
        time.sleep(2)
        
        # Paso 2: Encontrar el producto y hacer clic en editar
        print("\n▸ Buscando y editando producto...")
        product_row = self.find_product_row(original_data["name"])
        self.assertIsNotNone(product_row, "❌ Error: Producto no encontrado")
        
        edit_button = product_row.find_element(By.CLASS_NAME, "btn-edit")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", edit_button)
        time.sleep(0.5)
        edit_button.click()
        print("  ✓ Botón editar clickeado")
        
        # Paso 3: Esperar a que el formulario se llene
        time.sleep(1)
        
        # Paso 4: Verificar que el formulario está en modo edición
        form_title = self.driver.find_element(By.ID, "form-title")
        self.assertIn("Editar", form_title.text, "❌ Error: Formulario no en modo edición")
        print("✅ ASERCIÓN 1 PASADA: Formulario en modo edición")
        
        # Paso 5: Actualizar los datos
        print("\n▸ Actualizando datos...")
        updated_data = {
            "name": "Producto ACTUALIZADO",
            "quantity": 20,
            "price": 75.50,
            "description": "Versión actualizada por Selenium"
        }
        
        self.fill_product_form(
            updated_data["name"],
            updated_data["quantity"],
            updated_data["price"],
            updated_data["description"]
        )
        
        # Paso 6: Enviar actualización
        submit_btn = self.driver.find_element(By.ID, "submit-btn")
        self.assertIn("Actualizar", submit_btn.text, "❌ Error: Botón no dice 'Actualizar'")
        submit_btn.click()
        print("  ✓ Actualización enviada")
        
        time.sleep(2)
        
        # Paso 7: Verificar que los cambios se aplicaron
        print("\n▸ Verificando cambios...")
        updated_row = self.find_product_row(updated_data["name"])
        self.assertIsNotNone(
            updated_row,
            f"❌ Error: Producto actualizado '{updated_data['name']}' no encontrado"
        )
        print("✅ ASERCIÓN 2 PASADA: Producto actualizado encontrado")
        
        # Verificar que el producto original ya no existe
        original_row = self.find_product_row(original_data["name"])
        self.assertIsNone(
            original_row,
            f"❌ Error: Producto original '{original_data['name']}' todavía existe"
        )
        print("✅ ASERCIÓN 3 PASADA: Nombre actualizado correctamente")
        
        # Verificar los nuevos datos
        if updated_row:
            cells = updated_row.find_elements(By.TAG_NAME, "td")
            self.assertEqual(str(updated_data["quantity"]), cells[2].text)
            print("✅ ASERCIÓN 4 PASADA: Cantidad actualizada correctamente")
        
        print("\n✅ PRUEBA COMPLETADA EXITOSAMENTE")
    
    def test_04_delete_product(self):
        """
        CASO DE PRUEBA 4: DELETE - Eliminar Producto
        
        Objetivo:
            Verificar que se puede eliminar un producto correctamente
        
        Condiciones Previas:
            - Existe al menos un producto en el inventario
        
        Pasos:
            1. Crear un producto de prueba
            2. Contar productos iniciales
            3. Hacer clic en "Eliminar"
            4. Confirmar la eliminación en el diálogo
            5. Verificar que el producto ya no existe
            6. Verificar que el contador disminuyó
        
        Datos de Entrada:
            - Producto: "Producto Para Eliminar"
        
        Resultados Esperados:
            - Diálogo de confirmación aparece
            - Producto eliminado de la tabla
            - Contador de productos disminuye
            - Mensaje de éxito
        """
        print("\n📋 CASO DE PRUEBA 4: DELETE - Eliminar Producto")
        print("-" * 70)
        
        # Paso 1: Crear un producto para eliminar
        print("\n▸ Creando producto para eliminar...")
        test_product = {
            "name": "Producto Para Eliminar",
            "quantity": 5,
            "price": 25.00,
            "description": "Este producto será eliminado"
        }
        
        self.fill_product_form(
            test_product["name"],
            test_product["quantity"],
            test_product["price"],
            test_product["description"]
        )
        self.submit_form()
        time.sleep(2)
        
        # Paso 2: Contar productos antes de eliminar
        initial_count = self.get_product_count()
        print(f"Productos antes de eliminar: {initial_count}")
        
        # Paso 3: Encontrar el producto y hacer clic en eliminar
        print("\n▸ Buscando producto para eliminar...")
        product_row = self.find_product_row(test_product["name"])
        self.assertIsNotNone(
            product_row,
            f"❌ Error: Producto '{test_product['name']}' no encontrado"
        )
        print("✅ ASERCIÓN 1 PASADA: Producto encontrado")
        
        # Paso 4: Hacer clic en el botón eliminar
        print("\n▸ Eliminando producto...")
        delete_button = product_row.find_element(By.CLASS_NAME, "btn-delete")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", delete_button)
        time.sleep(0.5)
        delete_button.click()
        print("  ✓ Botón eliminar clickeado")
        
        # Paso 5: Manejar el diálogo de confirmación
        time.sleep(0.5)
        try:
            alert = self.driver.switch_to.alert
            alert_text = alert.text
            print(f"  ✓ Diálogo de confirmación: '{alert_text}'")
            self.assertIn("seguro", alert_text.lower(), "❌ Error: Texto de confirmación incorrecto")
            alert.accept()
            print("  ✓ Confirmación aceptada")
            print("✅ ASERCIÓN 2 PASADA: Diálogo de confirmación correcto")
        except Exception as e:
            self.fail(f"❌ Error: No se pudo manejar el diálogo de confirmación: {e}")
        
        # Paso 6: Esperar a que se recargue
        time.sleep(2)
        
        # Paso 7: Verificar que el producto fue eliminado
        print("\n▸ Verificando eliminación...")
        final_count = self.get_product_count()
        
        # Aserción: Debe haber un producto menos
        self.assertEqual(
            final_count,
            initial_count - 1,
            f"❌ Error: Se esperaban {initial_count - 1} productos, pero hay {final_count}"
        )
        print(f"✅ ASERCIÓN 3 PASADA: Contador decrementado correctamente")
        
        # Aserción: El producto no debe existir en la tabla
        deleted_row = self.find_product_row(test_product["name"])
        self.assertIsNone(
            deleted_row,
            f"❌ Error: Producto '{test_product['name']}' todavía existe después de eliminar"
        )
        print("✅ ASERCIÓN 4 PASADA: Producto eliminado de la tabla")
        
        print("\n✅ PRUEBA COMPLETADA EXITOSAMENTE")
    
    def test_05_form_validation(self):
        """
        CASO DE PRUEBA 5: Validación de Formulario
        
        Objetivo:
            Verificar que el formulario valida los datos correctamente
        
        Pasos:
            1. Intentar enviar formulario vacío
            2. Verificar validación HTML5
            3. Intentar con valores negativos
        
        Resultados Esperados:
            - No se puede enviar formulario vacío
            - Campos requeridos son validados
            - Valores numéricos son validados
        """
        print("\n📋 CASO DE PRUEBA 5: Validación de Formulario")
        print("-" * 70)
        
        # Paso 1: Intentar enviar formulario vacío
        print("\n▸ Probando envío de formulario vacío...")
        submit_btn = self.driver.find_element(By.ID, "submit-btn")
        submit_btn.click()
        
        # Verificar que el nombre es requerido
        name_input = self.driver.find_element(By.ID, "name")
        is_valid = self.driver.execute_script("return arguments[0].checkValidity();", name_input)
        self.assertFalse(is_valid, "❌ Error: Campo nombre debería ser inválido si está vacío")
        print("✅ ASERCIÓN 1 PASADA: Validación de campo requerido funciona")
        
        # Paso 2: Probar valores negativos en cantidad
        print("\n▸ Probando valores negativos...")
        quantity_input = self.driver.find_element(By.ID, "quantity")
        min_value = quantity_input.get_attribute("min")
        self.assertEqual(min_value, "0", "❌ Error: Cantidad debería tener mínimo 0")
        print("✅ ASERCIÓN 2 PASADA: Validación de cantidad mínima configurada")
        
        # Paso 3: Probar valores negativos en precio
        price_input = self.driver.find_element(By.ID, "price")
        min_price = price_input.get_attribute("min")
        self.assertEqual(min_price, "0", "❌ Error: Precio debería tener mínimo 0")
        print("✅ ASERCIÓN 3 PASADA: Validación de precio mínimo configurada")
        
        print("\n✅ PRUEBA COMPLETADA EXITOSAMENTE")


def suite():
    """Crea una suite de pruebas"""
    test_suite = unittest.TestSuite()
    test_suite.addTest(unittest.makeSuite(TestInventorySystem))
    return test_suite


if __name__ == '__main__':
    # Configurar el runner de pruebas
    runner = unittest.TextTestRunner(verbosity=2)
    
    # Ejecutar las pruebas
    print("\n" + "="*70)
    print("🧪 SELENIUM TEST SUITE - SISTEMA DE INVENTARIO")
    print("="*70)
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    # Ejecutar suite de pruebas
    result = runner.run(suite())
    
    # Resumen final
    print("\n" + "="*70)
    print("📊 RESUMEN DE EJECUCIÓN")
    print("="*70)
    print(f"✅ Pruebas ejecutadas: {result.testsRun}")
    print(f"✅ Pruebas exitosas: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Pruebas fallidas: {len(result.failures)}")
    print(f"⚠️  Errores: {len(result.errors)}")
    print("="*70)
    
    # Salir con código apropiado
    sys.exit(0 if result.wasSuccessful() else 1)
