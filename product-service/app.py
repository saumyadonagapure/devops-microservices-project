from flask import Flask, request, jsonify

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Phone"}
]

@app.route("/add-product", methods=["POST"])
def add_product():
    data = request.json
    products.append(data)
    return jsonify({"message": "Product added", "product": data})

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "Product service running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)