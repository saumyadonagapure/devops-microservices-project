from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/pay')
def pay():
    return jsonify({"status": "Payment Successful"})

@app.route('/health')
def health():
    return {"status": "Payment service running"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)