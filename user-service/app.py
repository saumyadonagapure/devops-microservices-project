from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

users = [
    {"id": 1, "name": "Saumya"},
    {"id": 2, "name": "Ramya"}
]

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    users.append(data)
    return jsonify({"message": "User registered", "user": data})

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "User service running"})

@app.route("/products-from-user", methods=["GET"])
def get_products_from_user():
    response = requests.get("http://product-service:5001/products")
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)