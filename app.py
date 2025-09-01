import pandas as pd
from flask import Flask, jsonify, request, render_template  # <-- Add request

app = Flask(__name__)

try:
    df = pd.read_excel('data.xlsx')
    products_data = df.to_dict(orient='records')
except FileNotFoundError:
    print("Error: data.xlsx not found. Make sure the file is in the same directory.")
    products_data = []

@app.route('/api/products', methods=['GET'])
def get_products():
    """Returns all products as a JSON list."""
    return jsonify(products_data)

@app.route('/api/products', methods=['POST'])
def add_product():
    """Adds a new product."""
    new_product = request.get_json()
    if not new_product or 'ProductID' not in new_product:
        return jsonify({"error": "ProductID is required"}), 400
    # Check for duplicate ProductID
    if any(p['ProductID'] == new_product['ProductID'] for p in products_data):
        return jsonify({"error": "ProductID already exists"}), 400
    products_data.append(new_product)
    # Save updated products_data to data.xlsx
    pd.DataFrame(products_data).to_excel('data.xlsx', index=False)
    return jsonify(new_product), 201

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Returns a single product matching the given ID."""
    product = next((p for p in products_data if p['ProductID'] == product_id), None)
    if product:
        return jsonify(product)
    else:
        return jsonify({"error": "Product not found"}), 404

@app.route('/')
def show_products():
    return render_template('products.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)