from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json(silent=True)
    print("Webhook recibido:", data)
    return jsonify({"status": "success"}), 200


if __name__ == '__main__':
    app.run(port=5000)