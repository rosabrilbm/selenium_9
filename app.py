"""
Aplicación Web de Inventario - CRUD en Memoria
Sistema simple de gestión de inventario con Flask
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Base de datos en memoria
inventory = {}
next_id = 1


class Product:
    """Clase para representar un producto en el inventario"""
    def __init__(self, id, name, quantity, price, description=""):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.description = description
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'quantity': self.quantity,
            'price': self.price,
            'description': self.description,
            'created_at': self.created_at
        }


@app.route('/')
def index():
    """Página principal - Muestra el inventario"""
    return render_template('index.html', products=inventory.values())


@app.route('/api/products', methods=['GET'])
def get_products():
    """API: Obtener todos los productos (READ)"""
    products_list = [p.to_dict() for p in inventory.values()]
    return jsonify({'products': products_list, 'count': len(products_list)})


@app.route('/api/product/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """API: Obtener un producto específico (READ)"""
    product = inventory.get(product_id)
    if product:
        return jsonify({'success': True, 'product': product.to_dict()})
    return jsonify({'success': False, 'message': 'Producto no encontrado'}), 404


@app.route('/api/product', methods=['POST'])
def create_product():
    """API: Crear un nuevo producto (CREATE)"""
    global next_id
    
    data = request.form if request.form else request.get_json()
    
    try:
        name = data.get('name', '').strip()
        quantity = int(data.get('quantity', 0))
        price = float(data.get('price', 0))
        description = data.get('description', '').strip()
        
        # Validaciones
        if not name:
            return jsonify({'success': False, 'message': 'El nombre es requerido'}), 400
        if quantity < 0:
            return jsonify({'success': False, 'message': 'La cantidad debe ser positiva'}), 400
        if price < 0:
            return jsonify({'success': False, 'message': 'El precio debe ser positivo'}), 400
        
        # Crear producto
        product = Product(next_id, name, quantity, price, description)
        inventory[next_id] = product
        next_id += 1
        
        return jsonify({
            'success': True, 
            'message': 'Producto creado exitosamente',
            'product': product.to_dict()
        }), 201
        
    except (ValueError, TypeError) as e:
        return jsonify({'success': False, 'message': f'Error en los datos: {str(e)}'}), 400


@app.route('/api/product/<int:product_id>', methods=['PUT', 'POST'])
def update_product(product_id):
    """API: Actualizar un producto existente (UPDATE)"""
    product = inventory.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'message': 'Producto no encontrado'}), 404
    
    data = request.form if request.form else request.get_json()
    
    try:
        # Actualizar campos si se proporcionan
        if 'name' in data:
            name = data['name'].strip()
            if name:
                product.name = name
        
        if 'quantity' in data:
            quantity = int(data['quantity'])
            if quantity >= 0:
                product.quantity = quantity
        
        if 'price' in data:
            price = float(data['price'])
            if price >= 0:
                product.price = price
        
        if 'description' in data:
            product.description = data['description'].strip()
        
        return jsonify({
            'success': True,
            'message': 'Producto actualizado exitosamente',
            'product': product.to_dict()
        })
        
    except (ValueError, TypeError) as e:
        return jsonify({'success': False, 'message': f'Error en los datos: {str(e)}'}), 400


@app.route('/api/product/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """API: Eliminar un producto (DELETE)"""
    product = inventory.pop(product_id, None)
    
    if product:
        return jsonify({
            'success': True,
            'message': f'Producto "{product.name}" eliminado exitosamente'
        })
    
    return jsonify({'success': False, 'message': 'Producto no encontrado'}), 404


@app.route('/clear', methods=['POST'])
def clear_inventory():
    """Limpiar todo el inventario (para testing)"""
    global inventory, next_id
    inventory.clear()
    next_id = 1
    return jsonify({'success': True, 'message': 'Inventario limpiado'})


if __name__ == '__main__':
    # Agregar algunos productos de ejemplo
    create_product_data = [
        {'name': 'Laptop HP', 'quantity': 10, 'price': 850.00, 'description': 'Laptop HP Core i5'},
        {'name': 'Mouse Logitech', 'quantity': 50, 'price': 25.50, 'description': 'Mouse inalámbrico'},
        {'name': 'Teclado Mecánico', 'quantity': 30, 'price': 75.00, 'description': 'Teclado RGB'}
    ]
    
    for data in create_product_data:
        product = Product(next_id, data['name'], data['quantity'], data['price'], data['description'])
        inventory[next_id] = product
        next_id += 1
    
    print("\n" + "="*60)
    print("🚀 SERVIDOR DE INVENTARIO INICIADO")
    print("="*60)
    print(f"📦 Productos en inventario: {len(inventory)}")
    print("🌐 URL: http://127.0.0.1:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000, use_reloader=False)
