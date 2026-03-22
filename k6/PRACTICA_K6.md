# Práctica de Automatización de Pruebas de Rendimiento con k6

## 1) Objetivo de la práctica

Realizar una prueba automatizada de carga y rendimiento sobre la API del sistema de inventario, utilizando k6 y generando evidencia de ejecución (métricas y archivos de salida).

---

## 2) Configuración del entorno

### Requisitos

- Aplicación Flask del proyecto ejecutándose en: `http://127.0.0.1:5000`
- k6 instalado en el sistema

### Instalar k6 (Windows)

Opción con Winget:

```powershell
winget install k6.k6
```

Opción con Chocolatey:

```powershell
choco install k6
```

Verificar instalación:

```powershell
k6 version
```

---

## 3) Escenarios de prueba definidos

Se implementaron 3 escenarios en `k6/inventory_performance_test.js`:

1. `smoke`
   - 5 usuarios virtuales durante 20 segundos.
   - Valida disponibilidad y checks básicos.

2. `load`
   - 100 usuarios virtuales simultáneos durante 1 minuto.
   - Escenario principal solicitado para medir carga sostenida.

3. `stress`
   - Rampa progresiva hasta 200 usuarios virtuales.
   - Evalúa comportamiento bajo presión.

### Endpoints cubiertos

- `GET /api/products`
- `GET /api/product/{id}`

Flujo de control incluido:

- `setup()`: limpia inventario y crea datos semilla.
- `teardown()`: limpia inventario al finalizar.

---

## 4) Ejecución local de la prueba

### Paso A: iniciar la aplicación

```powershell
python app.py
```

### Paso B: ejecutar k6 (manual)

Escenario de carga (100 VUs):

```powershell
k6 run -e BASE_URL=http://127.0.0.1:5000 -e SCENARIO=load k6/inventory_performance_test.js
```

### Paso C: ejecutar k6 (script batch)

```powershell
k6\run_k6.bat load
```

También puedes usar:

```powershell
k6\run_k6.bat smoke
k6\run_k6.bat stress
```

---

## 5) Personalización de la prueba

Variables disponibles:

- `BASE_URL`: URL base del sistema bajo prueba.
- `SCENARIO`: `smoke`, `load` o `stress`.
- `PAUSE_SECONDS`: pausa entre iteraciones por usuario virtual.

Ejemplo:

```powershell
k6 run -e BASE_URL=http://127.0.0.1:5000 -e SCENARIO=load -e PAUSE_SECONDS=0.5 k6/inventory_performance_test.js
```

Umbrales (thresholds) configurados:

- `http_req_failed < 2%`
- `http_req_duration p(95) < 800ms`
- `get_products_duration p(95) < 600ms`

---

## 6) Integración CI/CD (opcional)

Flujo recomendado:

1. Levantar entorno de pruebas (app/API).
2. Ejecutar `k6 run` en pipeline.
3. Exportar artefactos JSON de resultados.
4. Fallar pipeline cuando thresholds no se cumplan.

Comando típico para pipeline:

```bash
k6 run --out json=k6/results/ci_result.json -e BASE_URL=http://127.0.0.1:5000 -e SCENARIO=load k6/inventory_performance_test.js
```

---

## 7) Análisis de resultados

Métricas clave a revisar en salida de k6:

- `http_reqs`: total de solicitudes.
- `http_req_duration`: latencia general (especialmente p(90), p(95), p(99)).
- `http_req_failed`: tasa de errores.
- `iterations` e `iteration_duration`: rendimiento por ciclo.

Interpretación sugerida:

- Si `p(95)` supera el umbral, existe degradación percibida por usuarios.
- Si sube `http_req_failed`, revisar estabilidad del backend.
- Si `stress` mantiene errores altos, definir límite operativo y plan de escalado.

---

## 8) Generación de informes y gráficos

### Exportación JSON

```powershell
k6 run --out json=k6/results/load_result.json -e BASE_URL=http://127.0.0.1:5000 -e SCENARIO=load k6/inventory_performance_test.js
```

Además, el script genera automáticamente:

- `k6/results/summary.json`

### Visualización de dashboard web (opcional)

```powershell
$env:K6_WEB_DASHBOARD="true"
k6 run -e BASE_URL=http://127.0.0.1:5000 -e SCENARIO=load k6/inventory_performance_test.js
```

---

## 9) Documentación de evidencia

Para la entrega, adjuntar:

1. Script de prueba:
   - `k6/inventory_performance_test.js`
2. Evidencias de salida:
   - `k6/results/load_result.json`
   - `k6/results/summary.json`
3. Documento de resultados:
   - conclusiones de comportamiento por escenario
   - recomendaciones técnicas

Plantilla breve de resultados:

- Fecha y ambiente:
- Escenario ejecutado:
- Total requests:
- Error rate:
- Latencia p(95):
- Cumplimiento de thresholds: Sí/No
- Hallazgos:
- Recomendaciones:

---

## 10) Conclusiones y recomendaciones (guía)

Al finalizar tus ejecuciones, redacta conclusiones en función de:

- Capacidad máxima estable observada.
- Punto donde crece latencia o errores.
- Endpoint más sensible (`/api/products` o `/api/product/{id}`).

Recomendaciones típicas:

- Optimizar consultas y serialización JSON.
- Implementar caché para lecturas frecuentes.
- Afinar workers/concurrencia del servidor de aplicación.
- Incorporar la prueba `load` en CI/CD para prevenir regresiones.
