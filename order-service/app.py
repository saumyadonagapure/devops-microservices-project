from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/create-order')
def create_order():
    try:
        user = requests.get("http://user-service:5000/users").json()
        products = requests.get("http://product-service:5001/products").json()
        payment = requests.get("http://payment-service:5003/pay").json()
        
        return jsonify({
            "user": user,
            "products": products,
            "payment": payment,
            "order_status": "Order placed successfully"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health')
def health():
    return {"status": "Order service running"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)