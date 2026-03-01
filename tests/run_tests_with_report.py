"""
Generador de Reportes HTML para Pruebas de Selenium
Ejecuta las pruebas y genera un reporte detallado en HTML
"""

import unittest
import sys
import os
from datetime import datetime
from io import StringIO
import json


class WritelnDecorator:
    """Decorator to add writeln() method to StringIO"""
    def __init__(self, stream):
        self.stream = stream
    
    def __getattr__(self, attr):
        if attr == 'writeln':
            return lambda x: self.stream.write(x + '\n')
        return getattr(self.stream, attr)
    
    def write(self, msg):
        self.stream.write(msg)
    
    def flush(self):
        self.stream.flush()


class HTMLTestResult(unittest.TextTestResult):
    """Clase personalizada para capturar resultados de pruebas"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.test_results = []
        self.start_time = None
        self.end_time = None
    
    def startTest(self, test):
        super().startTest(test)
        self.current_test_start = datetime.now()
    
    def addSuccess(self, test):
        super().addSuccess(test)
        duration = (datetime.now() - self.current_test_start).total_seconds()
        self.test_results.append({
            'name': str(test),
            'status': 'success',
            'message': 'Prueba ejecutada exitosamente',
            'duration': duration
        })
    
    def addError(self, test, err):
        super().addError(test, err)
        duration = (datetime.now() - self.current_test_start).total_seconds()
        self.test_results.append({
            'name': str(test),
            'status': 'error',
            'message': self._exc_info_to_string(err, test),
            'duration': duration
        })
    
    def addFailure(self, test, err):
        super().addFailure(test, err)
        duration = (datetime.now() - self.current_test_start).total_seconds()
        self.test_results.append({
            'name': str(test),
            'status': 'failure',
            'message': self._exc_info_to_string(err, test),
            'duration': duration
        })
    
    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.test_results.append({
            'name': str(test),
            'status': 'skipped',
            'message': reason,
            'duration': 0
        })


class HTMLTestRunner:
    """Runner personalizado para generar reportes HTML"""
    
    def __init__(self, output_file='test_report.html', verbosity=2):
        self.output_file = output_file
        self.verbosity = verbosity
    
    def run(self, test):
        """Ejecuta las pruebas y genera el reporte HTML"""
        # Capturar salida de consola
        stream = WritelnDecorator(StringIO())
        
        # Crear resultado personalizado
        result = HTMLTestResult(stream, True, self.verbosity)
        result.start_time = datetime.now()
        
        # Ejecutar pruebas
        test(result)
        
        result.end_time = datetime.now()
        
        # Generar reporte HTML
        self._generate_html_report(result)
        
        # Imprimir salida de consola
        print(stream.getvalue())
        
        return result
    
    def _generate_html_report(self, result):
        """Genera el reporte HTML"""
        
        # Calcular estadísticas
        total_tests = result.testsRun
        successes = len([t for t in result.test_results if t['status'] == 'success'])
        failures = len([t for t in result.test_results if t['status'] == 'failure'])
        errors = len([t for t in result.test_results if t['status'] == 'error'])
        skipped = len([t for t in result.test_results if t['status'] == 'skipped'])
        
        duration = (result.end_time - result.start_time).total_seconds()
        success_rate = (successes / total_tests * 100) if total_tests > 0 else 0
        
        # Generar HTML
        html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de Pruebas - Sistema de Inventario</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        header p {{
            opacity: 0.9;
            font-size: 1.1em;
        }}
        
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        
        .stat-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-left: 5px solid #667eea;
        }}
        
        .stat-card.success {{
            border-left-color: #28a745;
        }}
        
        .stat-card.failure {{
            border-left-color: #dc3545;
        }}
        
        .stat-card.error {{
            border-left-color: #ffc107;
        }}
        
        .stat-card h2 {{
            font-size: 3em;
            margin-bottom: 10px;
            color: #333;
        }}
        
        .stat-card p {{
            color: #666;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .progress-bar {{
            width: 100%;
            height: 30px;
            background: #e9ecef;
            border-radius: 15px;
            overflow: hidden;
            margin: 20px 0;
        }}
        
        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #28a745 0%, #20c997 100%);
            transition: width 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
        }}
        
        .metadata {{
            padding: 30px;
            background: white;
            border-bottom: 2px solid #e9ecef;
        }}
        
        .metadata-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
        }}
        
        .metadata-item {{
            display: flex;
            align-items: center;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 8px;
        }}
        
        .metadata-item strong {{
            color: #667eea;
            margin-right: 10px;
        }}
        
        .tests-section {{
            padding: 30px;
        }}
        
        .tests-section h2 {{
            color: #333;
            margin-bottom: 20px;
            font-size: 1.8em;
        }}
        
        .test-card {{
            background: white;
            border: 2px solid #e9ecef;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 15px;
            transition: transform 0.2s, box-shadow 0.2s;
        }}
        
        .test-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .test-card.success {{
            border-left: 5px solid #28a745;
        }}
        
        .test-card.failure {{
            border-left: 5px solid #dc3545;
        }}
        
        .test-card.error {{
            border-left: 5px solid #ffc107;
        }}
        
        .test-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}
        
        .test-name {{
            font-size: 1.2em;
            font-weight: 600;
            color: #333;
        }}
        
        .test-status {{
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: 600;
            text-transform: uppercase;
        }}
        
        .test-status.success {{
            background: #d4edda;
            color: #155724;
        }}
        
        .test-status.failure {{
            background: #f8d7da;
            color: #721c24;
        }}
        
        .test-status.error {{
            background: #fff3cd;
            color: #856404;
        }}
        
        .test-duration {{
            color: #666;
            font-size: 0.9em;
            margin-top: 5px;
        }}
        
        .test-message {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
            font-family: monospace;
            font-size: 0.9em;
            white-space: pre-wrap;
            max-height: 200px;
            overflow-y: auto;
        }}
        
        footer {{
            background: #2c3e50;
            color: white;
            padding: 20px;
            text-align: center;
        }}
        
        .emoji {{
            font-size: 1.5em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📊 Reporte de Pruebas Automatizadas</h1>
            <p>Sistema de Inventario - Selenium WebDriver</p>
        </header>
        
        <div class="summary">
            <div class="stat-card">
                <h2>{total_tests}</h2>
                <p>Total de Pruebas</p>
            </div>
            
            <div class="stat-card success">
                <h2>{successes}</h2>
                <p>✅ Exitosas</p>
            </div>
            
            <div class="stat-card failure">
                <h2>{failures}</h2>
                <p>❌ Fallidas</p>
            </div>
            
            <div class="stat-card error">
                <h2>{errors}</h2>
                <p>⚠️ Errores</p>
            </div>
            
            <div class="stat-card">
                <h2>{duration:.2f}s</h2>
                <p>⏱️ Duración Total</p>
            </div>
            
            <div class="stat-card success">
                <h2>{success_rate:.1f}%</h2>
                <p>📈 Tasa de Éxito</p>
            </div>
        </div>
        
        <div class="metadata">
            <div class="progress-bar">
                <div class="progress-fill" style="width: {success_rate}%;">
                    {success_rate:.1f}% Completado
                </div>
            </div>
            
            <div class="metadata-grid">
                <div class="metadata-item">
                    <strong>📅 Fecha:</strong>
                    <span>{result.start_time.strftime('%Y-%m-%d')}</span>
                </div>
                <div class="metadata-item">
                    <strong>🕐 Hora Inicio:</strong>
                    <span>{result.start_time.strftime('%H:%M:%S')}</span>
                </div>
                <div class="metadata-item">
                    <strong>🕑 Hora Fin:</strong>
                    <span>{result.end_time.strftime('%H:%M:%S')}</span>
                </div>
                <div class="metadata-item">
                    <strong>🔧 Framework:</strong>
                    <span>Selenium WebDriver + unittest</span>
                </div>
            </div>
        </div>
        
        <div class="tests-section">
            <h2>📋 Detalle de Pruebas</h2>
"""
        
        # Agregar cada prueba al reporte
        for test_result in result.test_results:
            status_class = test_result['status']
            status_emoji = {
                'success': '✅',
                'failure': '❌',
                'error': '⚠️',
                'skipped': '⏭️'
            }.get(status_class, '❓')
            
            # Limpiar nombre de la prueba
            test_name = test_result['name'].split()[0].split('.')[-1]
            test_name = test_name.replace('test_', '').replace('_', ' ').title()
            
            html_content += f"""
            <div class="test-card {status_class}">
                <div class="test-header">
                    <div class="test-name">{status_emoji} {test_name}</div>
                    <div class="test-status {status_class}">{status_class}</div>
                </div>
                <div class="test-duration">⏱️ Duración: {test_result['duration']:.3f} segundos</div>
"""
            
            if test_result['status'] != 'success':
                html_content += f"""
                <div class="test-message">{test_result['message']}</div>
"""
            
            html_content += """
            </div>
"""
        
        # Cerrar HTML
        html_content += """
        </div>
        
        <footer>
            <p>🤖 Reporte generado automáticamente por Selenium Test Runner</p>
            <p style="margin-top: 10px; opacity: 0.8; font-size: 0.9em;">
                Sistema de Inventario © 2026
            </p>
        </footer>
    </div>
</body>
</html>
"""
        
        # Escribir archivo
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n{'='*70}")
        print(f"📄 Reporte HTML generado: {self.output_file}")
        print(f"{'='*70}")


if __name__ == '__main__':
    # Importar las pruebas
    from test_inventory import suite
    
    # Crear runner con generación de reportes
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f'test_report_{timestamp}.html'
    
    runner = HTMLTestRunner(output_file=output_file, verbosity=2)
    
    # Ejecutar pruebas
    print("\n" + "="*70)
    print("🧪 EJECUTANDO PRUEBAS CON GENERACIÓN DE REPORTES")
    print("="*70)
    
    result = runner.run(suite())
    
    # Mostrar resumen
    print("\n" + "="*70)
    print("📊 RESUMEN FINAL")
    print("="*70)
    print(f"✅ Pruebas exitosas: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Pruebas fallidas: {len(result.failures)}")
    print(f"⚠️  Errores: {len(result.errors)}")
    print(f"📄 Reporte guardado en: {output_file}")
    print("="*70)
    
    # Salir con código apropiado
    sys.exit(0 if result.wasSuccessful() else 1)
